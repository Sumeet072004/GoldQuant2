# GoldQuant v2.0 — F04 TOCTOU Remediation Gap Check Report

**Status:** Technical validation and adversarial gap analysis of `docs/F04_WINDOWS_TOCTOU_REMEDIATION_PROPOSAL.md` against `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md`.  
**Review Mode:** Documentation-only governance pass.  
**Classification Taxonomy:** **PASS**, **PASS WITH RESIDUAL RISK**, **PARTIAL**, **FAIL**, **NOT VERIFIED**.

---

## 1. Compliance Matrix across Core Findings & Technical Specifications

| # | Review Finding / Issue Focus | Evidence Classification | Technical Verdict | Proposal Ref | Details & Evidence Evaluation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Replacement of Primary Reliance on `OBJ_DONT_REPARSE` with Component-by-Component Traversal**<br>Component-by-component handle-relative traversal using `FILE_OPEN_REPARSE_POINT`; omitting `FILE_DIRECTORY_FILE`; inspecting attributes; `OBJ_DONT_REPARSE` relegated to defense-in-depth/unverified. | **SPECIFIED** / **NOT VERIFIED** | **PASS — Design specification**<br>**NOT VERIFIED — Runtime security guarantee** | §2.1, §2.2 | The proposal specifies component-by-component handle-relative traversal, `FILE_OPEN_REPARSE_POINT`, and post-open reparse tag and directory attribute checks. `OBJ_DONT_REPARSE` (`0x00001000`) is relegated to optional defense-in-depth. **Verdict distinction:** Design specification is complete (**PASS — Design specification**), but target Windows runtime behavior under concurrent reparse-point manipulation has not been empirically validated on the target kernel (**NOT VERIFIED — Runtime security guarantee**). The primary TOCTOU security guarantee cannot be labeled PASS until empirically validated in the pre-approval feasibility spike (§11), which remains **NOT EXECUTED** and **NOT AUTHORIZED** pending Project Owner approval. |
| **2** | **Removal of `FILE_OPEN_FOR_BACKUP_INTENT` from Traversal**<br>Ensure unprivileged callers do not fail `PRIVILEGE_NOT_HELD` (`0xC0000061`). | **SPECIFIED** | **PASS** | §2.1 | `FILE_OPEN_FOR_BACKUP_INTENT` (`0x00004000`) has been completely removed from both directory and leaf `CreateOptions`. Normal application execution succeeds without `SeBackupPrivilege`. |
| **3** | **`SUBST` Handling, Canonical Path Containment & Volume Locality Limits**<br>Distinguish fixed media from physical local volume; document `SUBST` as trust-boundary limitation; resolve aliases via `GetFinalPathNameByHandleW`. | **SPECIFIED** / **NOT VERIFIED** | **PASS — Design specification**<br>**NOT VERIFIED — Physical locality & runtime alias behavior** | §2.3, §7 | The proposal specifies querying canonical paths for both `h_allowed_root` and `h_leaf` via `GetFinalPathNameByHandleW(h, FILE_NAME_NORMALIZED | VOLUME_NAME_DOS)` according to its documented contract for final-path normalization and enforcing trailing-separator component containment. **Locality & Trust Clarifications:** `GetDriveTypeW == DRIVE_FIXED` verifies fixed-media classification, **not** physical local hardware provenance. `SUBST` virtual drive letters and directory-backed aliases are documented as explicit **trust-boundary limitations**: Microsoft documentation does not explicitly guarantee specific `SUBST` resolution behavior, and exact behavior for session-local `SUBST` aliases has not been established by cited documentation or empirically validated on the target Windows build. The engine relies on the configured-drive trust assumption; pre-launch session device-table manipulation remains explicitly out of scope. Physical hardware locality verification and runtime `SUBST` alias resolution remain classified as **NOT VERIFIED**. |
| **4** | **Hard-Link Protection, Transient Link Race Conditions & Residual Risks**<br>Distinguish open-handle identity, whole-file content integrity (§13.4 chunk re-hashing + `L-09`), and file-origin assurance (directory ACL isolation). Point-in-time checks cannot catch transient links; ACLs cannot isolate same-identity processes. | **SPECIFIED** / **DOCUMENTED** | **PASS WITH RESIDUAL RISK** | §3.1, §3.2, §3.3 | Leaf handle pinning locks the file object and stream binding. Point-in-time checks (`NumberOfLinks == 1` via `FileStandardInfo` at open and close) cannot detect transient hard links created and deleted during processing. Content integrity is safeguarded by mandatory §13.4 chunk re-hashing and single-writer assumption (`L-09`). File-origin assurance relies on filesystem ACLs to prevent untrusted security principals from creating files in workspace directories; however, ACLs do **not** isolate malicious processes running under the same Windows user/security identity. This is classified as **PASS WITH RESIDUAL RISK** with explicit residual limitations. |
| **5** | **Self-Contained 64-bit ABI Layout Verification & Separation of Evidence**<br>Executable script; executed in CPython 3.12.3 `win_amd64` with exit code 0; 25/25 assertions verified; layout assertions distinguished from runtime APIs. | **OBSERVED** / **DOCUMENTED** | **PASS** | §6.1, §6.2, §6.3, §6.4 | Provided an entirely self-contained ctypes script defining all required structures. Executed directly in CPython 3.12.3 `win_amd64` (`verify_abi.py`, exit code 0) producing exactly 25 matching `PASS` lines. Struct sizes, alignments, and member offsets are classified **OBSERVED**. Native FFI prototypes are classified **DOCUMENTED**. Runtime kernel behavior and system calls remain classified **NOT VERIFIED**. |
| **6** | **Destination Directory Publication Rights Least Privilege (`0x001000A2`)**<br>Exact corrected access mask for `h_dest_dir`; remove `FILE_LIST_DIRECTORY` and `FILE_ADD_SUBDIRECTORY`; preserve source `DELETE`. | **SPECIFIED** / **DOCUMENTED** | **PASS** | §2.1, §4.2 | `h_dest_dir` access rights are strictly limited to `FILE_ADD_FILE` (`0x02`) \| `FILE_READ_ATTRIBUTES` (`0x80`) \| `FILE_TRAVERSE` (`0x20`) \| `SYNCHRONIZE` (`0x00100000`). Correct combined bitwise mask is verified as exactly `0x001000A2` with zero extraneous bits. `FILE_LIST_DIRECTORY` (`0x01`) and `FILE_ADD_SUBDIRECTORY` (`0x04`) are omitted. Source scratch handle requires `DELETE | SYNCHRONIZE`, `ReplaceIfExists = FALSE`, enforcing `D-01`, `D-02`, and the first-rename evidence boundary. |
| **7** | **Clean NTSTATUS vs. Win32 Error Separation, API Signatures & Destination-Collision Scoping**<br>Verify API return channels and signatures (`NtClose` has no `IO_STATUS_BLOCK`); distinguish HANDLE from BOOL APIs; scope destination-collision detection exclusively to `FileRenameInfo`; enforce fail-closed error mapping. | **DOCUMENTED** / **SPECIFIED** / **NOT VERIFIED** | **PASS — API return-channel & signature separation**<br>**PASS — No-overwrite behavior specified**<br>**NOT VERIFIED — Exact destination-collision error mapping**<br>**NOT VERIFIED — Runtime validation** | §4.2, §5.1, §5.2, §5.3 | **API Boundaries & Signatures:** Native NT system calls return signed 32-bit `NTSTATUS`. `NtOpenFile` and `NtCreateFile` populate an `IO_STATUS_BLOCK`, whereas `NtClose` takes only a `HANDLE` and returns `NTSTATUS` without an `IO_STATUS_BLOCK`. Dedicated status helpers ensure `iosb.Information` is never accessed or reported for `NtClose`. Win32 calls are cleanly separated: `CreateFileW` checks against `INVALID_HANDLE_VALUE`, while boolean functions check for `FALSE` and query `GetLastError()`. Error channels are strictly separated without cross-channel conflation (**PASS — API return-channel & signature separation**).<br>**Collision Scoping & No-Overwrite:** Destination-collision candidate handling is scoped exclusively to `SetFileInformationByHandle` with `FileRenameInfo` and `ReplaceIfExists = FALSE`; generic Win32 error checks do not classify errors as collisions (**PASS — No-overwrite behavior specified**).<br>**Collision Mapping & Runtime Behavior:** Win32 candidate collision codes (`183` vs `80`) are not confirmed as unique collision indicators and remain classified as **NOT VERIFIED — Exact destination-collision error mapping**. Target runtime behavior remains **NOT VERIFIED — Runtime validation**.<br>**Fail-Closed Behavior:** Diagnostic numeric codes are preserved in exception text. Any unclassified rename error fails closed as `StreamIOError` (`GQE-034`) without assuming successful rename, file overwrite, automatic deletion, or automatic promotion. |
| **8** | **Publication Non-Atomicity Terminology & Interruption Vulnerability (`D-02`, `L-10`)**<br>Clarify dataset-and-manifest publication is non-atomic; first-rename boundary is irrevocable; no automatic deletion/promotion. | **SPECIFIED** / **DOCUMENTED** | **PASS** | §4.2 (Items 4–6) | Clarified that publication across dataset and manifest files consists of two sequential renames and is **not an atomic multi-file transaction** (`L-10`). A crash between the first and second rename leaves a published dataset payload without its final manifest. In accordance with `D-01` and `D-02`, the first-rename boundary is irrevocable: the engine is strictly forbidden from deleting surviving artifacts, quarantine reconciliation does not automatically resolve interrupted publications, and artifacts remain frozen as recovery evidence. |
| **9** | **Adversarial Test Outcomes Classification**<br>Formulate test cases as empirical hypotheses; mark all 12 cases as PLANNED / NOT EXECUTED. | **PLANNED** (Not Executed) | **PASS** | §8 (ADV-TOCTOU-01..12) | All 12 adversarial test cases (ADV-TOCTOU-01 through ADV-TOCTOU-12) are classified as **PLANNED (Not Executed)** to respect documentation-only review boundaries. Expected behaviors are documented as formal test hypotheses. |
| **10** | **Approval Sequencing & Standalone Pre-Approval Feasibility Activity**<br>Resolve circular dependency between Phase 3A approval and Windows API validation via an isolated pre-approval spike protocol. | **SPECIFIED / NOT EXECUTED / NOT AUTHORIZED** | **PASS — Protocol design specification**<br>**NOT AUTHORIZED — Execution pending Project Owner approval** | §11, §11.1 | Outlines a standalone pre-approval feasibility spike protocol (§11), specifying the proposed scope, isolation requirements, empirical evidence requirements, and execution procedure for a possible future spike (testing component-by-component `FILE_OPEN_REPARSE_POINT` traversal, `SetFileInformationByHandle` collision codes, and directory rename locking in isolation). **Authorization Distinction:** Documenting and approving the protocol specification does **not** grant authorization to execute the spike. The feasibility spike is classified as **SPECIFIED / NOT EXECUTED / NOT AUTHORIZED**; executing any test or script requires separate, explicit Project Owner authorization. Phase 3A production implementation remains strictly unauthorized. |

