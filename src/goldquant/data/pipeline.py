"""
Historical Ingestion Pipeline & Safe Publication Subsystem.
Phase 3B Session 4 Deliverable.
Implements:
- Binary codecs: GQTICK01 (§10.2) and GQDATA01 (§10.1)
- Authoritative two-sided candle construction from ticks (DEC-3B-16)
- Integration: Session 1 admission -> Session 2 adapters -> Session 3 quality audit -> Session 4 publication
- Atomic directory publication via frozen safe_io.publish_dataset_staged (F04-Lite Alternative 2)
"""

import os
import json
import stat
import struct
import hashlib
from pathlib import Path
from decimal import Decimal
from typing import Optional, List, Dict, Any, Tuple, Iterator

from goldquant.data.decimal_contract import (
    price_to_wire,
    wire_to_price,
    check_decimal_object,
    check_price_domain,
)
from goldquant.data.model import (
    CanonicalTick,
    CanonicalBar,
    Timeframe,
    FidelityGrade,
    StructuralCompleteness,
    SourceCompleteness,
)
from goldquant.data.raw_manifest import admit_raw_manifest
from goldquant.data.adapters import ExnessM1Adapter, ExnessTickAdapter, ExnessM1BidBar
from goldquant.data.cleaner import QualityAuditor, StreamQualitySummary
from goldquant.data.quarantine import QuarantineEngine
from goldquant.data.builder import CandleBuilder
from goldquant.data.safe_io import (
    publish_dataset_staged,
    verify_dataset_directory,
    scan_stale_staging_and_orphans,
    assert_same_volume,
)
from goldquant.data.exceptions import (
    OutputExistsError,
    DatasetCorruptionError,
    TruncatedDatasetError,
    InvalidPriceBoundsError,
    FieldTypeError,
    StreamIOError,
)

# Binary wire format headers
GQTICK01_MAGIC = b"GQTICK01"
GQDATA01_MAGIC = b"GQDATA01"


# ==============================================================================
# Binary Wire Codecs (Revision 23 §10)
# ==============================================================================

def encode_gqtick01_payload(symbol: str, ticks: List[CanonicalTick]) -> bytes:
    """
    Serializes a list of CanonicalTick into canonical GQTICK01 binary format (§10.2, §10.3).
    Header:
      magic (8 bytes) 'GQTICK01'
      symbol_len (uint16_be)
      symbol (ASCII)
      record_count (uint64_be)
    Record (43 bytes):
      epoch_ns (int64_be)
      bid (int64_be price wire)
      ask (int64_be price wire)
      bid_volume (uint64_be)
      ask_volume (uint64_be)
      flags (uint16_be)
      fidelity_grade (uint8)
    """
    sym_bytes = symbol.encode("ascii")
    rec_count = len(ticks)
    # Header: 8 + 2 + len + 8 = 18 + len
    header = struct.pack(f">8sH{len(sym_bytes)}sQ", GQTICK01_MAGIC, len(sym_bytes), sym_bytes, rec_count)
    
    records = bytearray()
    for t in ticks:
        bid_w = price_to_wire(t.bid)
        ask_w = price_to_wire(t.ask)
        rec = struct.pack(
            ">qqqQQHB",
            t.epoch_ns,
            bid_w,
            ask_w,
            t.bid_volume,
            t.ask_volume,
            t.flags,
            int(t.fidelity_grade)
        )
        records.extend(rec)

    return bytes(header + records)


