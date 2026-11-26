"""
Safe I/O and Staged Directory Publication Protocol.
Implements F04-Lite Data Integrity Spec and Alternative 2 Addendum:
- Same-volume verification (actual filesystem/volume identity check)
- Staging directory creation: stage_<dataset_id>_<uuid>
- Exclusive create ("xb")
- Flush and os.fsync() on files
- Read-back and full SHA-256 / byte-count re-verification before manifest authoring
- Manifest written LAST
- Single atomic os.rename() directory publication
- Bounded retry on transient Windows PermissionError (~2.0s total delay)
- Immediate fail-closed on destination collision (FileExistsError) without retry
- Rejection of symlinks and junctions
- Read-only attribute applied post-publication
- Staging directory preserved after failure (never deleted)
- Startup orphan and stale staging scan (never auto-deletes)
"""

import os
import sys
import uuid
import time
import json
import stat
import hashlib
from pathlib import Path
from typing import Dict, Any, Tuple
from goldquant.data.exceptions import (
    OutputExistsError,
    StreamIOError,
    ForbiddenPathError,
    DatasetCorruptionError,
    TruncatedDatasetError,
    ManifestBindingError,
    MalformedManifestError,
)

RETRY_ATTEMPTS = 5
BACKOFF_SECONDS = [0.05, 0.15, 0.30, 0.50, 1.00]  # Sum = 2.00s


def assert_not_reparse_or_link(path: Path) -> None:
    """Rejects symlinks, junctions, and reparse points (C-06, C-07)."""
    p = Path(path)
    if p.is_symlink() or os.path.islink(str(p)):
        raise ForbiddenPathError(f"Symlink rejected: {p}")
    if p.exists():
        try:
            st = os.lstat(str(p))
            if hasattr(st, "st_file_attributes") and (st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT):
                raise ForbiddenPathError(f"Reparse point/junction rejected: {p}")
        except OSError as e:
            raise StreamIOError(f"Failed to stat path: {e}")


def assert_same_volume(p1: Path, p2: Path) -> None:
    """
    Verifies that both paths reside on the identical physical/logical volume device.
    Strictly inspects original supplied paths and all ancestors before resolving paths,
    preventing Path.resolve() from silently following junctions or symlinks across boundaries.
    Establishes underlying volume identity using standard library os.stat().st_dev.
    Fails closed if volume identity cannot be determined or if st_dev differs.
    """
    raw_p1 = Path(p1)
    raw_p2 = Path(p2)

    # 1. Inspect original supplied paths and their literal directory ancestors BEFORE resolution
    for raw in (raw_p1, raw_p2):
        assert_not_reparse_or_link(raw)
        curr = raw.parent
        # Walk up the literal unresolved parent hierarchy
        visited = set()
        while curr not in visited and curr != curr.parent:
            visited.add(curr)
            assert_not_reparse_or_link(curr)
            curr = curr.parent
        if curr:
            assert_not_reparse_or_link(curr)

    # 2. Resolve paths to canonical representation
    p1 = raw_p1.resolve()
    p2 = raw_p2.resolve()

    if not p1.exists() or not p2.exists():
        raise StreamIOError(f"Cannot establish volume identity for nonexistent path: {p1} or {p2}")

    # 3. Inspect resolved canonical paths and ancestors as defense in depth
    for p in (p1, p2):
        assert_not_reparse_or_link(p)
        curr = p.parent
        visited = set()
        while curr not in visited and curr != curr.parent:
            visited.add(curr)
            assert_not_reparse_or_link(curr)
            curr = curr.parent
        if curr:
            assert_not_reparse_or_link(curr)

    try:
        st1 = os.stat(str(p1))
        st2 = os.stat(str(p2))
    except OSError as e:
        raise StreamIOError(f"Failed to stat path for volume identity: {e}")

    dev1 = getattr(st1, "st_dev", None)
    dev2 = getattr(st2, "st_dev", None)

    if dev1 is None or dev2 is None or dev1 == 0 or dev2 == 0:
        raise StreamIOError("Operating system failed to provide valid volume device identifier (st_dev)")

    if dev1 != dev2:
        raise StreamIOError(f"Cross-volume operation forbidden: volume device {dev1} != {dev2}")


def create_staging_directory(staging_root: Path, dataset_id: str) -> Path:
    """Creates isolated staging directory stage_<dataset_id>_<uuid>."""
    assert_not_reparse_or_link(staging_root)
    uid = uuid.uuid4().hex
    stage_dir = Path(staging_root) / f"stage_{dataset_id}_{uid}"
    try:
        os.makedirs(stage_dir, exist_ok=False)
    except FileExistsError:
        raise OutputExistsError(f"Staging directory already exists: {stage_dir}")
    except OSError as e:
        raise StreamIOError(f"Failed to create staging directory: {e}")
    return stage_dir


