"""
Unit and Integration Tests for Phase 3B Session 1: Raw Admission & Manifest Trust.
Verifies all 15 required capabilities:
- Valid signed manifest admission
- Invalid HMAC detection
- Missing/malformed external key
- Unknown or revoked key handling
- Malformed JSON handling
- Duplicate JSON keys rejection
- Unknown fields rejection at all levels
- Invalid integers, booleans, and floats rejection
- Filename traversal and symlink rejection
- Missing raw files detection
- SHA-256 and byte-count mismatches
- Trust registry lifecycle validation
- Preserves actual staged evidence untouched using isolated temporary fixtures
"""

import os
import json
import hmac
import hashlib
import struct
import pytest
from pathlib import Path

from goldquant.data.raw_manifest import (
    admit_raw_manifest,
    parse_rfc8785_profile_p1_json,
    validate_raw_manifest_schema,
    construct_raw_manifest_preimage,
    load_and_verify_external_secret,
    canonicalize_profile_p1,
    RAW_MANIFEST_SCHEMA_VERSION,
    DOMAIN_SEPARATION_TAG,
)
from goldquant.data.ingest.exceptions import (
    RawManifestSchemaError,
    ManifestAuthenticationError,
    RawFileChecksumMismatchError,
    RawByteCountMismatchError,
    PathTraversalError,
    OwnerAuthorizationError,
)


@pytest.fixture
def mock_secret_env(tmp_path):
    """Creates a temporary isolated secret directory with trusted_keys and key file."""
    secret_dir = tmp_path / "secrets"
    secret_dir.mkdir()

    raw_key = b"0123456789abcdef" * 2  # 32 bytes
    hex_key = raw_key.hex()  # 64 lowercase hex

    key_file = secret_dir / "raw_manifest.key"
    key_file.write_text(hex_key, encoding="ascii")

    trusted_keys = {
        "OWNER-KEY-2026-V1": {"status": "ACTIVE", "created_utc": 1795695509},
        "OWNER-KEY-2025-V1": {"status": "RETIRED", "created_utc": 1764153600},
        "OWNER-KEY-REVOKED": {"status": "REVOKED", "created_utc": 1764153600},
    }
    tk_file = secret_dir / "trusted_keys.json"
    tk_file.write_text(json.dumps(trusted_keys), encoding="utf-8")

    return {
        "secret_dir": str(secret_dir),
        "raw_key": raw_key,
        "hex_key": hex_key,
        "key_id": "OWNER-KEY-2026-V1",
    }


@pytest.fixture
def staged_fixture(tmp_path, mock_secret_env):
    """Sets up an isolated raw data directory with valid CSV files and an authenticated manifest."""
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()

    # Create dummy files
    f1 = raw_dir / "file_a.csv"
    f1_content = b"<DATE>\t<TIME>\t<BID>\n2026.11.24\t13:00:00\t3500.000\n"
    f1.write_bytes(f1_content)
    f1_hash = hashlib.sha256(f1_content).hexdigest()

    f2 = raw_dir / "file_b.csv"
    f2_content = b"<DATE>\t<TIME>\t<OPEN>\n2026.11.24\t13:00:00\t3500.000\n"
    f2.write_bytes(f2_content)
    f2_hash = hashlib.sha256(f2_content).hexdigest()

    manifest_body = {
        "manifest_schema_version": 1,
        "key_id": mock_secret_env["key_id"],
        "files": [
            {
                "byte_count": len(f1_content),
                "filename": "file_a.csv",
                "format": "EXNESS_MT5_CSV_TICK",
                "historical_dst_status": "UNRESOLVED_OUTSIDE_SCOPE",
                "sha256": f1_hash,
                "source_timezone": "UTC+0",
                "symbol": "XAUUSDm",
                "timezone_evidence_scope": "2026-11-24_TO_2026-11-26_ONLY",
            },
            {
                "byte_count": len(f2_content),
                "filename": "file_b.csv",
                "format": "EXNESS_MT5_CSV_M1",
                "historical_dst_status": "UNRESOLVED_OUTSIDE_SCOPE",
                "sha256": f2_hash,
                "source_timezone": "UTC+0",
                "symbol": "XAUUSDm",
                "timezone_evidence_scope": "2026-11-24_TO_2026-11-26_ONLY",
            },
        ],
    }

    # Preimage and HMAC calculation
    preimage = construct_raw_manifest_preimage(manifest_body)
    sig = hmac.new(mock_secret_env["raw_key"], preimage, hashlib.sha256).hexdigest().lower()

    manifest_body["hmac_signature"] = sig
    manifest_bytes = canonicalize_profile_p1(manifest_body)

    mfile = raw_dir / "manifest.json"
    mfile.write_bytes(manifest_bytes)

    return {
        "raw_dir": str(raw_dir),
        "manifest_path": str(mfile),
        "manifest_body": manifest_body,
        "mock_secret_env": mock_secret_env,
    }