def encode_gqdata01_payload(symbol: str, timeframe: str, bars: List[CanonicalBar]) -> bytes:
    """
    Serializes a list of CanonicalBar into canonical GQDATA01 binary format (§10.1).
    Header:
      magic (8 bytes) 'GQDATA01'
      symbol_len (uint16_be)
      symbol (ASCII)
      timeframe_len (uint16_be = 2)
      timeframe (ASCII = 'M1' / 'M3')
      record_count (uint64_be)
    Record (104 bytes, struct >qqq8qQIBBBB):
      start_epoch_ns (int64)
      end_epoch_ns (int64)
      availability_epoch_ns (int64)
      bid_open, bid_high, bid_low, bid_close, ask_open, ask_high, ask_low, ask_close (8 * int64)
      volume (uint64)
      tick_count (uint32)
      gap_prior (uint8, 0/1)
      fidelity_grade (uint8)
      structural_completeness (uint8)
      source_completeness (uint8)
    """
    sym_bytes = symbol.encode("ascii")
    tf_bytes = timeframe.encode("ascii")
    rec_count = len(bars)
    
    header = struct.pack(
        f">8sH{len(sym_bytes)}sH{len(tf_bytes)}sQ",
        GQDATA01_MAGIC,
        len(sym_bytes),
        sym_bytes,
        len(tf_bytes),
        tf_bytes,
        rec_count,
    )

    records = bytearray()
    for b in bars:
        bo_w = price_to_wire(b.bid_open)
        bh_w = price_to_wire(b.bid_high)
        bl_w = price_to_wire(b.bid_low)
        bc_w = price_to_wire(b.bid_close)
        ao_w = price_to_wire(b.ask_open)
        ah_w = price_to_wire(b.ask_high)
        al_w = price_to_wire(b.ask_low)
        ac_w = price_to_wire(b.ask_close)

        rec = struct.pack(
            ">qqq8qQIBBBB",
            b.start_epoch_ns,
            b.end_epoch_ns,
            b.availability_epoch_ns,
            bo_w, bh_w, bl_w, bc_w,
            ao_w, ah_w, al_w, ac_w,
            b.volume,
            b.tick_count,
            1 if b.gap_prior else 0,
            int(b.fidelity_grade),
            int(b.structural_completeness),
            int(b.source_completeness),
        )
        records.extend(rec)

    return bytes(header + records)


