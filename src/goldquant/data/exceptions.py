"""
Canonical Exception Hierarchy and Authoritative Registry for GoldQuant Data Engine.
Implements §17 of Revision 23:
- Base class GoldQuantDataError(Exception) (code GQE-000)
- Exactly 61 exception classes with stable codes GQE-000 through GQE-060
- Direct inheritance from GoldQuantDataError (depth 1), except FieldTypeError which also inherits TypeError.
"""

from typing import Optional


class GoldQuantDataError(Exception):
    """Base class for all GoldQuant data engine errors (GQE-000)."""
    code: str = "GQE-000"
    message: str = "GoldQuant base data error"

    def __init__(self, message: Optional[str] = None):
        if message:
            self.message = message
        super().__init__(f"[{self.code}] {self.message}")


class FieldTypeError(GoldQuantDataError, TypeError):
    """Wrong Python type (GQE-001)."""
    code = "GQE-001"
    message = "Wrong field type"


class FieldValueError(GoldQuantDataError):
    """Field value out of domain (GQE-002)."""
    code = "GQE-002"
    message = "Field value out of bounds"


class InvalidTimestampError(GoldQuantDataError):
    """Timestamp <= 0, > INT64_MAX, or civil result equal to 0 ns (GQE-003)."""
    code = "GQE-003"
    message = "Invalid timestamp"


class TimestampOverflowError(GoldQuantDataError):
    """Year outside 1970..2262 or derived timestamp > INT64_MAX (GQE-004)."""
    code = "GQE-004"
    message = "Timestamp overflow"


class InvalidCalendarDateError(GoldQuantDataError):
    """Calendar component out of range or nonexistent date (GQE-005)."""
    code = "GQE-005"
    message = "Invalid calendar date"


class DecimalGrammarError(GoldQuantDataError):
    """Price text violates canonical grammar (GQE-006)."""
    code = "GQE-006"
    message = "Decimal price grammar violation"


class DecimalNonCanonicalError(GoldQuantDataError):
    """Decimal object is non-canonical (GQE-007)."""
    code = "GQE-007"
    message = "Decimal object is not canonical"


class DecimalPrecisionLossError(GoldQuantDataError):
    """Decimal scale exceeds maximum allowed 5 digits (GQE-008)."""
    code = "GQE-008"
    message = "Decimal precision exceeds 5 fractional digits"


class NonFinitePriceError(GoldQuantDataError):
    """NaN, sNaN, or Infinity price (GQE-009)."""
    code = "GQE-009"
    message = "Price is non-finite"


class InvalidPriceBoundsError(GoldQuantDataError):
    """Price <= 0 or > 100000, or ask <= bid (GQE-010)."""
    code = "GQE-010"
    message = "Price out of bounds or ask <= bid"


class InvalidOHLCError(GoldQuantDataError):
    """High/Low does not enclose Open/Close (GQE-011)."""
    code = "GQE-011"
    message = "Invalid OHLC bounds"


class InvalidSymbolError(GoldQuantDataError):
    """Symbol does not match canonical pattern (GQE-012)."""
    code = "GQE-012"
    message = "Invalid symbol format"


class InvalidTimeframeError(GoldQuantDataError):
    """Unsupported or malformed timeframe (GQE-013)."""
    code = "GQE-013"
    message = "Invalid timeframe"


class InvalidEnumValueError(GoldQuantDataError):
    """Enum byte outside valid member set (GQE-014)."""
    code = "GQE-014"
    message = "Invalid enum member value"


class InvalidTickFlagsError(GoldQuantDataError):
    """Tick flags not 1, 2, or 3 (GQE-015)."""
    code = "GQE-015"
    message = "Invalid tick flags"


class InvalidDSTProfileError(GoldQuantDataError):
    """DST profile structural validation failure (GQE-016)."""
    code = "GQE-016"
    message = "Invalid DST profile"


class OutsideProfileCoverageError(GoldQuantDataError):
    """Timestamp outside profile coverage window (GQE-017)."""
    code = "GQE-017"
    message = "Timestamp outside DST profile coverage"


class NonexistentTimeError(GoldQuantDataError):
    """Local time falls within spring-forward gap (GQE-018)."""
    code = "GQE-018"
    message = "Local time falls in DST spring-forward gap"


class AmbiguousTimeError(GoldQuantDataError):
    """Three or more candidate UTC instants (GQE-019)."""
    code = "GQE-019"
    message = "Ambiguous local time"


class InvalidFoldError(GoldQuantDataError):
    """Fold parameter is not 0 or 1 (GQE-020)."""
    code = "GQE-020"
    message = "Invalid fold value"


class BarAlignmentError(GoldQuantDataError):
    """Bar start not aligned to timeframe boundary (GQE-021)."""
    code = "GQE-021"
    message = "Bar timestamp misaligned to timeframe"


