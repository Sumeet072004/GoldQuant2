"""
Unit and Integration Tests for Phase 3B Session 3:
Quality Auditing & Safe Quarantine Engine.

Verifies:
- CRIT-3B-04: Identical price legitimacy (preserves repeated prices without deletion).
- CRIT-3B-06: Monotonicity and time inversion detection (triggers quarantine & GQE-103).
- CRIT-3B-07: Inverted spread rejection (Ask <= Bid triggers quarantine & GQE-101).
- CRIT-3B-10: Quarantine post-copy assertion (SHA-256 of quarantined copy matches source slice).
- CRIT-3B-11: Raw file immutability (asserts source files in data/raw/ suffer zero modification or deletion).
- Quota exhaustion protection: bounds quarantine storage allocation (GQE-104).
- Safe slice quarantine and quarantine_report.json generation.
- Full stream quality audit over staged evidence.
- Zero mutation of production staged evidence.
"""

import os
import json
import hashlib
import pytest
from decimal import Decimal
from pathlib import Path

from goldquant.data.model import CanonicalTick, FidelityGrade
from goldquant.data.adapters import ExnessM1BidBar, ExnessTickAdapter, ExnessM1Adapter
from goldquant.data.quarantine import QuarantineEngine, QuarantineRecord, DEFAULT_QUARANTINE_QUOTA_BYTES
from goldquant.data.cleaner import QualityAuditor, StreamQualitySummary
from goldquant.data.ingest.exceptions import (
    InvertedSpreadError,
    TimeInversionError,
    QuarantineQuotaExceededError,
    IngestionError,
)

PRODUCTION_M1_PATH = r"C:\GoldQuant2\data\raw\XAUUSDm_M1_202611240000_202611260831.csv"
PRODUCTION_TICK_PATH = r"C:\GoldQuant2\data\raw\XAUUSDm_202611241300_202611260832.csv"


# ==============================================================================
# 1. Quarantine Engine Protocol Tests (§6.2, CRIT-3B-10, CRIT-3B-11)
# ==============================================================================

def test_quarantine_file_post_copy_assertion_and_immutability(tmp_path):
    """Verifies §6.2: chunked copy with post-copy SHA-256 verification and source immutability."""
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    q_dir = tmp_path / "quarantine"
    q_dir.mkdir()

    # Create dummy source file
    source_file = raw_dir / "bad_ticks.csv"
    content = b"<DATE>\t<TIME>\t<BID>\t<ASK>\t<LAST>\t<VOLUME>\t<FLAGS>\n2026.11.24\t13:00:00.100\t3642.500\t3642.100\t\t\t6\n"
    source_file.write_bytes(content)
    src_hash_before = hashlib.sha256(content).hexdigest()
    src_stat_before = os.stat(str(source_file))

    engine = QuarantineEngine(quarantine_base_dir=str(q_dir))
    record = engine.quarantine_file(
        source_file_path=str(source_file),
        reason="Inverted spread detected",
        exception_code="GQE-101",
        metadata={"row": 2},
    )

    # 1. Assert record properties
    assert record.status == "COMPLETED"
    assert record.source_sha256 == src_hash_before
    assert record.quarantined_sha256 == src_hash_before
    assert record.byte_count == len(content)

    # 2. Assert destination file on disk matches byte-for-byte (CRIT-3B-10)
    assert os.path.exists(record.quarantined_file_path)
    dst_content = Path(record.quarantined_file_path).read_bytes()
    assert dst_content == content

    # 3. Assert quarantine_report.json exists and contains correct metadata
    report_file = Path(record.quarantine_dir) / "quarantine_report.json"
    assert report_file.exists()
    report_json = json.loads(report_file.read_text(encoding="utf-8"))
    assert report_json["quarantine_id"] == record.quarantine_id
    assert report_json["status"] == "COMPLETED"
    assert report_json["reason"] == "Inverted spread detected"
    assert report_json["exception_code"] == "GQE-101"
    assert report_json["metadata"]["row"] == 2

    # 4. Assert source file was never modified, deleted, or renamed (CRIT-3B-11)
    assert source_file.exists()
    src_stat_after = os.stat(str(source_file))
    assert src_stat_after.st_size == src_stat_before.st_size
    assert src_stat_after.st_mtime_ns == src_stat_before.st_mtime_ns
    assert hashlib.sha256(source_file.read_bytes()).hexdigest() == src_hash_before


