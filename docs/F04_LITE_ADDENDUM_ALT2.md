# GoldQuant v2.0 — Phase 3 Data Engine
# F04-Lite Addendum: Alternative 2 Staged-Directory Publication & Phase 3A Plan

- **Document Identifier:** `docs/F04_LITE_ADDENDUM_ALT2.md`
- **Creation Date:** 2026-11-26
- **Status:** **PROPOSED ADDENDUM — PENDING PROJECT OWNER FORMAL REVIEW**
- **Governance:** **F04-Lite NOT YET APPROVED — Phase 3A NOT APPROVED — Sub-Phase 3B NOT AUTHORIZED — Tests NOT AUTHORIZED TO RUN — §11 Spike REJECTED**
- **Baseline Document Reference:** Complements [`docs/F04_LITE_DATA_INTEGRITY_SPEC.md`](file:///C:/GoldQuant2/docs/F04_LITE_DATA_INTEGRITY_SPEC.md). Historical F04 proposal (`docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md`) remains **HISTORICAL REFERENCE ONLY — NOT ADOPTED**.

---

## 1. Alternative 2 Publication Architecture: Staged Directory & Single `os.rename`

### 1.1 Directory-per-Dataset Namespace Layout & Registry Paths
Under Alternative 2, dataset storage transitions from a flat file directory to a structured, directory-per-dataset layout on the local NTFS volume:

```
data/
├── .staging/                                    <-- Dedicated staging root (same volume)
│   └── stage_<dataset_id>_<uuid>/               <-- Isolated staging container
│       ├── dataset.bin                          <-- Payload binary
│       └── dataset.manifest.json                <-- Cryptographic manifest (written last)
└── published/                                   <-- Published dataset repository
    └── <dataset_id>/                            <-- Fully published container (atomic entry)
        ├── dataset.bin
        └── dataset.manifest.json
```
- **Registry Query Paths:** The dataset registry resolves a dataset by `<dataset_id>`. The canonical payload path is `data/published/<dataset_id>/dataset.bin`, and its manifest is `data/published/<dataset_id>/dataset.manifest.json`.

---

### 1.2 Publication Protocol (Single `os.rename`)
Publication proceeds through a strict, single-transition sequence:

1. **Same-Volume Assertion:** Prior to staging, the engine asserts that `data/.staging/` and `data/published/` reside on the identical volume. This check must establish actual underlying volume identity (e.g. comparing volume serial numbers or verified volume root device objects), not merely matching drive-letter prefixes or path-root string representations which could mask junction redirections or virtual mount boundaries. Cross-volume publication is rejected.
2. **Staging Container Creation:** Create an isolated directory `data/.staging/stage_<dataset_id>_<uuid>/` using `os.makedirs(..., exist_ok=False)`.
3. **Payload Stream & Verification:** Open `.../dataset.bin` with exclusive creation (`"xb"`). Stream records while computing running SHA-256 and byte counts. Upon stream completion:
   ```python
   f_payload.flush()
   os.fsync(f_payload.fileno())
   f_payload.close()
   ```
   **Mandatory Re-Read & Filesystem Verification:** Before authoring the manifest, the engine must re-open and re-read the completed payload file through the filesystem interface, re-calculating its full SHA-256 digest and total byte count. This verifies that data read back from the filesystem matches the in-memory write buffer, but does not claim direct physical-media verification (which can be obscured by drive-controller write caches or hardware volatile buffers). Write the manifest **if and only if** both the re-read byte size and the re-read SHA-256 digest exactly match the expected values. If either check fails, the operation halts immediately and the manifest is never written.
4. **Manifest Assembly & Commit (Written Last):** Construct the manifest in memory, embedding the verified payload SHA-256, byte count, schema hash, and pinned `tzdata` version. Open `.../dataset.manifest.json` with mode `"xb"`, write formatted JSON:
   ```python
   f_manifest.flush()
   os.fsync(f_manifest.fileno())
   f_manifest.close()
   ```
5. **Single Atomic Publication Rename:** Move the staging folder to its final published location in a single call:
   ```python
   os.rename(staging_dir_path, published_dir_path)
   ```
   Both the payload and manifest appear in the `data/published/` namespace simultaneously in one directory-entry transition.

---

### 1.3 No-Overwrite Semantics & Prohibition of `os.replace`
- **Rejection of `os.replace`:** On Windows, `os.replace(src, dst)` will overwrite `dst` if `dst` is an empty directory or file and permissions allow. **`os.replace` is strictly prohibited.**
- **No-Overwrite Guarantee:** Standard library `os.rename(src, dst)` maps directly to Win32 `MoveFileW`. When `dst` already exists, Windows `MoveFileW` **fails closed immediately with `FileExistsError` (Win32 `ERROR_ALREADY_EXISTS` / `ERROR_FILE_EXISTS`)**. Zero bytes or directory entries in the target published directory are modified or overwritten.

---

### 1.4 Bounded Retry Protocol for Windows `PermissionError`
On Windows NTFS, antivirus scanners, search indexers, or background telemetry services may temporarily open newly created staging directories, triggering transient `PermissionError` (Win32 `ERROR_ACCESS_DENIED` / Win32 Error 5) during `os.rename`.

```python
# Bounded retry protocol for transient Windows sharing locks (~2.0s total delay)
max_retries = 5
backoff_seconds = [0.05, 0.15, 0.30, 0.50, 1.00]  # Sum = 2.00s total sleep

for attempt in range(max_retries + 1):
    try:
        os.rename(staging_dir, published_dir)
        break
    except FileExistsError:
        # Destination collision: permanent fail-closed, immediate failure without retry
        raise
    except PermissionError as e:
        if attempt < max_retries:
            time.sleep(backoff_seconds[attempt])
            continue
        # Retries exhausted: fail closed and preserve staging
        raise StreamIOError(f"Publication rename failed after {max_retries} retries ({sum(backoff_seconds):.2f}s backoff): {e}")
```
- **Fail-Closed Staging Preservation:** If retries are exhausted, the operation **fails closed**. The staging directory is **never deleted**. It remains preserved in `data/.staging/` after ordinary publication failure to facilitate diagnostic inspection, but survival across power loss is not guaranteed.

---

### 1.5 The Narrow Guarantee & What is NOT Guaranteed
- **The Guarantee:** A dataset in `data/published/<dataset_id>/` is **either fully published and valid, or not published at all**. Because publication occurs via a single directory entry transition, downstream consumers never encounter a published payload lacking a manifest.
- **What is NOT Guaranteed:**
  - *Power-Loss Directory Entry Durability:* Windows standard library does not support `os.fsync()` on directory handles (`os.fsync(dir_fd)` is unsupported on Windows OS). While file payload and manifest contents are forced to disk media via `os.fsync(fileno)`, the parent directory entry update (`MoveFileW`) is committed via the NTFS metadata journal. Host hardware power loss before journal write-through can revert the rename.
  - *Same-Identity Tampering:* No protection is provided against malicious processes running under the same Windows user token.

---

### 1.6 Discovery & Stale Staging Scan Policy
- **Admission Invariant:** The dataset registry discovers and admits datasets **if and only if** the dataset directory contains both `dataset.manifest.json` and `dataset.bin`, and the payload SHA-256 and byte size verify against the manifest.
- **Startup Scan & Orphan Reporting:** During engine startup, the registry executes a read-only scan:
  - Scans `data/.staging/`: Any leftover `stage_*` directories are reported via telemetry as **stale staging orphans**.
  - Scans `data/published/`: Any subfolder lacking a valid manifest or payload is reported as an **incomplete dataset orphan**.
- **Zero Automatic Repair or Deletion:** The engine is **strictly prohibited from automatically deleting, renaming, or repairing orphan directories**. All artifacts remain frozen for Project Owner inspection.

---

### 1.7 Crash Recovery Comparison: Alternative 1 vs. Alternative 2

| Failure Scenario | Alternative 1 (Two-Rename Flat Namespace) | Alternative 2 (Staged Directory Single Rename) |
|:---|:---|:---|
| **Crash during payload write** | Incomplete `.partial` file in `data/.scratch/`. | Incomplete staging folder in `data/.staging/`. Zero published artifacts. |
| **Crash between payload and manifest publication** | **VULNERABLE:** `dataset.bin` exists in `published/` without a manifest. Requires manual quarantine triage. | **ELIMINATED:** Staging folder remains in `data/.staging/`. `published/` contains zero artifacts. |
| **Crash during final publication rename** | Manifest rename fails; unmanifested payload left in production folder. | Directory rename fails or reverts; entire dataset remains in `data/.staging/`. |
| **Residual Operational Risk** | Published namespace exposed to unmanifested orphan files. | Published namespace remains completely clean; orphans isolated to `.staging/`. |

#### Why Automatic Manifest Regeneration or Deletion is Unsafe
- **Regeneration Unsafe:** Post-crash, the engine cannot verify whether uncommitted payload data suffered partial sector writes or torn pages during power loss. Recomputing a SHA-256 on an unmanifested file validates potentially corrupted data.
- **Deletion Unsafe:** In accordance with `D-01` and `D-02`, surviving payload data may represent an unrepeatable backtest run or valuable evidence. Automatic deletion risks catastrophic data loss.

---

### 1.8 Timezone & Daylight Saving Time (DST) Handling
- **Implementation Interface:** Pure standard library `zoneinfo` using standard IANA timezone identifiers (e.g., `"America/New_York"`, `"Europe/London"`).
- **Exact Pinned `tzdata` Enforcement & Verification Mechanism:**
  - `PYTHONTZPATH=""` must be explicitly set in the process environment before `zoneinfo` initializes, clearing `zoneinfo.TZPATH` so that host filesystem and OS timezone directories are entirely excluded from the search order.
  - Merely installing, importing, or reading the package version of `tzdata` does not constitute proof that `zoneinfo` actually resolved the requested rules from it. Because Python's public `zoneinfo.ZoneInfo` API does not expose an attribute identifying the physical backing file of an instantiated object, source attribution must be verified through controlled environment and package-resource discovery:
    1. Confirm `zoneinfo.TZPATH == ()` after clearing `PYTHONTZPATH`, establishing that search paths contain zero filesystem directories.
    2. Directly probe the pinned `tzdata` package resources via `importlib.resources` (e.g. verifying that the binary IANA timezone resource corresponding to the requested key, such as `tzdata.zoneinfo/America/New_York`, exists, is readable, and contains a valid `TZif` header).
    3. Instantiate `ZoneInfo(key)`. When `zoneinfo.TZPATH` is empty, CPython's `zoneinfo` specification falls back exclusively to importlib package data (`tzdata`).
  - If `zoneinfo.TZPATH` is non-empty, if `tzdata` cannot be imported, if the specific timezone resource cannot be located within `tzdata`, or if `ZoneInfo(key)` fails to construct from package resources, the data engine must **fail closed** immediately; timezone-dependent aggregation is prohibited from proceeding.
  - **Documented Limitations:** This verification confirms that filesystem search paths are completely disabled and that the requested zone exists and loads from the package resource fallback. It does not inspect unexported CPython C-extension internal pointers.
  - **Manifest Audit Trail:** The exact version of the `tzdata` package verified as supplying the rules (`importlib.metadata.version("tzdata")`) must be recorded in each published `dataset.manifest.json` (`tzdata_version`).
- **Update Discipline:** Any update to the pinned `tzdata` dependency is treated as a logged, breaking change requiring Project Owner approval.

---

### 1.9 TEST-LITE-11 Classification: Diagnostic Verification Only
- In accordance with the Project Owner's direction, **`TEST-LITE-11` (Dataset and Manifest Both Modified) is executed separately as a DIAGNOSTIC VERIFICATION TEST ONLY and is excluded from acceptance-gate pass/fail criteria**.
- It demonstrates the fundamental cryptographic boundary that hashes provide data integrity rather than digital authenticity. It does not gate Phase 3A acceptance.

---

## 2. One-Page Phase 3A Data Engine Implementation Plan

```
===========================================================================================================
                               PHASE 3A DATA ENGINE IMPLEMENTATION PLAN
===========================================================================================================
```

### 2.1 Scope, Isolation & Clean-Room Boundaries
- **Synthetic Data Only:** 100% deterministic synthetic tick and bar generation. Zero access to real market data, live feeds, broker APIs, network sockets, or MT5.
- **Clean-Room Isolation:** Zero access to `data/real/` or proprietary holdout vaults.
- **Standard Library:** Zero native `ntdll` bindings; pure Python 3.12 standard library.
- **Test-Driven Discipline:** Every unit test is authored and fails before production module code is implemented.

---

### 2.2 Core Modules & Master-Plan Data Quality Mapping

*Source Mapping Note:* In accordance with instructions, master-plan data-quality tests are mapped to their authoritative source sections from Revision 23 (`docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md`), without inventing alphanumeric IDs.

```
+---------------------------------------------------------------------------------------------------------+
|                                    MODULE & TEST SPECIFICATION MATRIX                                   |
+---------------------------------------------------------------------------------------------------------+
| Target Module                 | Authoritative Source Section   | Specific Test Suite Coverage           |
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.safe_io        | F04-Lite Spec §3; Addendum §1  | TEST-LITE-01 (Corrupted payload SHA)   |
|                               |                                | TEST-LITE-02 (Truncated payload size)  |
|                               |                                | TEST-LITE-03 (Missing manifest reject) |
|                               |                                | TEST-LITE-04 (Destination collision)  |
|                               |                                | TEST-LITE-05 (Interrupted publication) |
|                               |                                | TEST-LITE-06 (Stale staging orphan)    |
|                               |                                | TEST-LITE-07 (Symlink input rejection) |
|                               |                                | TEST-LITE-08 (Junction input rejection)|
|                               |                                | TEST-LITE-09 (Read-only attribute lock)|
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.model          | Revision 23 §3.1, §3.2         | M1, M3, M5, M15, H1, H4, D1 structures |
|                               |                                | Immutable bar NamedTuple/dataclass     |
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.validation     | Revision 23 §4.1, §4.2         | Monotonic timestamp sequence assertion |
|                               |                                | Price sanity: High >= Low, Open/Close  |
|                               |                                | Volume sanity: Volume >= 0             |
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.dst            | Revision 23 §4.3               | US/EU DST Spring-forward (23-hour day) |
|                               |                                | US/EU DST Fall-back (25-hour day)      |
|                               |                                | Pinned tzdata IANA UTC conversions     |
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.builder        | Revision 23 §3.3               | Streaming synthetic M1 -> M3 aggregate |
|                               |                                | Streaming synthetic M1 -> M5, M15, H1  |
|                               |                                | Volume accumulation & bar alignment    |
+-------------------------------+--------------------------------+----------------------------------------+
| goldquant.data.registry       | F04-Lite Spec §3 C-02, C-04;   | TEST-LITE-10 (Manifest schema validation)|
|                               | Addendum §1.1, §1.6            | Stale staging directory reporter       |
|                               |                                | Incomplete dataset orphan reporter     |
|                               |                                | TEST-LITE-11 (Diagnostic tampering)   |
+-------------------------------+--------------------------------+----------------------------------------+
```

---

### 2.3 Three Structured Implementation Sessions

#### Session 1: `safe_io` Staged Publication & Integrity Test Suite
- **Deliverables:**
  - Author synthetic unit tests `TEST-LITE-01` through `TEST-LITE-09`.
  - Implement `goldquant.data.safe_io` (staging container creation, exclusive create `"xb"`, flush/fsync, single `os.rename` directory publication, bounded retry on `PermissionError`, `os.path.islink` rejection).
- **Stopping Condition:** Any test failure, any silent overwrite under `os.rename`, or any requirement to bind native Win32/NT FFI.

#### Session 2: Data Model, Validation, DST Engine & M3 Aggregation
- **Deliverables:**
  - Author validation and candle aggregation unit tests from Revision 23 §3 and §4.
  - Implement `goldquant.data.model` (including **M3**), `goldquant.data.validation`, and `goldquant.data.dst` (pinned `tzdata` `zoneinfo`).
  - Implement `goldquant.data.builder` streaming M1 ticks into deterministic **M3**, M5, M15, H1, H4, and D1 candles.
- **Stopping Condition:** Any arithmetic bar aggregation mismatch, timestamp non-monotonicity, or timezone offset drift.

#### Session 3: Dataset Registry, Orphan Reporting & Final Gate Package
- **Deliverables:**
  - Author registry tests, `TEST-LITE-10`, and diagnostic `TEST-LITE-11`.
  - Implement `goldquant.data.registry` (directory-per-dataset resolution, manifest verification, non-destructive startup orphan scanner).
  - Execute full synthetic test suite; compile Phase 3A Test Gate Audit Report.
- **Stopping Condition:** Any failure of manifest-gated admission or attempt to delete orphan directories automatically.

---

### 2.4 Explicit Exclusions & Final Test Gate
- **Sub-Phase 3B (Live Ingestion / Broker Bridge):** **STRICTLY EXCLUDED / NOT AUTHORIZED**.
- **Phase 4+ (Strategy, Risk & Accounting):** **STRICTLY EXCLUDED**.
- **Real Market Data:** **STRICTLY EXCLUDED**.
- **Final Test Gate:** Work terminates completely upon Session 3 completion. A formal Test Gate package will be submitted to the Project Owner. No code will connect to real data feeds without separate Project Owner approval.

---

## 3. Estimated Typographic Page Equivalent — Not Rendered

In accordance with strict technical reporting standards, document length is evaluated via typographic line-height budgeting rather than actual visual rendering:

- **Calculation Methodology:** Typographic line-height calculation on standard US Letter / A4 ($8.5 \times 11\text{ in}$) with standard $1.0\text{ in}$ margins ($648\text{ pt}$ printable height). This represents an estimated typographic page equivalent; it has not been passed through a visual document rendering engine.
- **Document Line Count:** Exactly **206 lines** (excluding trailing whitespace).
- **Estimated Typographic Size:**
  - At standard 10pt prose ($13\text{ pt}$ line height = $50\text{ lines/page}$): **4.12 estimated typographic pages**.
  - At standard 11pt prose ($14\text{ pt}$ line height = $46\text{ lines/page}$): **4.48 estimated typographic pages**.
- **Breakdown:**
  - Section 1 (Alternative 2 Technical Addendum): 129 lines $\rightarrow$ **2.58 pages** (@ 50 lines/page).
  - Section 2 (Phase 3A Implementation Plan & Tables): 77 lines $\rightarrow$ **1.54 pages** (@ 50 lines/page).
- **Assessment:** This document exceeds a 2-page constraint under standard typographic formatting. Due to the inclusion of complete protocol specifications, crash matrices, retry algorithms, and the full Phase 3A plan with source-mapped test matrices, the estimated typographic equivalent spans **4 pages**. It cannot be condensed to 2 pages without stripping required technical specifications.

---

## 4. Current Governance Baseline & Next Actions

- **`docs/F04_LITE_ADDENDUM_ALT2.md` Status:** **PROPOSED SPECIFICATION ONLY — NOT APPROVED**.
- **Phase 3A:** **NOT APPROVED**.
- **Sub-Phase 3B:** **NOT AUTHORIZED**.
- **Planned Synthetic Tests:** **NOT AUTHORIZED TO RUN**.
- **§11 Feasibility Spike:** **REJECTED**.

*(Work has stopped. Awaiting Project Owner review and explicit formal decisions).*
