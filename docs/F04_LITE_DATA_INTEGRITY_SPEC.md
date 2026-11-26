# GoldQuant v2.0 — Phase 3 Data Engine
# F04-Lite Data Integrity & Resilient Publication Specification

- **Document Identifier:** `docs/F04_LITE_DATA_INTEGRITY_SPEC.md`
- **Date:** 2026-11-26
- **Status:** **PROPOSED SPECIFICATION — PENDING PROJECT OWNER REVIEW**
- **Governance:** **Phase 3A NOT APPROVED — Sub-Phase 3B NOT AUTHORIZED — §11 Spike NOT EXECUTED / NOT AUTHORIZED**
- **Historical Proposal Status:**
  `docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md` is designated:
  **HISTORICAL REFERENCE — NOT ADOPTED — IMPLEMENTATION NOT AUTHORIZED**

---

## 1. Design Objective & Operating Assumptions

This specification replaces the complex native `ntdll`/`ctypes` handle-relative traversal architecture with a pragmatic, Python standard-library-first data-integrity framework for GoldQuant v2.0.

### 1.1 Objective
Protect market datasets against realistic, high-impact data-integrity failure modes:
1. Truncated or bit-flipped files resulting from system crashes, unbuffered writes, or incomplete ingestion.
2. Interrupted writes leaving broken, partial datasets exposed to downstream consumers.
3. Accidental overwriting of raw ingestion source files or previously published datasets.
4. Silent modification or drift of published binary payloads.
5. Inadvertent ingestion through circular, dangling, or external directory symlinks/junctions.

### 1.2 Operating Assumptions & Identity Boundary
- **Environment:** Dedicated single-user Windows development and backtesting workstation.
- **Identity Scope:** Excludes protection against malicious processes executing under the exact same Windows user/service identity. Any process sharing the user's logon session can modify unprotected files or file attributes.

---

## 2. Threat Model (5-Line Specification)

1. **In-Scope (Accidental Corruption):** Host crashes, process termination mid-write, partial disk flushes, and truncated files are mitigated via explicit atomic publication boundaries and verify-then-consume checks.
2. **In-Scope (Accidental Overwrite):** Accidental clobbering of raw ingestion feeds or published datasets is blocked by read-only attributes, manifest immutability rules, and strict no-overwrite publication checks.
3. **Out-of-Scope (Same-Identity Malice):** Malicious processes executing under the same Windows user identity possess identical token privileges and can bypass user-space file locks, ACLs, and attributes.
4. **Defense-in-Depth (Reparse Points):** Path-based symlink and junction inspections are point-in-time sanity checks to prevent path confusion; they do not claim to be a race-free concurrent security boundary.
5. **Out-of-Scope (Privileged/Hardware):** No protection is claimed against Administrator/SYSTEM compromise, kernel rootkits, driver faults, raw physical disk sector degradation, or underlying media controller failure.

---

## 3. Required Controls (Standard-Library Implementation)

### C-01: Same-Filesystem Scratch Creation & Forced Persistence
- Temporary scratch files (`dataset.bin.tmp_<uuid>`) are created strictly inside a dedicated workspace scratch subfolder (`data/.scratch/`) residing on the **identical volume and filesystem** as the target published dataset.
- Prior to publication, writers must execute:
  ```python
  f.flush()
  os.fsync(f.fileno())
  ```
  This ensures byte payloads are committed from OS cache buffers to disk media before directory namespace transitions occur.

### C-02: Manifest-Driven Consumability & Two-Stage Publication
- A dataset is defined as valid and consumable **if and only if** its corresponding manifest file (`dataset.bin.manifest.json`) exists, is syntactically valid JSON, and matches the on-disk payload file across all three verification criteria: exact relative filename, exact byte size, and SHA-256 cryptographic digest.
- **Publication Ordering:** Payload data is published first (`D.tmp` $\rightarrow$ `D`). The manifest is published second (`manifest.tmp` $\rightarrow$ `manifest`). Consumers ignore any payload lacking a valid manifest.

### C-03: No-Overwrite Publication Discipline
- Standard library `os.replace()` provides atomic replacement on POSIX, but on Windows it will silently overwrite an existing target file if permissions permit. **Silent overwrite is strictly prohibited.**
- **Specification:** The engine checks for destination existence using standard library interfaces before renaming:
  ```python
  if os.path.exists(final_path):
      raise FileExistsError(f"Target dataset already exists: {final_path}")
  os.rename(temp_path, final_path)
  ```
