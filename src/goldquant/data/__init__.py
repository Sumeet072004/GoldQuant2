"""
GoldQuant Data Engine (Phase 3A).
Pure Python 3.12 Standard Library + pinned tzdata.
Zero native ntdll bindings.
"""

from goldquant.data.exceptions import *
from goldquant.data.decimal_contract import (
    parse_price_text,
    check_decimal_object,
    check_price_domain,
    price_to_wire,
    wire_to_price,
)
from goldquant.data.model import (
    FidelityGrade,
    StructuralCompleteness,
    SourceCompleteness,
    Timeframe,
    CanonicalBar,
    CanonicalTick,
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
from goldquant.data.safe_io import (
    create_staging_directory,
    write_verified_payload_and_manifest,
    publish_dataset_staged,
    verify_dataset_directory,
    scan_stale_staging_and_orphans,
)
from goldquant.data.builder import CandleBuilder
from goldquant.data.registry import DatasetRegistry
