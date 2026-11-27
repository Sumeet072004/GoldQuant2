"""
SourceDSTCompiler and Trading Session Resolver.
Implements:
- DEC-3B-06: Compilation of declarative vendor rules into frozen DSTProfile.
- Strictly handles approved Exness sample scope (2026-11-24 to 2026-11-26 UTC+0).
- Implements official XAUUSDm trading session schedule:
  - Sunday: 23:01 – 24:00
  - Monday – Wednesday: 00:00 – 21:58 and 23:00 – 24:00
  - Thursday: 00:00 – 19:30 and 23:01 – 24:00
  - Friday: 00:00 – 19:45
  - Saturday: Completely closed all day
"""

from dataclasses import dataclass
from typing import Tuple, Optional
from goldquant.data.dst import (
    DSTProfile,
    Transition,
    civil_to_epoch_sec,
    civil_to_epoch_ns,
    resolve_local_to_utc,
    is_leap_year,
)
from goldquant.data.ingest.exceptions import (
    OwnerAuthorizationError,
    SessionBoundaryViolationError,
    AdapterParsingError,
)

# Approved sample evidence boundary
APPROVED_SCOPE_START_SEC = civil_to_epoch_sec(2026, 11, 24, 0, 0, 0)
APPROVED_SCOPE_END_SEC = civil_to_epoch_sec(2026, 11, 26, 23, 59, 59) + 1  # 2026-11-27 00:00:00 exclusive
APPROVED_SCOPE_START_NS = APPROVED_SCOPE_START_SEC * 10**9
APPROVED_SCOPE_END_NS = APPROVED_SCOPE_END_SEC * 10**9


def create_exness_sample_dst_profile() -> DSTProfile:
    """
    Constructs the frozen DSTProfile for the approved Exness November 24-26 2026 window.
    Strictly UTC+0 (initial_utc_offset_sec = 0) with zero transitions during this scope.
    """
    return DSTProfile(
        profile_id="EXNESS_XAUUSDM_UTC0_20261124_20261126",
        coverage_start_ns=APPROVED_SCOPE_START_NS,
        coverage_end_ns=APPROVED_SCOPE_END_NS,
        initial_utc_offset_sec=0,
        transitions=(),
    )


class XAUUSDmSessionSchedule:
    """
    Authoritative trading session validator for Exness XAUUSDm instrument.
    Evaluates whether an instant falls within active trading hours or a closure/rollover.
    Also identifies which distinct trading session an instant belongs to.
    """

    @staticmethod
    def is_trading_open(year: int, month: int, day: int, hour: int, minute: int, second: int) -> bool:
        """
        Determines if the given civil time (in UTC) is within open trading hours for XAUUSDm.
        Schedule per Section 14.1 Item 8:
        - Sunday (day of week 6): 23:01:00 – 23:59:59 (inclusive)
        - Monday - Wednesday (days 0, 1, 2):
            00:00:00 – 21:57:59 (active, closure at 21:58)
            23:00:00 – 23:59:59 (active, reopened at 23:00)
            [21:58:00 - 22:59:59 is 62-minute daily rollover break]
        - Thursday (day 3):
            00:00:00 – 19:29:59 (early close at 19:30)
            23:01:00 – 23:59:59 (reopening at 23:01)
            [19:30:00 - 23:00:59 is break]
        - Friday (day 4):
            00:00:00 – 19:44:59 (weekend market closure at 19:45)
            [19:45:00 - 23:59:59 closed]
        - Saturday (day 5): Completely closed all day
        """
        # Calculate day of week using Hinnant civil to epoch
        sec = civil_to_epoch_sec(year, month, day, hour, minute, second)
        # 1970-01-01 was Thursday (day 3)
        # days_since_epoch = sec // 86400
        # (days_since_epoch + 3) % 7 gives 0=Mon, 1=Tue, 2=Wed, 3=Thu, 4=Fri, 5=Sat, 6=Sun
        days = sec // 86400
        weekday = (days + 3) % 7
        tod_sec = hour * 3600 + minute * 60 + second

        if weekday == 6:  # Sunday
            # 23:01:00 is 23*3600 + 60 = 82860
            return tod_sec >= 82860
        elif weekday in (0, 1, 2):  # Monday, Tuesday, Wednesday
            # 21:58:00 is 21*3600 + 58*60 = 79080
            # 23:00:00 is 82800
            if tod_sec < 79080:
                return True
            if tod_sec >= 82800:
                return True
            return False
        elif weekday == 3:  # Thursday
            # 19:30:00 is 19*3600 + 30*60 = 70200
            # 23:01:00 is 82860
            if tod_sec < 70200:
                return True
            if tod_sec >= 82860:
                return True
            return False
        elif weekday == 4:  # Friday
            # 19:45:00 is 19*3600 + 45*60 = 71100
            return tod_sec < 71100
        else:  # Saturday (5)
            return False

    @staticmethod
    def get_session_id(epoch_sec: int) -> int:
        """
        Computes a monotonic session identifier integer for grouping intra-session ticks.
        Any closure (daily rollover, weekend closure, or intraday break) advances the session identifier.
        """
        days = epoch_sec // 86400
        weekday = (days + 3) % 7
        tod_sec = epoch_sec % 86400

        # Each day can have up to 2 active sessions (morning session and late evening session)
        # Session slot 0: morning session
        # Session slot 1: evening session
        if weekday == 6:  # Sunday (only evening session)
            sub_id = 1 if tod_sec >= 82860 else 0
        elif weekday in (0, 1, 2):  # Mon-Wed
            sub_id = 0 if tod_sec < 79080 else (1 if tod_sec >= 82800 else -1)
        elif weekday == 3:  # Thu
            sub_id = 0 if tod_sec < 70200 else (1 if tod_sec >= 82860 else -1)
        elif weekday == 4:  # Fri (only morning session)
            sub_id = 0 if tod_sec < 71100 else -1
        else:  # Sat
            sub_id = -1

        if sub_id == -1:
            # Closed window: return special negative marker
            return -(days * 2 + 1)
        return days * 2 + sub_id
