"""
Streaming Adapters for Exness MT5 Historical Data.
Implements DEC-3B-16:
- EXNESS_MT5_CSV_M1 streaming adapter -> ExnessM1BidBar (Bid-only reference/validation stream; no fabricated Ask OHLC)
- EXNESS_MT5_CSV_TICK streaming adapter -> CanonicalTick (authoritative two-sided source)
- Decimal-safe price parsing using frozen decimal_contract.
- Streaming file reading; bounded O(1) buffer memory.
- Flag 2 Bid-only quote carry-forward within active trading session.
- Session-boundary quote cache reset; fail-closed on unresolvable Flag 2.
- Timestamp parsing and UTC validation within approved evidence scope (Nov 24-26, 2026).
"""

import os
import re
from decimal import Decimal
from dataclasses import dataclass
from typing import Iterator, Optional, Tuple, Dict, Any

from goldquant.data.model import (
    CanonicalTick,
    FidelityGrade,
    Timeframe,
)
from goldquant.data.decimal_contract import (
    parse_price_text,
    price_to_wire,
    wire_to_price,
    check_decimal_object,
    check_price_domain,
)
from goldquant.data.dst import civil_to_epoch_sec
from goldquant.data.dst_compiler import (
    create_exness_sample_dst_profile,
    XAUUSDmSessionSchedule,
    APPROVED_SCOPE_START_SEC,
    APPROVED_SCOPE_END_SEC,
)
from goldquant.data.ingest.exceptions import (
    AdapterParsingError,
    InvertedSpreadError,
    TimeInversionError,
    OwnerAuthorizationError,
    SessionBoundaryViolationError,
    PartialBarError,
    UnresolvedQuoteStateError,
)

# Frozen expected headers (tab-delimited)
EXNESS_M1_HEADER = "<DATE>\t<TIME>\t<OPEN>\t<HIGH>\t<LOW>\t<CLOSE>\t<TICKVOL>\t<VOL>\t<SPREAD>"
EXNESS_TICK_HEADER = "<DATE>\t<TIME>\t<BID>\t<ASK>\t<LAST>\t<VOLUME>\t<FLAGS>"

BAR_TF_NS = Timeframe.get_ns(Timeframe.M1)  # 60,000,000,000 ns



def normalize_to_canonical_decimal(raw_str: str) -> Decimal:
    """
    Parses vendor price string and normalizes to L2 canonical Decimal:
    - Strips non-significant trailing zeros after decimal point
    - Converts integral values to unscaled integer Decimal (e.g. '3642.000' -> Decimal('3642'))
    - Enforces finite value and maximum 5 decimal places
    """
    if not isinstance(raw_str, str) or not raw_str:
        raise AdapterParsingError(f"Invalid empty or non-string price: '{raw_str}'")

    # Validate numeric characters and at most 1 dot
    if not re.fullmatch(r"^\d+(?:\.\d+)?$", raw_str):
        raise AdapterParsingError(f"Invalid price characters in: '{raw_str}'")

    try:
        d = Decimal(raw_str)
    except Exception as exc:
        raise AdapterParsingError(f"Failed to parse Decimal from '{raw_str}': {exc}") from exc

    if not d.is_finite():
        raise AdapterParsingError(f"Non-finite price: '{raw_str}'")

    # Format canonically: if integral, integer representation; else strip trailing zeros
    if d == d.to_integral():
        canonical_str = str(d.to_integral())
    else:
        canonical_str = str(d).rstrip("0").rstrip(".")

    canonical_d = Decimal(canonical_str)
    check_decimal_object(canonical_d)
    check_price_domain(canonical_d)
    return canonical_d

BAR_TF_NS = Timeframe.get_ns(Timeframe.M1)  # 60,000,000,000 ns


def parse_civil_datetime_m1(date_str: str, time_str: str) -> Tuple[int, int, int, int, int, int]:
    """
    Parses 'YYYY.MM.DD' and 'HH:MM:SS' into integer components.
    Strictly verifies formatting and value ranges.
    """
    if len(date_str) != 10 or date_str[4] != "." or date_str[7] != ".":
        raise AdapterParsingError(f"Malformed date format '{date_str}', expected 'YYYY.MM.DD'")
    if len(time_str) != 8 or time_str[2] != ":" or time_str[5] != ":":
        raise AdapterParsingError(f"Malformed time format '{time_str}', expected 'HH:MM:SS'")

    try:
        y = int(date_str[0:4])
        m = int(date_str[5:7])
        d = int(date_str[8:10])
        h = int(time_str[0:2])
        mi = int(time_str[3:5])
        s = int(time_str[6:8])
    except ValueError as exc:
        raise AdapterParsingError(f"Non-integer timestamp tokens: {exc}") from exc

    return y, m, d, h, mi, s


