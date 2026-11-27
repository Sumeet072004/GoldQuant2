"""
Raw Admission and Manifest Trust Module.
Implements Phase 3B Session 1 specifications:
- Closed-schema validation for data/raw/manifest.json (DEC-3B-13)
- RFC 8785 Profile P1 canonical JSON parsing and duplicate-key rejection
- Type, value, and path-traversal validation
- External HMAC key-file and trust-registry resolution (Section 6.1, DEC-3B-10)
- Domain-separated HMAC-SHA256 signature verification (DEC-3B-15)
- Raw file SHA-256 and byte-count verification
"""

import os
import re
import json
import hmac
import hashlib
import struct
from typing import Dict, Any, List, Optional, Tuple

from goldquant.data.ingest.exceptions import (
    RawManifestSchemaError,
    ManifestAuthenticationError,
    RawFileChecksumMismatchError,
    RawByteCountMismatchError,
    PathTraversalError,
    OwnerAuthorizationError,
)

# Approved Constants
RAW_MANIFEST_SCHEMA_VERSION = 1
DOMAIN_SEPARATION_TAG = b"GOLDQUANT_RAW_MANIFEST_V1"
DOMAIN_SEPARATION_TAG_LEN = 25  # Exact programmatic length

ALLOWED_FORMATS = {
    "EXNESS_MT5_CSV_M1",
    "EXNESS_MT5_CSV_TICK",
}

ALLOWED_INITIAL_SYMBOLS = {"XAUUSDm"}
ALLOWED_TIMEZONE_EVIDENCE_SCOPE = "2026-11-24_TO_2026-11-26_ONLY"
ALLOWED_HISTORICAL_DST_STATUS = "UNRESOLVED_OUTSIDE_SCOPE"
ALLOWED_SOURCE_TIMEZONE = "UTC+0"

FILENAME_REGEX = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")
HEX64_REGEX = re.compile(r"^[0-9a-f]{64}$")
KEY_ID_REGEX = re.compile(r"^[A-Za-z0-9_-]{1,64}$")

TOP_LEVEL_REQUIRED_KEYS = {
    "manifest_schema_version",
    "key_id",
    "files",
    "hmac_signature",
}

FILE_ENTRY_REQUIRED_KEYS = {
    "filename",
    "format",
    "symbol",
    "sha256",
    "byte_count",
    "source_timezone",
    "timezone_evidence_scope",
    "historical_dst_status",
}


