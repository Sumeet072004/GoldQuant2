"""
Civil Time and Daylight Saving Time (DST) Resolver.
Implements §8 and §9 of Revision 23, plus pinned tzdata enforcement per F04-Lite Addendum §1.8.
"""

import os
import re
import bisect
import importlib.metadata
import importlib.resources
from dataclasses import dataclass
from typing import Tuple
from goldquant.data.exceptions import (
    FieldTypeError,
    InvalidTimestampError,
    TimestampOverflowError,
    InvalidCalendarDateError,
    InvalidDSTProfileError,
    OutsideProfileCoverageError,
    NonexistentTimeError,
    AmbiguousTimeError,
    InvalidFoldError,
    StreamIOError,
)

DAYS_IN_MONTH = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def is_leap_year(y: int) -> bool:
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)


def civil_to_epoch_sec(year: int, month: int, day: int, hour: int, minute: int, second: int) -> int:
    """§8.2 Hinnant civil to epoch seconds algorithm."""
    for name, v in [
        ("year", year), ("month", month), ("day", day),
        ("hour", hour), ("minute", minute), ("second", second)
    ]:
        if type(v) is not int or type(v) is bool:
            raise FieldTypeError(f"{name} must be exact int")

    if not (1970 <= year <= 2262):
        raise TimestampOverflowError(f"Year {year} outside [1970, 2262]")

    max_days = 29 if (month == 2 and is_leap_year(year)) else (DAYS_IN_MONTH[month] if 1 <= month <= 12 else 0)
    if not (1 <= month <= 12 and 1 <= day <= max_days and 0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= second <= 59):
        raise InvalidCalendarDateError(f"Invalid calendar date: {year}-{month}-{day} {hour}:{minute}:{second}")

    y = year - (1 if month <= 2 else 0)
    era = y // 400
    yoe = y - era * 400
    mp = month - 3 if month > 2 else month + 9
    doy = (153 * mp + 2) // 5 + day - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    days = era * 146097 + doe - 719468
    sec = days * 86400 + hour * 3600 + minute * 60 + second

    if sec > 9_223_372_036:
        raise TimestampOverflowError(f"Calculated seconds {sec} exceeds INT64_MAX / 1e9")
    return sec


def civil_to_epoch_ns(year: int, month: int, day: int, hour: int, minute: int, second: int, nano: int) -> int:
    """§8.3 Civil to epoch nanoseconds."""
    if type(nano) is not int or type(nano) is bool:
        raise FieldTypeError("nano must be exact int")
    if not (0 <= nano <= 999_999_999):
        raise InvalidCalendarDateError("nano outside [0, 999999999]")

    sec = civil_to_epoch_sec(year, month, day, hour, minute, second)
    if sec == 9_223_372_036 and nano > 854_775_807:
        raise TimestampOverflowError("Timestamp nanoseconds exceeds INT64_MAX")

    ns = sec * 1_000_000_000 + nano
    if ns <= 0:
        raise InvalidTimestampError(f"Epoch ns {ns} <= 0")
    return ns


@dataclass(frozen=True, slots=True)
class Transition:
    transition_epoch_sec: int
    prev_utc_offset_sec: int
    new_utc_offset_sec: int


