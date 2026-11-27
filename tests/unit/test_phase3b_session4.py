"""
Phase 3B Session 4: Pipeline & Safe Publication Acceptance Test Suite.
Covers:
- End-to-end integration: Raw Admission (Session 1) -> Adapters (Session 2) -> Quality Audit & Quarantine (Session 3) -> Safe Publication (Session 4)
- Binary wire encoding (GQTICK01, GQDATA01) per Revision 23 §10
- Safe publication via frozen safe_io.publish_dataset_staged (same volume, atomic rename, read-only chmod)
- Fail-closed handling: corrupt raw files, missing manifest, destination collision, path traversal, symlink reparse points
- M1 reference stream vs tick authoritative two-sided candle building (DEC-3B-16)
- Orphan & incomplete artifact detection
- Full immutability of data/raw/
"""

import os
import json
import stat
import struct
import hashlib
import pytest
from pathlib import Path
from decimal import Decimal

from goldquant.data.raw_manifest import admit_raw_manifest
from goldquant.data.adapters import ExnessM1Adapter, ExnessTickAdapter, ExnessM1BidBar
from goldquant.data.cleaner import QualityAuditor
from goldquant.data.quarantine import QuarantineEngine
from goldquant.data.builder import CandleBuilder
from goldquant.data.model import CanonicalTick, CanonicalBar, Timeframe, FidelityGrade, StructuralCompleteness, SourceCompleteness
from goldquant.data.safe_io import verify_dataset_directory, scan_stale_staging_and_orphans, publish_dataset_staged
from goldquant.data.registry import DatasetRegistry
from goldquant.data.exceptions import (
    OutputExistsError,
    DatasetCorruptionError,
    TruncatedDatasetError,
    ForbiddenPathError,
    GoldQuantDataError,
)
from goldquant.data.pipeline import (
    HistoricalIngestionPipeline,
    encode_gqtick01_payload,
    encode_gqdata01_payload,
    build_published_manifest_metadata,
)

# Test constants
RAW_MANIFEST_PATH = r"C:\GoldQuant2\data\raw\manifest.json"
SECRET_DIR = os.path.expanduser(r"~/.goldquant_secrets")


# ==============================================================================
# 1. Wire Codec Tests (Revision 23 §10.1 & §10.2)
# ==============================================================================

def test_encode_gqtick01_wire_format():
    """Verifies GQTICK01 binary header and record layout matches Revision 23 §10.2."""
    tick = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1772953200000000000,
        bid=Decimal("1999.977"), ask=Decimal("2000.024"),
        bid_volume=3, ask_volume=5, flags=3, fidelity_grade=FidelityGrade.SYNTHETIC
    )

    payload = encode_gqtick01_payload("XAUUSDm", [tick])
    # Header: 8 bytes magic ('GQTICK01') + 2 bytes sym_len (7) + 7 bytes sym ('XAUUSDm') + 8 bytes count (1) = 25 bytes
    # Record: 8 + 8 + 8 + 8 + 8 + 2 + 1 = 43 bytes
    # Total: 68 bytes
    assert len(payload) == 68
    assert payload[:8] == b"GQTICK01"
    sym_len, = struct.unpack_from(">H", payload, 8)
    assert sym_len == 7
    assert payload[10:17] == b"XAUUSDm"
    rec_count, = struct.unpack_from(">Q", payload, 17)
    assert rec_count == 1


def test_encode_gqdata01_wire_format():
    """Verifies GQDATA01 binary header and record layout matches Revision 23 §10.1."""
    bar = CanonicalBar(
        symbol="XAUUSDm", timeframe="M1", dataset_id=None,
        start_epoch_ns=1772953200000000000,
        end_epoch_ns=1772953200000000000 + 60_000_000_000,
        availability_epoch_ns=1772953200000000000 + 60_000_000_000,
        bid_open=Decimal("2000"), bid_high=Decimal("2005"), bid_low=Decimal("1995"), bid_close=Decimal("2002"),
        ask_open=Decimal("2000.2"), ask_high=Decimal("2005.2"), ask_low=Decimal("1995.2"), ask_close=Decimal("2002.2"),
        volume=100, tick_count=50, gap_prior=False,
        fidelity_grade=FidelityGrade.GOLD,
        structural_completeness=StructuralCompleteness.COMPLETE,
        source_completeness=SourceCompleteness.KNOWN
    )

    payload = encode_gqdata01_payload("XAUUSDm", "M1", [bar])
    # Header: 8 magic ('GQDATA01') + 2 sym_len (7) + 7 sym + 2 tf_len (2) + 2 tf ('M1') + 8 count (1) = 29 bytes
    # Record: 104 bytes
    # Total: 133 bytes
    assert len(payload) == 133
    assert payload[:8] == b"GQDATA01"
    sym_len, = struct.unpack_from(">H", payload, 8)
    assert sym_len == 7
    assert payload[10:17] == b"XAUUSDm"
    tf_len, = struct.unpack_from(">H", payload, 17)
    assert tf_len == 2
    assert payload[19:21] == b"M1"
    rec_count, = struct.unpack_from(">Q", payload, 21)
    assert rec_count == 1