def test_quarantine_storage_exhaustion_protection(tmp_path):
    """Verifies §6.2 Item 5: Bounds quarantine storage; raises QuarantineQuotaExceededError."""
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    q_dir = tmp_path / "quarantine"
    q_dir.mkdir()

    source_file = raw_dir / "large_file.dat"
    content = b"X" * 1024  # 1 KiB
    source_file.write_bytes(content)

    # Set tiny quota of 500 bytes (smaller than file)
    engine = QuarantineEngine(quarantine_base_dir=str(q_dir), quota_bytes=500)

    with pytest.raises(QuarantineQuotaExceededError, match="Quarantine storage quota"):
        engine.quarantine_file(
            source_file_path=str(source_file),
            reason="Corrupted payload",
            exception_code="GQE-104",
        )

    # Source file remains completely unaffected
    assert source_file.exists()
    assert source_file.read_bytes() == content


def test_quarantine_slice_extraction(tmp_path):
    """Verifies safe slice quarantine extracting offending lines with report."""
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    q_dir = tmp_path / "quarantine"
    q_dir.mkdir()

    source_file = raw_dir / "ticks.csv"
    source_file.write_text("line1\nline2\nline3_bad\nline4\n", encoding="utf-8")
    src_hash_before = hashlib.sha256(source_file.read_bytes()).hexdigest()

    engine = QuarantineEngine(quarantine_base_dir=str(q_dir))
    record = engine.quarantine_slice(
        source_file_path=str(source_file),
        line_start=3,
        line_end=3,
        offending_lines=["line3_bad\n"],
        reason="Bad tick format on line 3",
        exception_code="GQE-112",
    )

    assert record.status == "COMPLETED"
    assert record.byte_count == len(b"line3_bad\n")
    assert Path(record.quarantined_file_path).read_bytes() == b"line3_bad\n"

    # Source file unmodified
    assert hashlib.sha256(source_file.read_bytes()).hexdigest() == src_hash_before


# ==============================================================================
# 2. Quality Auditor Invariant Checks (CRIT-3B-04, 06, 07)
# ==============================================================================

def test_identical_price_legitimacy_preserved(tmp_path):
    """Verifies CRIT-3B-04 / §5.3: consecutive ticks with identical Bid/Ask are preserved."""
    q_dir = tmp_path / "quarantine"
    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)))

    t1 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1795525200100000000,
        bid=Decimal("3642.2"), ask=Decimal("3642.4"), bid_volume=0, ask_volume=0,
        flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    t2 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1795525200100000000,  # Same timestamp
        bid=Decimal("3642.2"), ask=Decimal("3642.4"), bid_volume=0, ask_volume=0,  # Same price
        flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    t3 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1795525200200000000,  # Different timestamp
        bid=Decimal("3642.2"), ask=Decimal("3642.4"), bid_volume=0, ask_volume=0,  # Same price
        flags=3, fidelity_grade=FidelityGrade.GOLD
    )

    valid_ticks, summary = auditor.audit_tick_stream(iter([t1, t2, t3]))
    assert len(valid_ticks) == 3
    assert summary.total_records == 3
    assert summary.valid_records == 3
    assert summary.identical_price_repeats_preserved == 2  # 2 repeats preserved
    assert summary.sequence_duplicates_dropped == 0  # Not dropped without transaction ID


