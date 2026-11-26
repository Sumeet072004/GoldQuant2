"""
Synthetic unit tests for CanonicalDataModel, DecimalContract, Validation, DST Engine, and CandleBuilder.
Follows test-first development discipline according to Revision 23 design.
"""

from decimal import Decimal
import pytest
from goldquant.data.exceptions import (
    FieldTypeError,
    FieldValueError,
    InvalidTimestampError,
    TimestampOverflowError,
    InvalidCalendarDateError,
    DecimalGrammarError,
    DecimalNonCanonicalError,
    DecimalPrecisionLossError,
    NonFinitePriceError,
    InvalidPriceBoundsError,
    InvalidOHLCError,
    InvalidSymbolError,
    InvalidTimeframeError,
    BarAlignmentError,
    BarDurationError,
    LookaheadAvailabilityError,
    InvalidDSTProfileError,
    OutsideProfileCoverageError,
    NonexistentTimeError,
    InvalidFoldError,
    AmbiguousTimeError,
    StreamIOError,
)
from goldquant.data.model import (
    FidelityGrade,
    StructuralCompleteness,
    SourceCompleteness,
    CanonicalBar,
    CanonicalTick,
    Timeframe,
)
from goldquant.data.decimal_contract import (
    parse_price_text,
    check_decimal_object,
    check_price_domain,
    price_to_wire,
    wire_to_price,
)
from goldquant.data.dst import (
    Transition,
    DSTProfile,
    civil_to_epoch_sec,
    civil_to_epoch_ns,
    get_active_offset,
    resolve_local_to_utc,
    verify_pinned_tzdata_enforcement,
)
from goldquant.data.builder import CandleBuilder


class TestDecimalContract:
    """Verifies §7 Decimal contract."""

    def test_canonical_price_parsing(self):
        assert parse_price_text("2045") == Decimal("2045")
        assert parse_price_text("2045.12345") == Decimal("2045.12345")
        assert parse_price_text("0.00001") == Decimal("0.00001")
        assert parse_price_text("100000") == Decimal("100000")

    def test_decimal_grammar_rejections(self):
        with pytest.raises(DecimalGrammarError):
            parse_price_text("")
        with pytest.raises(DecimalGrammarError):
            parse_price_text(" 2045 ")
        with pytest.raises(DecimalGrammarError):
            parse_price_text("-2045")
        with pytest.raises(DecimalGrammarError):
            parse_price_text("+2045")
        with pytest.raises(DecimalGrammarError):
            parse_price_text("1e5")
        with pytest.raises(DecimalGrammarError):
            parse_price_text("2045.10")  # Trailing fractional zero
        with pytest.raises(DecimalGrammarError):
            parse_price_text("100000.00000")
        with pytest.raises(DecimalGrammarError):
            parse_price_text(".5")
        with pytest.raises(DecimalGrammarError):
            parse_price_text("5.")

    def test_check_decimal_object(self):
        with pytest.raises(FieldTypeError):
            check_decimal_object(2045)
        with pytest.raises(FieldTypeError):
            check_decimal_object(2045.5)
        with pytest.raises(FieldTypeError):
            check_decimal_object("2045")
        with pytest.raises(FieldTypeError):
            check_decimal_object(True)

        with pytest.raises(NonFinitePriceError):
            check_decimal_object(Decimal("NaN"))
        with pytest.raises(NonFinitePriceError):
            check_decimal_object(Decimal("Infinity"))

        with pytest.raises(DecimalNonCanonicalError):
            check_decimal_object(Decimal("-0"))
        with pytest.raises(DecimalNonCanonicalError):
            check_decimal_object(Decimal("1E+3"))
        with pytest.raises(DecimalNonCanonicalError):
            check_decimal_object(Decimal("2045.10"))

        with pytest.raises(DecimalPrecisionLossError):
            check_decimal_object(Decimal("2045.123456"))  # Scale 6

    def test_price_domain_and_wire_conversions(self):
        with pytest.raises(InvalidPriceBoundsError):
            check_price_domain(Decimal("0"))
        with pytest.raises(InvalidPriceBoundsError):
            check_price_domain(Decimal("-1"))
        with pytest.raises(InvalidPriceBoundsError):
            check_price_domain(Decimal("100000.00001"))

        # Valid wire conversions
        assert price_to_wire(Decimal("2045")) == 204500000
        assert price_to_wire(Decimal("2045.12345")) == 204512345
        assert price_to_wire(Decimal("0.00001")) == 1
        assert price_to_wire(Decimal("100000")) == 10000000000

        assert wire_to_price(204500000) == Decimal("2045")
        assert wire_to_price(204512345) == Decimal("2045.12345")
        assert wire_to_price(1) == Decimal("0.00001")
        assert wire_to_price(10000000000) == Decimal("100000")


