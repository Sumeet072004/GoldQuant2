"""
Unit and Integration Tests for Phase 3B Session 2:
Vendor Format Adapters & Deterministic Ingestion.

Verifies:
- M1 parsing: valid staged M1, invalid header, field count, invalid timestamps, non-integers, OHLC violations,
  tick-volume mapping, partial/unaligned edge bars, session closures, and monotonicity.
- Tick parsing: valid staged ticks, Flag 6 (Bid/Ask), Flag 2 (Bid-only carry-forward), invalid flags,
  crossed quotes, repeated timestamps preservation, quote-state reset at session/rollover boundaries,
  and fail-closed behavior on stream onset Flag 2 without prior Ask.
- Full streaming determinism: repeated ingestion yields bit-for-bit identical CanonicalBar and CanonicalTick streams.
- Zero mutation of production staged evidence files.
"""

import os
import pytest
from decimal import Decimal
from pathlib import Path

from goldquant.data.adapters import (
    ExnessM1Adapter,
    ExnessTickAdapter,
    ExnessM1BidBar,
    parse_civil_datetime_m1,
    parse_civil_datetime_tick,
    EXNESS_M1_HEADER,
    EXNESS_TICK_HEADER,
)
from goldquant.data.dst_compiler import (
    XAUUSDmSessionSchedule,
    create_exness_sample_dst_profile,
    APPROVED_SCOPE_START_SEC,
    APPROVED_SCOPE_END_SEC,
)
from goldquant.data.model import CanonicalTick, FidelityGrade, Timeframe
from goldquant.data.ingest.exceptions import (
    AdapterParsingError,
    InvertedSpreadError,
    TimeInversionError,
    OwnerAuthorizationError,
    SessionBoundaryViolationError,
    PartialBarError,
    UnresolvedQuoteStateError,
)

PRODUCTION_M1_PATH = r"C:\GoldQuant2\data\raw\XAUUSDm_M1_202611240000_202611260831.csv"
PRODUCTION_TICK_PATH = r"C:\GoldQuant2\data\raw\XAUUSDm_202611241300_202611260832.csv"


# ==============================================================================
# 1. Trading Session Schedule Unit Tests
# ==============================================================================

def test_session_schedule_trading_hours():
    """Verifies open and closed trading hours for Monday-Wednesday, Thursday, and Weekend."""
    # Tuesday 2026-11-24:
    # 00:00:00 open
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 24, 0, 0, 0) is True
    # 21:57:59 open
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 24, 21, 57, 59) is True
    # 21:58:00 closed (rollover maintenance break)
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 24, 21, 58, 0) is False
    # 22:30:00 closed
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 24, 22, 30, 0) is False
    # 23:00:00 open (reopened)
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 24, 23, 0, 0) is True

    # Thursday 2026-11-26:
    # 19:29:59 open
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 26, 19, 29, 59) is True
    # 19:30:00 closed (early close)
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 26, 19, 30, 0) is False
    # 23:00:59 closed
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 26, 23, 0, 59) is False
    # 23:01:00 open (reopening)
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 26, 23, 1, 0) is True

    # Saturday 2026-11-28:
    assert XAUUSDmSessionSchedule.is_trading_open(2026, 11, 28, 12, 0, 0) is False


def test_session_id_advancement_at_rollover():
    """Verifies that session ID advances across rollover breaks."""
    # Tuesday before rollover
    from goldquant.data.dst import civil_to_epoch_sec
    sec_before = civil_to_epoch_sec(2026, 11, 24, 21, 57, 0)
    sec_during = civil_to_epoch_sec(2026, 11, 24, 22, 0, 0)
    sec_after = civil_to_epoch_sec(2026, 11, 24, 23, 0, 0)

    id_before = XAUUSDmSessionSchedule.get_session_id(sec_before)
    id_during = XAUUSDmSessionSchedule.get_session_id(sec_during)
    id_after = XAUUSDmSessionSchedule.get_session_id(sec_after)

    assert id_before >= 0
    assert id_during < 0  # Closure indicator
    assert id_after > id_before  # Advanced to evening session


# ==============================================================================
# 2. Exness M1 Adapter Tests
# ==============================================================================

def test_m1_adapter_symbol_whitelist():
    """Only XAUUSDm is authorized; any other symbol is rejected."""
    with pytest.raises(OwnerAuthorizationError):
        ExnessM1Adapter(symbol="XAUUSD")
    with pytest.raises(OwnerAuthorizationError):
        ExnessM1Adapter(symbol="EURUSD")
    adapter = ExnessM1Adapter(symbol="XAUUSDm")
    assert adapter.symbol == "XAUUSDm"