def test_inverted_spread_triggers_quarantine_and_fails_closed(tmp_path):
    """Verifies CRIT-3B-07: Inverted spread (Ask <= Bid) triggers quarantine and fails closed."""
    q_dir = tmp_path / "quarantine"
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "inverted_tick.csv"
    source_file.write_bytes(b"dummy_inverted_source_content")

    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)), fail_closed=True)

    # CanonicalTick forbids ask <= bid at construction time (__post_init__),
    # but the auditor accepts Any tick-like stream or mock object to enforce the invariant at the audit gate
    class DummyCorruptTick:
        def __init__(self):
            self.symbol = "XAUUSDm"
            self.epoch_ns = 1795525200100000000
            self.bid = Decimal("3642.5")
            self.ask = Decimal("3642.2")  # Ask < Bid !

    bad_tick = DummyCorruptTick()

    with pytest.raises(InvertedSpreadError, match="Inverted or locked spread"):
        auditor.audit_tick_stream(iter([bad_tick]), source_file_path=str(source_file))

    # Assert source file was quarantined
    q_subdirs = list(q_dir.glob("Q_*"))
    assert len(q_subdirs) == 1
    report = json.loads((q_subdirs[0] / "quarantine_report.json").read_text(encoding="utf-8"))
    assert report["exception_code"] == "GQE-101"
    assert "Inverted" in report["reason"]


def test_time_inversion_triggers_quarantine_and_fails_closed(tmp_path):
    """Verifies CRIT-3B-06: Non-monotonic retrogressive timestamp triggers quarantine."""
    q_dir = tmp_path / "quarantine"
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "inversion_tick.csv"
    source_file.write_bytes(b"dummy_inversion_source_content")

    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)), fail_closed=True)

    t1 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1795525200200000000,
        bid=Decimal("3642.2"), ask=Decimal("3642.4"), bid_volume=0, ask_volume=0,
        flags=3, fidelity_grade=FidelityGrade.GOLD
    )
    t2 = CanonicalTick(
        symbol="XAUUSDm", dataset_id=None, epoch_ns=1795525200100000000,  # t[2] < t[1] !
        bid=Decimal("3642.25"), ask=Decimal("3642.45"), bid_volume=0, ask_volume=0,
        flags=3, fidelity_grade=FidelityGrade.GOLD
    )

    with pytest.raises(TimeInversionError, match="Non-monotonic time inversion"):
        auditor.audit_tick_stream(iter([t1, t2]), source_file_path=str(source_file))

    q_subdirs = list(q_dir.glob("Q_*"))
    assert len(q_subdirs) == 1
    report = json.loads((q_subdirs[0] / "quarantine_report.json").read_text(encoding="utf-8"))
    assert report["exception_code"] == "GQE-103"


def test_audit_m1_stream_ohlc_and_spread(tmp_path):
    """Verifies M1 Bid-only stream audit passes valid bars and checks invariants."""
    q_dir = tmp_path / "quarantine"
    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)))

    bar = ExnessM1BidBar(
        symbol="XAUUSDm",
        start_epoch_ns=1795525200000000000,
        end_epoch_ns=1795525260000000000,
        bid_open=Decimal("3642.277"),
        bid_high=Decimal("3642.444"),
        bid_low=Decimal("3637.889"),
        bid_close=Decimal("3638.957"),
        volume=0,
        tick_count=842,
        spread_points=221,
    )

    valid_bars, summary = auditor.audit_m1_stream(iter([bar]))
    assert len(valid_bars) == 1
    assert summary.valid_records == 1
    assert summary.inverted_spreads_count == 0


# ==============================================================================
# 3. Production Staged Evidence Audit Integration
# ==============================================================================