def parse_civil_datetime_tick(date_str: str, time_str: str) -> Tuple[int, int, int, int, int, int, int]:
    """
    Parses 'YYYY.MM.DD' and 'HH:MM:SS.mmm' into (y, m, d, h, mi, s, ms).
    Strictly verifies formatting and millisecond precision.
    """
    if len(date_str) != 10 or date_str[4] != "." or date_str[7] != ".":
        raise AdapterParsingError(f"Malformed date format '{date_str}', expected 'YYYY.MM.DD'")
    if len(time_str) != 12 or time_str[2] != ":" or time_str[5] != ":" or time_str[8] != ".":
        raise AdapterParsingError(f"Malformed tick time format '{time_str}', expected 'HH:MM:SS.mmm'")

    try:
        y = int(date_str[0:4])
        m = int(date_str[5:7])
        d = int(date_str[8:10])
        h = int(time_str[0:2])
        mi = int(time_str[3:5])
        s = int(time_str[6:8])
        ms = int(time_str[9:12])
    except ValueError as exc:
        raise AdapterParsingError(f"Non-integer tick timestamp tokens: {exc}") from exc

    if not (0 <= ms <= 999):
        raise AdapterParsingError(f"Millisecond component outside [0, 999]: {ms}")

    return y, m, d, h, mi, s, ms


@dataclass(frozen=True, slots=True)
class ExnessM1BidBar:
    """
    Empirically grounded bid-only M1 bar from Exness MT5 export.
    Conforms to DEC-3B-16:
    - Retains genuine Bid OHLC, tick count, volume, and raw spread points snapshot.
    - Does NOT fabricate or project Ask OHLC candles.
    - Used strictly as a reference and validation stream.
    """
    symbol: str
    start_epoch_ns: int
    end_epoch_ns: int
    bid_open: Decimal
    bid_high: Decimal
    bid_low: Decimal
    bid_close: Decimal
    volume: int
    tick_count: int
    spread_points: int


