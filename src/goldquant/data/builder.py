"""
Candle Builder and Multi-Timeframe Streaming Aggregator.
Implements §16 of Revision 23:
- Supports M1 to M3, M5, M15, H1, H4, D1 aggregation
- Deterministic bucket boundaries and strict validation
- Volume and tick_count accumulation
- High/Low extremes and Open/Close resolution
"""

from typing import Optional, List
from decimal import Decimal
from goldquant.data.exceptions import (
    FieldTypeError,
    InvalidTimeframeError,
    AggregationConsistencyError,
    TimestampDisorderError,
    BarAlignmentError,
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


class CandleBuilder:
    """Aggregates source timeframe bars (e.g. M1) into target timeframe bars (e.g. M3, M5, H1)."""

    def __init__(self, source_timeframe: str, target_timeframe: str):
        self.source_tf = source_timeframe
        self.target_tf = target_timeframe

        self.source_ns = Timeframe.get_ns(source_timeframe)
        self.target_ns = Timeframe.get_ns(target_timeframe)

        if self.target_ns % self.source_ns != 0 or self.target_ns <= self.source_ns:
            raise InvalidTimeframeError(f"Target timeframe {target_timeframe} must be multiple of {source_timeframe}")

        self.bars_per_bucket = self.target_ns // self.source_ns
        self.current_bucket: List[CanonicalBar] = []
        self.current_bucket_start_ns: Optional[int] = None
        self.last_bar_end_ns: Optional[int] = None

    def add_bar(self, bar: CanonicalBar) -> Optional[CanonicalBar]:
        """Adds a source bar and returns completed target bar if bucket is full, else None."""
        if type(bar) is not CanonicalBar:
            raise FieldTypeError("Expected CanonicalBar")

        if bar.timeframe != self.source_tf:
            raise InvalidTimeframeError(f"Expected bar with timeframe {self.source_tf}, got {bar.timeframe}")

        if self.last_bar_end_ns is not None:
            if bar.start_epoch_ns < self.last_bar_end_ns:
                raise TimestampDisorderError("Bar timestamp disorder or overlap")

        # Bucket start timestamp
        bucket_start = (bar.start_epoch_ns // self.target_ns) * self.target_ns

        if self.current_bucket_start_ns is None:
            self.current_bucket_start_ns = bucket_start

        if bucket_start != self.current_bucket_start_ns:
            # Bar belongs to a new bucket before previous was completed
            raise AggregationConsistencyError(f"Unexpected bar jumped bucket boundary: {bar.start_epoch_ns}")

        # Check metadata consistency across bucket
        if self.current_bucket:
            first = self.current_bucket[0]
            if bar.symbol != first.symbol:
                raise AggregationConsistencyError("Symbol mismatch within aggregation bucket")
            if bar.fidelity_grade != first.fidelity_grade:
                raise AggregationConsistencyError("Fidelity mismatch within aggregation bucket")

        self.current_bucket.append(bar)
        self.last_bar_end_ns = bar.end_epoch_ns

        if len(self.current_bucket) == self.bars_per_bucket:
            # Bucket complete, construct aggregated target bar
            completed_bar = self._synthesize_bucket(self.current_bucket, self.current_bucket_start_ns)
            self.current_bucket = []
            self.current_bucket_start_ns = None
            return completed_bar

        return None

    def _synthesize_bucket(self, bucket: List[CanonicalBar], bucket_start_ns: int) -> CanonicalBar:
        first = bucket[0]
        last = bucket[-1]

        symbol = first.symbol
        target_tf = self.target_tf
        start_epoch_ns = bucket_start_ns
        end_epoch_ns = bucket_start_ns + self.target_ns
        availability_epoch_ns = last.availability_epoch_ns

        bid_open = first.bid_open
        bid_close = last.bid_close
        bid_high = max(b.bid_high for b in bucket)
        bid_low = min(b.bid_low for b in bucket)

        ask_open = first.ask_open
        ask_close = last.ask_close
        ask_high = max(b.ask_high for b in bucket)
        ask_low = min(b.ask_low for b in bucket)

        total_volume = sum(b.volume for b in bucket)
        total_ticks = sum(b.tick_count for b in bucket)

        if total_volume > 18446744073709551615:
            raise VolumeOverflowError("Accumulated volume overflow")
        if total_ticks > 4294967295:
            raise TickCountOverflowError("Accumulated tick count overflow")

        gap_prior = first.gap_prior
        fidelity_grade = first.fidelity_grade
        structural_completeness = StructuralCompleteness.COMPLETE
        source_completeness = SourceCompleteness.KNOWN

        return CanonicalBar(
            symbol=symbol,
            timeframe=target_tf,
            dataset_id=None,
            start_epoch_ns=start_epoch_ns,
            end_epoch_ns=end_epoch_ns,
            availability_epoch_ns=availability_epoch_ns,
            bid_open=bid_open,
            bid_high=bid_high,
            bid_low=bid_low,
            bid_close=bid_close,
            ask_open=ask_open,
            ask_high=ask_high,
            ask_low=ask_low,
            ask_close=ask_close,
            volume=total_volume,
            tick_count=total_ticks,
            gap_prior=gap_prior,
            fidelity_grade=fidelity_grade,
            structural_completeness=structural_completeness,
            source_completeness=source_completeness,
        )