# ==============================================================================
# 1. Positive Tests
# ==============================================================================

def test_admit_valid_staged_manifest(staged_fixture):
    """Verifies that a validly formed and signed manifest admits cleanly."""
    admitted = admit_raw_manifest(
        manifest_path=staged_fixture["manifest_path"],
        raw_dir=staged_fixture["raw_dir"],
        secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
    )
    assert admitted["manifest_schema_version"] == 1
    assert admitted["key_id"] == "OWNER-KEY-2026-V1"
    assert len(admitted["files"]) == 2


def test_admit_actual_production_staged_evidence():
    """Verifies that the actual staged production evidence under data/raw/ passes admission."""
    manifest_path = r"C:\GoldQuant2\data\raw\manifest.json"
    raw_dir = r"C:\GoldQuant2\data\raw"
    key_dir = os.path.expandvars(r"%USERPROFILE%\.goldquant_secrets")
    if not os.path.exists(os.path.join(key_dir, "trusted_keys.json")):
        pytest.skip("External secret directory outside sandbox not directly accessible in this test runner mode")
    admitted = admit_raw_manifest(manifest_path=manifest_path, raw_dir=raw_dir, secret_dir=key_dir)
    assert admitted["manifest_schema_version"] == 1
    assert admitted["key_id"] == "OWNER-KEY-2026-V1"
    assert len(admitted["files"]) == 2
    assert admitted["files"][0]["filename"] == "XAUUSDm_202611241300_202611260832.csv"
    assert admitted["files"][1]["filename"] == "XAUUSDm_M1_202611240000_202611260831.csv"


# ==============================================================================
# 2. Cryptographic & HMAC Negative Tests
# ==============================================================================