class ExnessM1Adapter:
    """
    Streaming adapter for Exness MT5 M1 CSV files.
    Emits ExnessM1BidBar reference objects with strictly validated fields and OHLC relationships.
    Conforms to DEC-3B-16: Does NOT fabricate Ask OHLC candles or emit ungrounded two-sided CanonicalBars.
    """

    def __init__(self, symbol: str = "XAUUSDm"):
        if symbol != "XAUUSDm":
            raise OwnerAuthorizationError(f"Symbol '{symbol}' outside authorized scope whitelist (XAUUSDm only)")
        self.symbol = symbol
        self.dst_profile = create_exness_sample_dst_profile()

    def iter_bars(self, file_path: str) -> Iterator[ExnessM1BidBar]:
        """
        Streamingly parses file_path line by line.
        Preserves source order; detects non-monotonic timestamp inversions.
        Emits ExnessM1BidBar bid-only reference records.
        """
        if not os.path.exists(file_path):
            raise AdapterParsingError(f"Source file not found: '{file_path}'")

        prev_epoch_sec = -1
        line_num = 0

        with open(file_path, "r", encoding="utf-8") as f:
            header_line = f.readline()
            line_num += 1
            if not header_line:
                raise AdapterParsingError(f"Empty M1 CSV file: '{file_path}'")

            header_clean = header_line.rstrip("\r\n")
            if header_clean != EXNESS_M1_HEADER:
                raise AdapterParsingError(
                    f"Invalid M1 header on line 1: expected '{EXNESS_M1_HEADER}', got '{header_clean}'"
                )

            for line in f:
                line_num += 1
                line_clean = line.rstrip("\r\n")
                if not line_clean:
                    continue  # Skip blank lines

                fields = line_clean.split("\t")
                if len(fields) != 9:
                    raise AdapterParsingError(
                        f"Field count mismatch on line {line_num}: expected 9 fields, got {len(fields)}"
                    )

                date_str, time_str, o_str, h_str, l_str, c_str, tickvol_str, vol_str, spread_str = fields

                # 1. Parse timestamp
                y, m, d, h, mi, s = parse_civil_datetime_m1(date_str, time_str)
                if s != 0:
                    raise PartialBarError(f"M1 bar start timestamp second component must be 00, got {s:02d} on line {line_num}")

                epoch_sec = civil_to_epoch_sec(y, m, d, h, mi, s)

                # Scope boundary check (Nov 24-26, 2026)
                if not (APPROVED_SCOPE_START_SEC <= epoch_sec < APPROVED_SCOPE_END_SEC):
                    raise OwnerAuthorizationError(
                        f"Timestamp {date_str} {time_str} outside authorized scope 2026-11-24 to 2026-11-26 on line {line_num}"
                    )

                # Monotonicity check
                if epoch_sec < prev_epoch_sec:
                    raise TimeInversionError(
                        f"Non-monotonic timestamp inversion on line {line_num}: {epoch_sec} < {prev_epoch_sec}"
                    )
                prev_epoch_sec = epoch_sec

                # Session schedule verification
                if not XAUUSDmSessionSchedule.is_trading_open(y, m, d, h, mi, s):
                    raise SessionBoundaryViolationError(
                        f"Bar timestamp {date_str} {time_str} is during market closure or rollover break on line {line_num}"
                    )

                # 2. Parse prices safely via decimal contract
                bid_open = normalize_to_canonical_decimal(o_str)
                bid_high = normalize_to_canonical_decimal(h_str)
                bid_low = normalize_to_canonical_decimal(l_str)
                bid_close = normalize_to_canonical_decimal(c_str)

                # Bid OHLC consistency check
                if not (bid_low <= min(bid_open, bid_close) and bid_high >= max(bid_open, bid_close)):
                    raise AdapterParsingError(f"Bid OHLC relationship violated on line {line_num}")

                # 3. Parse volumes and spread
                try:
                    tickvol = int(tickvol_str)
                    vol = int(vol_str)
                    spread_pts = int(spread_str)
                except ValueError as exc:
                    raise AdapterParsingError(f"Non-integer volume or spread on line {line_num}: {exc}") from exc

                if tickvol < 0:
                    raise AdapterParsingError(f"Negative tickvol {tickvol} on line {line_num}")
                if spread_pts < 0:
                    raise AdapterParsingError(f"Negative spread points {spread_pts} on line {line_num}")

                # Structural spread check (must be positive points snapshot)
                if spread_pts == 0:
                    raise InvertedSpreadError(f"Zero or inverted spread points ({spread_pts}) on line {line_num}")

                start_ns = epoch_sec * 10**9
                end_ns = start_ns + BAR_TF_NS

                bar = ExnessM1BidBar(
                    symbol=self.symbol,
                    start_epoch_ns=start_ns,
                    end_epoch_ns=end_ns,
                    bid_open=bid_open,
                    bid_high=bid_high,
                    bid_low=bid_low,
                    bid_close=bid_close,
                    volume=vol,
                    tick_count=tickvol,
                    spread_points=spread_pts,
                )
                yield bar