- **Race Condition Limitation (Owner Decision Required):** On Windows, `os.rename()` will fail with `FileExistsError` if `final_path` exists, but between `os.path.exists()` and `os.rename()`, an external process could create the target. `os.rename()` fails closed on collision (refusing to overwrite), which satisfies data safety, but Windows error semantics can vary across network filesystems. On local NTFS, `os.rename` guarantees no overwrite.

### C-04: Non-Destructive Orphan Handling
- Incomplete temporary files (`*.tmp_*`) and unmanifested dataset payloads are classified as **orphans**.
- The engine logs warnings and reports orphans via telemetry. **The engine is strictly forbidden from automatically deleting or overwriting orphan files.** Surviving files remain preserved for Project Owner triage and audit inspection.

### C-05: Mandatory Verify-Then-Consume Load Pipeline
- Raw data or published datasets are never parsed or loaded into memory until the file's SHA-256 digest is recomputed and compared against the recorded manifest digest.
- Digest mismatch raises `DatasetCorruptionError` (`GQE-032`) and halts pipeline execution immediately.

### C-06: Manifest Protection & Authentication Boundaries
- Published manifest files are marked read-only immediately after publication.
- **Authentication Limit:** Hashes provide data integrity (detecting accidental bitrot, truncated writes, and disk corruption), not cryptographic authenticity. An adversary with write access to the filesystem can modify both the dataset and the manifest simultaneously. Digital signatures (e.g. Ed25519) are not implemented in F04-Lite.

### C-07: Ingestion Source Read-Only Safeguard
- Ingestion source files are set to read-only via standard library:
  ```python
  import stat
  os.chmod(raw_file_path, stat.S_IREAD)
  ```
- **Limitation:** Read-only attributes prevent accidental overwrite by user scripts, standard editors, or normal programmatic write handles. They do not protect against deliberate unsetting of attributes by same-identity processes.

### C-08: Point-in-Time Reparse-Point & Symlink Sanity Checks
- Traversal sanity checks verify that the data root and candidate ingestion files are not symlinks:
  ```python
  if os.path.islink(path):
      raise ValueError(f"Path is a symlink: {path}")
  ```
- On Windows Python 3.8+, `os.path.islink()` detects both symlinks and directory junctions (reparse points).
- **Limitation:** Point-in-time checks verify the path at the moment of inspection. They do not eliminate concurrent replacement races if an untrusted background process alters path nodes before open.

### C-09: Local NTFS Filesystem Verification
- Python standard library does not provide a built-in cross-platform API to query filesystem type on Windows (`os.statvfs` is unsupported).
- `GetVolumeInformationW` is a **native Win32 API** invoked through Python's `ctypes` foreign function interface (FFI), not a pure standard-library filesystem function.
- **Unresolved Project Owner Decision Choices:** To enforce the local NTFS operational requirement without introducing unintended architecture dependencies, the Project Owner must select one of the following three alternatives:
  - **Choice A (Diagnostic Win32 Query via ctypes):** Authorize a minimal, read-only diagnostic query to `kernel32.GetVolumeInformationW` via `ctypes` during engine startup to assert that the volume format string is `"NTFS"`.
  - **Choice B (Subprocess-Based Query):** Query the volume filesystem name via standard library `subprocess` invoking system tools (e.g., PowerShell `Get-Volume` or `fsutil`), accepting execution latency, subshell overhead, and host execution environment dependencies.
  - **Choice C (Deployment Assumption):** Treat local NTFS as a validated host environment and deployment prerequisite documented in system requirements, omitting programmatic startup enforcement in core application code.

---

## 4. Publication and Crash-Recovery Protocol

```
+---------------------------------------------------------------------------------------------------------+
|                                    F04-LITE PUBLICATION SEQUENCE                                        |
+---------------------------------------------------------------------------------------------------------+
  1. SCRATCH ALLOCATION: Open data/.scratch/dataset.bin.tmp_<uuid> with exclusive create mode ("xb").
  2. PAYLOAD STREAM:     Write record stream; compute incremental SHA-256 and count bytes.
  3. FLUSH & COMMIT:     Call f.flush() followed by os.fsync(f.fileno()). Close file.
  4. VERIFICATION:       Re-verify on-disk byte count against expected record count.
  5. MANIFEST BUILD:     Construct manifest in memory (dataset_id, byte_size, sha256, schema_hash).
  6. MANIFEST SCRATCH:   Write data/.scratch/manifest.json.tmp_<uuid>; f.flush(); os.fsync(); close.
  7. FIRST PUBLISH:      Publish payload: os.rename(payload_scratch, final_payload_path) [No overwrite].
                         -> IRREVOCABLE FIRST-RENAME BOUNDARY: Payload is now durable recovery evidence.
  8. SECOND PUBLISH:     Publish manifest: os.rename(manifest_scratch, final_manifest_path) [No overwrite].
  9. ATTRIBUTE LOCK:     Set read-only attributes on both published files via os.chmod(..., stat.S_IREAD).
 10. ACTIVE CONSUMPTION: Consumers may now discover, verify, and load the published dataset.
+---------------------------------------------------------------------------------------------------------+
```