---

## 2. ABI Verification Script Execution Evidence

- **Script Location:** `verify_abi.py` (executed via CPython 3.12.3 win_amd64)
- **Exit Code:** `0`
- **Output:**
```
PASS: UNICODE_STRING size == 16
PASS: UNICODE_STRING align == 8
PASS: UNICODE_STRING.Length offset == 0
PASS: UNICODE_STRING.MaximumLength offset == 2
PASS: UNICODE_STRING.Buffer offset == 8
PASS: OBJECT_ATTRIBUTES size == 48
PASS: OBJECT_ATTRIBUTES align == 8
PASS: OBJECT_ATTRIBUTES.Length offset == 0
PASS: OBJECT_ATTRIBUTES.RootDirectory offset == 8
PASS: OBJECT_ATTRIBUTES.ObjectName offset == 16
PASS: OBJECT_ATTRIBUTES.Attributes offset == 24
PASS: OBJECT_ATTRIBUTES.SecurityDescriptor offset == 32
PASS: OBJECT_ATTRIBUTES.SecurityQualityOfService offset == 40
PASS: IO_STATUS_BLOCK size == 16
PASS: IO_STATUS_BLOCK align == 8
PASS: IO_STATUS_BLOCK Information offset == 8
PASS: FILE_RENAME_INFO size == 24
PASS: FILE_RENAME_INFO align == 8
PASS: FILE_RENAME_INFO.RootDirectory offset == 8
PASS: FILE_RENAME_INFO.FileNameLength offset == 16
PASS: FILE_RENAME_INFO.FileName offset == 20
PASS: FILE_ID_INFO size == 24
PASS: FILE_ID_INFO align == 8
PASS: FILE_ID_INFO.VolumeSerialNumber offset == 0
PASS: FILE_ID_INFO.FileId offset == 8
Total assertions: 25
```
- **Scope of Evidence:** This test verifies only the 64-bit in-memory layout, size, alignment, and field offsets of the ctypes structures (**OBSERVED**). It does **not** validate runtime API calling conventions, live dynamic linking, or kernel behavior.

