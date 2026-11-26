"""
Canonical Data Models for GoldQuant Data Engine.
Implements §6 of Revision 23:
- FidelityGrade, StructuralCompleteness, SourceCompleteness (IntEnum with @unique)
- Timeframe enum (M1, M3, M5, M15, H1, H4, D1)
- CanonicalBar (20 fields, immutable dataclass)
- CanonicalTick (9 fields, immutable dataclass)
"""

import re
from enum import IntEnum, unique
from decimal import Decimal
from dataclasses import dataclass
from typing import Optional
from goldquant.data.exceptions import (
    FieldTypeError,
    FieldValueError,
    InvalidTimestampError,
    BarAlignmentError,
    BarDurationError,
    LookaheadAvailabilityError,
    InvalidOHLCError,
    InvalidPriceBoundsError,
    InvalidSymbolError,
    InvalidTimeframeError,
    InvalidEnumValueError,
    InvalidTickFlagsError,
)
from goldquant.data.decimal_contract import check_decimal_object, check_price_domain

_SYMBOL_REGEX = re.compile(r"^[A-Za-z0-9]{1,16}$")
_HEX64_REGEX = re.compile(r"^[0-9a-f]{64}$")


@unique
class FidelityGrade(IntEnum):
    GOLD = 1
    SILVER = 2
    BRONZE = 3
    SYNTHETIC = 4


@unique
class StructuralCompleteness(IntEnum):
    COMPLETE = 1
    INTERPOLATED = 2
    GAP_FILLED = 3
    PARTIAL = 4


@unique
class SourceCompleteness(IntEnum):
    KNOWN = 0
    UNKNOWN = 1
    SUSPECT = 2
    PROVEN_GAP = 3


class Timeframe:
    M1 = "M1"
    M3 = "M3"
    M5 = "M5"
    M15 = "M15"
    H1 = "H1"
    H4 = "H4"
    D1 = "D1"

    NANOSECONDS = {
        "M1": 60 * 10**9,
        "M3": 180 * 10**9,
        "M5": 300 * 10**9,
        "M15": 900 * 10**9,
        "H1": 3600 * 10**9,
        "H4": 14400 * 10**9,
        "D1": 86400 * 10**9,
    }

    @classmethod
    def get_ns(cls, tf: str) -> int:
        if tf not in cls.NANOSECONDS:
            raise InvalidTimeframeError(f"Unsupported timeframe: {tf}")
        return cls.NANOSECONDS[tf]