### 4.1 Crash Recovery & Failure Scenarios
1. **Crash during Step 2 or 3:** Leaves `dataset.bin.tmp_<uuid>` in `data/.scratch/`. Recovered on restart as an unindexed scratch orphan; logged and ignored. Zero production files affected.
2. **Crash between Step 7 and 8:** `final_payload_path` exists on disk, but `final_manifest_path` does not exist. On restart, the engine's manifest loader scans datasets. The unmanifested payload file is flagged as an **unmanifested orphan** and excluded from consumption. No automatic deletion occurs.
3. **Crash during Step 8:** If manifest rename is interrupted, `manifest.json.tmp` remains in scratch. Dataset remains unmanifested and unconsumed.

### 4.2 Namespace Visibility vs. Power-Loss Durability
- `os.rename()` on Windows NTFS provides atomic directory entry replacement within the volume namespace (the file appears under its final name instantaneously to directory queries).
- Directory metadata updates are journaled by NTFS metadata logs, while payload durability is governed by the pre-rename `os.fsync()`.
- Extreme power loss without battery-backed write cache can result in filesystem journal rollback; power-loss durability limits (`L-10`) remain a documented constraint.

---

## 5. Synthetic Test Specification (PLANNED / NOT EXECUTED)

The following 11 synthetic tests validate data integrity controls. In accordance with read-only governance, **zero tests have been executed**.

| Test ID | Category | Setup Scenario | Expected Outcome | Execution Type |
|:---|:---|:---|:---|:---|
| **TEST-LITE-01** | Corrupted Dataset | 1 byte flipped in published `dataset.bin` after manifest publication. | Verify-then-read fails SHA-256 check; raises `DatasetCorruptionError` (`GQE-032`); zero records consumed. | Automated Unit Test |
| **TEST-LITE-02** | Truncated Dataset | Published `dataset.bin` truncated by 1,024 bytes. | Size validation fails prior to hash check; raises `DatasetCorruptionError` (`GQE-032`). | Automated Unit Test |
| **TEST-LITE-03** | Missing Manifest | `dataset.bin` present in repository; manifest file deleted or missing. | Consumer scan ignores file; raises `ManifestNotFoundError` (`GQE-050`); dataset rejected. | Automated Unit Test |
| **TEST-LITE-04** | Existing Destination Collision | Target `dataset.bin` already exists at publication destination. | `os.rename()` fails with `FileExistsError`; scratch file preserved; zero overwrite of existing file. | Automated Unit Test |
| **TEST-LITE-05** | Interrupted Publication | Test harness simulates crash between Step 7 (payload publish) and Step 8 (manifest publish). | Unmanifested payload detected during scan; quarantined/flagged as orphan; consumer rejects ingestion. | Automated Integration Test |
| **TEST-LITE-06** | Orphan Scratch Dataset | Incomplete `.tmp_*` files left in `data/.scratch/` from simulated aborted write. | Engine startup reports orphan files in logs; does not delete them; pipeline runs normally. | Automated Unit Test |
| **TEST-LITE-07** | Symlink Input Detection | Ingestion path points to an NTFS directory symlink pointing to an external folder. | `os.path.islink()` detects symlink; raises `ValueError` / `ForbiddenPathError` (`GQE-060`); halts. | Automated Unit Test |
| **TEST-LITE-08** | Junction / Reparse Point Input | Ingestion path points to an NTFS directory junction (`IO_REPARSE_TAG_MOUNT_POINT`). | `os.path.islink()` detects reparse point; raises `ForbiddenPathError` (`GQE-060`); admission rejected. | Automated Unit Test |
| **TEST-LITE-09** | Read-Only Raw File Modification | Worker process attempts write handle (`"wb"`) to ingestion file marked `stat.S_IREAD`. | OS raises `PermissionError` (Access Denied); original raw file content preserved unmodified. | Automated Unit Test |
| **TEST-LITE-10** | Modified Manifest | Manifest `record_count` or schema metadata altered; hash unchanged. | Manifest JSON schema / record-count validation fails on load; dataset rejected. | Automated Unit Test |
| **TEST-LITE-11** | Dataset and Manifest Both Modified | Attacker alters dataset payload and updates manifest SHA-256 to match altered data. | SHA-256 matches; test demonstrates limitation: integrity check passes without digital signature. | Diagnostic Verification Test |