def parse_rfc8785_profile_p1_json(raw_bytes: bytes) -> Dict[str, Any]:
    """
    Parses JSON under RFC 8785 restricted Profile P1:
    - Must be valid UTF-8, strictly no BOM.
    - No trailing whitespace or newlines.
    - Duplicate keys rejected at all nesting levels.
    - Disallows null, booleans, floating-point numbers.
    - Disallows non-printable ASCII strings.
    - Integers bounded by 0 <= n <= 2^53 - 1.
    """
    if not isinstance(raw_bytes, (bytes, bytearray)):
        raise RawManifestSchemaError("Manifest input must be raw bytes")

    if len(raw_bytes) > 65536:
        raise RawManifestSchemaError(f"Manifest size exceeds 64 KiB limit: {len(raw_bytes)}")

    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        raise RawManifestSchemaError("BOM forbidden under Profile P1")

    if raw_bytes.endswith(b"\n") or raw_bytes.endswith(b"\r") or raw_bytes.endswith(b" ") or raw_bytes.endswith(b"\t"):
        raise RawManifestSchemaError("Trailing whitespace/newline forbidden under Profile P1")

    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RawManifestSchemaError(f"Manifest is not valid UTF-8: {exc}") from exc

    def object_pairs_hook(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        seen = set()
        res = {}
        for k, v in pairs:
            if not isinstance(k, str):
                raise RawManifestSchemaError("Object keys must be strings")
            if k in seen:
                raise RawManifestSchemaError(f"Duplicate key forbidden: '{k}'")
            seen.add(k)
            res[k] = v
        return res

    try:
        data = json.loads(text, object_pairs_hook=object_pairs_hook)
    except json.JSONDecodeError as exc:
        raise RawManifestSchemaError(f"Malformed JSON: {exc}") from exc

    # Validate types recursively under Profile P1
    _validate_p1_types(data)
    return data


def _validate_p1_types(obj: Any) -> None:
    """Recursively enforce Profile P1 type constraints."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            _validate_p1_string(k)
            _validate_p1_types(v)
    elif isinstance(obj, list):
        for item in obj:
            _validate_p1_types(item)
    elif isinstance(obj, bool):
        # Must check bool before int because in Python isinstance(True, int) is True!
        raise RawManifestSchemaError("Booleans are forbidden under Profile P1")
    elif isinstance(obj, int):
        if obj < 0 or obj > (2**53 - 1):
            raise RawManifestSchemaError(f"Integer out of Profile P1 bounds [0, 2^53-1]: {obj}")
    elif isinstance(obj, str):
        _validate_p1_string(obj)
    elif obj is None:
        raise RawManifestSchemaError("null values are forbidden under Profile P1")
    elif isinstance(obj, float):
        raise RawManifestSchemaError("Floating-point values are forbidden under Profile P1")
    else:
        raise RawManifestSchemaError(f"Unsupported Profile P1 type: {type(obj)}")


def _validate_p1_string(s: str) -> None:
    """Enforce printable ASCII U+0020..U+007E."""
    for ch in s:
        cp = ord(ch)
        if cp < 0x20 or cp > 0x7E:
            raise RawManifestSchemaError(f"Non-printable or non-ASCII character forbidden: U+{cp:04X}")


def canonicalize_profile_p1(obj: Dict[str, Any]) -> bytes:
    """Serializes a Python dict to RFC 8785 Profile P1 byte-exact representation."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def construct_raw_manifest_preimage(body: Dict[str, Any]) -> bytes:
    """
    Constructs the domain-separated binary preimage for raw manifest signing:
    uint16_be(25) || b"GOLDQUANT_RAW_MANIFEST_V1" || uint64_be(len(body_c14n)) || body_c14n
    """
    body_without_sig = {k: v for k, v in body.items() if k != "hmac_signature"}
    body_c14n = canonicalize_profile_p1(body_without_sig)
    tag = DOMAIN_SEPARATION_TAG
    tag_len = len(tag)
    assert tag_len == DOMAIN_SEPARATION_TAG_LEN, f"Domain tag length must be {DOMAIN_SEPARATION_TAG_LEN}"
    return struct.pack(">H", tag_len) + tag + struct.pack(">Q", len(body_c14n)) + body_c14n


def validate_raw_manifest_schema(data: Dict[str, Any]) -> None:
    """Strictly validates data/raw/manifest.json against the closed schema."""
    if not isinstance(data, dict):
        raise RawManifestSchemaError("Raw manifest root must be a JSON object")

    actual_keys = set(data.keys())
    if actual_keys != TOP_LEVEL_REQUIRED_KEYS:
        missing = TOP_LEVEL_REQUIRED_KEYS - actual_keys
        extra = actual_keys - TOP_LEVEL_REQUIRED_KEYS
        if missing:
            raise RawManifestSchemaError(f"Missing required top-level key(s): {sorted(missing)}")
        if extra:
            raise RawManifestSchemaError(f"Unknown top-level key(s) forbidden: {sorted(extra)}")

    if data["manifest_schema_version"] != RAW_MANIFEST_SCHEMA_VERSION:
        raise RawManifestSchemaError(
            f"Invalid manifest_schema_version: expected {RAW_MANIFEST_SCHEMA_VERSION}, got {data['manifest_schema_version']}"
        )

    key_id = data["key_id"]
    if not isinstance(key_id, str) or not KEY_ID_REGEX.fullmatch(key_id):
        raise RawManifestSchemaError(f"Invalid key_id format: '{key_id}'")

    sig = data["hmac_signature"]
    if not isinstance(sig, str) or not HEX64_REGEX.fullmatch(sig):
        raise RawManifestSchemaError(f"Invalid hmac_signature format: '{sig}'")

    files = data["files"]
    if not isinstance(files, list) or len(files) == 0:
        raise RawManifestSchemaError("'files' must be a non-empty list")

    # Validate filename ordering
    prev_filename = ""
    for idx, entry in enumerate(files):
        if not isinstance(entry, dict):
            raise RawManifestSchemaError(f"File entry at index {idx} must be a JSON object")

        entry_keys = set(entry.keys())
        if entry_keys != FILE_ENTRY_REQUIRED_KEYS:
            missing = FILE_ENTRY_REQUIRED_KEYS - entry_keys
            extra = entry_keys - FILE_ENTRY_REQUIRED_KEYS
            if missing:
                raise RawManifestSchemaError(f"File entry {idx} missing key(s): {sorted(missing)}")
            if extra:
                raise RawManifestSchemaError(f"File entry {idx} has unknown key(s): {sorted(extra)}")

        fname = entry["filename"]
        if not isinstance(fname, str) or not FILENAME_REGEX.fullmatch(fname) or fname in (".", ".."):
            raise PathTraversalError(f"Invalid or illegal filename: '{fname}'")

        if "/" in fname or "\\" in fname:
            raise PathTraversalError(f"Path separators forbidden in filename: '{fname}'")

        if idx > 0 and fname <= prev_filename:
            raise RawManifestSchemaError(
                f"Files array must be sorted in strictly ascending ASCII filename order: '{prev_filename}' >= '{fname}'"
            )
        prev_filename = fname

        fmt = entry["format"]
        if fmt not in ALLOWED_FORMATS:
            raise RawManifestSchemaError(f"Unsupported format '{fmt}'. Allowed: {sorted(ALLOWED_FORMATS)}")

        sym = entry["symbol"]
        if sym not in ALLOWED_INITIAL_SYMBOLS:
            raise OwnerAuthorizationError(f"Symbol '{sym}' outside initial scope whitelist. Allowed: {sorted(ALLOWED_INITIAL_SYMBOLS)}")

        sha = entry["sha256"]
        if not isinstance(sha, str) or not HEX64_REGEX.fullmatch(sha):
            raise RawManifestSchemaError(f"Invalid sha256 format for '{fname}': '{sha}'")

        bc = entry["byte_count"]
        if isinstance(bc, bool) or not isinstance(bc, int) or bc < 1 or bc > (2**53 - 1):
            raise RawManifestSchemaError(f"byte_count for '{fname}' must be integer in [1, 2^53-1], got: {bc}")

        tz = entry["source_timezone"]
        if tz != ALLOWED_SOURCE_TIMEZONE:
            raise RawManifestSchemaError(f"source_timezone must be '{ALLOWED_SOURCE_TIMEZONE}', got '{tz}'")

        scope = entry["timezone_evidence_scope"]
        if scope != ALLOWED_TIMEZONE_EVIDENCE_SCOPE:
            raise RawManifestSchemaError(f"timezone_evidence_scope must be '{ALLOWED_TIMEZONE_EVIDENCE_SCOPE}', got '{scope}'")

        dst_stat = entry["historical_dst_status"]
        if dst_stat != ALLOWED_HISTORICAL_DST_STATUS:
            raise RawManifestSchemaError(f"historical_dst_status must be '{ALLOWED_HISTORICAL_DST_STATUS}', got '{dst_stat}'")


def load_and_verify_external_secret(
    key_id: str,
    secret_dir: Optional[str] = None,
    allow_retired_for_verification: bool = True
) -> bytes:
    """
    Loads secret bytes from external storage outside workspace.
    Verifies key_id exists in trusted_keys.json and is ACTIVE (or RETIRED if verification mode).
    Returns raw secret bytes.
    """
    if secret_dir is None:
        user_profile = os.environ.get("USERPROFILE", "")
        secret_dir = os.path.join(user_profile, ".goldquant_secrets")

    tk_path = os.path.join(secret_dir, "trusted_keys.json")
    key_path = os.path.join(secret_dir, "raw_manifest.key")

    if not os.path.exists(tk_path):
        raise ManifestAuthenticationError(f"Trust registry missing at '{tk_path}'")
    if not os.path.exists(key_path):
        raise ManifestAuthenticationError(f"Secret key file missing at '{key_path}'")

    try:
        with open(tk_path, "r", encoding="utf-8") as f:
            tk_data = json.load(f)
    except Exception as exc:
        raise ManifestAuthenticationError(f"Malformed trust registry at '{tk_path}': {exc}") from exc

    if key_id not in tk_data:
        raise ManifestAuthenticationError(f"Key ID '{key_id}' not found in trust registry")

    key_meta = tk_data[key_id]
    status = key_meta.get("status")
    if status == "REVOKED":
        raise ManifestAuthenticationError(f"Key ID '{key_id}' is REVOKED")
    elif status == "RETIRED":
        if not allow_retired_for_verification:
            raise ManifestAuthenticationError(f"Key ID '{key_id}' is RETIRED (forbidden for signing)")
    elif status == "ACTIVE":
        pass
    else:
        raise ManifestAuthenticationError(f"Key ID '{key_id}' has unrecognized status: '{status}'")

    try:
        with open(key_path, "rb") as f:
            raw_key_bytes = f.read()
    except Exception as exc:
        raise ManifestAuthenticationError(f"Failed to read key file at '{key_path}': {exc}") from exc

    if len(raw_key_bytes) != 64:
        raise ManifestAuthenticationError(f"Invalid key file length: expected 64 hex characters, got {len(raw_key_bytes)}")

    try:
        hex_text = raw_key_bytes.decode("ascii")
    except UnicodeDecodeError as exc:
        raise ManifestAuthenticationError("Key file is not valid ASCII") from exc

    if not HEX64_REGEX.fullmatch(hex_text):
        raise ManifestAuthenticationError("Key file must contain exactly 64 lowercase hexadecimal characters")

    secret_bytes = bytes.fromhex(hex_text)
    del hex_text
    del raw_key_bytes
    return secret_bytes


def verify_file_integrity_and_containment(raw_dir: str, file_entry: Dict[str, Any]) -> None:
    """Verifies regular-file containment inside raw_dir, exact byte count, and SHA-256."""
    fname = file_entry["filename"]
    expected_hash = file_entry["sha256"]
    expected_size = file_entry["byte_count"]

    fpath = os.path.join(raw_dir, fname)
    norm_raw = os.path.abspath(raw_dir)
    norm_path = os.path.abspath(fpath)

    # Path traversal check
    if os.path.dirname(norm_path) != norm_raw:
        raise PathTraversalError(f"Path traversal detected: '{fname}' resolves outside '{raw_dir}'")

    if not os.path.exists(fpath):
        raise RawFileChecksumMismatchError(f"Referenced raw file missing: '{fname}'")

    # Symlink protection
    if os.path.islink(fpath):
        raise PathTraversalError(f"Symlinks forbidden for raw evidence files: '{fname}'")

    if not os.path.isfile(fpath):
        raise PathTraversalError(f"Raw evidence must be a regular file: '{fname}'")

    actual_size = os.path.getsize(fpath)
    if actual_size != expected_size:
        raise RawByteCountMismatchError(
            f"Byte count mismatch for '{fname}': expected {expected_size}, actual {actual_size}"
        )

    hasher = hashlib.sha256()
    with open(fpath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    actual_hash = hasher.hexdigest().lower()

    if not hmac.compare_digest(actual_hash, expected_hash):
        raise RawFileChecksumMismatchError(
            f"SHA-256 checksum mismatch for '{fname}': expected {expected_hash}, actual {actual_hash}"
        )


def admit_raw_manifest(
    manifest_path: str,
    raw_dir: Optional[str] = None,
    secret_dir: Optional[str] = None
) -> Dict[str, Any]:
    """
    Authoritative admission function for data/raw/manifest.json.
    1. Reads and Profile P1 validates manifest.json.
    2. Validates closed schema.
    3. Resolves and validates external key from trusted_keys.json.
    4. Computes domain-separated preimage and verifies HMAC signature using constant-time comparison.
    5. Validates containment, size, and SHA-256 hash of every referenced raw file.
    Returns parsed manifest dict on success; raises IngestionError on any failure.
    """
    if not os.path.exists(manifest_path):
        raise ManifestAuthenticationError(f"Raw manifest not found at '{manifest_path}'")

    if raw_dir is None:
        raw_dir = os.path.dirname(os.path.abspath(manifest_path))

    with open(manifest_path, "rb") as f:
        raw_bytes = f.read()

    # 1. Profile P1 JSON parse and duplicate-key check
    parsed = parse_rfc8785_profile_p1_json(raw_bytes)

    # 2. Closed schema validation
    validate_raw_manifest_schema(parsed)

    key_id = parsed["key_id"]
    stored_signature = parsed["hmac_signature"]

    # 3. Load external secret key
    secret_bytes = load_and_verify_external_secret(
        key_id=key_id,
        secret_dir=secret_dir,
        allow_retired_for_verification=True
    )

    # 4. Verify HMAC-SHA256 signature
    preimage = construct_raw_manifest_preimage(parsed)
    expected_signature = hmac.new(secret_bytes, preimage, hashlib.sha256).hexdigest().lower()
    del secret_bytes

    if not hmac.compare_digest(expected_signature, stored_signature):
        raise ManifestAuthenticationError("Raw manifest HMAC-SHA256 signature verification failed")

    # 5. Verify integrity and containment of all raw files
    for file_entry in parsed["files"]:
        verify_file_integrity_and_containment(raw_dir, file_entry)

    return parsed