class TestCanonicalModelAndValidation:
    """Verifies §6 Canonical models and validation."""

    def test_valid_canonical_bar(self):
        bar = CanonicalBar(
            symbol="XAUUSDm",
            timeframe="M1",
            dataset_id=None,
            start_epoch_ns=1772953200000000000,
            end_epoch_ns=1772953260000000000,
            availability_epoch_ns=1772953260000000000,
            bid_open=Decimal("1999.977"),
            bid_high=Decimal("1999.982"),
            bid_low=Decimal("1999.951"),
            bid_close=Decimal("1999.953"),
            ask_open=Decimal("2000.024"),
            ask_high=Decimal("2000.029"),
            ask_low=Decimal("1999.998"),
            ask_close=Decimal("2000"),
            volume=135,
            tick_count=135,
            gap_prior=False,
            fidelity_grade=FidelityGrade.SYNTHETIC,
            structural_completeness=StructuralCompleteness.COMPLETE,
            source_completeness=SourceCompleteness.KNOWN,
        )
        assert bar.symbol == "XAUUSDm"
        assert bar.volume == 135

    def test_invalid_ohlc_rejection(self):
        with pytest.raises(InvalidOHLCError):
            # High lower than Open
            CanonicalBar(
                symbol="XAUUSDm",
                timeframe="M1",
                dataset_id=None,
                start_epoch_ns=1772953200000000000,
                end_epoch_ns=1772953260000000000,
                availability_epoch_ns=1772953260000000000,
                bid_open=Decimal("2000"),
                bid_high=Decimal("1999"),  # Invalid: high < open
                bid_low=Decimal("1995"),
                bid_close=Decimal("1998"),
                ask_open=Decimal("2001"),
                ask_high=Decimal("2002"),
                ask_low=Decimal("2000"),
                ask_close=Decimal("2001"),
                volume=10,
                tick_count=10,
                gap_prior=False,
                fidelity_grade=FidelityGrade.SYNTHETIC,
                structural_completeness=StructuralCompleteness.COMPLETE,
                source_completeness=SourceCompleteness.KNOWN,
            )

    def test_spread_violation_rejection(self):
        with pytest.raises(InvalidPriceBoundsError):
            # ask <= bid
            CanonicalBar(
                symbol="XAUUSDm",
                timeframe="M1",
                dataset_id=None,
                start_epoch_ns=1772953200000000000,
                end_epoch_ns=1772953260000000000,
                availability_epoch_ns=1772953260000000000,
                bid_open=Decimal("2000"),
                bid_high=Decimal("2001"),
                bid_low=Decimal("1999"),
                bid_close=Decimal("2000"),
                ask_open=Decimal("1999"),  # Invalid: ask <= bid
                ask_high=Decimal("2001"),
                ask_low=Decimal("1998"),
                ask_close=Decimal("2000"),
                volume=10,
                tick_count=10,
                gap_prior=False,
                fidelity_grade=FidelityGrade.SYNTHETIC,
                structural_completeness=StructuralCompleteness.COMPLETE,
                source_completeness=SourceCompleteness.KNOWN,
            )


class TestDSTEngineAndCivilTime:
    """Verifies §8 Civil Time and §9 DST Resolver."""

    def test_civil_to_epoch_sec(self):
        assert civil_to_epoch_sec(2026, 3, 8, 7, 0, 0) == 1772953200
        assert civil_to_epoch_sec(2024, 2, 29, 12, 0, 0) == 1709208000
        with pytest.raises(InvalidCalendarDateError):
            civil_to_epoch_sec(2023, 2, 29, 12, 0, 0)  # Non-leap year

    def test_reference_profile_us_eastern(self):
        t1 = Transition(1772953200, -18000, -14400)
        t2 = Transition(1793512800, -14400, -18000)
        profile = DSTProfile(
            profile_id="US_EASTERN_2026_TEST",
            coverage_start_ns=1767225600 * 10**9,
            coverage_end_ns=1798761600 * 10**9,
            initial_utc_offset_sec=-18000,
            transitions=(t1, t2),
        )

        assert get_active_offset(profile, profile.coverage_start_ns) == -18000
        assert get_active_offset(profile, 1772953200 * 10**9) == -14400

        # Spring-forward gap test (2026-03-08 02:30:00 local is nonexistent)
        with pytest.raises(NonexistentTimeError):
            resolve_local_to_utc(profile, 2026, 3, 8, 2, 30, 0, 0, 0)

        # Fall-back ambiguity test (2026-11-01 01:30:00 local, fold 0 vs fold 1)
        utc_fold0 = resolve_local_to_utc(profile, 2026, 11, 1, 1, 30, 0, 0, 0)
        utc_fold1 = resolve_local_to_utc(profile, 2026, 11, 1, 1, 30, 0, 0, 1)
        assert utc_fold0 == 1793511000 * 10**9
        assert utc_fold1 == 1793514600 * 10**9
        assert utc_fold1 - utc_fold0 == 3600 * 10**9

    def test_pinned_tzdata_verification(self):
        # Must verify PYTHONTZPATH and tzdata availability across multiple keys
        v_ny = verify_pinned_tzdata_enforcement("America/New_York")
        assert isinstance(v_ny, str)
        assert len(v_ny) > 0

        v_lon = verify_pinned_tzdata_enforcement("Europe/London")
        assert v_lon == v_ny

        v_tok = verify_pinned_tzdata_enforcement("Asia/Tokyo")
        assert v_tok == v_ny

        # Fails closed on nonexistent timezone key
        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("Nonexistent/Zone_12345")

        # Fails closed on invalid traversal syntax and malformed inputs
        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("../Malicious/Traversal")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("America/../New_York")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("/LeadingSlash/America")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("TrailingSlash/London/")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("Double//Slash")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("Dot/./Component")

        with pytest.raises(StreamIOError):
            verify_pinned_tzdata_enforcement("")

        # Type error on non-string
        with pytest.raises(FieldTypeError):
            verify_pinned_tzdata_enforcement(12345)