---

## 6. Mapping of Original F04 Findings (Findings 1–10)

The original F04 technical findings are mapped to their F04-Lite resolution category below:

| Original Finding ID | Gap Report Title & Focus Area | F04-Lite Resolution Category | Disposition & Justification in F04-Lite |
|:---:|:---|:---|:---|
| **Finding 1** | Primary Reliance on `OBJ_DONT_REPARSE` & Component Traversal | **Rejected as Unnecessary Complexity** | Complex `ntdll` handle-relative walk rejected. Replaced with standard-library `os.path.islink()` pre-traversal checks (Control C-08). |
| **Finding 2** | Removal of `FILE_OPEN_FOR_BACKUP_INTENT` from Traversal | **Rejected as Unnecessary Complexity** | Native `NtOpenFile` traversal eliminated entirely; backup privilege issue moot in pure standard library. |
| **Finding 3** | `SUBST` Handling, Canonical Path Containment & Locality | **Retained as Documented Residual Risk** | Physical locality verification rejected. Configured-drive trust assumption retained. Standard `os.path.realpath` used for canonical containment. |
| **Finding 4** | Hard-Link Protection & Transient Link Races | **Retained as Documented Residual Risk** | Point-in-time link count checks omitted. Single-writer assumption (`L-09`) and mandatory verify-then-read SHA-256 re-hashing (§13.4, Control C-05) mitigate content tampering. |
| **Finding 5** | Self-Contained 64-bit ABI Layout Verification | **Rejected as Unnecessary Complexity** | `ntdll.dll` C-struct layouts (`OBJECT_ATTRIBUTES`, `IO_STATUS_BLOCK`) are no longer used by the application runtime. |
| **Finding 6** | Destination Directory Access Rights (`0x001000A2`) | **Replaced by F04-Lite Control** | Handle-relative `SetFileInformationByHandle` replaced with standard filesystem directory permissions and `os.rename()` (Control C-03). |
| **Finding 7** | NTSTATUS vs. Win32 Separation & Collision Scoping | **Replaced by F04-Lite Control** | Native NTSTATUS mapping replaced by standard Python exception hierarchy (`FileExistsError`, `PermissionError`, `StreamIOError`). |
| **Finding 8** | Publication Non-Atomicity & Irrevocable First-Rename (`L-10`) | **Retained as Documented Residual Risk** | The two-stage dataset/manifest publication protocol remains non-atomic (`L-10`). A crash between the payload rename and manifest rename can leave an unmanifested payload file. Manifest-gated consumability (Control C-02) and non-destructive orphan reporting (Control C-04) mitigate exposure to downstream readers, but do not eliminate the physical crash-interruption window. |
| **Finding 9** | Adversarial Test Outcomes Classification | **Replaced by F04-Lite Control** | Replaced by 11 synthetic unit/integration test specifications (Section 5), classified as PLANNED (Not Executed). |
| **Finding 10** | Pre-Approval Feasibility Spike Protocol (§11) | **Rejected / Superseded** | The native §11 feasibility spike is **rejected and will not be executed**. Feasibility relies on standard, documented Python library functions. |

---

## 7. Open Technical Decisions for Project Owner Review

The Project Owner is requested to confirm the following decisions:

1. **Adoption of F04-Lite Architecture:** Confirm replacement of the complex `ntdll`/`ctypes` proposal with this standard-library data-integrity specification.
2. **De-Authorization of §11 Feasibility Spike:** Formally confirm that the native Windows feasibility spike is rejected and will not be executed.
3. **Acceptance of Win32 `os.rename()` Collision Limitation:** Confirm acceptance of `os.rename()` no-overwrite behavior on local NTFS as sufficient for single-user workstation operation, acknowledging that true atomic rename-without-replace requires Windows-specific APIs.
4. **Phase 3A Status:** Maintain Phase 3A implementation freeze until this specification is formally accepted.
