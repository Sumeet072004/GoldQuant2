"""
Authoritative Phase 3B Ingestion Exception Hierarchy.
Implements Section 6.1.A.4 of PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md:
- Sub-Phase 3B exceptions reside in `goldquant.data.ingest.exceptions`.
- All classes inherit from frozen Phase 3A `GoldQuantDataError` (GQE-000).
- Exception codes are in the reserved range GQE-100 through GQE-199.
- `src/goldquant/data/exceptions.py` remains completely untouched and frozen.
"""

from typing import Optional
from goldquant.data.exceptions import GoldQuantDataError


class IngestionError(GoldQuantDataError):
    """Base class for Phase 3B ingestion and admission errors (GQE-100)."""
    code: str = "GQE-100"
    message: str = "Phase 3B raw ingestion error"


class InvertedSpreadError(IngestionError):
    """Tick or bar where Ask <= Bid (GQE-101)."""
    code: str = "GQE-101"
    message: str = "Inverted or locked spread detected (Ask <= Bid)"


class ExcessiveSpreadError(IngestionError):
    """Spread exceeds calibrated threshold (GQE-102 - provisional/unapproved in initial scope)."""
    code: str = "GQE-102"
    message: str = "Spread exceeds calibrated permissible limit"


class TimeInversionError(IngestionError):
    """Non-monotonic timestamp inversion t[i] < t[i-1] in stream (GQE-103)."""
    code: str = "GQE-103"
    message: str = "Non-monotonic timestamp inversion detected in input stream"


class QuarantineQuotaExceededError(IngestionError):
    """Quarantine disk quota exceeded (GQE-104)."""
    code: str = "GQE-104"
    message: str = "Quarantine storage quota exceeded"


class AmbiguousTickOrderingError(IngestionError):
    """Ambiguous tick ordering where deterministic chronological order cannot be resolved (GQE-105)."""
    code: str = "GQE-105"
    message: str = "Ambiguous tick ordering cannot be resolved fail-closed"


class RawFileChecksumMismatchError(IngestionError):
    """Raw file SHA-256 does not match manifest registered hash (GQE-106)."""
    code: str = "GQE-106"
    message: str = "Raw file SHA-256 checksum does not match manifest registration"


class ManifestAuthenticationError(IngestionError):
    """HMAC-SHA256 signature verification failure or key trust failure (GQE-107)."""
    code: str = "GQE-107"
    message: str = "Raw manifest HMAC-SHA256 authentication failed"


class OwnerAuthorizationError(IngestionError):
    """Scope or instrument authorization failure (GQE-108)."""
    code: str = "GQE-108"
    message: str = "Owner authorization check failed"


class PathTraversalError(IngestionError):
    """Attempted path traversal or symlink escape outside data/raw/ (GQE-109)."""
    code: str = "GQE-109"
    message: str = "Path traversal or non-regular file detected in raw catalog"


class RawManifestSchemaError(IngestionError):
    """Raw manifest closed schema violation, duplicate key, or Profile P1 violation (GQE-110)."""
    code: str = "GQE-110"
    message: str = "Raw manifest schema or Profile P1 canonicalization error"


class RawByteCountMismatchError(IngestionError):
    """Raw file byte count does not match registered byte count (GQE-111)."""
    code: str = "GQE-111"
    message: str = "Raw file byte count does not match manifest registration"


class AdapterParsingError(IngestionError):
    """Malformed record, invalid header, field count mismatch, or corrupt value in CSV stream (GQE-112)."""
    code: str = "GQE-112"
    message: str = "Adapter CSV parsing or formatting error"


class SessionBoundaryViolationError(IngestionError):
    """Timestamp outside trading schedule or quote state reset violation (GQE-113)."""
    code: str = "GQE-113"
    message: str = "Trading session schedule or quote-state boundary violation"


class PartialBarError(IngestionError):
    """Incomplete edge bar or unaligned bucket at session boundary (GQE-114)."""
    code: str = "GQE-114"
    message: str = "Partial bar detected at session boundary"


class UnresolvedQuoteStateError(IngestionError):
    """Flag 2 one-sided tick without prior valid Ask quote (GQE-115)."""
    code: str = "GQE-115"
    message: str = "One-sided Flag 2 tick cannot be resolved without prior Ask quote"