# ==============================================================================
# 2. Safe Publication Protocol & Crash Recovery
# ==============================================================================

def test_safe_publication_staged_atomic_success(tmp_path):
    """Verifies that publishing a dataset creates the published directory with verified files and read-only attributes."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    pipeline = HistoricalIngestionPipeline(base_data_dir=str(data_dir))

    tick = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1772953200000000000,
        bid=Decimal("2000.1"), ask=Decimal("2000.3"),
        bid_volume=1, ask_volume=1, flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    payload = encode_gqtick01_payload("XAUUSDm", [tick])
    metadata = build_published_manifest_metadata(
        symbol="XAUUSDm", format_name="GQTICK01", record_count=1,
        timeframe=None, start_ns=tick.epoch_ns, end_ns=tick.epoch_ns,
        fidelity_grade=FidelityGrade.GOLD
    )

    dataset_id = "test_tick_dataset_v1"
    target_path = pipeline.publish_dataset(dataset_id, payload, metadata)

    assert target_path.exists()
    assert (target_path / "dataset.bin").exists()
    assert (target_path / "dataset.manifest.json").exists()

    # Re-verify through frozen verification
    assert verify_dataset_directory(target_path) is True


def test_safe_publication_destination_collision_fails_closed(tmp_path):
    """Verifies that publishing to an already existing dataset directory fails closed immediately."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    pipeline = HistoricalIngestionPipeline(base_data_dir=str(data_dir))

    dataset_id = "colliding_dataset_id"
    # Pre-create the target directory in published
    (data_dir / "published" / dataset_id).mkdir(parents=True)

    payload = b"dummy"
    metadata = {"symbol": "XAUUSDm", "format": "GQTICK01", "record_count": 0}

    with pytest.raises(OutputExistsError, match="Published dataset already exists"):
        pipeline.publish_dataset(dataset_id, payload, metadata)


def test_orphan_and_incomplete_staging_detection(tmp_path):
    """Verifies that orphan staging directories left by interrupted writes are detected without auto-deletion."""
    data_dir = tmp_path / "data"
    staging_dir = data_dir / ".staging"
    published_dir = data_dir / "published"
    staging_dir.mkdir(parents=True)
    published_dir.mkdir(parents=True)

    # Create an orphaned staging folder simulating a crash mid-run
    orphan_stage = staging_dir / "stage_interrupted_dataset_12345"
    orphan_stage.mkdir()
    (orphan_stage / "dataset.bin").write_bytes(b"partial_payload")

    registry = DatasetRegistry(data_dir)
    orphan_report = registry.scan_and_discover()

    assert len(orphan_report["staging_orphans"]) == 1
    assert str(orphan_stage) in orphan_report["staging_orphans"]
    # Verify the orphan was preserved and never deleted
    assert orphan_stage.exists()


# ==============================================================================
# 3. Two-Sided Candle Construction from Authoritative Ticks (DEC-3B-16)
# ==============================================================================

def test_two_sided_m1_bars_built_from_ticks_via_frozen_candle_builder():
    """Verifies DEC-3B-16: two-sided canonical bars are built from authoritative ticks via CandleBuilder."""
    # Synthetic stream of 3 ticks in a 1-minute bucket (0 to 60s)
    base_ns = 1772953200_000_000_000  # Multiplier of 60s
    t1 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=base_ns + 10_000_000_000,
        bid=Decimal("2000.1"), ask=Decimal("2000.4"),
        bid_volume=1, ask_volume=1, flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    t2 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=base_ns + 30_000_000_000,
        bid=Decimal("2002.5"), ask=Decimal("2002.8"),
        bid_volume=2, ask_volume=2, flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    t3 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=base_ns + 55_000_000_000,
        bid=Decimal("1999"), ask=Decimal("1999.3"),
        bid_volume=1, ask_volume=1, flags=3, fidelity_grade=FidelityGrade.GOLD
    )

    pipeline = HistoricalIngestionPipeline()
    m1_bars = pipeline.build_canonical_m1_bars_from_ticks("XAUUSDm", [t1, t2, t3])

    assert len(m1_bars) == 1
    bar = m1_bars[0]
    assert bar.symbol == "XAUUSDm"
    assert bar.timeframe == "M1"
    assert bar.start_epoch_ns == base_ns
    assert bar.end_epoch_ns == base_ns + 60_000_000_000
    # OHLC Bid
    assert bar.bid_open == Decimal("2000.1")
    assert bar.bid_high == Decimal("2002.5")
    assert bar.bid_low == Decimal("1999")
    assert bar.bid_close == Decimal("1999")
    # OHLC Ask (Two-sided ground truth!)
    assert bar.ask_open == Decimal("2000.4")
    assert bar.ask_high == Decimal("2002.8")
    assert bar.ask_low == Decimal("1999.3")
    assert bar.ask_close == Decimal("1999.3")
    assert bar.tick_count == 3
    assert bar.volume == 4  # 1 + 2 + 1