@dataclass(frozen=True, slots=True)
class CanonicalBar:
    symbol: str
    timeframe: str
    dataset_id: Optional[str]
    start_epoch_ns: int
    end_epoch_ns: int
    availability_epoch_ns: int
    bid_open: Decimal
    bid_high: Decimal
    bid_low: Decimal
    bid_close: Decimal
    ask_open: Decimal
    ask_high: Decimal
    ask_low: Decimal
    ask_close: Decimal
    volume: int
    tick_count: int
    gap_prior: bool
    fidelity_grade: FidelityGrade
    structural_completeness: StructuralCompleteness
    source_completeness: SourceCompleteness

    def __post_init__(self):
        # 1. Type validation
        if type(self.symbol) is not str:
            raise FieldTypeError("symbol must be str")
        if type(self.timeframe) is not str:
            raise FieldTypeError("timeframe must be str")
        for name, val in [
            ("start_epoch_ns", self.start_epoch_ns),
            ("end_epoch_ns", self.end_epoch_ns),
            ("availability_epoch_ns", self.availability_epoch_ns),
            ("volume", self.volume),
            ("tick_count", self.tick_count),
        ]:
            if type(val) is not int or type(val) is bool:
                raise FieldTypeError(f"{name} must be exact int")
        if type(self.gap_prior) is not bool:
            raise FieldTypeError("gap_prior must be exact bool")
        if type(self.fidelity_grade) is not FidelityGrade:
            raise FieldTypeError("fidelity_grade must be FidelityGrade enum member")
        if type(self.structural_completeness) is not StructuralCompleteness:
            raise FieldTypeError("structural_completeness must be StructuralCompleteness enum member")
        if type(self.source_completeness) is not SourceCompleteness:
            raise FieldTypeError("source_completeness must be SourceCompleteness enum member")

        # 2. Symbol and Timeframe
        if not _SYMBOL_REGEX.match(self.symbol):
            raise InvalidSymbolError(f"Symbol '{self.symbol}' does not match [A-Za-z0-9]{{1,16}}")
        tf_ns = Timeframe.get_ns(self.timeframe)

        # 3. Timestamps
        for ts_name, ts in [
            ("start", self.start_epoch_ns),
            ("end", self.end_epoch_ns),
            ("availability", self.availability_epoch_ns),
        ]:
            if not (1 <= ts <= 9223372036854775807):
                raise InvalidTimestampError(f"{ts_name} timestamp outside [1, INT64_MAX]")

        if self.start_epoch_ns % tf_ns != 0:
            raise BarAlignmentError(f"start_epoch_ns {self.start_epoch_ns} not multiple of {tf_ns}")
        if (self.end_epoch_ns - self.start_epoch_ns) != tf_ns:
            raise BarDurationError(f"end - start != {tf_ns}")
        if self.availability_epoch_ns < self.end_epoch_ns:
            raise LookaheadAvailabilityError("availability_epoch_ns < end_epoch_ns")

        # 4. Prices
        for p in (
            self.bid_open, self.bid_high, self.bid_low, self.bid_close,
            self.ask_open, self.ask_high, self.ask_low, self.ask_close
        ):
            check_decimal_object(p)
            check_price_domain(p)

        # 5. OHLC validation
        if not (self.bid_low <= min(self.bid_open, self.bid_close) and self.bid_high >= max(self.bid_open, self.bid_close)):
            raise InvalidOHLCError("Bid OHLC relationship violated")
        if not (self.ask_low <= min(self.ask_open, self.ask_close) and self.ask_high >= max(self.ask_open, self.ask_close)):
            raise InvalidOHLCError("Ask OHLC relationship violated")

        # 6. Spread validation
        if not (
            self.ask_open > self.bid_open
            and self.ask_high > self.bid_high
            and self.ask_low > self.bid_low
            and self.ask_close > self.bid_close
        ):
            raise InvalidPriceBoundsError("Ask prices must be strictly greater than bid prices")

        # 7. Volume and tick count domains
        if not (0 <= self.volume <= 18446744073709551615):
            raise FieldValueError("volume outside uint64 range")
        if not (0 <= self.tick_count <= 4294967295):
            raise FieldValueError("tick_count outside uint32 range")

        # 8. dataset_id check
        if self.dataset_id is not None:
            if type(self.dataset_id) is not str or not _HEX64_REGEX.match(self.dataset_id):
                raise FieldValueError("dataset_id must be 64 lowercase hex or None")

        # 9. Cross-field completeness invariants
        if self.structural_completeness in {
            StructuralCompleteness.INTERPOLATED,
            StructuralCompleteness.GAP_FILLED,
            StructuralCompleteness.PARTIAL,
        }:
            if self.source_completeness == SourceCompleteness.KNOWN:
                raise FieldValueError("source_completeness cannot be KNOWN for non-COMPLETE bar")
            if self.structural_completeness == StructuralCompleteness.GAP_FILLED and not self.gap_prior:
                raise FieldValueError("gap_prior must be True for GAP_FILLED bar")


@dataclass(frozen=True, slots=True)
class CanonicalTick:
    symbol: str
    dataset_id: Optional[str]
    epoch_ns: int
    bid: Decimal
    ask: Decimal
    bid_volume: int
    ask_volume: int
    flags: int
    fidelity_grade: FidelityGrade

    def __post_init__(self):
        if type(self.symbol) is not str:
            raise FieldTypeError("symbol must be str")
        if not _SYMBOL_REGEX.match(self.symbol):
            raise InvalidSymbolError(f"Symbol '{self.symbol}' invalid")

        for name, val in [
            ("epoch_ns", self.epoch_ns),
            ("bid_volume", self.bid_volume),
            ("ask_volume", self.ask_volume),
            ("flags", self.flags),
        ]:
            if type(val) is not int or type(val) is bool:
                raise FieldTypeError(f"{name} must be exact int")

        if not (1 <= self.epoch_ns <= 9223372036854775807):
            raise InvalidTimestampError("epoch_ns out of range")

        check_decimal_object(self.bid)
        check_price_domain(self.bid)
        check_decimal_object(self.ask)
        check_price_domain(self.ask)

        if self.ask <= self.bid:
            raise InvalidPriceBoundsError("ask must be strictly greater than bid")

        if not (0 <= self.bid_volume <= 18446744073709551615):
            raise FieldValueError("bid_volume outside uint64 range")
        if not (0 <= self.ask_volume <= 18446744073709551615):
            raise FieldValueError("ask_volume outside uint64 range")

        if self.flags not in (1, 2, 3):
            raise InvalidTickFlagsError(f"Tick flags {self.flags} must be 1, 2, or 3")

        if type(self.fidelity_grade) is not FidelityGrade:
            raise FieldTypeError("fidelity_grade must be FidelityGrade enum member")

        if self.dataset_id is not None:
            if type(self.dataset_id) is not str or not _HEX64_REGEX.match(self.dataset_id):
                raise FieldValueError("dataset_id must be 64 lowercase hex or None")