---

## 3. Governance & Systemic Guardrails Validation

| Check | Focus Area | Assessment | Details |
| :--- | :--- | :--- | :--- |
| **G-01** | Verified Guarantees vs. Threat Model Boundaries | **DOCUMENTED** | §9 explicitly restricts anti-TOCTOU guarantees to unprivileged local filesystem manipulation. Raw disk sector modifications, kernel compromises, hardware power loss (`L-10`), Administrator/SYSTEM tampering, and malicious processes executing under the exact same user identity remain explicit residual risks. |
| **G-02** | Core Architecture Preservation (`D-01`, `D-02`, `L-09`, `L-10`) | **PASS** | Ingestion source raw data files are opened read-only and never deleted (`D-01`); consumer commit uses handle-based sequential renames with no-overwrite (`D-02`); single-writer pipeline semantics are preserved (`L-09`); dual-rename crash vulnerability is bounded by manual quarantine recovery, acknowledging that multi-file renames are non-atomic (`L-10`). |
| **G-03** | Technical Scope & Production Authorization Boundaries | **PASS** | No Python implementation files, test scripts, or harness files were created or modified in the repository. `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md` and Phase 1/2 governance artifacts remain untouched. Phase 3A and Sub-Phase 3B remain **NOT AUTHORIZED**. |
| **G-04** | Owner Risk Acceptance Assessment | **PENDING** | Technical design is ready for review, but Project Owner formal risk acceptance is still pending for runtime `ctypes` `ntdll` binding, local NTFS/ReFS requirement, point-in-time hard-link residual risk, and same-identity ACL limitation. |