class TestCandleBuilderAndM3:
    """Verifies §16 and multi-timeframe aggregation including M3."""

    def test_m1_to_m3_aggregation(self):
        builder = CandleBuilder(source_timeframe=Timeframe.M1, target_timeframe=Timeframe.M3)

        # Feed three consecutive 1-minute bars
        start_ns = 1772953200000000000
        bar1 = CanonicalBar(
            symbol="XAUUSDm", timeframe="M1", dataset_id=None,
            start_epoch_ns=start_ns, end_epoch_ns=start_ns + 60*10**9,
            availability_epoch_ns=start_ns + 60*10**9,
            bid_open=Decimal("2000"), bid_high=Decimal("2005"), bid_low=Decimal("1998"), bid_close=Decimal("2002"),
            ask_open=Decimal("2001"), ask_high=Decimal("2006"), ask_low=Decimal("1999"), ask_close=Decimal("2003"),
            volume=50, tick_count=50, gap_prior=False,
            fidelity_grade=FidelityGrade.SYNTHETIC, structural_completeness=StructuralCompleteness.COMPLETE, source_completeness=SourceCompleteness.KNOWN
        )
        bar2 = CanonicalBar(
            symbol="XAUUSDm", timeframe="M1", dataset_id=None,
            start_epoch_ns=start_ns + 60*10**9, end_epoch_ns=start_ns + 120*10**9,
            availability_epoch_ns=start_ns + 120*10**9,
            bid_open=Decimal("2002"), bid_high=Decimal("2008"), bid_low=Decimal("2001"), bid_close=Decimal("2007"),
            ask_open=Decimal("2003"), ask_high=Decimal("2009"), ask_low=Decimal("2002"), ask_close=Decimal("2008"),
            volume=70, tick_count=70, gap_prior=False,
            fidelity_grade=FidelityGrade.SYNTHETIC, structural_completeness=StructuralCompleteness.COMPLETE, source_completeness=SourceCompleteness.KNOWN
        )
        bar3 = CanonicalBar(
            symbol="XAUUSDm", timeframe="M1", dataset_id=None,
            start_epoch_ns=start_ns + 120*10**9, end_epoch_ns=start_ns + 180*10**9,
            availability_epoch_ns=start_ns + 180*10**9,
            bid_open=Decimal("2007"), bid_high=Decimal("2010"), bid_low=Decimal("2004"), bid_close=Decimal("2006"),
            ask_open=Decimal("2008"), ask_high=Decimal("2011"), ask_low=Decimal("2005"), ask_close=Decimal("2007"),
            volume=80, tick_count=80, gap_prior=False,
            fidelity_grade=FidelityGrade.SYNTHETIC, structural_completeness=StructuralCompleteness.COMPLETE, source_completeness=SourceCompleteness.KNOWN
        )

        res1 = builder.add_bar(bar1)
        assert res1 is None
        res2 = builder.add_bar(bar2)
        assert res2 is None
        m3_bar = builder.add_bar(bar3)
        assert m3_bar is not None
        assert m3_bar.timeframe == "M3"
        assert m3_bar.start_epoch_ns == start_ns
        assert m3_bar.end_epoch_ns == start_ns + 180*10**9
        assert m3_bar.bid_open == Decimal("2000")
        assert m3_bar.bid_high == Decimal("2010")
        assert m3_bar.bid_low == Decimal("1998")
        assert m3_bar.bid_close == Decimal("2006")
        assert m3_bar.volume == 200
        assert m3_bar.tick_count == 200