def write_verified_payload_and_manifest(
    staging_dir: Path,
    dataset_id: str,
    payload_bytes: bytes,
    manifest_metadata: Dict[str, Any],
) -> Tuple[str, int]:
    """
    Writes payload, verifies read-back digest/size, then authors manifest LAST.
    """
    assert_not_reparse_or_link(staging_dir)
    payload_path = Path(staging_dir) / "dataset.bin"
    manifest_path = Path(staging_dir) / "dataset.manifest.json"

    expected_sha256 = hashlib.sha256(payload_bytes).hexdigest()
    expected_size = len(payload_bytes)

    # 1. Exclusive create and stream write payload
    try:
        with open(payload_path, "xb") as f:
            f.write(payload_bytes)
            f.flush()
            os.fsync(f.fileno())
    except FileExistsError:
        raise OutputExistsError(f"Payload file already exists: {payload_path}")
    except OSError as e:
        raise StreamIOError(f"Failed to write payload: {e}")

    # 2. Mandatory Re-Read from filesystem interface
    hasher = hashlib.sha256()
    re_read_size = 0
    try:
        with open(payload_path, "rb") as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
                re_read_size += len(chunk)
    except OSError as e:
        raise StreamIOError(f"Failed to re-read payload for verification: {e}")

    computed_sha256 = hasher.hexdigest()
    if re_read_size != expected_size:
        raise TruncatedDatasetError(f"Re-read byte size {re_read_size} != expected {expected_size}")
    if computed_sha256 != expected_sha256:
        raise DatasetCorruptionError(f"Re-read SHA-256 {computed_sha256} != expected {expected_sha256}")

    # 3. Assemble and write manifest LAST
    manifest_dict = dict(manifest_metadata)
    manifest_dict["dataset_id"] = dataset_id
    manifest_dict["file_sha256"] = computed_sha256
    manifest_dict["byte_count"] = re_read_size

    manifest_json_bytes = json.dumps(manifest_dict, indent=2, sort_keys=True).encode("utf-8")

    try:
        with open(manifest_path, "xb") as f:
            f.write(manifest_json_bytes)
            f.flush()
            os.fsync(f.fileno())
    except FileExistsError:
        raise OutputExistsError(f"Manifest file already exists: {manifest_path}")
    except OSError as e:
        raise StreamIOError(f"Failed to write manifest: {e}")

    return computed_sha256, re_read_size


def publish_dataset_staged(
    staging_root: Path,
    published_root: Path,
    dataset_id: str,
    payload_bytes: bytes,
    manifest_metadata: Dict[str, Any],
) -> Path:
    """
    Executes Alternative 2 staged-directory publication protocol:
    1. Assert same volume
    2. Create staging directory
    3. Write payload, read-back verify, write manifest last
    4. Atomic single os.rename with bounded retry on PermissionError (~2.0s)
    5. Set read-only attribute
    """
    staging_root = Path(staging_root)
    published_root = Path(published_root)
    assert_same_volume(staging_root, published_root)

    stage_dir = create_staging_directory(staging_root, dataset_id)
    target_dir = published_root / dataset_id

    # If target already exists, fail closed immediately without writing
    if target_dir.exists():
        raise OutputExistsError(f"Published dataset already exists: {target_dir}")

    # Write and verify payload & manifest in staging
    write_verified_payload_and_manifest(stage_dir, dataset_id, payload_bytes, manifest_metadata)

    # Single atomic directory rename with bounded retry on PermissionError
    for attempt in range(RETRY_ATTEMPTS + 1):
        try:
            os.rename(str(stage_dir), str(target_dir))
            break
        except FileExistsError:
            # Immediate fail closed without retry on destination collision
            raise OutputExistsError(f"Destination collision on publication: {target_dir}")
        except PermissionError as e:
            if attempt < RETRY_ATTEMPTS:
                time.sleep(BACKOFF_SECONDS[attempt])
                continue
            raise StreamIOError(f"Publication rename failed after {RETRY_ATTEMPTS} retries (~2.0s backoff): {e}")
        except OSError as e:
            raise StreamIOError(f"Publication rename failed: {e}")

    # Apply read-only attributes to published files
    try:
        for f in target_dir.iterdir():
            if f.is_file():
                # Remove write permission
                mode = f.stat().st_mode
                f.chmod(mode & ~stat.S_IWRITE)
    except OSError:
        pass

    return target_dir


def verify_dataset_directory(dataset_dir: Path) -> bool:
    """Admission check: validates dataset files against manifest."""
    dataset_dir = Path(dataset_dir)
    assert_not_reparse_or_link(dataset_dir)

    payload_path = dataset_dir / "dataset.bin"
    manifest_path = dataset_dir / "dataset.manifest.json"

    if not manifest_path.exists():
        raise ManifestBindingError(f"Dataset manifest missing: {manifest_path}")
    if not payload_path.exists():
        raise TruncatedDatasetError(f"Payload file missing: {payload_path}")

    try:
        manifest_data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as e:
        raise MalformedManifestError(f"Failed to parse manifest JSON: {e}")

    expected_sha = manifest_data.get("file_sha256")
    expected_size = manifest_data.get("byte_count")
    if not expected_sha or expected_size is None:
        raise MalformedManifestError("Manifest missing file_sha256 or byte_count")

    actual_size = payload_path.stat().st_size
    if actual_size != expected_size:
        raise TruncatedDatasetError(f"Actual size {actual_size} != manifest size {expected_size}")

    hasher = hashlib.sha256()
    with open(payload_path, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)

    actual_sha = hasher.hexdigest()
    if actual_sha != expected_sha:
        raise DatasetCorruptionError(f"Actual SHA-256 {actual_sha} != manifest SHA-256 {expected_sha}")

    return True


def scan_stale_staging_and_orphans(staging_root: Path, published_root: Path) -> Dict[str, list]:
    """Startup scan reporting orphans; strictly never deletes or modifies anything."""
    staging_root = Path(staging_root)
    published_root = Path(published_root)

    staging_orphans = []
    if staging_root.exists():
        for item in staging_root.iterdir():
            if item.is_dir() and item.name.startswith("stage_"):
                staging_orphans.append(str(item))

    published_orphans = []
    if published_root.exists():
        for item in published_root.iterdir():
            if item.is_dir():
                manifest = item / "dataset.manifest.json"
                payload = item / "dataset.bin"
                if not manifest.exists() or not payload.exists():
                    published_orphans.append(str(item))

    return {
        "staging_orphans": staging_orphans,
        "published_orphans": published_orphans,
    }