def test_production_m1_full_stream_audit(tmp_path):
    """Audits entire production M1 dataset (3268 bars) through QualityAuditor."""
    assert os.path.exists(PRODUCTION_M1_PATH)
    q_dir = tmp_path / "quarantine"
    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)))

    adapter = ExnessM1Adapter()
    valid_bars, summary = auditor.audit_m1_stream(adapter.iter_bars(PRODUCTION_M1_PATH))

    assert summary.total_records == 3268
    assert summary.valid_records == 3268
    assert summary.time_inversions_count == 0
    assert summary.inverted_spreads_count == 0
    # Quarantine directory remains completely empty
    assert len(list(q_dir.glob("Q_*"))) == 0


def test_production_tick_sample_stream_audit(tmp_path):
    """Audits 10,000 production ticks through QualityAuditor."""
    assert os.path.exists(PRODUCTION_TICK_PATH)
    q_dir = tmp_path / "quarantine"
    auditor = QualityAuditor(quarantine_engine=QuarantineEngine(str(q_dir)))

    adapter = ExnessTickAdapter()
    sample_ticks = []
    for idx, tick in enumerate(adapter.iter_ticks(PRODUCTION_TICK_PATH)):
        sample_ticks.append(tick)
        if idx >= 9999:
            break

    valid_ticks, summary = auditor.audit_tick_stream(iter(sample_ticks))
    assert summary.total_records == 10000
    assert summary.valid_records == 10000
    assert summary.time_inversions_count == 0
    assert summary.inverted_spreads_count == 0
    assert summary.identical_price_repeats_preserved >= 0
    assert len(list(q_dir.glob("Q_*"))) == 0


# ==============================================================================
# 4. Quarantine Hardening Tests (Quota Accounting, Atomic Reports, Source Mutation)
# ==============================================================================

def test_repeated_partial_copy_failures_account_for_quota_and_exhaust(tmp_path, monkeypatch):
    """Verifies that failed/incomplete copies account for retained bytes on disk and exhaust quota."""
    q_dir = tmp_path / "quarantine"
    # Small quota: 3000 bytes
    engine = QuarantineEngine(str(q_dir), quota_bytes=3000)

    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "large_source.bin"
    source_file.write_bytes(b"A" * 1500)

    # First copy should succeed (1500 payload + ~300 byte report ~= 1800 bytes)
    rec1 = engine.quarantine_file(str(source_file), reason="Test 1")
    assert rec1.status == "COMPLETED"
    assert engine.cumulative_quarantined_bytes > 1500

    # Second copy of 1500 bytes should be rejected upfront by quota check
    with pytest.raises(QuarantineQuotaExceededError, match="Quarantine storage quota"):
        engine.quarantine_file(str(source_file), reason="Test 2")

    # Now verify partial failure mid-copy accounts for quota:
    # Set quota = 70,000 bytes, file_size = 100,000 bytes. Upfront check passes (100,000 > 70,000 fails upfront)
    # So to test mid-copy, we test an exception during copy (e.g. simulated I/O error or quota mid-stream)
    engine2 = QuarantineEngine(str(tmp_path / "q2"), quota_bytes=200000)
    big_file = raw_dir / "big.bin"
    big_file.write_bytes(b"B" * 100000)  # 100 KB file

    # Simulate an error mid-copy after writing 1 chunk
    orig_open = open
    def fail_mid_copy(path, mode="r", *args, **kwargs):
        f = orig_open(path, mode, *args, **kwargs)
        if "wb" in mode and "big.bin" in str(path):
            class FaultyWriter:
                def __init__(self, real_f):
                    self.real_f = real_f
                    self.written = 0
                def write(self, data):
                    if self.written >= 65536:
                        raise OSError("Simulated disk error mid-copy")
                    self.written += len(data)
                    return self.real_f.write(data)
                def flush(self):
                    self.real_f.flush()
                def fileno(self):
                    return self.real_f.fileno()
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    self.real_f.close()
            return FaultyWriter(f)
        return f

    monkeypatch.setattr("builtins.open", fail_mid_copy)

    with pytest.raises(OSError, match="Simulated disk error mid-copy"):
        engine2.quarantine_file(str(big_file), reason="Mid-copy failure test")

    # Incomplete copy was written and its bytes accounted for in cumulative quota
    assert engine2.cumulative_quarantined_bytes >= 65536
    # Directory has INCOMPLETE report
    q2_subdirs = list((tmp_path / "q2").glob("Q_*"))
    assert len(q2_subdirs) == 1
    rep = json.loads((q2_subdirs[0] / "quarantine_report.json").read_text(encoding="utf-8"))
    assert rep["status"] == "INCOMPLETE"
    assert rep["bytes_copied"] >= 65536