def build_published_manifest_metadata(
    symbol: str,
    format_name: str,
    record_count: int,
    timeframe: Optional[str] = None,
    start_ns: Optional[int] = None,
    end_ns: Optional[int] = None,
    fidelity_grade: FidelityGrade = FidelityGrade.GOLD,
    extra_metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Assembles manifest metadata dict conforming to Revision 23 dataset manifest schema."""
    meta: Dict[str, Any] = {
        "manifest_schema_version": 1,
        "symbol": symbol,
        "format": format_name,
        "record_count": record_count,
        "fidelity_grade": int(fidelity_grade),
        "tzdata_version": "2026.2",
    }
    if timeframe:
        meta["timeframe"] = timeframe
    if start_ns is not None:
        meta["start_epoch_ns"] = start_ns
    if end_ns is not None:
        meta["end_epoch_ns"] = end_ns
    if extra_metadata:
        meta.update(extra_metadata)
    return meta


# ==============================================================================
# Historical Ingestion Pipeline
# ==============================================================================

class HistoricalIngestionPipeline:
    """
    End-to-end historical market data ingestion and publication orchestrator.
    Integrates Sessions 1, 2, 3, and 4 into an atomic, safe publication pipeline.
    """

    def __init__(
        self,
        base_data_dir: str = r"C:\GoldQuant2\data",
        raw_manifest_path: str = r"C:\GoldQuant2\data\raw\manifest.json",
        secret_dir: Optional[str] = None,
    ):
        self.base_data_dir = Path(base_data_dir)
        self.staging_root = self.base_data_dir / ".staging"
        self.published_root = self.base_data_dir / "published"
        self.quarantine_dir = self.base_data_dir / "quarantine"
        self.raw_dir = self.base_data_dir / "raw"
        self.raw_manifest_path = Path(raw_manifest_path)
        self.secret_dir = secret_dir or os.path.expanduser(r"~/.goldquant_secrets")

        self.quarantine_engine = QuarantineEngine(str(self.quarantine_dir))
        self.quality_auditor = QualityAuditor(quarantine_engine=self.quarantine_engine)

    def publish_dataset(
        self,
        dataset_id: str,
        payload_bytes: bytes,
        manifest_metadata: Dict[str, Any],
    ) -> Path:
        """Publishes binary dataset into data/published/<dataset_id>/ via safe_io."""
        self.staging_root.mkdir(parents=True, exist_ok=True)
        self.published_root.mkdir(parents=True, exist_ok=True)

        return publish_dataset_staged(
            staging_root=self.staging_root,
            published_root=self.published_root,
            dataset_id=dataset_id,
            payload_bytes=payload_bytes,
            manifest_metadata=manifest_metadata,
        )

    def build_canonical_m1_bars_from_ticks(
        self, symbol: str, ticks: List[CanonicalTick]
    ) -> List[CanonicalBar]:
        """
        Synthesizes authoritative two-sided CanonicalBar (M1) records from audited ticks (DEC-3B-16).
        Uses exact integer nanosecond alignment (60s buckets).
        """
        if not ticks:
            return []

        bucket_ns = Timeframe.get_ns("M1")
        bars: List[CanonicalBar] = []

        current_bucket_ticks: List[CanonicalTick] = []
        current_bucket_start_ns: Optional[int] = None

        for tick in ticks:
            b_start = (tick.epoch_ns // bucket_ns) * bucket_ns
            if current_bucket_start_ns is None:
                current_bucket_start_ns = b_start

            if b_start != current_bucket_start_ns:
                # Synthesize completed bucket
                bar = self._synthesize_m1_bar_from_tick_bucket(
                    symbol, current_bucket_start_ns, current_bucket_ticks
                )
                bars.append(bar)
                current_bucket_ticks = [tick]
                current_bucket_start_ns = b_start
            else:
                current_bucket_ticks.append(tick)

        if current_bucket_ticks and current_bucket_start_ns is not None:
            bar = self._synthesize_m1_bar_from_tick_bucket(
                symbol, current_bucket_start_ns, current_bucket_ticks
            )
            bars.append(bar)

        return bars

    def _synthesize_m1_bar_from_tick_bucket(
        self, symbol: str, start_ns: int, bucket: List[CanonicalTick]
    ) -> CanonicalBar:
        bucket_ns = Timeframe.get_ns("M1")
        end_ns = start_ns + bucket_ns

        first = bucket[0]
        last = bucket[-1]

        bid_open = first.bid
        bid_close = last.bid
        ask_open = first.ask
        ask_close = last.ask

        bid_high = max(t.bid for t in bucket)
        bid_low = min(t.bid for t in bucket)
        ask_high = max(t.ask for t in bucket)
        ask_low = min(t.ask for t in bucket)

        total_vol = sum(t.bid_volume for t in bucket)
        if total_vol == 0:
            total_vol = len(bucket)

        return CanonicalBar(
            symbol=symbol,
            timeframe="M1",
            dataset_id=None,
            start_epoch_ns=start_ns,
            end_epoch_ns=end_ns,
            availability_epoch_ns=end_ns,
            bid_open=bid_open,
            bid_high=bid_high,
            bid_low=bid_low,
            bid_close=bid_close,
            ask_open=ask_open,
            ask_high=ask_high,
            ask_low=ask_low,
            ask_close=ask_close,
            volume=total_vol,
            tick_count=len(bucket),
            gap_prior=False,
            fidelity_grade=FidelityGrade.GOLD,
            structural_completeness=StructuralCompleteness.COMPLETE,
            source_completeness=SourceCompleteness.KNOWN,
        )

    def ingest_and_publish_ticks(
        self,
        dataset_id: str,
        symbol: str = "XAUUSDm",
        max_ticks: Optional[int] = None,
    ) -> Tuple[Path, StreamQualitySummary]:
        """
        Admit manifest -> adapt Exness tick stream -> audit quality -> serialize GQTICK01 -> safe publish.
        """
        # 1. Admit raw manifest
        manifest = admit_raw_manifest(
            manifest_path=str(self.raw_manifest_path),
            secret_dir=str(self.secret_dir)
        )

        tick_entry = next(f for f in manifest["files"] if f["format"] == "EXNESS_MT5_CSV_TICK")
        tick_file_path = os.path.join(str(self.raw_manifest_path.parent), tick_entry["filename"])

        # 2. Stream and adapt ticks
        adapter = ExnessTickAdapter()
        raw_tick_iter = adapter.iter_ticks(tick_file_path)

        sampled_ticks: List[CanonicalTick] = []
        for idx, t in enumerate(raw_tick_iter):
            sampled_ticks.append(t)
            if max_ticks is not None and idx >= max_ticks - 1:
                break

        # 3. Quality audit
        valid_ticks, summary = self.quality_auditor.audit_tick_stream(
            iter(sampled_ticks), source_file_path=tick_file_path
        )

        # 4. Serialize to canonical GQTICK01
        payload = encode_gqtick01_payload(symbol, valid_ticks)

        # 5. Build published manifest metadata
        start_ns = valid_ticks[0].epoch_ns if valid_ticks else 0
        end_ns = valid_ticks[-1].epoch_ns if valid_ticks else 0
        metadata = build_published_manifest_metadata(
            symbol=symbol,
            format_name="GQTICK01",
            record_count=len(valid_ticks),
            timeframe=None,
            start_ns=start_ns,
            end_ns=end_ns,
            fidelity_grade=FidelityGrade.GOLD,
            extra_metadata={
                "source_file": tick_entry["filename"],
                "source_sha256": tick_entry["sha256"],
                "audit_summary": {
                    "total_records": summary.total_records,
                    "valid_records": summary.valid_records,
                    "identical_price_repeats_preserved": summary.identical_price_repeats_preserved,
                }
            }
        )

        # 6. Publish via frozen safe_io
        published_dir = self.publish_dataset(dataset_id, payload, metadata)
        return published_dir, summary

    def ingest_and_publish_canonical_m1_bars(
        self,
        dataset_id: str,
        symbol: str = "XAUUSDm",
        max_ticks: Optional[int] = None,
    ) -> Tuple[Path, int]:
        """
        Admit manifest -> adapt Exness tick stream -> audit ticks -> build canonical two-sided M1 bars -> serialize GQDATA01 -> safe publish.
        Conforms strictly to DEC-3B-16: two-sided canonical bars are built from authoritative ticks.
        """
        # 1. Admit raw manifest
        manifest = admit_raw_manifest(
            manifest_path=str(self.raw_manifest_path),
            secret_dir=str(self.secret_dir)
        )

        tick_entry = next(f for f in manifest["files"] if f["format"] == "EXNESS_MT5_CSV_TICK")
        tick_file_path = os.path.join(str(self.raw_manifest_path.parent), tick_entry["filename"])

        # 2. Stream ticks
        adapter = ExnessTickAdapter()
        raw_tick_iter = adapter.iter_ticks(tick_file_path)

        sampled_ticks: List[CanonicalTick] = []
        for idx, t in enumerate(raw_tick_iter):
            sampled_ticks.append(t)
            if max_ticks is not None and idx >= max_ticks - 1:
                break

        # 3. Quality audit
        valid_ticks, summary = self.quality_auditor.audit_tick_stream(
            iter(sampled_ticks), source_file_path=tick_file_path
        )

        # 4. Build canonical two-sided M1 bars from audited ticks
        canonical_bars = self.build_canonical_m1_bars_from_ticks(symbol, valid_ticks)

        # 5. Serialize to GQDATA01
        payload = encode_gqdata01_payload(symbol, "M1", canonical_bars)

        # 6. Metadata
        start_ns = canonical_bars[0].start_epoch_ns if canonical_bars else 0
        end_ns = canonical_bars[-1].end_epoch_ns if canonical_bars else 0
        metadata = build_published_manifest_metadata(
            symbol=symbol,
            format_name="GQDATA01",
            record_count=len(canonical_bars),
            timeframe="M1",
            start_ns=start_ns,
            end_ns=end_ns,
            fidelity_grade=FidelityGrade.GOLD,
            extra_metadata={
                "source_file": tick_entry["filename"],
                "source_sha256": tick_entry["sha256"],
                "derivation": "TICK_TO_M1_CANONICAL_V1",
            }
        )

        # 7. Publish via frozen safe_io
        published_dir = self.publish_dataset(dataset_id, payload, metadata)
        return published_dir, len(canonical_bars)
        return published_dir, summary