class ExnessTickAdapter:
    """
    Streaming adapter for Exness MT5 Tick CSV files.
    Emits CanonicalTick objects with millisecond timestamps and strictly resolved quotes.
    Handles Flag 6 (Bid & Ask) and Flag 2 (Bid-only carry forward within active session).
    """

    def __init__(self, symbol: str = "XAUUSDm"):
        if symbol != "XAUUSDm":
            raise OwnerAuthorizationError(f"Symbol '{symbol}' outside authorized scope whitelist (XAUUSDm only)")
        self.symbol = symbol
        self.dst_profile = create_exness_sample_dst_profile()

    def iter_ticks(self, file_path: str) -> Iterator[CanonicalTick]:
        """
        Streamingly parses tick CSV file line by line.
        Bounded memory O(1); preserves physical row order; retains repeated timestamps.
        Resets derived Ask quote cache at every session boundary and rollover closure.
        """
        if not os.path.exists(file_path):
            raise AdapterParsingError(f"Source tick file not found: '{file_path}'")

        prev_epoch_ns = -1
        cached_ask: Optional[Decimal] = None
        current_session_id: Optional[int] = None
        line_num = 0

        with open(file_path, "r", encoding="utf-8") as f:
            header_line = f.readline()
            line_num += 1
            if not header_line:
                raise AdapterParsingError(f"Empty tick CSV file: '{file_path}'")

            header_clean = header_line.rstrip("\r\n")
            if header_clean != EXNESS_TICK_HEADER:
                raise AdapterParsingError(
                    f"Invalid tick header on line 1: expected '{EXNESS_TICK_HEADER}', got '{header_clean}'"
                )

            for line in f:
                line_num += 1
                line_clean = line.rstrip("\r\n")
                if not line_clean:
                    continue

                fields = line_clean.split("\t")
                if len(fields) != 7:
                    raise AdapterParsingError(
                        f"Field count mismatch on line {line_num}: expected 7 fields, got {len(fields)}"
                    )

                date_str, time_str, bid_str, ask_str, last_str, vol_str, flags_str = fields

                # 1. Parse timestamp (millisecond precision)
                y, m, d, h, mi, s, ms = parse_civil_datetime_tick(date_str, time_str)
                epoch_sec = civil_to_epoch_sec(y, m, d, h, mi, s)
                epoch_ns = epoch_sec * 10**9 + ms * 10**6

                # Scope check (Nov 24-26, 2026)
                if not (APPROVED_SCOPE_START_SEC <= epoch_sec < APPROVED_SCOPE_END_SEC):
                    raise OwnerAuthorizationError(
                        f"Tick timestamp {date_str} {time_str} outside authorized scope on line {line_num}"
                    )

                # Non-monotonic time inversion check: epoch_ns < prev_epoch_ns is forbidden.
                # Identical timestamps (epoch_ns == prev_epoch_ns) are retained in source physical order.
                if epoch_ns < prev_epoch_ns:
                    raise TimeInversionError(
                        f"Non-monotonic tick timestamp inversion on line {line_num}: {epoch_ns} < {prev_epoch_ns}"
                    )
                prev_epoch_ns = epoch_ns

                # 2. Session and rollover boundary evaluation
                session_id = XAUUSDmSessionSchedule.get_session_id(epoch_sec)
                if session_id < 0 or not XAUUSDmSessionSchedule.is_trading_open(y, m, d, h, mi, s):
                    raise SessionBoundaryViolationError(
                        f"Tick timestamp {date_str} {time_str} is during market closure or rollover break on line {line_num}"
                    )

                # Reset quote state if we transitioned into a new session
                if current_session_id is not None and session_id != current_session_id:
                    cached_ask = None
                current_session_id = session_id

                # 3. Parse flags
                try:
                    raw_flags = int(flags_str)
                except ValueError as exc:
                    raise AdapterParsingError(f"Non-integer flag on line {line_num}: {flags_str}") from exc

                # Parse prices based on flag
                if raw_flags == 6:
                    # Both Bid and Ask present
                    if not bid_str:
                        raise AdapterParsingError(f"Empty Bid quote for Flag 6 on line {line_num}")
                    if not ask_str:
                        raise AdapterParsingError(f"Empty Ask quote for Flag 6 on line {line_num}")

                    bid_price = normalize_to_canonical_decimal(bid_str)
                    ask_price = normalize_to_canonical_decimal(ask_str)

                    # Inverted spread check
                    if ask_price <= bid_price:
                        raise InvertedSpreadError(
                            f"Inverted spread Ask ({ask_price}) <= Bid ({bid_price}) on line {line_num}"
                        )

                    # Update session quote cache
                    cached_ask = ask_price

                    # Canonical flags: 3 = BID_AND_ASK (Bit 1 + Bit 2 in canonical representation)
                    canon_flags = 3

                elif raw_flags == 2:
                    # Bid only: Ask quote carried forward within active session
                    if not bid_str:
                        raise AdapterParsingError(f"Empty Bid quote for Flag 2 on line {line_num}")
                    if ask_str != "":
                        raise AdapterParsingError(f"Non-empty Ask quote for Flag 2 on line {line_num}: '{ask_str}'")

                    if cached_ask is None:
                        raise UnresolvedQuoteStateError(
                            f"Flag 2 Bid-only tick without prior valid Ask quote in current session on line {line_num}"
                        )

                    bid_price = normalize_to_canonical_decimal(bid_str)
                    ask_price = cached_ask

                    if ask_price <= bid_price:
                        raise InvertedSpreadError(
                            f"Inverted spread Ask ({ask_price}) <= Bid ({bid_price}) for Flag 2 tick on line {line_num}"
                        )

                    # Canonical flags: 1 = BID_ONLY
                    canon_flags = 1

                else:
                    raise AdapterParsingError(f"Unsupported Exness tick flag '{raw_flags}' on line {line_num}")

                tick = CanonicalTick(
                    symbol=self.symbol,
                    dataset_id=None,
                    epoch_ns=epoch_ns,
                    bid=bid_price,
                    ask=ask_price,
                    bid_volume=0,
                    ask_volume=0,
                    flags=canon_flags,
                    fidelity_grade=FidelityGrade.GOLD,
                )
                yield tick