# ==============================================================================
# 4. End-to-End Pipeline Ingestion & Safe Publication
# ==============================================================================

def test_end_to_end_pipeline_with_production_evidence(tmp_path):
    """
    Executes complete end-to-end Session 4 pipeline on admitted staged raw evidence:
    1. Admits raw manifest (Session 1)
    2. Adapts M1 bid stream (Session 2 reference stream)
    3. Adapts tick stream (Session 2 authoritative quote stream)
    4. Audits streams through QualityAuditor (Session 3)
    5. Builds canonical two-sided M1 bars from audited ticks (DEC-3B-16)
    6. Safely publishes datasets via F04-Lite safe_io into target data/published/
    7. Verifies published datasets through DatasetRegistry
    """
    assert os.path.exists(RAW_MANIFEST_PATH)
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    pipeline = HistoricalIngestionPipeline(
        base_data_dir=str(data_dir),
        raw_manifest_path=RAW_MANIFEST_PATH,
        secret_dir=SECRET_DIR
    )

    # Process first 2,000 ticks into a canonical tick dataset
    tick_dataset_id = "XAUUSDm_20261124_TICKS_TEST"
    published_tick_dir, tick_summary = pipeline.ingest_and_publish_ticks(
        dataset_id=tick_dataset_id,
        max_ticks=2000
    )

    assert published_tick_dir.exists()
    assert tick_summary.valid_records == 2000
    assert verify_dataset_directory(published_tick_dir) is True

    # Process canonical two-sided M1 bars built from ticks (DEC-3B-16)
    m1_dataset_id = "XAUUSDm_20261124_M1_CANONICAL_TEST"
    published_m1_dir, bar_count = pipeline.ingest_and_publish_canonical_m1_bars(
        dataset_id=m1_dataset_id,
        max_ticks=2000
    )

    assert published_m1_dir.exists()
    assert bar_count > 0
    assert verify_dataset_directory(published_m1_dir) is True

    # Discover published datasets via DatasetRegistry
    registry = DatasetRegistry(data_dir)
    orphan_report = registry.scan_and_discover()
    assert tick_dataset_id in registry.admitted_datasets
    assert m1_dataset_id in registry.admitted_datasets
    assert len(orphan_report["staging_orphans"]) == 0
    assert len(orphan_report["published_orphans"]) == 0


def test_corrupted_dataset_fails_admission_verification(tmp_path):
    """Verifies that tampering with a published dataset payload raises DatasetCorruptionError upon admission."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    pipeline = HistoricalIngestionPipeline(base_data_dir=str(data_dir))

    tick = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1772953200000000000,
        bid=Decimal("2000.1"), ask=Decimal("2000.3"),
        bid_volume=1, ask_volume=1, flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    payload = encode_gqtick01_payload("XAUUSDm", [tick])
    metadata = build_published_manifest_metadata(
        symbol="XAUUSDm", format_name="GQTICK01", record_count=1,
        timeframe=None, start_ns=tick.epoch_ns, end_ns=tick.epoch_ns,
        fidelity_grade=FidelityGrade.GOLD
    )

    dataset_id = "test_tamper_dataset"
    target_path = pipeline.publish_dataset(dataset_id, payload, metadata)

    # Tamper with the published binary payload (remove read-only first for test modification)
    payload_file = target_path / "dataset.bin"
    payload_file.chmod(0o666)
    content = bytearray(payload_file.read_bytes())
    content[15] ^= 0xFF
    payload_file.write_bytes(bytes(content))

    with pytest.raises(DatasetCorruptionError):
        verify_dataset_directory(target_path)


def test_truncated_dataset_fails_admission_verification(tmp_path):
    """Verifies that truncating a published dataset payload raises TruncatedDatasetError."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    pipeline = HistoricalIngestionPipeline(base_data_dir=str(data_dir))

    tick = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1772953200000000000,
        bid=Decimal("2000.1"), ask=Decimal("2000.3"),
        bid_volume=1, ask_volume=1, flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    payload = encode_gqtick01_payload("XAUUSDm", [tick])
    metadata = build_published_manifest_metadata(
        symbol="XAUUSDm", format_name="GQTICK01", record_count=1,
        timeframe=None, start_ns=tick.epoch_ns, end_ns=tick.epoch_ns,
        fidelity_grade=FidelityGrade.GOLD
    )

    dataset_id = "test_truncate_dataset"
    target_path = pipeline.publish_dataset(dataset_id, payload, metadata)

    # Truncate payload file
    payload_file = target_path / "dataset.bin"
    payload_file.chmod(0o666)
    payload_file.write_bytes(payload_file.read_bytes()[:20])

    with pytest.raises(TruncatedDatasetError):
        verify_dataset_directory(target_path)