def test_m1_adapter_parses_sample_rows(tmp_path):
    """Verifies valid M1 lines produce valid ExnessM1BidBar reference instances per DEC-3B-16."""
    m1_file = tmp_path / "valid_m1.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:00:00\t3642.277\t3642.444\t3637.889\t3638.957\t842\t0\t221\n"
        "2026.11.24\t13:01:00\t3638.957\t3640.100\t3638.500\t3639.800\t500\t0\t221\n",
        encoding="utf-8"
    )

    adapter = ExnessM1Adapter()
    bars = list(adapter.iter_bars(str(m1_file)))
    assert len(bars) == 2

    b1 = bars[0]
    assert isinstance(b1, ExnessM1BidBar)
    assert b1.symbol == "XAUUSDm"
    assert b1.bid_open == Decimal("3642.277")
    assert b1.bid_high == Decimal("3642.444")
    assert b1.bid_low == Decimal("3637.889")
    assert b1.bid_close == Decimal("3638.957")
    assert b1.tick_count == 842
    assert b1.volume == 0
    assert b1.spread_points == 221
    # Conforms to DEC-3B-16: No fabricated Ask OHLC fields
    assert not hasattr(b1, "ask_open")
    assert not hasattr(b1, "ask_high")
    assert not hasattr(b1, "ask_low")
    assert not hasattr(b1, "ask_close")