@dataclass(frozen=True, slots=True)
class DSTProfile:
    profile_id: str
    coverage_start_ns: int
    coverage_end_ns: int
    initial_utc_offset_sec: int
    transitions: Tuple[Transition, ...]

    def __post_init__(self):
        if type(self.profile_id) is not str:
            raise FieldTypeError("profile_id must be str")
        for name, v in [
            ("coverage_start_ns", self.coverage_start_ns),
            ("coverage_end_ns", self.coverage_end_ns),
            ("initial_utc_offset_sec", self.initial_utc_offset_sec),
        ]:
            if type(v) is not int or type(v) is bool:
                raise FieldTypeError(f"{name} must be exact int")

        if type(self.transitions) is not tuple:
            raise FieldTypeError("transitions must be tuple")

        if not (1 <= len(self.profile_id) <= 64):
            raise InvalidDSTProfileError("profile_id length must be 1..64")
        if not (1 <= self.coverage_start_ns < self.coverage_end_ns <= 9223372036854775807):
            raise InvalidDSTProfileError("coverage_start_ns < coverage_end_ns range violation")

        if self.initial_utc_offset_sec % 60 != 0 or not (-43200 <= self.initial_utc_offset_sec <= 50400):
            raise InvalidDSTProfileError("initial_utc_offset_sec out of domain")

        if len(self.transitions) > 4096:
            raise InvalidDSTProfileError("transitions exceed 4096 cap")

        prev_tau = -1
        prev_offset = self.initial_utc_offset_sec
        for idx, t in enumerate(self.transitions):
            if type(t) is not Transition:
                raise FieldTypeError("transition element must be Transition NamedTuple")
            if t.prev_utc_offset_sec == t.new_utc_offset_sec:
                raise InvalidDSTProfileError("No-op transition (prev == new) rejected")
            if t.prev_utc_offset_sec != prev_offset:
                raise InvalidDSTProfileError(f"Transition {idx} continuity mismatch")

            for off in (t.prev_utc_offset_sec, t.new_utc_offset_sec):
                if off % 60 != 0 or not (-43200 <= off <= 50400):
                    raise InvalidDSTProfileError("Transition offset outside domain")

            tau_ns = t.transition_epoch_sec * 10**9
            if not (self.coverage_start_ns < tau_ns < self.coverage_end_ns):
                raise InvalidDSTProfileError("Transition tau outside (start, end) strict coverage")
            if t.transition_epoch_sec <= prev_tau:
                raise InvalidDSTProfileError("Transition timestamps not strictly increasing")

            prev_tau = t.transition_epoch_sec
            prev_offset = t.new_utc_offset_sec


def get_active_offset(profile: DSTProfile, t_ns: int) -> int:
    """§9.3 Get active UTC offset at instant t_ns."""
    if type(t_ns) is not int or type(t_ns) is bool:
        raise FieldTypeError("t_ns must be exact int")
    if not (1 <= t_ns <= 9223372036854775807):
        raise InvalidTimestampError("t_ns out of bounds")

    if not (profile.coverage_start_ns <= t_ns < profile.coverage_end_ns):
        raise OutsideProfileCoverageError(f"t_ns {t_ns} outside coverage [{profile.coverage_start_ns}, {profile.coverage_end_ns})")

    tau_list = [t.transition_epoch_sec * 10**9 for t in profile.transitions]
    k = bisect.bisect_right(tau_list, t_ns)
    if k == 0:
        return profile.initial_utc_offset_sec
    return profile.transitions[k - 1].new_utc_offset_sec


def resolve_local_to_utc(
    profile: DSTProfile,
    y: int, mo: int, d: int, h: int, mi: int, s: int, nano: int,
    fold: int
) -> int:
    """§9.4 Local civil time to UTC nanoseconds resolver."""
    if type(fold) is not int or type(fold) is bool:
        raise FieldTypeError("fold must be exact int")
    if fold not in (0, 1):
        raise InvalidFoldError("fold must be 0 or 1")

    local_sec = civil_to_epoch_sec(y, mo, d, h, mi, s)
    if type(nano) is not int or type(nano) is bool or not (0 <= nano <= 999_999_999):
        raise InvalidCalendarDateError("nano outside range")
    local_ns = local_sec * 10**9 + nano

    distinct_offsets = sorted({profile.initial_utc_offset_sec} | {t.new_utc_offset_sec for t in profile.transitions})
    candidates = []

    for o in distinct_offsets:
        cand_sec = local_sec - o
        cand_ns = cand_sec * 10**9 + nano
        if 1 <= cand_ns <= 9223372036854775807 and (profile.coverage_start_ns <= cand_ns < profile.coverage_end_ns):
            if get_active_offset(profile, cand_ns) == o:
                candidates.append(cand_ns)

    candidates.sort()
    n = len(candidates)
    if n == 1:
        return candidates[0]
    elif n == 2:
        return candidates[fold]
    elif n >= 3:
        raise AmbiguousTimeError(f"{n} candidate UTC instants found")
    else:
        # Check if inside a spring-forward gap
        for t in profile.transitions:
            if t.new_utc_offset_sec > t.prev_utc_offset_sec:
                gap_start_ns = (t.transition_epoch_sec + t.prev_utc_offset_sec) * 10**9
                gap_end_ns = (t.transition_epoch_sec + t.new_utc_offset_sec) * 10**9
                if gap_start_ns <= local_ns < gap_end_ns:
                    raise NonexistentTimeError("Local time falls in spring-forward gap")
        raise OutsideProfileCoverageError("Local time outside profile coverage or invalid")


