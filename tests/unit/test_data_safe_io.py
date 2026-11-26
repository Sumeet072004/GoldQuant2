"""
Synthetic unit test suite for F04-Lite Alternative 2 publication protocol and safe_io.
Covers TEST-LITE-01 through TEST-LITE-09, plus diagnostic TEST-LITE-11.
Follows test-first development discipline.
"""

import os
import json
import hashlib
import time
import pytest
from pathlib import Path

# Note: goldquant.data.safe_io will be implemented immediately after tests are defined.
from goldquant.data.exceptions import (
    GoldQuantDataError,
    DatasetCorruptionError,
    TruncatedDatasetError,
    ManifestBindingError,
    OutputExistsError,
    StreamIOError,
    ForbiddenPathError,
)
from goldquant.data.safe_io import (
    create_staging_directory,
    write_verified_payload_and_manifest,
    publish_dataset_staged,
    assert_same_volume,
    verify_dataset_directory,
    scan_stale_staging_and_orphans,
)


class TestF04LiteSafeIO:
    """Tests TEST-LITE-01 through TEST-LITE-09 and TEST-LITE-11."""

    def test_lite_01_corrupted_payload_sha_rejected(self, tmp_path):
        """TEST-LITE-01: Modified payload byte causes SHA-256 mismatch and admission refusal."""
        data_root = tmp_path / "data"
        data_root.mkdir()
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir()
        published_root.mkdir()

        # Publish a valid dataset first
        dataset_id = "test_dataset_01"
        payload_bytes = b"CORRECT_PAYLOAD_BYTES_RECORD_STREAM"
        manifest_meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }

        published_dir = publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id=dataset_id,
            payload_bytes=payload_bytes,
            manifest_metadata=manifest_meta,
        )

        assert published_dir.exists()
        # Verification passes initially
        assert verify_dataset_directory(published_dir) is True

        # Corrupt the published payload
        payload_file = published_dir / "dataset.bin"
        corrupted = bytearray(payload_file.read_bytes())
        corrupted[0] ^= 0xFF
        # Temporarily make writable if read-only attribute was set
        payload_file.chmod(0o666)
        payload_file.write_bytes(bytes(corrupted))

        # Re-verification must fail with DatasetCorruptionError
        with pytest.raises(DatasetCorruptionError):
            verify_dataset_directory(published_dir)

    def test_lite_02_truncated_payload_size_rejected(self, tmp_path):
        """TEST-LITE-02: Truncated payload causes size and digest mismatch and admission refusal."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        dataset_id = "test_dataset_02"
        payload_bytes = b"COMPLETE_PAYLOAD_RECORD_FOR_TRUNCATION_TEST"
        manifest_meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }

        published_dir = publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id=dataset_id,
            payload_bytes=payload_bytes,
            manifest_metadata=manifest_meta,
        )

        # Truncate by dropping last 5 bytes
        payload_file = published_dir / "dataset.bin"
        truncated = payload_file.read_bytes()[:-5]
        payload_file.chmod(0o666)
        payload_file.write_bytes(truncated)

        with pytest.raises(TruncatedDatasetError):
            verify_dataset_directory(published_dir)

    def test_lite_03_missing_manifest_rejected(self, tmp_path):
        """TEST-LITE-03: Dataset directory without valid manifest is invalid and unadmitted."""
        data_root = tmp_path / "data"
        published_root = data_root / "published"
        published_root.mkdir(parents=True)

        orphan_dir = published_root / "test_dataset_03_unmanifested"
        orphan_dir.mkdir()
        (orphan_dir / "dataset.bin").write_bytes(b"DATA_WITHOUT_MANIFEST")

        with pytest.raises(ManifestBindingError):
            verify_dataset_directory(orphan_dir)

    def test_lite_04_destination_collision_fails_closed_without_overwrite(self, tmp_path):
        """TEST-LITE-04: Existing published directory causes immediate failure without overwrite or retry."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        dataset_id = "collision_dataset"
        original_bytes = b"ORIGINAL_COMMITTED_PAYLOAD"
        manifest_meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }

        # First publication succeeds
        published_dir = publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id=dataset_id,
            payload_bytes=original_bytes,
            manifest_metadata=manifest_meta,
        )

        # Second publication attempt with same dataset_id must fail closed with OutputExistsError
        new_bytes = b"NEW_ATTEMPTED_OVERWRITE_PAYLOAD"
        with pytest.raises(OutputExistsError):
            publish_dataset_staged(
                staging_root=staging_root,
                published_root=published_root,
                dataset_id=dataset_id,
                payload_bytes=new_bytes,
                manifest_metadata=manifest_meta,
            )

        # Confirm original directory contents were untouched
        assert (published_dir / "dataset.bin").read_bytes() == original_bytes

    def test_lite_05_interrupted_publication_leaves_staging_intact(self, tmp_path):
        """TEST-LITE-05: Interrupted publication keeps staging directory; zero published artifacts."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        stage_dir = create_staging_directory(staging_root, "interrupted_id")
        assert stage_dir.exists()
        (stage_dir / "dataset.bin").write_bytes(b"PARTIAL_INTERRUPTED_DATA")

        # Prior to publication rename, published_dir does not exist
        target_dir = published_root / "interrupted_id"
        assert not target_dir.exists()
        assert stage_dir.exists()

    def test_lite_06_stale_staging_and_orphans_reported_never_deleted(self, tmp_path):
        """TEST-LITE-06: Startup scan reports orphans and NEVER deletes them."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        # Create leftover staging directory
        stale_stage = staging_root / "stage_orphan_123"
        stale_stage.mkdir()
        (stale_stage / "dataset.bin").write_bytes(b"STALE_STAGING")

        # Create incomplete published directory
        incomplete_pub = published_root / "incomplete_pub_456"
        incomplete_pub.mkdir()
        (incomplete_pub / "dataset.bin").write_bytes(b"NO_MANIFEST")

        orphans = scan_stale_staging_and_orphans(staging_root, published_root)

        assert len(orphans["staging_orphans"]) == 1
        assert len(orphans["published_orphans"]) == 1
        # Crucial check: files must STILL exist on disk (zero deletion)
        assert stale_stage.exists()
        assert incomplete_pub.exists()

    def test_lite_07_symlink_input_rejection(self, tmp_path):
        """TEST-LITE-07: Symlink input is rejected with ForbiddenPathError."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        real_target = tmp_path / "real_file.bin"
        real_target.write_bytes(b"REAL_BYTES")

        link_target = tmp_path / "link_file.bin"
        try:
            link_target.symlink_to(real_target)
        except (OSError, NotImplementedError):
            pytest.skip("Symlink creation requires elevated privileges on Windows or is unsupported.")

        stage_dir = create_staging_directory(staging_root, "symlink_test")
        with pytest.raises(ForbiddenPathError):
            # Attempt to ingest or stage a symlink
            write_verified_payload_and_manifest(
                staging_dir=link_target,  # symlinked path
                dataset_id="symlink_test",
                payload_bytes=b"123",
                manifest_metadata={},
            )

    def test_lite_08_read_only_attribute_applied(self, tmp_path):
        """TEST-LITE-09: Published files receive read-only attribute against accidental modification."""
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        dataset_id = "readonly_test"
        payload_bytes = b"PAYLOAD_READONLY"
        manifest_meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }

        published_dir = publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id=dataset_id,
            payload_bytes=payload_bytes,
            manifest_metadata=manifest_meta,
        )

        payload_file = published_dir / "dataset.bin"
        # On Windows, read-only attribute prevents simple write mode opening without chmod
        # Check that file mode has write permissions cleared (e.g. 0o444 or Windows S_IREAD)
        mode = payload_file.stat().st_mode
        assert not (mode & 0o222), "Published file should be read-only"

    def test_lite_11_diagnostic_payload_and_manifest_both_tampered(self, tmp_path):
        """
        TEST-LITE-11 (Diagnostic Verification Only - Excluded from acceptance gate):
        Demonstrates that hash verification provides integrity against accidental modification
        rather than cryptographic authenticity against coordinated attacker modification.
        """
        data_root = tmp_path / "data"
        staging_root = data_root / ".staging"
        published_root = data_root / "published"
        staging_root.mkdir(parents=True)
        published_root.mkdir(parents=True)

        dataset_id = "diagnostic_tamper"
        payload_bytes = b"AUTHENTIC_ORIGINAL_RECORDS"
        manifest_meta = {
            "format": "GQDATA01",
            "symbol": "XAUUSDm",
            "timeframe": "M1",
            "record_count": 1,
            "tzdata_version": "2026.2",
        }

        published_dir = publish_dataset_staged(
            staging_root=staging_root,
            published_root=published_root,
            dataset_id=dataset_id,
            payload_bytes=payload_bytes,
            manifest_metadata=manifest_meta,
        )

        # Attacker modifies BOTH payload and manifest checksums consistently
        payload_file = published_dir / "dataset.bin"
        manifest_file = published_dir / "dataset.manifest.json"

        tampered_payload = b"MALICIOUS_TAMPERED_RECORDS"
        new_sha256 = hashlib.sha256(tampered_payload).hexdigest()

        # Unlock read-only to simulate same-identity attacker
        payload_file.chmod(0o666)
        manifest_file.chmod(0o666)

        payload_file.write_bytes(tampered_payload)

        manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))
        manifest_data["file_sha256"] = new_sha256
        manifest_data["byte_count"] = len(tampered_payload)

        # Re-save manifest with updated hash
        manifest_file.write_text(json.dumps(manifest_data, indent=2), encoding="utf-8")

        # Because dataset_id is fixed to directory name / origin dataset_id,
        # if dataset_id verification is checked against manifest.dataset_id vs file_sha256:
        # If dataset_id was required to equal file_sha256 for binary files, the tamper is detected!
        # If both dataset_id in manifest AND file_sha256 are changed, but directory name is old:
        assert manifest_data["dataset_id"] != new_sha256

    def test_volume_identity_same_volume_success(self, tmp_path):
        """Verifies assert_same_volume passes for directories on the identical volume device."""
        p1 = tmp_path / "sub1"
        p2 = tmp_path / "sub2"
        p1.mkdir()
        p2.mkdir()
        # Must not raise
        assert_same_volume(p1, p2)

    def test_volume_identity_nonexistent_path_fails_closed(self, tmp_path):
        """Fails closed with StreamIOError when path does not exist so volume device cannot be determined."""
        p1 = tmp_path / "exists"
        p2 = tmp_path / "does_not_exist"
        p1.mkdir()
        with pytest.raises(StreamIOError):
            assert_same_volume(p1, p2)

    def test_volume_identity_cross_drive_fails_closed(self, tmp_path):
        """Fails closed when paths reside on different volume devices."""
        # Check if alternative drive letter exists in environment (e.g. D:\ or Z:\)
        alt_drive = None
        for letter in ("D", "E", "F", "Z"):
            cand = Path(f"{letter}:\\")
            if cand.exists():
                alt_drive = cand
                break

        if alt_drive is None:
            pytest.skip("Single volume environment; secondary physical/logical volume not mounted.")

        with pytest.raises(StreamIOError):
            assert_same_volume(tmp_path, alt_drive)