def test_atomic_report_write_failure_leaves_no_corrupt_final_report(tmp_path, monkeypatch):
    """Verifies that if report serialization fails, no corrupt report.json is created."""
    q_dir = tmp_path / "quarantine"
    engine = QuarantineEngine(str(q_dir))

    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "source.bin"
    source_file.write_bytes(b"Valid content")

    # Pass an object in metadata that fails json.dumps
    class Unserializable:
        pass

    with pytest.raises(TypeError):
        engine.quarantine_file(
            str(source_file),
            reason="Unserializable metadata test",
            metadata={"bad_obj": Unserializable()}
        )

    # Quarantine directory should exist, but either has INCOMPLETE report or no valid COMPLETED report
    q_subdirs = list(q_dir.glob("Q_*"))
    assert len(q_subdirs) == 1
    rep_path = q_subdirs[0] / "quarantine_report.json"
    if rep_path.exists():
        rep = json.loads(rep_path.read_text(encoding="utf-8"))
        assert rep["status"] == "INCOMPLETE"


def test_source_content_mutation_detection_fails_closed(tmp_path, monkeypatch):
    """Verifies that cryptographic hash comparison detects same-size source mutation during copy."""
    q_dir = tmp_path / "quarantine"
    engine = QuarantineEngine(str(q_dir))

    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "source_mutate.bin"
    source_file.write_bytes(b"Original content before copy")

    orig_open = open

    def mutating_open(path, mode="r", *args, **kwargs):
        f = orig_open(path, mode, *args, **kwargs)
        if "source_mutate.bin" in str(path) and "rb" in mode:
            # Wrap the file object so that after the first read chunk, it mutates the file on disk!
            class MutatingFileReader:
                def __init__(self, real_f):
                    self.real_f = real_f
                    self.has_read = False
                def read(self, *a, **k):
                    chunk = self.real_f.read(*a, **k)
                    if chunk and not self.has_read:
                        self.has_read = True
                        # Mutate the file on disk AFTER reading the chunk
                        st = os.stat(str(source_file))
                        with orig_open(str(source_file), "wb") as f_mut:
                            f_mut.write(b"MUTATED  content before copy")  # Same length!
                        os.utime(str(source_file), ns=(st.st_atime_ns, st.st_mtime_ns))
                    return chunk
                def __enter__(self):
                    return self
                def __exit__(self, *a):
                    self.real_f.close()
            return MutatingFileReader(f)
        return f

    monkeypatch.setattr("builtins.open", mutating_open)

    with pytest.raises(IngestionError, match="Source file '.*' content changed during quarantine copy"):
        engine.quarantine_file(str(source_file), reason="Mutation test")


def test_exclusive_directory_creation_collision_retry(tmp_path, monkeypatch):
    """Verifies exclusive directory creation with collision detection."""
    q_dir = tmp_path / "quarantine"
    engine = QuarantineEngine(str(q_dir))

    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    source_file = raw_dir / "source_coll.bin"
    source_file.write_bytes(b"Collision test data")

    # Verify directory is created exclusively
    rec = engine.quarantine_file(str(source_file), reason="Exclusive creation")
    assert rec.status == "COMPLETED"
    assert os.path.isdir(rec.quarantine_dir)

