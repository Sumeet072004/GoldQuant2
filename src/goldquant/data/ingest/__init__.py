"""
Phase 3B Ingestion Subsystem Package.
Authorized by Project Owner on 2026-11-26.
"""

from goldquant.data.ingest.exceptions import (
    IngestionError,
    InvertedSpreadError,
    ExcessiveSpreadError,
    TimeInversionError,
    QuarantineQuotaExceededError,
    AmbiguousTickOrderingError,
    RawFileChecksumMismatchError,
    ManifestAuthenticationError,
    OwnerAuthorizationError,
    PathTraversalError,
    RawManifestSchemaError,
    RawByteCountMismatchError,
    AdapterParsingError,
    SessionBoundaryViolationError,
    PartialBarError,
    UnresolvedQuoteStateError,
)

__all__ = [
    "IngestionError",
    "InvertedSpreadError",
    "ExcessiveSpreadError",
    "TimeInversionError",
    "QuarantineQuotaExceededError",
    "AmbiguousTickOrderingError",
    "RawFileChecksumMismatchError",
    "ManifestAuthenticationError",
    "OwnerAuthorizationError",
    "PathTraversalError",
    "RawManifestSchemaError",
    "RawByteCountMismatchError",
    "AdapterParsingError",
    "SessionBoundaryViolationError",
    "PartialBarError",
    "UnresolvedQuoteStateError",
]