_IANA_COMPONENT_REGEX = re.compile(r"^[A-Za-z0-9_+-]+$")


def verify_pinned_tzdata_enforcement(tz_name: str = "America/New_York") -> str:
    """
    Enforces F04-Lite Addendum §1.8 and dynamic timezone resource verification:
    - Strictly validates IANA timezone key syntax without silent normalization.
    - Rejects leading/trailing slashes, empty parts, dot components ('.', '..'), and malformed characters.
    - Forces PYTHONTZPATH="" and clears zoneinfo.TZPATH == ().
    - Clears zoneinfo.ZoneInfo cache to prove construction is not served from pre-existing unverified cache.
    - Probes the exact requested IANA timezone resource inside tzdata.zoneinfo via importlib.resources.
    - Validates binary resource presence and standard 'TZif' magic header.
    - Proves ZoneInfo object is constructed strictly from the pinned tzdata fallback under isolated TZPATH.
    - Fails closed immediately if unavailable, unimportable, or invalid.
    - Returns verified pinned tzdata version string for manifest recording.
    """
    if type(tz_name) is not str:
        raise FieldTypeError("tz_name must be str")

    # Strict syntax validation: must be non-empty, no leading/trailing slash, no double slashes
    if not tz_name or tz_name.startswith("/") or tz_name.endswith("/") or "//" in tz_name:
        raise StreamIOError(f"Malformed IANA timezone key: '{tz_name}'")

    parts = tz_name.split("/")
    for p in parts:
        if not p or p == "." or p == ".." or not _IANA_COMPONENT_REGEX.match(p):
            raise StreamIOError(f"Invalid timezone key component '{p}' in '{tz_name}'")

    # 1. Establish source isolation in process environment
    os.environ["PYTHONTZPATH"] = ""
    import zoneinfo
    if hasattr(zoneinfo, "reset_tzpath"):
        zoneinfo.reset_tzpath()

    if zoneinfo.TZPATH != ():
        raise StreamIOError("Failed to clear zoneinfo.TZPATH: host filesystem search paths still active")

    # 2. Clear ZoneInfo internal cache so lookup cannot be satisfied by pre-existing cached object
    if hasattr(zoneinfo.ZoneInfo, "clear_cache"):
        zoneinfo.ZoneInfo.clear_cache()

    # 3. Verify pinned tzdata package metadata
    try:
        version = importlib.metadata.version("tzdata")
    except Exception as e:
        raise StreamIOError(f"Pinned tzdata package unavailable: {e}")

    # 4. Directly inspect underlying binary resource in tzdata package
    try:
        traversable = importlib.resources.files("tzdata.zoneinfo")
        for part in parts:
            traversable = traversable.joinpath(part)

        with traversable.open("rb") as f:
            header = f.read(4)
            if header != b"TZif":
                raise StreamIOError(f"Resource {tz_name} in tzdata does not contain valid TZif header")
    except Exception as e:
        raise StreamIOError(f"Failed to load verified timezone resource '{tz_name}' from pinned tzdata: {e}")

    # 5. Construct ZoneInfo object strictly under isolated environment and empty cache
    try:
        zi = zoneinfo.ZoneInfo(tz_name)
        if zi.key != tz_name:
            raise StreamIOError(f"Instantiated ZoneInfo key '{zi.key}' != requested '{tz_name}'")
    except Exception as e:
        raise StreamIOError(f"Failed to construct ZoneInfo for '{tz_name}': {e}")

    return version