class BarDurationError(GoldQuantDataError):
    """end_epoch_ns - start_epoch_ns != timeframe duration (GQE-022)."""
    code = "GQE-022"
    message = "Bar duration does not match timeframe length"


class LookaheadAvailabilityError(GoldQuantDataError):
    """availability_epoch_ns < end_epoch_ns (GQE-023)."""
    code = "GQE-023"
    message = "Lookahead violation: availability before bar end"


class TimestampDisorderError(GoldQuantDataError):
    """Timestamps decrease or bar overlaps previous bar (GQE-024)."""
    code = "GQE-024"
    message = "Monotonic timestamp disorder detected"


class GapFlagInconsistencyError(GoldQuantDataError):
    """gap_prior inconsistent with actual previous bar boundary (GQE-025)."""
    code = "GQE-025"
    message = "Inconsistent gap_prior flag"


class DuplicateTickError(GoldQuantDataError):
    """Duplicate tick signature within same timestamp group (GQE-026)."""
    code = "GQE-026"
    message = "Duplicate tick signature in timestamp group"


class FeedFloodingError(GoldQuantDataError):
    """Exceeded 1,000 distinct tick signatures at one timestamp (GQE-027)."""
    code = "GQE-027"
    message = "Feed flooding: too many ticks at single timestamp"


class FidelityMismatchError(GoldQuantDataError):
    """Record fidelity differs from manifest fidelity (GQE-028)."""
    code = "GQE-028"
    message = "Fidelity grade mismatch"


class HeaderValidationError(GoldQuantDataError):
    """Binary header magic or field length invalid (GQE-029)."""
    code = "GQE-029"
    message = "Header validation failed"


class TruncatedDatasetError(GoldQuantDataError):
    """File shorter than expected record length or partial record (GQE-030)."""
    code = "GQE-030"
    message = "Dataset is truncated"


class TrailingBytesError(GoldQuantDataError):
    """Extraneous trailing bytes beyond expected record count (GQE-031)."""
    code = "GQE-031"
    message = "Extraneous trailing bytes detected"


class DatasetCorruptionError(GoldQuantDataError):
    """SHA-256 digest or dataset_id mismatch (GQE-032)."""
    code = "GQE-032"
    message = "Dataset corrupted: SHA-256 mismatch"


class SourceMutatedError(GoldQuantDataError):
    """Chunk digest mutated during reading (GQE-033)."""
    code = "GQE-033"
    message = "Source data mutated during read"


class StreamIOError(GoldQuantDataError):
    """I/O failure during streaming (GQE-034)."""
    code = "GQE-034"
    message = "Stream I/O failure"


class EmptyFileError(GoldQuantDataError):
    """Zero-byte file encountered where data was expected (GQE-035)."""
    code = "GQE-035"
    message = "Unexpected zero-byte file"


class MalformedCSVError(GoldQuantDataError):
    """CSV parsing or syntax error (GQE-036)."""
    code = "GQE-036"
    message = "Malformed CSV structure"


class ResourceLimitExceededError(GoldQuantDataError):
    """Resource quota or limit exceeded (GQE-037)."""
    code = "GQE-037"
    message = "Resource limit exceeded"


class StreamStateError(GoldQuantDataError):
    """Invalid streaming state transition (GQE-038)."""
    code = "GQE-038"
    message = "Stream state violation"


class StreamPermanentlyFailedError(GoldQuantDataError):
    """Operation attempted on permanently failed reader (GQE-039)."""
    code = "GQE-039"
    message = "Stream is permanently failed"


class IncompleteConsumptionError(GoldQuantDataError):
    """Reader finalized before consuming all records (GQE-040)."""
    code = "GQE-040"
    message = "Stream finalized before complete consumption"


class MalformedManifestError(GoldQuantDataError):
    """Manifest parsing error, BOM, or invalid JSON (GQE-041)."""
    code = "GQE-041"
    message = "Malformed dataset manifest"


class DuplicateKeyManifestError(GoldQuantDataError):
    """Duplicate JSON key in manifest (GQE-042)."""
    code = "GQE-042"
    message = "Duplicate key in manifest JSON"


class UnknownFieldManifestError(GoldQuantDataError):
    """Unknown field in manifest (GQE-043)."""
    code = "GQE-043"
    message = "Unknown field in manifest JSON"


class ManifestDigestMismatchError(GoldQuantDataError):
    """Manifest digest verification failed (GQE-044)."""
    code = "GQE-044"
    message = "Manifest digest mismatch"


class ManifestBindingError(GoldQuantDataError):
    """Manifest fields do not match dataset header or payload (GQE-045)."""
    code = "GQE-045"
    message = "Manifest binding mismatch"


