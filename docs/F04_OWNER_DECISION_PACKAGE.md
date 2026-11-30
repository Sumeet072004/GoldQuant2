# GoldQuant v2.0 — Phase 3 Data Engine
## F04 Project Owner Decision Package: Windows TOCTOU Remediation & Feasibility Authorization

- **Document Identifier:** `docs/F04_OWNER_DECISION_PACKAGE.md`
- **Creation Date:** 2026-11-26
- **Status:** **PENDING PROJECT OWNER REVIEW & FORMAL DETERMINATION**
- **Referenced Source Documents:**
  - Proposal: [`docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md`](file:///C:/GoldQuant2/docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md) (SHA-256: `FE6EA513BACE9F181B2F80EC99D273D44A9A07F9FF13C3EABAA36E69E13D5FFE`, 69,102 bytes)
  - Gap Report: [`docs/F04_GAP_CHECK_REPORT.md`](file:///C:/GoldQuant2/docs/F04_GAP_CHECK_REPORT.md) (SHA-256: `B1F495B5A6D62B2BFA30A47684F089FF9D355C5B10A93C90A8476C5223DA0B89`, 16,503 bytes)
- **Current Project Governance Status:**
  - **Phase 3A:** **NOT APPROVED** (Implementation Freeze Maintained)
  - **Sub-Phase 3B:** **NOT AUTHORIZED**
  - **§11 Feasibility Spike:** **NOT EXECUTED / NOT AUTHORIZED**

---

## 1. Executive Summary

### 1.1 Remediation Objective
The F04 Windows TOCTOU Remediation initiative was established to resolve critical Time-of-Check to Time-of-Use (TOCTOU) filesystem race conditions identified in the Phase 3 Data Engine design on Windows NTFS/ReFS filesystems. 

On Windows, standard path-string lookups are susceptible to intermediate directory symlink and junction redirection attacks, hard-link poisoning, concurrent directory renames, and destination collisions during dataset publication. The F04 technical proposal replaces path-based open and rename operations with:
1. **Handle-Relative Component Traversal:** Sequential, anchor-pinned component traversal utilizing native `ntdll.dll` (`NtOpenFile`) with `FILE_OPEN_REPARSE_POINT` to pin every intermediate directory handle and inspect attributes prior to step-in.
2. **Pinned Directory Lease Protection:** Holding directory handles open without `FILE_SHARE_DELETE` to deny external directory renames during reading and publication (`ERROR_SHARING_VIOLATION`).
3. **Handle-Based Least-Privilege Publication:** Atomic-like dataset publication relative to a pinned destination directory handle using `SetFileInformationByHandle(FileRenameInfo)` with `ReplaceIfExists = FALSE` and minimal reconciled directory access rights (`0x001000A2`).
4. **Fail-Closed Diagnostic Discipline:** Strict separation of native NTSTATUS values from Win32 error codes, zero reliance on unverified collision mappings, and elimination of unverified kernel status field reads.

### 1.2 Purpose of this Decision Package
This package isolates the technical specifications, verified evidence, residual risk boundaries, and governance constraints into an actionable decision framework for the Project Owner. **Documentation acceptance of this package does not constitute implementation approval or Phase 3A authorization.**

---

## 2. Final Status of Technical Findings (Findings 1–10)

All ten technical findings identified during independent review have been rigorously remediated, audited, and reconciled across the proposal and gap-check report:

| Finding ID | Focus Area & Description | Evidence Basis | Recommendation / Status |
|:---|:---|:---|:---|
| **Finding 1** | **Replacement of Primary Reliance on `OBJ_DONT_REPARSE` with Component-by-Component Traversal**<br>Replaces undocumented open attributes with documented `FILE_OPEN_REPARSE_POINT` traversal without `FILE_DIRECTORY_FILE`. | **SPECIFIED / NOT VERIFIED** | **PASS — Design specification**<br>**NOT VERIFIED — Runtime security guarantee** |
| **Finding 2** | **Removal of `FILE_OPEN_FOR_BACKUP_INTENT` from Traversal**<br>Removes `FILE_OPEN_FOR_BACKUP_INTENT` (`0x00004000`) from directory and leaf `CreateOptions` to avoid `PRIVILEGE_NOT_HELD` (`0xC0000061`) for unprivileged callers. | **SPECIFIED** | **PASS** |
| **Finding 3** | **`SUBST` Handling, Canonical Path Containment & Volume Locality Limits**<br>Distinguishes fixed media (`DRIVE_FIXED`) from physical local hardware; documents `SUBST` as a trust-boundary limit. | **SPECIFIED / NOT VERIFIED** | **PASS — Design specification**<br>**NOT VERIFIED — Physical locality & runtime alias behavior** |
| **Finding 4** | **Hard-Link Protection, Transient Link Race Conditions & Residual Risks**<br>Distinguishes handle identity, content integrity (§13.4 hashing + `L-09`), and origin assurance (ACL isolation). | **SPECIFIED / DOCUMENTED** | **PASS WITH RESIDUAL RISK** |
| **Finding 5** | **Self-Contained 64-bit ABI Layout Verification & Separation of Evidence**<br>CPython 3.12.3 `win_amd64` executable script executed with exit code 0; 25/25 assertions verified. | **OBSERVED / DOCUMENTED** | **PASS** |
| **Finding 6** | **Destination Directory Publication Rights Least Privilege (`0x001000A2`)**<br>Reconciled access mask: `FILE_ADD_FILE \| FILE_READ_ATTRIBUTES \| FILE_TRAVERSE \| SYNCHRONIZE`. | **SPECIFIED / DOCUMENTED** | **PASS** |
| **Finding 7** | **Clean NTSTATUS vs. Win32 Error Separation, API Signatures & Destination-Collision Scoping**<br>Separates `ntdll` NTSTATUS from `k32` last-error private slot; fail-closed `StreamIOError` without premature collision mapping. | **DOCUMENTED / SPECIFIED / NOT VERIFIED** | **PASS — API separation & no-overwrite spec**<br>**NOT VERIFIED — Exact collision mapping** |
| **Finding 8** | **Publication Non-Atomicity Terminology & Interruption Vulnerability (`D-02`, `L-10`)**<br>Clarifies two-stage publication is non-atomic; first-rename boundary is irrevocable; zero automatic deletions. | **SPECIFIED / DOCUMENTED** | **PASS** |
| **Finding 9** | **Adversarial Test Outcomes Classification**<br>All 12 test cases (ADV-TOCTOU-01..12) formulated as formal hypotheses and classified as PLANNED / NOT EXECUTED. | **PLANNED (Not Executed)** | **PASS** |
| **Finding 10** | **Approval Sequencing & Standalone Pre-Approval Feasibility Activity**<br>Specifies isolated pre-approval spike protocol (§11); distinguishes protocol approval from execution authorization. | **SPECIFIED / NOT EXECUTED / NOT AUTHORIZED** | **PASS — Protocol design specification**<br>**NOT AUTHORIZED — Execution pending approval** |

*Note: Confirmed that Finding 11 does not exist in the project registry.*

---

## 3. Epistemic Classification: Evidence vs. Assumptions

To maintain strict scientific and security integrity, every technical claim is segregated by its verifiable basis:

```
+---------------------------------------------------------------------------------------------------------+
|                                    EPISTEMIC EVIDENCE CLASSIFICATION                                    |
+---------------------------------------------------------------------------------------------------------+
| [OBSERVED]   - Directly proven on host CPython 3.12.3 win_amd64 (e.g. 25 struct size/offset assertions).|
| [DOCUMENTED] - Guaranteed by published Microsoft Win32/NT specifications and MSDN contracts.           |
| [SPECIFIED]  - Architectural rules and constraints defined in the F04 proposal for Phase 3A compliance. |
| [NOT VERIFIED]- Kernel behaviors, runtime races, or hardware proofs not yet empirically executed on OS. |
+---------------------------------------------------------------------------------------------------------+
```

1. **OBSERVED:**
   - 64-bit structure sizes, alignments, and member offsets for `UNICODE_STRING` (16 bytes), `OBJECT_ATTRIBUTES` (48 bytes), `IO_STATUS_BLOCK` (16 bytes), `FILE_RENAME_INFO` (24 bytes), and `FILE_ID_INFO` (24 bytes) via `verify_abi.py` (Exit code 0).
2. **DOCUMENTED:**
   - `FILE_RENAME_INFO.ReplaceIfExists = FALSE` kernel rejection of destination overwrite.
   - `FILE_SHARE_READ` denying concurrent writers (`ERROR_SHARING_VIOLATION`).
   - Open directory handle without `FILE_SHARE_DELETE` denying directory rename/deletion.
   - ctypes `use_last_error=True` saving native `GetLastError()` to a C-level per-thread slot.
   - Sequential multi-file rename non-atomicity across crashes (`L-10`).
3. **SPECIFIED:**
   - Reconciled destination publication rights (`0x001000A2`).
   - Fresh per-call `IO_STATUS_BLOCK()` allocation requirement.
   - Immediate invocation of `check_rename_result()` following `SetFileInformationByHandle`.
   - Fail-closed mapping of all unverified rename failures to `StreamIOError` (`GQE-034`).
4. **NOT VERIFIED (Empirical Runtime Dependencies):**
   - Live Windows kernel behavior when opening intermediate directory junctions using `NtOpenFile` with `FILE_OPEN_REPARSE_POINT` without `FILE_DIRECTORY_FILE`.
   - The exact Win32 `GetLastError()` numeric code (`183` vs `80`) and NTSTATUS returned by `SetFileInformationByHandle` upon collision.
   - Physical local hardware volume provenance via `GetDriveTypeW == DRIVE_FIXED`.
   - Canonical path normalization behavior under session-local `SUBST` directory aliases.

---

## 4. Comprehensive Residual Risk Register

The Project Owner must evaluate and formally accept the following explicit residual risks and operational boundaries:

### RR-01: Native NT System Calls via `ctypes` in Core Engine
- **Description:** Core engine runtime will bind directly to `ntdll.dll` functions (`NtOpenFile`, `NtCreateFile`, `NtClose`) via standard library `ctypes`.
- **Mitigation:** Self-contained ABI layout verification (exit code 0); documented standard x64 calling conventions; strict argument typing (`argtypes`/`restype`).
- **Residual Risk:** Microsoft marks native NT APIs as subject to change across major OS releases without notice.

### RR-02: Local NTFS/ReFS Operational Restriction
- **Description:** GoldQuant v2.0 data engine will strictly reject FAT32, exFAT, and network SMB filesystems.
- **Mitigation:** Configured-drive bootstrap validates volume filesystem name is `"NTFS"` or `"ReFS"` and requires FileID / handle-relative capabilities.
- **Residual Risk:** Storage portability is restricted; running on unsupported filesystems fails closed immediately.

### RR-03: Fixed-Media Classification vs. Physical Local Hardware Locality
- **Description:** `GetDriveTypeW == DRIVE_FIXED` confirms fixed media, not physical silicon/spindle hardware attached to local buses.
- **Mitigation:** Configured-drive trust assumption; anchoring all relative walks to the validated root handle.
- **Residual Risk:** Loopback virtual disks (VHD/VHDX) and storage pool devices report `DRIVE_FIXED`. Pre-launch manipulation of session device tables remains out of scope.

### RR-04: Transient Hard Links & Same-Identity Process Limitation
- **Description:** Windows file sharing modes do not prevent external processes from creating hard links to open files. Point-in-time checks (`NumberOfLinks == 1` at open and finalize) cannot detect transient links added and removed mid-stream.
- **Mitigation:** Whole-file content integrity is guaranteed by mandatory §13.4 chunk SHA-256 re-hashing and `L-09` single-writer assumption. Filesystem ACL isolation prevents untrusted principals from accessing workspace folders.
- **Residual Risk:** ACLs isolate between distinct security principals; they cannot protect against malicious processes executing under the exact same Windows user/service identity.

### RR-05: Non-Atomic Two-Rename Publication Interruption (`L-10`)
- **Description:** Sequential rename of dataset payload (`D.partial` $\rightarrow$ `D`) followed by manifest (`manifest.partial` $\rightarrow$ `manifest`) is non-atomic. A host crash or power loss between renames leaves an unmanifested payload file.
- **Mitigation:** In accordance with `D-01` and `D-02`, the first-rename boundary is irrevocable. The engine is strictly prohibited from deleting surviving artifacts. Surviving files remain preserved as recovery evidence for manual Project Owner reconciliation.
- **Residual Risk:** Power-loss recovery requires manual administrator intervention; automatic promotion or deletion is forbidden.

---

## 5. Proposed §11 Feasibility Spike Specification

To resolve the circular dependency between requiring live Windows API evidence and granting Phase 3A approval, §11 proposes an isolated feasibility spike.

### 5.1 Proposed Scope & Boundaries
- **Isolated Scratch Location:** `docs/spikes/win_toctou_feasibility_spike.py`
- **Execution Target:** Target Windows workstation (CPython 3.12.3 win_amd64).
- **Target Inquiries:**
  1. *Reparse Traversal:* Does `NtOpenFile` with `FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT` successfully open a directory junction without traversing, allowing immediate reparse tag inspection?
  2. *Destination Collision:* Does `SetFileInformationByHandle` with `ReplaceIfExists = FALSE` reliably return error `183` or `80` without overwriting the target?
  3. *Directory Rename Lock:* Does holding a directory handle open with `FILE_SHARE_READ | FILE_SHARE_WRITE` (no `FILE_SHARE_DELETE`) reliably block external rename attempts with `ERROR_SHARING_VIOLATION`?
- **Strict Isolation Boundaries:**
  - Zero modifications to production source code.
  - Zero access to real market data, holdout data, brokers, or MT5.
  - Test operates strictly within an isolated temporary directory in `tempfile.gettempdir()`.
- **Current Status:** **SPECIFIED / NOT EXECUTED / NOT AUTHORIZED**. Requires explicit Project Owner authorization prior to creation or execution.

---

## 6. Project Owner Action & Decision Log

The Project Owner is requested to review the proposal and gap report, and record formal determinations below.

### Decision Request 1: Acceptance of F04 Documentation Specification
- **Subject:** Approval of `docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md` and `docs/F04_GAP_CHECK_REPORT.md` as the authoritative Phase 3 TOCTOU remediation design specification.
- **Determination:** `[  ] ACCEPTED    [  ] REJECTED    [  ] REVISE`
- **Conditions / Notes:** 

### Decision Request 2: Residual Risk Acceptance (RR-01 through RR-05)
- **RR-01 (`ctypes` `ntdll` binding):** `[  ] ACCEPTED    [  ] REJECTED`
- **RR-02 (Local NTFS/ReFS requirement):** `[  ] ACCEPTED    [  ] REJECTED`
- **RR-03 (Configured-drive trust assumption):** `[  ] ACCEPTED    [  ] REJECTED`
- **RR-04 (Same-identity ACL limitation):** `[  ] ACCEPTED    [  ] REJECTED`
- **RR-05 (Non-atomic dual rename recovery):** `[  ] ACCEPTED    [  ] REJECTED`
- **Conditions / Notes:**

### Decision Request 3: Authorization of Isolated §11 Feasibility Spike
- **Subject:** Authorization to create and execute `docs/spikes/win_toctou_feasibility_spike.py` under the strict isolation guardrails of §11.1.
- **Determination:** `[  ] AUTHORIZED    [  ] NOT AUTHORIZED`
- **Conditions / Scope Limits:**

### Decision Request 4: Phase 3A Production Implementation Approval
- **Subject:** Formal approval to lift the Phase 3A implementation freeze and begin coding Data Engine components.
- **Status Note:** *Must remain separate from documentation acceptance and spike authorization.*
- **Determination:** `[  ] APPROVED    [  ] NOT APPROVED (FROZEN)`
- **Conditions / Prerequisites:**

---

### Sign-off & Audit Record

- **Project Owner Signature / ID:** ______________________________________
- **Date of Decision:** ____________________
- **Authorized Execution Scope:** ______________________________________
- **Next Mandatory Checkpoint:** ______________________________________