---

## 4. Residual Risks & Outstanding Decisions for Project Owner

1. **Empirical Validation of Native Kernel Behaviors (NOT VERIFIED)**:
   - Kernel behavior of `SetFileInformationByHandle` collision reporting (`ERROR_FILE_EXISTS` vs `ERROR_ALREADY_EXISTS`) and intermediate component traversal via `FILE_OPEN_REPARSE_POINT` without `FILE_DIRECTORY_FILE` are specified and documented, but remain classified **NOT VERIFIED** until executed in the §11 pre-approval feasibility spike.
2. **Fixed-Media Classification vs. Physical Locality Verification (NOT VERIFIED)**:
   - `GetDriveTypeW == DRIVE_FIXED` verifies fixed-media classification, not physical local hardware storage. Virtual disks (VHD/VHDX) and loopback storage report `DRIVE_FIXED`. Physical locality verification is classified as **NOT VERIFIED**. The design operates under the configured-drive trust assumption; pre-launch session device-table manipulation remains explicitly out of scope.
3. **`SUBST` Virtual Drive Aliases as Trust-Boundary Limitation (NOT VERIFIED)**:
   - While `GetFinalPathNameByHandleW` is specified to resolve virtual drive aliases, the runtime behavior of `SUBST` under non-standard namespace configurations has not been empirically validated and remains an unverified assumption (**NOT VERIFIED**).
4. **Transient Hard Links & Same-Identity Process Limitation (PASS WITH RESIDUAL RISK)**:
   - Point-in-time link count checks (`NumberOfLinks == 1`) verify link count at open and close. Any transient link introduced and removed during open reading cannot be prevented by Windows file-sharing modes alone.
   - Filesystem ACL isolation prevents untrusted security principals from creating links, but cannot protect against malicious processes running under the same Windows user/service account identity.
   - Protection against content tampering relies on mandatory §13.4 chunk re-hashing and the single-writer assumption (`L-09`).
5. **Publication Non-Atomicity (`L-10`)**:
   - The sequential two-rename commit protocol (`D.partial` $\rightarrow$ `D`, then `manifest.partial` $\rightarrow$ `manifest`) is non-atomic. A host or engine crash between renames leaves an unmanifested payload file. Automatic promotion or deletion is prohibited; manual Project Owner quarantine reconciliation is required.
6. **Action Required**:
   - Project Owner review and formal risk acceptance of F04 proposal and gap check report.
   - Project Owner review of proposed §11 feasibility spike protocol specification (separate explicit authorization required prior to executing any spike or lifting the Phase 3A implementation freeze).
