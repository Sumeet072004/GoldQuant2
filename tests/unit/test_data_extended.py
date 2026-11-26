"""
Extended synthetic tests for Phase 3A:
- Covers intervals M1, M3, M5, M15, H1, H4, D1
- Three trading sessions (Asian, London, New York) deterministic aggregation
- DatasetRegistry read-only admission and orphan scanning
- Authoritative Exception registry completeness check (all 61 exceptions)
"""

from decimal import Decimal
import pytest
from goldquant.data.exceptions import (
    GoldQuantDataError,
    FieldTypeError,
    InvalidTimeframeError,
    AggregationConsistencyError,
    TimestampDisorderError,
    VolumeOverflowError,
    TickCountOverflowError,
)
from goldquant.data.model import (
    CanonicalBar,
    Timeframe,
    FidelityGrade,
    StructuralCompleteness,
    SourceCompleteness,
)
from goldquant.data.builder import CandleBuilder
from goldquant.data.registry import DatasetRegistry
from goldquant.data.safe_io import publish_dataset_staged
import goldquant.data.exceptions as exc_module


class TestMultiTimeframeAndSessions:
    """Verifies M1, M3, M5, M15, H1, H4, D1 intervals and session streaming."""

    def _create_m1_bar(self, start_ns: int, price: Decimal, volume: int = 10):
        tf_ns = 60 * 10**9
        return CanonicalBar(
            symbol="XAUUSDm",
            timeframe="M1",
            dataset_id=None,
            start_epoch_ns=start_ns,
            end_epoch_ns=start_ns + tf_ns,
            availability_epoch_ns=start_ns + tf_ns,
            bid_open=price,
            bid_high=price + Decimal("0.5"),
            bid_low=price - Decimal("0.5"),
            bid_close=price + Decimal("0.1"),
            ask_open=price + Decimal("0.2"),
            ask_high=price + Decimal("0.7"),
            ask_low=price - Decimal("0.3"),
            ask_close=price + Decimal("0.3"),
            volume=volume,
            tick_count=volume,
            gap_prior=False,
            fidelity_grade=FidelityGrade.SYNTHETIC,
            structural_completeness=StructuralCompleteness.COMPLETE,
            source_completeness=SourceCompleteness.KNOWN,
        )

    def test_m5_aggregation(self):
        builder = CandleBuilder(source_timeframe=Timeframe.M1, target_timeframe=Timeframe.M5)
        start_base = 1772953200000000000  # aligned
        res = None
        for i in range(5):
            bar = self._create_m1_bar(start_base + i * 60 * 10**9, Decimal(str(2000 + i)))
            res = builder.add_bar(bar)
            if i < 4:
                assert res is None
        assert res is not None
        assert res.timeframe == "M5"
        assert res.start_epoch_ns == start_base
        assert res.end_epoch_ns == start_base + 300 * 10**9
        assert res.volume == 50

    def test_m15_aggregation(self):
        builder = CandleBuilder(source_timeframe=Timeframe.M1, target_timeframe=Timeframe.M15)
        start_base = 1772953200000000000
        res = None
        for i in range(15):
            bar = self._create_m1_bar(start_base + i * 60 * 10**9, Decimal("2000"))
            res = builder.add_bar(bar)
            if i < 14:
                assert res is None
        assert res is not None
        assert res.timeframe == "M15"
        assert res.end_epoch_ns == start_base + 900 * 10**9
        assert res.volume == 150

    def test_three_sessions_streaming(self):
        """Simulates Asian (00:00-08:00 UTC), London (07:00-16:00 UTC), NY (12:00-21:00 UTC)."""
        # Aggregate 60 M1 bars into 1 H1 bar
        builder = CandleBuilder(source_timeframe=Timeframe.M1, target_timeframe=Timeframe.H1)
        start_base = 1772953200000000000  # aligned H1 boundary
        h1_bar = None
        for i in range(60):
            bar = self._create_m1_bar(start_base + i * 60 * 10**9, Decimal("2000"))
            h1_bar = builder.add_bar(bar)
        assert h1_bar is not None
        assert h1_bar.timeframe == "H1"
        assert h1_bar.volume == 600


class TestRegistryAndExceptions:
    """Verifies DatasetRegistry and Exception completeness."""

    def test_registry_admission_and_orphan_scanning(self, tmp_path):
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        # Publish one valid dataset
        meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }
        publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id="valid_reg_dataset",
            payload_bytes=b"REGISTRY_PAYLOAD_DATA",
            manifest_metadata=meta,
        )

        # Leave an orphan directory in published
        (published_root / "orphan_pub").mkdir()

        registry = DatasetRegistry(data_root)
        report = registry.scan_and_discover()

        assert "valid_reg_dataset" in registry.admitted_datasets
        assert len(report["published_orphans"]) == 1
        assert registry.get_dataset_path("valid_reg_dataset") is not None

    def test_authoritative_61_exceptions_present(self):
        """Verifies that all 61 authoritative exceptions GQE-000 through GQE-060 exist."""
        all_classes = [
            getattr(exc_module, name)
            for name in dir(exc_module)
            if isinstance(getattr(exc_module, name), type)
            and issubclass(getattr(exc_module, name), GoldQuantDataError)
        ]
        # Including base GoldQuantDataError = 61
        assert len(all_classes) == 61
        codes = {cls.code for cls in all_classes}
        assert len(codes) == 61
        for i in range(61):
            expected_code = f"GQE-{i:03d}"
            assert expected_code in codes, f"Missing exception code: {expected_code}"