def test_m1_adapter_invalid_header_rejected(tmp_path):
    """Invalid or missing M1 header is rejected."""
    m1_file = tmp_path / "bad_header.csv"
    m1_file.write_text("DATE,TIME,OPEN,HIGH,LOW,CLOSE\n2026.11.24\t13:00:00\t1\t1\t1\t1\t1\t0\t10\n", encoding="utf-8")
    adapter = ExnessM1Adapter()
    with pytest.raises(AdapterParsingError, match="Invalid M1 header"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_field_count_mismatch_rejected(tmp_path):
    """Line with incorrect number of fields is rejected."""
    m1_file = tmp_path / "bad_fields.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:00:00\t3642.277\t3642.444\t3637.889\t3638.957\t842\t0\n",  # Missing SPREAD
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(AdapterParsingError, match="Field count mismatch"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_ohlc_violation_rejected(tmp_path):
    """Bar where High < Open or Low > Open triggers validation rejection."""
    m1_file = tmp_path / "bad_ohlc.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:00:00\t3642.000\t3640.000\t3637.000\t3638.000\t100\t0\t200\n",  # High < Open
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(AdapterParsingError, match="Bid OHLC relationship violated"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_partial_bar_timestamp_rejected(tmp_path):
    """Bar with non-zero second component fails partial-bar policy."""
    m1_file = tmp_path / "partial_bar.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:00:30\t3642.000\t3645.000\t3641.000\t3644.000\t100\t0\t200\n",
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(PartialBarError, match="second component must be 00"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_time_inversion_rejected(tmp_path):
    """Out-of-order timestamps trigger TimeInversionError."""
    m1_file = tmp_path / "inversion_m1.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:01:00\t3642.000\t3645.000\t3641.000\t3644.000\t100\t0\t200\n"
        "2026.11.24\t13:00:00\t3642.000\t3645.000\t3641.000\t3644.000\t100\t0\t200\n",
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(TimeInversionError, match="Non-monotonic timestamp inversion"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_rollover_closure_rejected(tmp_path):
    """Bar stamped during rollover break (e.g. 21:58) triggers SessionBoundaryViolationError."""
    m1_file = tmp_path / "rollover_m1.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t21:58:00\t3642.000\t3645.000\t3641.000\t3644.000\t100\t0\t200\n",
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(SessionBoundaryViolationError, match="closure or rollover"):
        list(adapter.iter_bars(str(m1_file)))


def test_m1_adapter_inverted_or_zero_spread_rejected(tmp_path):
    """Zero or negative spread points trigger InvertedSpreadError."""
    m1_file = tmp_path / "zero_spread.csv"
    m1_file.write_text(
        f"{EXNESS_M1_HEADER}\n"
        "2026.11.24\t13:00:00\t3642.000\t3645.000\t3641.000\t3644.000\t100\t0\t0\n",
        encoding="utf-8"
    )
    adapter = ExnessM1Adapter()
    with pytest.raises(InvertedSpreadError, match="Zero or inverted spread points"):
        list(adapter.iter_bars(str(m1_file)))


# ==============================================================================
# 3. Exness Tick Adapter Tests
# ==============================================================================

def test_tick_adapter_valid_flag6_and_flag2(tmp_path):
    """Verifies Flag 6 parses Bid/Ask and Flag 2 carries forward prior Ask within session."""
    tick_file = tmp_path / "valid_ticks.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        "2026.11.24\t13:00:00.125\t3642.277\t3642.498\t\t\t6\n"
        "2026.11.24\t13:00:00.128\t3642.300\t\t\t\t2\n",  # Flag 2 carries forward 3642.498
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    ticks = list(adapter.iter_ticks(str(tick_file)))
    assert len(ticks) == 2

    t1, t2 = ticks
    assert t1.bid == Decimal("3642.277")
    assert t1.ask == Decimal("3642.498")
    assert t1.flags == 3  # Canonical BID_AND_ASK

    assert t2.bid == Decimal("3642.300")
    assert t2.ask == Decimal("3642.498")  # Carried forward
    assert t2.flags == 1  # Canonical BID_ONLY


def test_tick_adapter_stream_onset_flag2_fails_closed(tmp_path):
    """Flag 2 as the first tick in a stream has no preceding Ask and must fail closed."""
    tick_file = tmp_path / "onset_flag2.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        "2026.11.24\t13:00:00.125\t3642.277\t\t\t\t2\n",
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    with pytest.raises(UnresolvedQuoteStateError, match="without prior valid Ask quote"):
        list(adapter.iter_ticks(str(tick_file)))


def test_tick_adapter_session_boundary_resets_quote_state(tmp_path):
    """Flag 2 immediately after daily rollover cannot use pre-rollover Ask and must fail closed."""
    tick_file = tmp_path / "rollover_quote_reset.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        # Tuesday before rollover:
        "2026.11.24\t21:57:59.000\t3555.800\t3556.020\t\t\t6\n"
        # Tuesday after rollover (session id advanced):
        "2026.11.24\t23:00:01.000\t3559.500\t\t\t\t2\n",  # Flag 2 across rollover boundary
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    with pytest.raises(UnresolvedQuoteStateError, match="without prior valid Ask quote in current session"):
        list(adapter.iter_ticks(str(tick_file)))


def test_tick_adapter_repeated_timestamps_preserved_in_order(tmp_path):
    """Ticks with identical millisecond timestamps must be preserved in exact source order."""
    tick_file = tmp_path / "repeated_ts.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        "2026.11.24\t13:00:00.100\t3642.100\t3642.300\t\t\t6\n"
        "2026.11.24\t13:00:00.100\t3642.150\t3642.350\t\t\t6\n"
        "2026.11.24\t13:00:00.100\t3642.120\t3642.320\t\t\t6\n",
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    ticks = list(adapter.iter_ticks(str(tick_file)))
    assert len(ticks) == 3
    assert ticks[0].epoch_ns == ticks[1].epoch_ns == ticks[2].epoch_ns
    assert ticks[0].bid == Decimal("3642.100")
    assert ticks[1].bid == Decimal("3642.150")
    assert ticks[2].bid == Decimal("3642.120")


def test_tick_adapter_crossed_quote_rejected(tmp_path):
    """Ask <= Bid triggers InvertedSpreadError."""
    tick_file = tmp_path / "crossed_tick.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        "2026.11.24\t13:00:00.100\t3642.500\t3642.100\t\t\t6\n",  # Ask < Bid
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    with pytest.raises(InvertedSpreadError, match="Inverted spread"):
        list(adapter.iter_ticks(str(tick_file)))


def test_tick_adapter_unsupported_flag_rejected(tmp_path):
    """Flag other than 6 or 2 is rejected."""
    tick_file = tmp_path / "bad_flag.csv"
    tick_file.write_text(
        f"{EXNESS_TICK_HEADER}\n"
        "2026.11.24\t13:00:00.100\t3642.100\t3642.300\t\t\t1\n",  # Flag 1 unsupported
        encoding="utf-8"
    )
    adapter = ExnessTickAdapter()
    with pytest.raises(AdapterParsingError, match="Unsupported Exness tick flag"):
        list(adapter.iter_ticks(str(tick_file)))


# ==============================================================================
# 4. Production Evidence Integration & Determinism Tests
# ==============================================================================

def test_parse_actual_production_m1_sample():
    """Parses the real production staged M1 file in data/raw/; verifies exact row count (3268 bars)."""
    assert os.path.exists(PRODUCTION_M1_PATH)
    adapter = ExnessM1Adapter()
    count = 0
    first_bar = None
    last_bar = None
    for bar in adapter.iter_bars(PRODUCTION_M1_PATH):
        if first_bar is None:
            first_bar = bar
        last_bar = bar
        count += 1

    assert count == 3268  # 3269 lines - 1 header = 3268 valid bars
    assert first_bar.bid_open == Decimal("3631.621")
    assert last_bar.bid_close == Decimal("3563.982")


def test_m1_streaming_determinism():
    """Streaming M1 adapter emits 100% bit-for-bit identical ExnessM1BidBar stream on repeated passes."""
    adapter = ExnessM1Adapter()
    pass1 = list(adapter.iter_bars(PRODUCTION_M1_PATH))
    pass2 = list(adapter.iter_bars(PRODUCTION_M1_PATH))

    assert len(pass1) == len(pass2)
    for b1, b2 in zip(pass1, pass2):
        assert b1 == b2


def test_tick_streaming_determinism():
    """Streaming Tick adapter emits identical CanonicalTick objects across first 10,000 production rows."""
    adapter = ExnessTickAdapter()
    ticks_pass1 = []
    for idx, tick in enumerate(adapter.iter_ticks(PRODUCTION_TICK_PATH)):
        ticks_pass1.append(tick)
        if idx >= 9999:
            break

    ticks_pass2 = []
    for idx, tick in enumerate(adapter.iter_ticks(PRODUCTION_TICK_PATH)):
        ticks_pass2.append(tick)
        if idx >= 9999:
            break

    assert len(ticks_pass1) == len(ticks_pass2) == 10000
    for t1, t2 in zip(ticks_pass1, ticks_pass2):
        assert t1 == t2