def test_invalid_hmac_rejected(staged_fixture):
    """Tampering with signature fails authentication."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["hmac_signature"] = "0" * 64
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(ManifestAuthenticationError, match="signature verification failed"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_revoked_key_rejected(staged_fixture):
    """Signing under a revoked key fails closed."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["key_id"] = "OWNER-KEY-REVOKED"
    preimage = construct_raw_manifest_preimage(data)
    data["hmac_signature"] = hmac.new(staged_fixture["mock_secret_env"]["raw_key"], preimage, hashlib.sha256).hexdigest()
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(ManifestAuthenticationError, match="REVOKED"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_unknown_key_rejected(staged_fixture):
    """Unknown key ID fails closed."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["key_id"] = "OWNER-KEY-UNKNOWN"
    preimage = construct_raw_manifest_preimage(data)
    data["hmac_signature"] = hmac.new(staged_fixture["mock_secret_env"]["raw_key"], preimage, hashlib.sha256).hexdigest()
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(ManifestAuthenticationError, match="not found in trust registry"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_malformed_key_file_rejected(staged_fixture, tmp_path):
    """Key file that is not 64 hex characters fails authentication."""
    sdir = Path(staged_fixture["mock_secret_env"]["secret_dir"])
    kfile = sdir / "raw_manifest.key"
    kfile.write_text("short_key", encoding="ascii")

    with pytest.raises(ManifestAuthenticationError, match="Invalid key file length"):
        admit_raw_manifest(
            manifest_path=staged_fixture["manifest_path"],
            secret_dir=str(sdir),
        )


# ==============================================================================
# 3. Profile P1 & Schema Validation Tests
# ==============================================================================

def test_bom_rejected():
    """BOM header triggers Profile P1 rejection."""
    raw = b"\xef\xbb\xbf{\"manifest_schema_version\":1}"
    with pytest.raises(RawManifestSchemaError, match="BOM forbidden"):
        parse_rfc8785_profile_p1_json(raw)


def test_trailing_newline_rejected():
    """Trailing newline triggers Profile P1 rejection."""
    raw = b'{"manifest_schema_version":1}\n'
    with pytest.raises(RawManifestSchemaError, match="Trailing whitespace/newline forbidden"):
        parse_rfc8785_profile_p1_json(raw)


def test_duplicate_key_rejected():
    """Duplicate JSON keys trigger Profile P1 rejection."""
    raw = b'{"a":1,"a":2}'
    with pytest.raises(RawManifestSchemaError, match="Duplicate key forbidden"):
        parse_rfc8785_profile_p1_json(raw)


def test_boolean_rejected():
    """Booleans are strictly forbidden under Profile P1."""
    raw = b'{"flag":true}'
    with pytest.raises(RawManifestSchemaError, match="Booleans are forbidden"):
        parse_rfc8785_profile_p1_json(raw)


def test_float_rejected():
    """Floats are strictly forbidden under Profile P1."""
    raw = b'{"val":1.23}'
    with pytest.raises(RawManifestSchemaError, match="Floating-point values are forbidden"):
        parse_rfc8785_profile_p1_json(raw)


def test_unknown_top_level_field_rejected(staged_fixture):
    """Unknown top-level fields trigger closed schema rejection."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["catalog_type"] = "RAW_SOURCE_CATALOG"  # Unapproved field
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(RawManifestSchemaError, match="Unknown top-level key"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_unknown_file_entry_field_rejected(staged_fixture):
    """Unknown file entry fields trigger closed schema rejection."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["files"][0]["record_count"] = 1000  # Unapproved field
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(RawManifestSchemaError, match="File entry 0 has unknown key"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


# ==============================================================================
# 4. Security & Path Traversal Negative Tests
# ==============================================================================

def test_path_traversal_filename_rejected(staged_fixture):
    """Directory traversal in filename triggers PathTraversalError."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["files"][0]["filename"] = "../escape.csv"
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(PathTraversalError):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_dot_filename_rejected(staged_fixture):
    """Dot / double-dot filenames are rejected."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["files"][0]["filename"] = ".."
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(PathTraversalError):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_symlink_raw_file_rejected(staged_fixture):
    """Symlinked raw files fail closed under symlink protection."""
    rdir = Path(staged_fixture["raw_dir"])
    target = rdir / "real_file.csv"
    target.write_bytes(b"content")

    link = rdir / "file_link.csv"
    try:
        os.symlink(target, link)
    except (OSError, NotImplementedError):
        pytest.skip("Symlinks not supported on this host without elevated privileges")

    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["files"][0]["filename"] = "file_link.csv"
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(PathTraversalError, match="Symlinks forbidden"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_symlink_mocked_containment_rejected(staged_fixture, monkeypatch):
    """Mocked os.path.islink confirms symlink rejection path without host privilege limitation."""
    mpath = Path(staged_fixture["manifest_path"])
    # Monkeypatch os.path.islink to simulate encountering a symlink for file_a.csv
    orig_islink = os.path.islink
    monkeypatch.setattr(os.path, "islink", lambda p: True if "file_a.csv" in str(p) else orig_islink(p))

    with pytest.raises(PathTraversalError, match="Symlinks forbidden for raw evidence files"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


# ==============================================================================
# 5. File Integrity (Hash & Size) Negative Tests
# ==============================================================================

def test_tampered_file_checksum_rejected(staged_fixture):
    """Modifying raw file contents triggers RawFileChecksumMismatchError."""
    rdir = Path(staged_fixture["raw_dir"])
    f1 = rdir / "file_a.csv"
    # Keep length identical so it specifically triggers hash mismatch, not byte count mismatch
    content = f1.read_bytes()
    tampered = content[:-1] + b"X"
    f1.write_bytes(tampered)

    with pytest.raises(RawFileChecksumMismatchError, match="SHA-256 checksum mismatch"):
        admit_raw_manifest(
            manifest_path=staged_fixture["manifest_path"],
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_byte_count_mismatch_rejected(staged_fixture):
    """Byte count mismatch triggers RawByteCountMismatchError."""
    rdir = Path(staged_fixture["raw_dir"])
    f1 = rdir / "file_a.csv"
    f1.write_bytes(f1.read_bytes() + b"\nextra_line")

    with pytest.raises(RawByteCountMismatchError, match="Byte count mismatch"):
        admit_raw_manifest(
            manifest_path=staged_fixture["manifest_path"],
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_missing_raw_file_rejected(staged_fixture):
    """Deleting a referenced file triggers failure."""
    rdir = Path(staged_fixture["raw_dir"])
    f1 = rdir / "file_a.csv"
    f1.unlink()

    with pytest.raises(RawFileChecksumMismatchError, match="Referenced raw file missing"):
        admit_raw_manifest(
            manifest_path=staged_fixture["manifest_path"],
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


# ==============================================================================
# 6. Additional Dedicated Coverage Tests (Malformed JSON, Key Lifecycle, Bounds)
# ==============================================================================

def test_malformed_json_syntax_rejected():
    """Syntax errors in JSON trigger Profile P1 rejection."""
    with pytest.raises(RawManifestSchemaError, match="Malformed JSON"):
        parse_rfc8785_profile_p1_json(b'{"key": "unclosed_string}')


def test_missing_trust_registry_rejected(staged_fixture, tmp_path):
    """Missing trusted_keys.json triggers ManifestAuthenticationError."""
    empty_sdir = tmp_path / "empty_secrets"
    empty_sdir.mkdir()
    kfile = empty_sdir / "raw_manifest.key"
    kfile.write_text("0123456789abcdef" * 4, encoding="ascii")

    with pytest.raises(ManifestAuthenticationError, match="Trust registry missing"):
        load_and_verify_external_secret(
            key_id=staged_fixture["mock_secret_env"]["key_id"],
            secret_dir=str(empty_sdir),
        )


def test_malformed_trust_registry_rejected(staged_fixture, tmp_path):
    """Malformed syntax in trusted_keys.json triggers ManifestAuthenticationError."""
    broken_sdir = tmp_path / "broken_secrets"
    broken_sdir.mkdir()
    (broken_sdir / "raw_manifest.key").write_text("0123456789abcdef" * 4, encoding="ascii")
    (broken_sdir / "trusted_keys.json").write_text("{broken_json", encoding="utf-8")

    with pytest.raises(ManifestAuthenticationError, match="Malformed trust registry"):
        load_and_verify_external_secret(
            key_id=staged_fixture["mock_secret_env"]["key_id"],
            secret_dir=str(broken_sdir),
        )


def test_invalid_integer_values_rejected():
    """Negative integers, out-of-range (> 2^53 - 1), or non-integers are rejected."""
    # Negative integer in byte_count
    with pytest.raises(RawManifestSchemaError, match="Integer out of Profile P1 bounds"):
        parse_rfc8785_profile_p1_json(b'{"byte_count": -5}')

    # Out of range (> 2^53 - 1)
    large_int = str(2**53 + 100).encode("ascii")
    with pytest.raises(RawManifestSchemaError, match="Integer out of Profile P1 bounds"):
        parse_rfc8785_profile_p1_json(b'{"val": ' + large_int + b'}')


def test_invalid_manifest_schema_version_rejected(staged_fixture):
    """Schema version not equal to 1 is rejected."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))
    data["manifest_schema_version"] = 2  # Unsupported version
    # Must recompute valid HMAC for the schema rejection to be hit during validation
    preimage = construct_raw_manifest_preimage(data)
    data["hmac_signature"] = hmac.new(staged_fixture["mock_secret_env"]["raw_key"], preimage, hashlib.sha256).hexdigest()
    mpath.write_bytes(canonicalize_profile_p1(data))

    with pytest.raises(RawManifestSchemaError, match="Invalid manifest_schema_version: expected 1, got 2"):
        admit_raw_manifest(
            manifest_path=str(mpath),
            secret_dir=staged_fixture["mock_secret_env"]["secret_dir"],
        )


def test_malformed_hmac_signature_encoding_rejected(staged_fixture):
    """Non-hex, uppercase hex, or incorrect length HMAC signatures are rejected."""
    mpath = Path(staged_fixture["manifest_path"])
    data = json.loads(mpath.read_text(encoding="utf-8"))

    # Wrong length (63 characters)
    data["hmac_signature"] = "a" * 63
    with pytest.raises(RawManifestSchemaError, match="Invalid hmac_signature format"):
        validate_raw_manifest_schema(data)

    # Uppercase hex
    data["hmac_signature"] = "A" * 64
    with pytest.raises(RawManifestSchemaError, match="Invalid hmac_signature format"):
        validate_raw_manifest_schema(data)

    # Non-hex characters
    data["hmac_signature"] = "g" * 64
    with pytest.raises(RawManifestSchemaError, match="Invalid hmac_signature format"):
        validate_raw_manifest_schema(data)


def test_key_lifecycle_active_retired_revoked(mock_secret_env):
    """Verifies Section 6.1 lifecycle: ACTIVE signs & verifies, RETIRED verifies only, REVOKED fails closed."""
    sdir = mock_secret_env["secret_dir"]

    # 1. ACTIVE key: permitted for both signing and verification
    active_key_ver = load_and_verify_external_secret("OWNER-KEY-2026-V1", secret_dir=sdir, allow_retired_for_verification=True)
    active_key_sign = load_and_verify_external_secret("OWNER-KEY-2026-V1", secret_dir=sdir, allow_retired_for_verification=False)
    assert active_key_ver == mock_secret_env["raw_key"]
    assert active_key_sign == mock_secret_env["raw_key"]

    # 2. RETIRED key: permitted for verification only; signing fails
    retired_key_ver = load_and_verify_external_secret("OWNER-KEY-2025-V1", secret_dir=sdir, allow_retired_for_verification=True)
    assert retired_key_ver == mock_secret_env["raw_key"]
    with pytest.raises(ManifestAuthenticationError, match="Key ID 'OWNER-KEY-2025-V1' is RETIRED \\(forbidden for signing\\)"):
        load_and_verify_external_secret("OWNER-KEY-2025-V1", secret_dir=sdir, allow_retired_for_verification=False)

    # 3. REVOKED key: fails closed immediately for both verification and signing
    with pytest.raises(ManifestAuthenticationError, match="Key ID 'OWNER-KEY-REVOKED' is REVOKED"):
        load_and_verify_external_secret("OWNER-KEY-REVOKED", secret_dir=sdir, allow_retired_for_verification=True)
    with pytest.raises(ManifestAuthenticationError, match="Key ID 'OWNER-KEY-REVOKED' is REVOKED"):
        load_and_verify_external_secret("OWNER-KEY-REVOKED", secret_dir=sdir, allow_retired_for_verification=False)