class InvalidSeedError(GoldQuantDataError):
    """PRNG seed out of range (GQE-046)."""
    code = "GQE-046"
    message = "Invalid PRNG seed"


class InvalidPRNGRangeError(GoldQuantDataError):
    """PRNG range invalid (GQE-047)."""
    code = "GQE-047"
    message = "Invalid PRNG range"


class PRNGExhaustionError(GoldQuantDataError):
    """PRNG rejection draws exceeded 100 iterations (GQE-048)."""
    code = "GQE-048"
    message = "PRNG loop exhaustion"


class InvalidGeneratorConfigError(GoldQuantDataError):
    """Synthetic generator config validation failed (GQE-049)."""
    code = "GQE-049"
    message = "Invalid generator configuration"


class SyntheticPriceOutOfBoundsError(GoldQuantDataError):
    """Synthetic generator produced price outside valid bounds (GQE-050)."""
    code = "GQE-050"
    message = "Synthetic price bounds exceeded"


class OutputExistsError(GoldQuantDataError):
    """Target output file or published directory already exists (GQE-051)."""
    code = "GQE-051"
    message = "Output destination already exists"


class AggregationConsistencyError(GoldQuantDataError):
    """Inconsistent metadata across aggregated bars (GQE-052)."""
    code = "GQE-052"
    message = "Aggregation consistency violation"


class IncompleteBucketInputError(GoldQuantDataError):
    """Missing bar or partial aggregation bucket (GQE-053)."""
    code = "GQE-053"
    message = "Incomplete bucket for aggregation"


class ContradictoryGapFlagError(GoldQuantDataError):
    """Internal bucket bar had gap_prior set (GQE-054)."""
    code = "GQE-054"
    message = "Contradictory gap flag in aggregation bucket"


class VolumeOverflowError(GoldQuantDataError):
    """Accumulated volume exceeded 2^64-1 (GQE-055)."""
    code = "GQE-055"
    message = "Volume overflow"


class TickCountOverflowError(GoldQuantDataError):
    """Accumulated tick count exceeded 2^32-1 (GQE-056)."""
    code = "GQE-056"
    message = "Tick count overflow"


class QuarantineFileSystemError(GoldQuantDataError):
    """File system failure during quarantine operations (GQE-057)."""
    code = "GQE-057"
    message = "Quarantine filesystem operation failed"


class QuarantineStorageExhaustedError(GoldQuantDataError):
    """Quarantine disk space or quota exceeded (GQE-058)."""
    code = "GQE-058"
    message = "Quarantine storage quota exhausted"


class QuarantineVerificationError(GoldQuantDataError):
    """Quarantine evidence copy hash verification failed (GQE-059)."""
    code = "GQE-059"
    message = "Quarantine copy verification failed"


class ForbiddenPathError(GoldQuantDataError):
    """Path outside allowed roots, symlink, or holdout vault (GQE-060)."""
    code = "GQE-060"
    message = "Forbidden path or reparse point detected"


__all__ = [
    "GoldQuantDataError", "FieldTypeError", "FieldValueError", "InvalidTimestampError",
    "TimestampOverflowError", "InvalidCalendarDateError", "DecimalGrammarError",
    "DecimalNonCanonicalError", "DecimalPrecisionLossError", "NonFinitePriceError",
    "InvalidPriceBoundsError", "InvalidOHLCError", "InvalidSymbolError",
    "InvalidTimeframeError", "InvalidEnumValueError", "InvalidTickFlagsError",
    "InvalidDSTProfileError", "OutsideProfileCoverageError", "NonexistentTimeError",
    "AmbiguousTimeError", "InvalidFoldError", "BarAlignmentError", "BarDurationError",
    "LookaheadAvailabilityError", "TimestampDisorderError", "GapFlagInconsistencyError",
    "DuplicateTickError", "FeedFloodingError", "FidelityMismatchError",
    "HeaderValidationError", "TruncatedDatasetError", "TrailingBytesError",
    "DatasetCorruptionError", "SourceMutatedError", "StreamIOError", "EmptyFileError",
    "MalformedCSVError", "ResourceLimitExceededError", "StreamStateError",
    "StreamPermanentlyFailedError", "IncompleteConsumptionError", "MalformedManifestError",
    "DuplicateKeyManifestError", "UnknownFieldManifestError", "ManifestDigestMismatchError",
    "ManifestBindingError", "InvalidSeedError", "InvalidPRNGRangeError",
    "PRNGExhaustionError", "InvalidGeneratorConfigError", "SyntheticPriceOutOfBoundsError",
    "OutputExistsError", "AggregationConsistencyError", "IncompleteBucketInputError",
    "ContradictoryGapFlagError", "VolumeOverflowError", "TickCountOverflowError",
    "QuarantineFileSystemError", "QuarantineStorageExhaustedError",
    "QuarantineVerificationError", "ForbiddenPathError"
]
