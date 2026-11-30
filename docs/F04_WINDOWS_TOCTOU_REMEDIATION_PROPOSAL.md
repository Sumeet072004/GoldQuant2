# GoldQuant v2.0 — F04 Windows Filesystem TOCTOU Security Remediation Proposal

**Document Status:** Design-Only Security Proposal (Not Technically Approved — Engineering Review Draft)  
**Target Reference:** `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md` (§26, `REV23-F04`, §17.2 `GQE-060`)  
**Scope:** Architecture and technical specification for Windows-native handle-based path resolution, configured-drive anchor bootstrap, component-by-component reparse-suppressed directory traversal, leaf handle transfer mechanics, hard-link security boundaries, handle-based two-stage publication, canonical path comparison containment, pre-approval feasibility protocol, and 64-bit ctypes ABI requirements. Does **not** modify Revision 23, frozen governance documents, or application code. Does **not** authorize Phase 3A implementation or Sub-Phase 3B.

---

## 1. Root Cause Analysis & Flaw Mechanics

### 1.1 The `realpath()`-then-`open()` TOCTOU Flaw
In Revision 23 §26, path containment relies on standard CPython string canonicalization and lexical validation:
1. Lexical checks (`\\?\`, Alternate Data Streams `:`).
2. Canonicalization via `os.path.normcase(os.path.realpath(path))`.
3. Prefix/containment checks (`os.path.commonpath([allowed_root, realpath]) == allowed_root`).
4. Forbidden component checks (`data/real`, `holdout`, 8.3 short-name aliases).
5. Opening the file with standard CPython `open(path, 'rb')`.

**Vulnerability:** Between step 2 (`os.path.realpath`) and step 5 (`open`), execution yields to the OS scheduler. A concurrent local unprivileged or compromised process sharing the workspace volume can:
- Replace any intermediate directory with an NTFS junction or directory symlink pointing to forbidden areas (`data/real/`, `holdout/`, or system volumes).
- Replace the leaf file itself with a symbolic link or junction to sensitive files.
- Rename intermediate directories or manipulate 8.3 short-name aliases.

Because standard CPython `open()` (which wraps C runtime `fopen` / Win32 `CreateFileW` without reparse-point suppression flags) automatically resolves junctions and symbolic links across all intermediate components and the leaf target, the file descriptor opened in step 5 does **not** necessarily correspond to the path verified in step 2.

### 1.2 Inadequacy of Naive `FILE_FLAG_OPEN_REPARSE_POINT` on Leaf Open
Opening only the leaf target with `CreateFileW(..., FILE_FLAG_OPEN_REPARSE_POINT, ...)` prevents following a reparse point on the final component. However, **it provides zero protection for intermediate directory components**. If `C:\GoldQuant2\data\synthetic\bars\test.bin` has `bars` replaced with an NTFS junction pointing to `C:\GoldQuant2\data\real\bars`, opening `test.bin` with `FILE_FLAG_OPEN_REPARSE_POINT` still traverses the junction at `bars` and opens the real data file.

---

## 2. Revised Component-by-Component Handle-Relative Traversal Architecture

To eliminate reliance on unverified flags like `OBJ_DONT_REPARSE`, the primary traversal architecture uses **strict component-by-component, handle-relative traversal with `FILE_OPEN_REPARSE_POINT`**:

```
+---------------------------------------------------------------------------------------------------------+
|                               SECURE HANDLE-RELATIVE TRAVERSAL PIPELINE                                 |
+---------------------------------------------------------------------------------------------------------+
  1. Configured-Drive Anchor Bootstrap:
     -> Parse absolute path into Configured-Drive Root (e.g. "C:\") and relative tokens.
     -> Verify Volume Locality & Filesystem Type:
        * GetDriveTypeW(drive_root) == DRIVE_FIXED (identifies fixed drive category; see §2.3 limitations).
        * GetVolumeInformationByHandleW on opened root confirms lpFileSystemNameBuffer is "NTFS" or "ReFS".
     -> Open Configured-Drive Root directly:
        CreateFileW(drive_root, FILE_READ_ATTRIBUTES | FILE_TRAVERSE | SYNCHRONIZE,
                    FILE_SHARE_READ | FILE_SHARE_WRITE, OPEN_EXISTING,
                    FILE_FLAG_BACKUP_SEMANTICS | FILE_FLAG_OPEN_REPARSE_POINT)
     -> Query 64-bit Volume Serial Number (GetFileInformationByHandleEx: FileIdInfo).
     -> KEEP CONFIGURED-DRIVE HANDLE OPEN.

  2. Sequential Ancestor Walk from Drive Root to Allowed Root:
     -> Walk each ancestor directory segment (e.g. "C:\" -> "GoldQuant2"):
        * NtOpenFile with RootDirectory = h_parent,
          DesiredAccess = FILE_READ_ATTRIBUTES | FILE_TRAVERSE | SYNCHRONIZE,
          OpenOptions = FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT.
          (Note: FILE_DIRECTORY_FILE and FILE_OPEN_FOR_BACKUP_INTENT are explicitly omitted).
        * Query FileAttributeTagInfo on h_child:
          If (FileAttributes & FILE_ATTRIBUTE_REPARSE_POINT) -> FAIL CLOSED with ForbiddenPathError (GQE-060).
        * Query FileStandardInfo on h_child:
          If (Directory == FALSE) -> FAIL CLOSED with ForbiddenPathError (GQE-060).
        * Verify component resides on the identical 64-bit volume serial number.
        * Hold intermediate handles open with FILE_SHARE_READ | FILE_SHARE_WRITE (no FILE_SHARE_DELETE).
     -> Result: Verified, pinned handle to allowed_root (e.g. "C:\GoldQuant2").

  3. Mandatory Handle-Relative Walk to Leaf Directory:
     For each relative segment S below allowed_root (lexically sanitized, no "..", no ADS, no 8.3 aliases):
       -> Open child relative to active parent directory handle:
          NtOpenFile(&h_child,
                     FILE_READ_ATTRIBUTES | FILE_TRAVERSE | SYNCHRONIZE,
                     &ObjectAttributes{ RootDirectory = h_parent, ObjectName = &UNICODE_STRING(S), Attributes = OBJ_CASE_INSENSITIVE },
                     &IoStatusBlock,
                     FILE_SHARE_READ | FILE_SHARE_WRITE,
                     FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT)
       -> Query FileAttributeTagInfo:
          If (FileAttributes & FILE_ATTRIBUTE_REPARSE_POINT) -> FAIL CLOSED with ForbiddenPathError (GQE-060).
       -> Query FileStandardInfo:
          If (Directory == FALSE) -> FAIL CLOSED with ForbiddenPathError (GQE-060).
       -> Verify 64-bit Volume Serial Number matches anchor volume.
       -> ONLY VERIFIED ORDINARY DIRECTORIES ARE USED AS SUBSEQUENT RootDirectory HANDLES.
       -> Advance: h_parent = h_child; repeat until leaf parent directory.

  4. Leaf File Acquisition & Transfer Mechanics:
     -> Open leaf relative to leaf parent directory handle:
        NtCreateFile/NtOpenFile with FILE_NON_DIRECTORY_FILE | FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT.
        * DesiredAccess (Reader): SYNCHRONIZE | FILE_READ_DATA | FILE_READ_ATTRIBUTES
        * DesiredAccess (Sink Scratch): SYNCHRONIZE | FILE_GENERIC_READ | FILE_GENERIC_WRITE | DELETE
        * ShareAccess: FILE_SHARE_READ (reader) or 0 (sink exclusive).
     -> Reparse Check: Query FileAttributeTagInfo on leaf handle. If (FileAttributes & FILE_ATTRIBUTE_REPARSE_POINT) -> FAIL CLOSED (GQE-060).
     -> Link Count Check: Query FileStandardInfo. If (NumberOfLinks > 1) -> FAIL CLOSED (GQE-060).
     -> Canonical Path Comparison Containment (§7):
        Compare canonical final paths from pinned allowed_root and leaf handles via GetFinalPathNameByHandleW.
        Ensure leaf path strictly resides within allowed_root directory tree across component boundaries.
     -> Transfer OS Handle to CPython:
        * On any validation error prior to transfer: CloseHandle(h_leaf), close directory handles, fail closed.
        * fd = _open_osfhandle(h_leaf, os.O_RDONLY | os.O_BINARY)
        * stream = io.FileIO(fd, mode='rb', closefd=True)
+---------------------------------------------------------------------------------------------------------+
```

### 2.1 Reconciled Operation-to-Access-Rights Mapping Table
Every handle operation is explicitly audited and reconciled against least-privilege access rights:

| Handle Role / Operation | Target Object | Win32 / Native API Invoked | Reconciled Access Rights (`DesiredAccess`) | Technical Justification |
| :--- | :--- | :--- | :--- | :--- |
| **Drive Anchor Open** | Volume/Drive Root | `CreateFileW` | `FILE_READ_ATTRIBUTES \| FILE_TRAVERSE \| SYNCHRONIZE` | `FILE_READ_ATTRIBUTES` queries volume serial; `FILE_TRAVERSE` allows root directory to serve as `RootDirectory` for child walks; `SYNCHRONIZE` enables synchronous operations. |
| **Intermediate Directory Walk** | Ancestor / Intermediate Directory | `NtOpenFile` | `FILE_READ_ATTRIBUTES \| FILE_TRAVERSE \| SYNCHRONIZE` | `FILE_READ_ATTRIBUTES` queries `FileAttributeTagInfo` and `FileStandardInfo`; `FILE_TRAVERSE` allows directory to serve as `RootDirectory` for child `NtOpenFile` calls. |
| **Destination Directory Publication (`h_dest_dir`)** | Output Directory | `NtOpenFile` / `CreateFileW` | `FILE_ADD_FILE \| FILE_READ_ATTRIBUTES \| FILE_TRAVERSE \| SYNCHRONIZE` (`0x001000A2`) | `FILE_ADD_FILE` (`0x02`) creates destination file entries during relative rename; `FILE_READ_ATTRIBUTES` (`0x80`) validates attributes; `FILE_TRAVERSE` (`0x20`) allows relative lookups; `SYNCHRONIZE` (`0x00100000`) enables synchronous I/O. Combined mask = `0x001000A2`. Least-privilege: `FILE_ADD_SUBDIRECTORY` and `FILE_LIST_DIRECTORY` are explicitly omitted. |
| **Reader Leaf Acquisition** | Input Data / Manifest File | `NtOpenFile` | `FILE_READ_DATA \| FILE_READ_ATTRIBUTES \| SYNCHRONIZE` | `FILE_READ_DATA` reads byte stream; `FILE_READ_ATTRIBUTES` queries `FileAttributeTagInfo`, `FileStandardInfo`, and `FileIdInfo`; `SYNCHRONIZE` enables MSVCRT `_open_osfhandle` synchronous I/O. |
| **Sink Leaf Scratch Creation** | Output `.partial` Scratch File | `NtCreateFile` | `SYNCHRONIZE \| FILE_GENERIC_READ \| FILE_GENERIC_WRITE \| DELETE` | `FILE_GENERIC_WRITE` writes data; `DELETE` is mandatory for Windows kernel to permit subsequent `SetFileInformationByHandle(FileRenameInfo)`. |

### 2.2 Component-by-Component `FILE_OPEN_REPARSE_POINT` Design & Limitations
1. **Primary Traversal Mechanism:**
   - Instead of relying on `OBJ_DONT_REPARSE` (which is kept as an optional, unverified enhancement), intermediate directory traversal uses **documented `FILE_OPEN_REPARSE_POINT` with `OpenOptions` compatibility**:
     - `OpenOptions = FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT`.
     - `FILE_DIRECTORY_FILE` is explicitly **omitted** from intermediate traversal calls to avoid undocumented compatibility conflicts with `FILE_OPEN_REPARSE_POINT`.
     - `FILE_OPEN_FOR_BACKUP_INTENT` is explicitly **omitted** from ordinary traversal.
   - When a child component $S$ is opened relative to $h_{parent}$, `FILE_OPEN_REPARSE_POINT` ensures that if $S$ is a junction or directory symlink, the kernel does **not** follow the reparse point to the target directory. It opens the reparse point itself.
   - Immediately upon acquiring $h_{child}$, the engine queries:
     1. `FileAttributeTagInformation`: If `FileAttributes & FILE_ATTRIBUTE_REPARSE_POINT` is true, traversal **fails closed** immediately with `ForbiddenPathError` (`GQE-060`).
     2. `FileStandardInformation`: If `Directory == FALSE` (i.e. child is a file, not a directory), traversal **fails closed** with `ForbiddenPathError` (`GQE-060`).
   - **Only verified, ordinary, non-reparse directories are ever used as subsequent `RootDirectory` handles.**
2. **Exact Limitations:**
   - Opening a reparse point with `FILE_OPEN_REPARSE_POINT` requires `FILE_READ_ATTRIBUTES`. If an unprivileged user created a reparse point without read-attribute permissions, `NtOpenFile` fails with `STATUS_ACCESS_DENIED`, failing closed safely.
   - `OBJ_DONT_REPARSE` (`0x00001000`) remains an optional, unverified attribute mask (`Attributes = OBJ_CASE_INSENSITIVE | OBJ_DONT_REPARSE = 0x00001040`). It is **not** a security dependency of this design.

### 2.3 Configured-Drive Anchor Bootstrap, Fixed-Media Classification & Physical Locality Limits
1. **Configured-Drive Anchor vs. Physical Volume Root:**
   - A Windows drive letter (e.g. `C:`) is a symbolic link residing within an object directory namespace (global `\GLOBAL??\C:` or session-local `\Sessions\0\DosDevices\<LUID>\C:`).
   - A drive letter alone does **not** cryptographically authenticate a physical volume or guarantee hardware provenance.
2. **Fixed-Media Classification vs. Physical-Local-Volume Verification:**
   - Microsoft documentation for `GetDriveTypeW` defines `DRIVE_FIXED` as identifying fixed media (e.g., hard disks, flash memory drives, non-removable media), in contrast to `DRIVE_REMOVABLE`, `DRIVE_CDROM`, `DRIVE_REMOTE`, or `DRIVE_RAMDISK`.
   - **`GetDriveTypeW == DRIVE_FIXED` does NOT prove a physical local disk.** It does not differentiate physical hardware storage from virtual disk images (VHD/VHDX), loopback devices, storage spaces, or certain virtualized block devices.
   - If strict *physical locality* (i.e. cryptographic or hardware proof that storage is physically attached local silicon/spindle) is a mandatory security requirement, it is **NOT VERIFIED**: Windows Win32 API does not provide a lightweight, unprivileged user-mode API to authenticate physical hardware locality without device-level or IOCTL queries (`IOCTL_STORAGE_QUERY_PROPERTY`), which are driver-dependent and unverified.
3. **`SUBST` and Virtual Drive Aliases as Trust-Boundary Limitations:**
   - The command `subst X: C:\path` creates a session-local MS-DOS device name alias associating a virtual drive letter with an arbitrary directory path.
   - A `SUBST` drive root `X:\` is a virtual directory-backed alias, **not a volume root**.
   - `SUBST` and equivalent virtual drive aliases represent an explicit **trust-boundary limitation**: the engine relies on `GetFinalPathNameByHandleW` to resolve handle paths to their underlying volume namespace, but the exact behavior of `SUBST` under conflicting namespace redirections or unprivileged manipulation is an unverified assumption.
4. **Bootstrap Reality & Explicit Trust Assumptions:**
   - The bootstrap relies on a **configured-drive trust assumption**: the engine assumes that at startup, the path configured in `project_root` (e.g. `C:\GoldQuant2`) points to the legitimate volume intended by the Project Owner.
   - The engine validates properties of the opened handle: it checks `GetDriveTypeW == DRIVE_FIXED` (confirming fixed media classification), verifies the filesystem name is `"NTFS"` or `"ReFS"`, captures the 64-bit `VolumeSerialNumber`, and anchors all subsequent relative walks to that specific opened handle.
   - **Pre-Launch Session Device-Table Manipulation Out of Scope:** Protection against an adversary who manipulated session-local device tables, drive mappings, or DOS device symlinks prior to engine launch is explicitly **out of scope** and not claimed.

---

## 3. Dedicated Hard-Link & Concurrent Mutation Analysis

### 3.1 Hard-Link Threat Mechanics & Microsoft Documentation
In Windows NTFS, hard links (`FILE_LINK_INFORMATION` / `CreateHardLinkW`) create multiple directory entries pointing to the same underlying MFT record on a volume.
- **Access Rights for Link Creation:** Authoritative Microsoft documentation for `FILE_LINK_INFORMATION` states:
  > *"No specific access rights are required to create a hard link to an existing file."*
  Creating a hard link requires write access (`FILE_ADD_FILE`) to the *target directory* where the new link is placed, but does **not** require write access to the file itself.
- **Correction of Unsupported Sharing Claim:** Opening an existing file with `GENERIC_READ` and `FILE_SHARE_READ` does **not** universally prevent an external process from creating a hard link to that file. An unprivileged process with write permissions in *any* directory on the same volume can create a hard link to the file, even while the file is held open with `FILE_SHARE_READ`.

### 3.2 Hard-Link Security Boundaries: Distinguishing Identity, Content & Origin
To prevent overstating hard-link protections, the proposal strictly distinguishes three distinct concepts:
1. **File-Handle Identity Invariance:**
   - When a hard link is added to or removed from a file, Windows updates the file's MFT record metadata (link count increments/decrements, directory indices update).
   - However, adding or removing a directory entry does **not** detach an open handle from its underlying file object or alter the data stream bytes referenced by that handle.
   - Pinned leaf handles preserve **open-handle file-object identity**.
2. **Point-in-Time Link-Count Checks & Transient Race Conditions:**
   - Pre-read check: Queries `NumberOfLinks` immediately after leaf handle acquisition. If `NumberOfLinks != 1`, the file is already multi-linked; engine fails closed with `ForbiddenPathError` (`GQE-060`).
   - Finalize check: Queries `NumberOfLinks` at `reader.finalize()`. If `NumberOfLinks != 1`, a link was added during the run; engine raises `DatasetCorruptionError` (`GQE-032`) and quarantines the file.
   - **Explicit Transient Race Disclosure:** Point-in-time checks establish link count only at those specific moments. They do **not** prevent or detect a transient attack where an external process adds a hard link and removes it between the pre-read and finalize checks.
3. **File-Origin Assurance & Directory ACL Isolation:**
   - Preventing unauthorized hard-link creation relies on **filesystem ACL isolation**: workspace directories (e.g. `data/synthetic/`) must have restrictive ACLs that prevent untrusted security principals from obtaining `FILE_ADD_FILE` permissions within workspace directory trees.
   - **Crucial Threat-Model Boundary:** Standard Windows filesystem ACLs isolate across distinct security principals (users/service accounts). ACLs do **not** isolate malicious processes executing under the exact same Windows user/security identity as GoldQuant. If same-identity untrusted processes reside within the threat model, this remains an **unresolved residual limitation** that cannot be mitigated by NTFS permissions or handle pinning alone.
4. **Content Integrity Guarantee:**
   - Pinned handles and link-count checks do **not** guarantee immutable file content.
   - Whole-file content integrity is guaranteed strictly by §13.4 verify-then-read chunk table SHA-256 re-hashing and the single-writer assumption (`L-09`).
   - **Review Status:** Evaluated as **PASS WITH RESIDUAL RISK**.

### 3.3 Directory Rename Protection: Honest Capabilities & Limitations
Holding an open directory handle without `FILE_SHARE_DELETE` provides specific, but not universal, rename protection:
1. **Direct Rename Prevention:** Windows NTFS refuses any request to rename or delete a directory if an open handle to that exact directory exists without `FILE_SHARE_DELETE` (`STATUS_CANNOT_DELETE` / `ERROR_SHARING_VIOLATION`).
2. **Ancestor Renames with Pre-Existing Handles:** If an external process opened an ancestor directory prior to the engine's bootstrap with `FILE_SHARE_DELETE` or `FILE_SHARE_WRITE`, or if an external process has permissions to rename an unpinned ancestor above the volume root, the directory tree could shift.
3. **Sharing Compatibility Limits:** If an external legitimate process already holds a directory handle with incompatible sharing, the engine's attempt to open without `FILE_SHARE_DELETE` will fail with `StreamIOError` (`GQE-034`), failing closed safely.
4. **Residual Boundary:** Pinned handles guarantee that the engine reads from the physical directory it opened; however, universal immunity against arbitrary parent-directory renaming by high-privileged actors is **not claimed**.

### 3.4 Sharing Compatibility, Pre-Existing Handles & Writable Mapped Sections
Windows file sharing compatibility rules are strictly **bidirectional** across all open handles and file mapping sections:

1. **Documented Windows Sharing Contract:**
   - Under Microsoft's documented `CreateFile` sharing contract, sharing modes specify the access rights that an opener grants to subsequent openers.
   - Every file open request is evaluated against all existing open handles:
     - The requested `dwDesiredAccess` must be granted by every existing handle's `dwShareMode`.
     - The requested `dwShareMode` must grant every existing handle's `dwDesiredAccess`.
2. **Ordinary Pre-Existing Handles:**
   - If an existing handle holds write access (`GENERIC_WRITE`), and the engine reader opens with `dwShareMode = FILE_SHARE_READ` (without `FILE_SHARE_WRITE`), the engine's open is **denied by Windows with `ERROR_SHARING_VIOLATION` (`0x20` / `STATUS_SHARING_VIOLATION`)**.
   - Ordinary pre-existing writable handles cannot silently coexist with an engine reader that shares only read access.
3. **Memory-Mapped File Sections:**
   - Under Microsoft's documented sharing rules for `CreateFileMappingW` and `CreateFileW`, creating a writable file mapping section (`PAGE_READWRITE`) acquires write access permissions on the underlying file object.
   - When an application attempts to open a file with `CreateFileW` specifying `dwShareMode = FILE_SHARE_READ` (denying write sharing), and an active writable file mapping exists for that file, Windows rejects the open request with `ERROR_SHARING_VIOLATION`.
   - Therefore, under documented Windows sharing behavior, a writable mapped section cannot silently coexist with an engine reader opening with `FILE_SHARE_READ`.
4. **Honest Defense Summary:**
   - The engine reader's `FILE_SHARE_READ` mode causes Windows to reject both ordinary concurrent writers and pre-existing writable mapped sections with `ERROR_SHARING_VIOLATION`.
   - Regardless, as defense-in-depth, §13.4 chunk table re-verification catches any mid-stream mutation, and `L-09` single-writer discipline is maintained.

---

## 4. Leaf Handle Transfer & Output Publication Mechanics

### 4.1 Leaf Handle Rights, Synchronous I/O & `_open_osfhandle` Ownership
Transferring an OS `HANDLE` to CPython `io.FileIO` via the MSVCRT runtime imposes strict access right and synchronization requirements:
1. **Required Native Open Options & Access Rights:**
   - MSVCRT `_open_osfhandle(intptr_t osfhandle, int flags)` and CPython `io.FileIO` require synchronous handle operations.
   - Therefore, `NtOpenFile` / `NtCreateFile` must include **`FILE_SYNCHRONOUS_IO_NONALERT`** (or `FILE_SYNCHRONOUS_IO_ALERT`) in `OpenOptions`/`CreateOptions`.
   - Native `DesiredAccess` mask must include **`SYNCHRONIZE`** in addition to `FILE_READ_DATA` (for readers) or `FILE_GENERIC_WRITE` (for sinks). Opening without `SYNCHRONIZE` when synchronous options are specified fails with `STATUS_INVALID_PARAMETER` (`0xC000000D`).
2. **Handle Ownership & Cleanup Discipline:**
   - Before `_open_osfhandle`: If any validation check (reparse query, link count, canonical path check) fails, the engine must explicitly call `CloseHandle(h_leaf)` (or `NtClose(h_leaf)`) and close all pinned directory handles before raising an exception.
   - After `_open_osfhandle`: MSVCRT associates the OS handle with a C runtime file descriptor `fd`. When wrapped in `io.FileIO(fd, mode='rb', closefd=True)`, ownership transfers to the Python stream object. Calling `stream.close()` automatically invokes C runtime `_close(fd)`, which closes the underlying Windows OS handle. The engine must **not** call `CloseHandle` on transferred handles.

### 4.2 Handle-Based Output Publication & Publication Least Privilege
Output publication operates strictly through verified directory handles while fully preserving `D-02`, no-overwrite semantics, two-stage publication sequencing, and the first-rename evidence boundary. Publication across both dataset and manifest files is **not** an atomic multi-file transaction (`L-10`).

1. **Reconciled Destination Directory Access Rights (`h_dest_dir`):**
   - Least privilege analysis: Creating a file entry during a handle-relative rename requires `FILE_ADD_FILE` (`0x00000002`). `FILE_ADD_SUBDIRECTORY` (`0x00000004`) and `FILE_LIST_DIRECTORY` (`0x00000001`) are explicitly **omitted** as GoldQuant publication only creates regular files and does not enumerate directory contents.
   - Reconciled rights for `h_dest_dir` (matching §2.1):
     `DesiredAccess = FILE_ADD_FILE | FILE_READ_ATTRIBUTES | FILE_TRAVERSE | SYNCHRONIZE` (`0x001000A2`)
     - `FILE_ADD_FILE = 0x00000002`
     - `FILE_READ_ATTRIBUTES = 0x00000080`
     - `FILE_TRAVERSE = 0x00000020`
     - `SYNCHRONIZE = 0x00100000`
     - Combined mask: `0x001000A2` (verified exact bitwise OR, with no extraneous bits).
     `ShareAccess = FILE_SHARE_READ | FILE_SHARE_WRITE` (no `FILE_SHARE_DELETE`).
   - Holding `h_dest_dir` without `FILE_SHARE_DELETE` prevents external actors from deleting or renaming the destination directory during publication.
2. **Source File Handle Rights for Rename:**
   - The handle to the scratch file being renamed (`D.partial`) must be opened with **`DELETE`** access right.
   - Without `DELETE` access on the source handle, Windows kernel rejects `FileRenameInfo` with `STATUS_ACCESS_DENIED` (`ERROR_ACCESS_DENIED` / `WinError 5`).
   - Therefore, `AtomicDatasetSink` opens its `.partial` scratch files with:
     `dwDesiredAccess = SYNCHRONIZE | FILE_GENERIC_READ | FILE_GENERIC_WRITE | DELETE`
     `dwShareMode = 0` (exclusive lock).
3. **Pre-Rename Commit Validation (§13.6, §2.1):**
   - Inside `commit(receipt)`, before any rename is attempted:
     - Verify record-count invariant (`written_count == receipt.record_count` or M1$\rightarrow$M3 formula).
     - Verify dataset identity invariant (`receipt.dataset_id == expected_source_dataset_id`).
   - If validation fails: perform **zero** renames. Unlink **only** the active sink-owned `.partial` scratch files tracked in memory by the current sink instance.
4. **The First-Rename Irrevocable Transition Boundary:**
   - The first publication rename (`D.partial` $\rightarrow$ final `D`) is executed via `SetFileInformationByHandle(h_data_partial, FileRenameInfo, ...)`:
     - `ReplaceIfExists = FALSE` (exact boolean field in `FILE_RENAME_INFO`).
     - `RootDirectory = h_dest_dir`.
   - **No-Overwrite Requirement (Status: NOT VERIFIED for exact collision error mapping):**
     - Documented `FILE_RENAME_INFO.ReplaceIfExists = FALSE` contract guarantees that if the target file already exists, Windows rejects the rename and does not overwrite the existing file.
     - **Immediate Error Capture Sequence:** Win32 `SetFileInformationByHandle` returns a `BOOL` (`FALSE` on failure). Callers must invoke `check_rename_result(res, ...)` immediately following the call. This ensures `ctypes.get_last_error()` reads the private error value saved by the ctypes `use_last_error=True` call machinery before any subsequent ctypes call configured with `use_last_error=True` can replace that private value.
     - *Exact Collision Mapping Classified NOT VERIFIED:* The exact Win32 `GetLastError()` error code (e.g. `ERROR_ALREADY_EXISTS` / `183` vs `ERROR_FILE_EXISTS` / `80`) and underlying NTSTATUS returned on destination collision remain strictly **NOT VERIFIED** until reproduced on the target Windows build.
     - Authoritative Microsoft documentation does not establish that a specific `GetLastError()` code uniquely and exclusively denotes a name collision to the exclusion of other rename failures.
     - **Fail-Closed Unclassified Error Handling:** Because exact collision mapping remains unverified, error codes 183 and 80 are **not** mapped directly to a confirmed `OutputExistsError`. Instead, all failed rename operations raise `StreamIOError` (`GQE-034`) while preserving the original numeric Win32 error code and operation context in the exception diagnostic message.
     - Under no circumstances is a rename failure treated as success, nor does it trigger retries, automatic deletion, automatic promotion, or file overwrite. The no-overwrite guarantee is enforced by the kernel rejecting the rename (`ReplaceIfExists = FALSE`); zero files are overwritten.
   - **Boundary Enforcement:** The exact instant the first rename is attempted, the operation transitions irrevocably from disposable scratch generation to publication/recovery evidence.
5. **Post-First-Rename Interruption & Non-Atomic Publication Vulnerability (`L-10`):**
   - Publication of a complete dataset consists of two sequential renames:
     1. Dataset payload file rename (`D.partial` $\rightarrow$ final `D`) occurs first.
     2. Manifest file rename (`manifest.partial` $\rightarrow$ final `D.manifest.json`) occurs second.
   - **The two operations do NOT form an atomic multi-file transaction.** Windows NTFS does not provide transactional multi-file rename primitives.
   - If the system, host, or engine crashes after the first rename succeeds but before the second rename completes, the file system is left with a published dataset payload file `D` without its corresponding final manifest `D.manifest.json`.
   - **No Automatic Recovery Promotion or Deletion:** In accordance with `D-01` and the irrevocable first-rename boundary:
     - The sink and engine are **strictly prohibited from automatically deleting, renaming, or unlinking any partial or final artifact** following an interruption.
     - Quarantine reconciliation does **not** automatically fix or resolve an interrupted publication; quarantine isolates unrecognized or unindexed files into quarantine directories for Project Owner manual inspection.
     - All surviving artifacts on disk remain preserved as *recovery evidence*.
     - Power-loss durability limitations (`L-10`) remain fully applicable.
6. **Second Publication Rename:**
   - Rename `manifest.partial` $\rightarrow$ final `D.manifest.json` relative to `h_dest_dir` with `ReplaceIfExists = FALSE`.
   - A dataset is committed and consumable **only** after the second rename succeeds and the manifest validates. Dual handle-based renames do not constitute an atomic multi-file transaction (`L-10`).

---

## 5. Systematic NTSTATUS Handling & Win32 GetLastError Separation (§17.2)

To avoid ambiguity, native NTSTATUS handling from `ntdll.dll` is cleanly separated from Win32 `GetLastError()` handling from `kernel32.dll`. Native NTSTATUS values and Win32 error codes belong to distinct error return channels and are never mixed, substituted, or silently converted.

### 5.1 Systematic NTSTATUS Conversion Logic (Native NT APIs)
Native NT system calls return signed 32-bit `NTSTATUS` values directly as their function return values:
- `NtCreateFile` and `NtOpenFile` take a pointer to an `IO_STATUS_BLOCK` structure (`ctypes.POINTER(IO_STATUS_BLOCK)`), which the kernel populates with status information (such as `Information`).
- `NtClose` takes only a `HANDLE` (`wintypes.HANDLE`) and returns `NTSTATUS`. It does **not** take or populate an `IO_STATUS_BLOCK`.

To prevent incorrect attribute access and avoid reporting unverified or stale kernel status fields, status checking is structured with API-specific diagnostic handling:

- `IO_STATUS_BLOCK.Information` is structurally present in the declared ctypes structure. However, field existence does not establish that the native operation populated the field.
- On failed native operations (`status < 0`), Microsoft API contracts do not guarantee that `Information` is populated or authoritative; its value may remain uninitialized or reflect stale data.
- Therefore, the failure handler `check_ntstatus()` excludes `iosb.Information` from failure diagnostics entirely. The diagnostic exception string preserves the original hexadecimal NTSTATUS, the operation context, and maps to the appropriate fail-closed exception class.
- **Per-Call Initialization Requirement:** Each `NtOpenFile` and `NtCreateFile` invocation must receive a freshly initialized `IO_STATUS_BLOCK` instance (`iosb = IO_STATUS_BLOCK()`). Reusing an `IO_STATUS_BLOCK` across separate native calls is strictly prohibited unless an independent, verified design establishes that reuse is safe.

```python
def check_ntstatus(status: int, context: str = "") -> None:
    # NTSTATUS convention:
    # 0x00000000..0x3FFFFFFF: Success (STATUS_SUCCESS = 0)
    # 0x40000000..0x7FFFFFFF: Informational
    # 0x80000000..0xBFFFFFFF: Warning
    # 0xC0000000..0xFFFFFFFF: Error (status < 0 in signed 32-bit arithmetic)
    if status >= 0:
        return
    u_status = status & 0xFFFFFFFF
    # On failure paths, iosb.Information is not guaranteed populated by the kernel
    # and is excluded from diagnostics to avoid reporting undefined or stale values.
    exc_class = NTSTATUS_MAP.get(u_status)
    if exc_class:
        raise exc_class(f"Native NTSTATUS error 0x{u_status:08X} during {context}")
    # Unknown or unmapped NT status fails closed without discarding original error code
    raise StreamIOError(f"Unhandled native NTSTATUS failure 0x{u_status:08X} during {context}")

def check_ntclose(status: int, context: str = "") -> None:
    # Dedicated helper for NtClose: does not access or report IO_STATUS_BLOCK
    if status >= 0:
        return
    u_status = status & 0xFFFFFFFF
    exc_class = NTSTATUS_MAP.get(u_status, StreamIOError)
    raise exc_class(f"Native NtClose NTSTATUS error 0x{u_status:08X} during {context}")
```

#### 5.1.1 Required Native Call & Fresh IOSB Pattern (Illustrative Specification)

> [!IMPORTANT]
> **Specification requirement — not an executable implementation or evidence of runtime validation.**
> Each native open or create invocation must allocate a fresh `IO_STATUS_BLOCK` to ensure clean boundaries and prevent cross-call state leakage. The native return value `status` is the authoritative status passed to `check_ntstatus()`; `iosb.Status` is never used as a replacement for the function return value.

```python
# Illustrative specification pseudocode (SPECIFICATION ONLY — NOT VERIFIED AT RUNTIME)
iosb = IO_STATUS_BLOCK()
status = NtOpenFile(
    ctypes.byref(h_child),
    desired_access,
    ctypes.byref(object_attributes),
    ctypes.byref(iosb),
    share_access,
    open_options
)
check_ntstatus(status, context="open child")
```

### 5.2 Security-Relevant NTSTATUS Mapping Table

| NTSTATUS Constant | Unsigned Hex | Signed 32-bit | Win32 Error Reference | Exception Class | GQE Code | Status / Support Basis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `STATUS_SUCCESS` | `0x00000000` | `0` | `ERROR_SUCCESS` (`0`) | *None* | — | DOCUMENTED (Win32 baseline) |
| `STATUS_OBJECT_NAME_NOT_FOUND` | `0xC0000034` | `-1073741772` | `ERROR_FILE_NOT_FOUND` (`2`) | `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_OBJECT_PATH_NOT_FOUND` | `0xC000003A` | `-1073741766` | `ERROR_PATH_NOT_FOUND` (`3`) | `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_ACCESS_DENIED` | `0xC0000022` | `-1073741790` | `ERROR_ACCESS_DENIED` (`5`) | `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_SHARING_VIOLATION` | `0xC0000043` | `-1073741757` | `ERROR_SHARING_VIOLATION` (`32`)| `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_OBJECT_NAME_COLLISION` | `0xC0000035` | `-1073741771` | `ERROR_ALREADY_EXISTS` (`183`)| `OutputExistsError` | `GQE-051` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_REPARSE_POINT_ENCOUNTERED`| `0xC000050B`| `-1073740533` | `ERROR_REPARSE_POINT_ENCOUNTERED` (`4395`) | `ForbiddenPathError` | `GQE-060` | DOCUMENTED (ntstatus.h) |
| `STATUS_NOT_A_REPARSE_POINT` | `0xC0000275` | `-1073741195` | `ERROR_NOT_A_REPARSE_POINT` (`4390`) | `ForbiddenPathError` | `GQE-060` | DOCUMENTED (ntstatus.h) |
| `STATUS_NOT_A_DIRECTORY` | `0xC0000103` | `-1073741565` | `ERROR_DIRECTORY` (`267`) | `ForbiddenPathError` | `GQE-060` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_NOT_SUPPORTED` | `0xC00000BB` | `-1073741637` | `ERROR_NOT_SUPPORTED` (`50`) | `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| `STATUS_INVALID_DEVICE_REQUEST`| `0xC0000010` | `-1073741808` | `ERROR_INVALID_FUNCTION` (`1`)| `StreamIOError` | `GQE-034` | DOCUMENTED (MSDN NTSTATUS) |
| *Any Unmapped Error Status* | `0xC000xxxx` | `< 0` | *Varies* | `StreamIOError` | `GQE-034` | SPECIFIED (Fail-closed design) |

### 5.3 Win32 GetLastError Retrieval & Error Mapping (Kernel32 APIs)
For Win32 calls, the DLL object must be initialized with `use_last_error=True` (as in `ctypes.WinDLL('kernel32', use_last_error=True)`). This configures every function obtained from that DLL object to participate in ctypes' private last-error mechanism. The precise semantics are:

- **Private slot save (C level, not Python level):** After the native Win32 function returns, the ctypes call machinery immediately saves the value of `GetLastError()` into a **ctypes-private per-thread slot**, before Python code resumes. This save is performed inside the ctypes trampoline, not at the `ctypes.get_last_error()` call site.
- **`ctypes.get_last_error()` reads, not captures:** `ctypes.get_last_error()` retrieves the value already stored in the private slot. It does **not** call the Windows `GetLastError()` API itself.
- **Isolation from Windows thread state:** The private slot is distinct from the Windows thread's native last-error state. Ordinary Python operations and calls that do not go through a `use_last_error=True` DLL object do not modify the private slot.
- **Overwrite hazard from other `use_last_error=True` calls:** Any subsequent ctypes call through **any** DLL object configured with `use_last_error=True` — including this proposal's `k32` or `ntdll` bindings — will overwrite the private slot with that call's captured error. Callers must therefore invoke `check_rename_result()` before making any other `k32` or `ntdll` ctypes call after `SetFileInformationByHandle` returns.

To ensure error channels are handled accurately, helper functions are differentiated by return type and operational context:
1. **HANDLE-Returning APIs (`CreateFileW`):** Check against `INVALID_HANDLE_VALUE` (`-1` or `0xFFFFFFFFFFFFFFFF` in unsigned pointer width).
2. **Generic BOOL-Returning APIs (`GetVolumeInformationByHandleW`, `GetFileInformationByHandleEx`):** Check for boolean `FALSE`.
3. **Handle-Based Publication Rename (`SetFileInformationByHandle` with `FileRenameInfo`):** Collision classification is scoped **exclusively** to this operation and is strictly separated from generic Win32 error checking.

```python
INVALID_HANDLE_VALUE = wintypes.HANDLE(-1).value

def check_win32_handle(handle: wintypes.HANDLE, context: str = "") -> wintypes.HANDLE:
    # Dedicated check for HANDLE-returning APIs (e.g. CreateFileW)
    if handle and handle != INVALID_HANDLE_VALUE:
        return handle
    err = ctypes.get_last_error()
    if err in (5,):    # ERROR_ACCESS_DENIED
        raise StreamIOError(f"Win32 CreateFile access denied error {err} during {context}")
    elif err in (32,): # ERROR_SHARING_VIOLATION
        raise StreamIOError(f"Win32 CreateFile sharing violation error {err} during {context}")
    elif err in (4390, 4392, 4393, 4395): # Reparse errors
        raise ForbiddenPathError(f"Win32 CreateFile reparse error {err} during {context}")
    raise StreamIOError(f"Win32 CreateFile failure error {err} during {context}")

def check_win32_bool(result: bool, context: str = "") -> None:
    # Dedicated check for generic BOOL-returning APIs
    if result:
        return
    err = ctypes.get_last_error()
    # Generic BOOL errors preserve numeric code and fail closed without collision assumptions
    if err in (5,):    # ERROR_ACCESS_DENIED
        raise StreamIOError(f"Win32 access denied error {err} during {context}")
    elif err in (32,): # ERROR_SHARING_VIOLATION
        raise StreamIOError(f"Win32 sharing violation error {err} during {context}")
    elif err in (4390, 4392, 4393, 4395): # Reparse errors
        raise ForbiddenPathError(f"Win32 reparse error {err} during {context}")
    raise StreamIOError(f"Win32 API failure error {err} during {context}")

def check_rename_result(result: bool, context: str = "") -> None:
    # Scoped exclusively to SetFileInformationByHandle(FileRenameInfo, ReplaceIfExists=FALSE)
    # Caller must execute this check immediately after the Win32 call to capture GetLastError
    if result:
        return
    err = ctypes.get_last_error()
    # Exact destination collision mapping remains NOT VERIFIED.
    # To prevent premature assumption of collision semantics without authoritative evidence,
    # candidate collision codes (183 = ERROR_ALREADY_EXISTS, 80 = ERROR_FILE_EXISTS) are NOT mapped
    # to OutputExistsError. Instead, all failed renames fail closed with StreamIOError (GQE-034),
    # preserving the original numeric error code and context for diagnostics.
    # A failed rename is NEVER treated as successful publication, and never triggers overwrites or retries.
    raise StreamIOError(f"Win32 SetFileInformationByHandle rename failure error {err} during {context} (ReplaceIfExists=FALSE)")
```

#### 5.3.1 Required Call-Order Illustration (SetFileInformationByHandle → check_rename_result)

> [!IMPORTANT]
> **Specification requirement — not an executable implementation or evidence of runtime validation.**
> The following pseudocode illustrates the required call order. `SetFileInformationByHandle` must be the last `use_last_error=True` ctypes call before `check_rename_result()` is invoked. No other `k32` or `ntdll` ctypes call, logging call, or any intervening operation that could trigger another `use_last_error=True` save may appear between them.

```python
# Required call order: illustrative pseudocode (SPECIFICATION ONLY — NOT VERIFIED AT RUNTIME)
res = SetFileInformationByHandle(
    h_scratch,       # source handle opened with DELETE | SYNCHRONIZE | FILE_GENERIC_WRITE
    FileRenameInfo,  # = 10 (FileInformationClass enum value)
    ctypes.byref(rename_buf),
    alloc_size
)
# check_rename_result must be the very next statement after SetFileInformationByHandle returns.
# No logging, cleanup, or other use_last_error=True ctypes call may intervene.
check_rename_result(res, "data rename D.partial → D")
```

> [!NOTE]
> `check_rename_result()` reads `ctypes.get_last_error()` as its **first action after the success guard**. Because `SetFileInformationByHandle` is bound from `k32` (a `use_last_error=True` DLL object), ctypes already saved the private error value at the C level before Python code resumed. Any other `k32` or `ntdll` call between the two statements would overwrite that private save. The actual implementation call site must preserve this ordering. Runtime correctness of the error-capture sequence remains **NOT VERIFIED** pending Sub-Phase 3A implementation review.

---

## 6. Reproducible 64-Bit CPython 3.12.3 ABI Verification Requirements

To ensure complete binary fidelity, the proposal defines exact structure sizes, alignments, and field offsets verified on 64-bit Windows CPython 3.12.3.

### 6.1 Validated 64-Bit Structure Layouts & Offsets

```python
import ctypes
from ctypes import wintypes

# 1. UNICODE_STRING: sizeof = 16, alignment = 8
class UNICODE_STRING(ctypes.Structure):
    _fields_ = [
        ("Length", wintypes.USHORT),          # size = 2, offset = 0
        ("MaximumLength", wintypes.USHORT),   # size = 2, offset = 2
        # 4 bytes padding
        ("Buffer", wintypes.LPWSTR),          # size = 8, offset = 8
    ]

# 2. OBJECT_ATTRIBUTES: sizeof = 48, alignment = 8
class OBJECT_ATTRIBUTES(ctypes.Structure):
    _fields_ = [
        ("Length", wintypes.ULONG),                   # size = 4, offset = 0
        # 4 bytes padding
        ("RootDirectory", wintypes.HANDLE),           # size = 8, offset = 8
        ("ObjectName", ctypes.POINTER(UNICODE_STRING)),# size = 8, offset = 16
        ("Attributes", wintypes.ULONG),               # size = 4, offset = 24
        # 4 bytes padding
        ("SecurityDescriptor", wintypes.LPVOID),      # size = 8, offset = 32
        ("SecurityQualityOfService", wintypes.LPVOID),# size = 8, offset = 40
    ]

# 3. IO_STATUS_BLOCK: sizeof = 16, alignment = 8
class IO_STATUS_BLOCK(ctypes.Structure):
    class _U(ctypes.Union):
        _fields_ = [
            ("Status", ctypes.c_long),                # size = 4, offset = 0
            ("Pointer", wintypes.LPVOID),             # size = 8, offset = 0
        ]
    _anonymous_ = ("_u",)
    _fields_ = [
        ("_u", _U),                                   # size = 8, offset = 0
        ("Information", ctypes.c_size_t),             # size = 8, offset = 8
    ]

# 4. LARGE_INTEGER & PLARGE_INTEGER: sizeof = 8, alignment = 8
class LARGE_INTEGER(ctypes.Union):
    class _S(ctypes.Structure):
        _fields_ = [("LowPart", wintypes.DWORD), ("HighPart", wintypes.LONG)]
    _anonymous_ = ("_s",)
    _fields_ = [
        ("_s", _S),
        ("QuadPart", ctypes.c_longlong),
    ]

PLARGE_INTEGER = ctypes.POINTER(LARGE_INTEGER)

# 5. FILE_RENAME_INFO (Win32 SetFileInformationByHandle)
# Base size = 24, alignment = 8
class FILE_RENAME_INFO(ctypes.Structure):
    _fields_ = [
        ("ReplaceIfExists", wintypes.BOOLEAN),        # size = 1, offset = 0
        # 7 bytes padding to align HANDLE to 8-byte boundary
        ("RootDirectory", wintypes.HANDLE),           # size = 8, offset = 8
        ("FileNameLength", wintypes.ULONG),           # size = 4, offset = 16
        ("FileName", wintypes.WCHAR * 1),             # size = 2, offset = 20
        # 2 bytes padding to align struct to 24 bytes
    ]

# 6. FILE_ID_128 & FILE_ID_INFO: sizeof = 24, alignment = 8
class FILE_ID_128(ctypes.Structure):
    _fields_ = [("Identifier", ctypes.c_ubyte * 16)] # size = 16, offset = 0

class FILE_ID_INFO(ctypes.Structure):
    _fields_ = [
        ("VolumeSerialNumber", ctypes.c_ulonglong),  # size = 8, offset = 0 (64-bit int)
        ("FileId", FILE_ID_128),                     # size = 16, offset = 8
    ]
```

### 6.2 Executable Self-Contained ABI Verification Script & Recorded Test Output
The following self-contained test script was executed directly in CPython 3.12.3 win_amd64 (via scratch file `verify_abi.py`, exit code 0) during this review.

> [!IMPORTANT]
> **Evidence Boundary:** These 25 assertions validate strictly in-memory ctypes struct sizes, alignments, and field offsets (classified as **OBSERVED**). They do **not** validate native API calling conventions at runtime, kernel behavior, or live system calls (which remain classified as **DOCUMENTED** or **NOT VERIFIED**).

```python
import ctypes
from ctypes import wintypes

class UNICODE_STRING(ctypes.Structure):
    _fields_ = [
        ("Length", wintypes.USHORT),
        ("MaximumLength", wintypes.USHORT),
        ("Buffer", wintypes.LPWSTR),
    ]

class OBJECT_ATTRIBUTES(ctypes.Structure):
    _fields_ = [
        ("Length", wintypes.ULONG),
        ("RootDirectory", wintypes.HANDLE),
        ("ObjectName", ctypes.POINTER(UNICODE_STRING)),
        ("Attributes", wintypes.ULONG),
        ("SecurityDescriptor", wintypes.LPVOID),
        ("SecurityQualityOfService", wintypes.LPVOID),
    ]

class IO_STATUS_BLOCK(ctypes.Structure):
    class _U(ctypes.Union):
        _fields_ = [("Status", ctypes.c_long), ("Pointer", wintypes.LPVOID)]
    _anonymous_ = ("_u",)
    _fields_ = [
        ("_u", _U),
        ("Information", ctypes.c_size_t),
    ]

class FILE_RENAME_INFO(ctypes.Structure):
    _fields_ = [
        ("ReplaceIfExists", wintypes.BOOLEAN),
        ("RootDirectory", wintypes.HANDLE),
        ("FileNameLength", wintypes.ULONG),
        ("FileName", wintypes.WCHAR * 1),
    ]

class FILE_ID_128(ctypes.Structure):
    _fields_ = [("Identifier", ctypes.c_ubyte * 16)]

class FILE_ID_INFO(ctypes.Structure):
    _fields_ = [
        ("VolumeSerialNumber", ctypes.c_ulonglong),
        ("FileId", FILE_ID_128),
    ]

checks = [
    (ctypes.sizeof(UNICODE_STRING) == 16, "UNICODE_STRING size == 16"),
    (ctypes.alignment(UNICODE_STRING) == 8, "UNICODE_STRING align == 8"),
    (UNICODE_STRING.Length.offset == 0, "UNICODE_STRING.Length offset == 0"),
    (UNICODE_STRING.MaximumLength.offset == 2, "UNICODE_STRING.MaximumLength offset == 2"),
    (UNICODE_STRING.Buffer.offset == 8, "UNICODE_STRING.Buffer offset == 8"),

    (ctypes.sizeof(OBJECT_ATTRIBUTES) == 48, "OBJECT_ATTRIBUTES size == 48"),
    (ctypes.alignment(OBJECT_ATTRIBUTES) == 8, "OBJECT_ATTRIBUTES align == 8"),
    (OBJECT_ATTRIBUTES.Length.offset == 0, "OBJECT_ATTRIBUTES.Length offset == 0"),
    (OBJECT_ATTRIBUTES.RootDirectory.offset == 8, "OBJECT_ATTRIBUTES.RootDirectory offset == 8"),
    (OBJECT_ATTRIBUTES.ObjectName.offset == 16, "OBJECT_ATTRIBUTES.ObjectName offset == 16"),
    (OBJECT_ATTRIBUTES.Attributes.offset == 24, "OBJECT_ATTRIBUTES.Attributes offset == 24"),
    (OBJECT_ATTRIBUTES.SecurityDescriptor.offset == 32, "OBJECT_ATTRIBUTES.SecurityDescriptor offset == 32"),
    (OBJECT_ATTRIBUTES.SecurityQualityOfService.offset == 40, "OBJECT_ATTRIBUTES.SecurityQualityOfService offset == 40"),

    (ctypes.sizeof(IO_STATUS_BLOCK) == 16, "IO_STATUS_BLOCK size == 16"),
    (ctypes.alignment(IO_STATUS_BLOCK) == 8, "IO_STATUS_BLOCK align == 8"),
    (IO_STATUS_BLOCK.Information.offset == 8, "IO_STATUS_BLOCK Information offset == 8"),

    (ctypes.sizeof(FILE_RENAME_INFO) == 24, "FILE_RENAME_INFO size == 24"),
    (ctypes.alignment(FILE_RENAME_INFO) == 8, "FILE_RENAME_INFO align == 8"),
    (FILE_RENAME_INFO.RootDirectory.offset == 8, "FILE_RENAME_INFO.RootDirectory offset == 8"),
    (FILE_RENAME_INFO.FileNameLength.offset == 16, "FILE_RENAME_INFO.FileNameLength offset == 16"),
    (FILE_RENAME_INFO.FileName.offset == 20, "FILE_RENAME_INFO.FileName offset == 20"),

    (ctypes.sizeof(FILE_ID_INFO) == 24, "FILE_ID_INFO size == 24"),
    (ctypes.alignment(FILE_ID_INFO) == 8, "FILE_ID_INFO align == 8"),
    (FILE_ID_INFO.VolumeSerialNumber.offset == 0, "FILE_ID_INFO.VolumeSerialNumber offset == 0"),
    (FILE_ID_INFO.FileId.offset == 8, "FILE_ID_INFO.FileId offset == 8"),
]

for passed, msg in checks:
    assert passed, msg
    print(f"PASS: {msg}")
print(f"Total assertions: {len(checks)}")
```

**Recorded Verification Output (CPython 3.12.3 win_amd64 — Exact Order):**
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
PASS: IO_STATUS_BLOCK.Information offset == 8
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

### 6.3 Variable-Length Buffer Allocation Specification for `FILE_RENAME_INFO`
To prevent buffer overflows and ensure correct Unicode handling during `SetFileInformationByHandle`:
1. **Offset of `FileName`:** Exactly 20 bytes from struct base.
2. **UTF-16 Filename Encoding:** Filename must be encoded strictly to UTF-16-LE code units without BOM (`filename_bytes = filename_str.encode('utf-16-le')`).
3. **`FileNameLength` Value:** Must be set to `len(filename_bytes)` (measured in **bytes**, excluding null terminator).
4. **Total Allocation Size:**
   `alloc_size = FILE_RENAME_INFO.FileName.offset + len(filename_bytes)`
   (Minimum allocation size is `sizeof(FILE_RENAME_INFO)` = 24 bytes).
5. **Memory Buffer Lifetime:** The allocated `raw_buffer` must be kept alive in a local Python variable throughout the `SetFileInformationByHandle` call.

### 6.4 Complete FFI Function Prototypes & Calling Conventions
On 64-bit Windows, standard C calls and `stdcall` use the Microsoft x64 calling convention:
```python
k32 = ctypes.WinDLL('kernel32', use_last_error=True)
ntdll = ctypes.WinDLL('ntdll', use_last_error=True)

# 1. NtOpenFile
NtOpenFile = ntdll.NtOpenFile
NtOpenFile.argtypes = [
    ctypes.POINTER(wintypes.HANDLE),      # FileHandle
    wintypes.DWORD,                       # DesiredAccess
    ctypes.POINTER(OBJECT_ATTRIBUTES),    # ObjectAttributes
    ctypes.POINTER(IO_STATUS_BLOCK),      # IoStatusBlock
    wintypes.DWORD,                       # ShareAccess
    wintypes.DWORD                        # OpenOptions
]
NtOpenFile.restype = ctypes.c_long        # NTSTATUS (signed 32-bit)

# 2. NtCreateFile
NtCreateFile = ntdll.NtCreateFile
NtCreateFile.argtypes = [
    ctypes.POINTER(wintypes.HANDLE),      # FileHandle
    wintypes.DWORD,                       # DesiredAccess
    ctypes.POINTER(OBJECT_ATTRIBUTES),    # ObjectAttributes
    ctypes.POINTER(IO_STATUS_BLOCK),      # IoStatusBlock
    PLARGE_INTEGER,                       # AllocationSize (PLARGE_INTEGER)
    wintypes.DWORD,                       # FileAttributes
    wintypes.DWORD,                       # ShareAccess
    wintypes.DWORD,                       # CreateDisposition
    wintypes.DWORD,                       # CreateOptions
    ctypes.c_void_p,                      # EaBuffer
    wintypes.DWORD                        # EaLength
]
NtCreateFile.restype = ctypes.c_long      # NTSTATUS (signed 32-bit)

# 3. NtClose
NtClose = ntdll.NtClose
NtClose.argtypes = [wintypes.HANDLE]
NtClose.restype = ctypes.c_long

# 4. CreateFileW
CreateFileW = k32.CreateFileW
CreateFileW.argtypes = [
    wintypes.LPCWSTR,                     # lpFileName
    wintypes.DWORD,                       # dwDesiredAccess
    wintypes.DWORD,                       # dwShareMode
    wintypes.LPVOID,                      # lpSecurityAttributes
    wintypes.DWORD,                       # dwCreationDisposition
    wintypes.DWORD,                       # dwFlagsAndAttributes
    wintypes.HANDLE                       # hTemplateFile
]
CreateFileW.restype = wintypes.HANDLE

# 5. GetDriveTypeW
GetDriveTypeW = k32.GetDriveTypeW
GetDriveTypeW.argtypes = [wintypes.LPCWSTR]
GetDriveTypeW.restype = wintypes.UINT

# 6. GetVolumeInformationByHandleW
GetVolumeInformationByHandleW = k32.GetVolumeInformationByHandleW
GetVolumeInformationByHandleW.argtypes = [
    wintypes.HANDLE,                      # hFile
    wintypes.LPWSTR,                      # lpVolumeNameBuffer
    wintypes.DWORD,                       # nVolumeNameSize
    ctypes.POINTER(wintypes.DWORD),       # lpVolumeSerialNumber
    ctypes.POINTER(wintypes.DWORD),       # lpMaximumComponentLength
    ctypes.POINTER(wintypes.DWORD),       # lpFileSystemFlags
    wintypes.LPWSTR,                      # lpFileSystemNameBuffer
    wintypes.DWORD                        # nFileSystemNameSize
]
GetVolumeInformationByHandleW.restype = wintypes.BOOL

# 7. GetFileInformationByHandleEx
GetFileInformationByHandleEx = k32.GetFileInformationByHandleEx
GetFileInformationByHandleEx.argtypes = [
    wintypes.HANDLE,                      # hFile
    ctypes.c_int,                         # FileInformationClass
    wintypes.LPVOID,                      # lpFileInformation
    wintypes.DWORD                        # dwBufferSize
]
GetFileInformationByHandleEx.restype = wintypes.BOOL

# 8. SetFileInformationByHandle
SetFileInformationByHandle = k32.SetFileInformationByHandle
SetFileInformationByHandle.argtypes = [
    wintypes.HANDLE,                      # hFile
    ctypes.c_int,                         # FileInformationClass
    wintypes.LPVOID,                      # lpFileInformation
    wintypes.DWORD                        # dwBufferSize
]
SetFileInformationByHandle.restype = wintypes.BOOL

# 9. GetFinalPathNameByHandleW
GetFinalPathNameByHandleW = k32.GetFinalPathNameByHandleW
GetFinalPathNameByHandleW.argtypes = [
    wintypes.HANDLE,                      # hFile
    wintypes.LPWSTR,                      # lpszFilePath
    wintypes.DWORD,                       # cchFilePath
    wintypes.DWORD                        # dwFlags
]
GetFinalPathNameByHandleW.restype = wintypes.DWORD

# 10. CloseHandle
CloseHandle = k32.CloseHandle
CloseHandle.argtypes = [wintypes.HANDLE]
CloseHandle.restype = wintypes.BOOL
```

---

## 7. Canonical Path Comparison Containment & SUBST Resolution

To eliminate `SUBST` directory-alias confusion and prefix collision breakouts:
1. **Canonical Path Comparison:**
   - Instead of comparing raw path strings, the engine queries the canonical normalized path from **both** the pinned `allowed_root` directory handle and the opened leaf handle:
     ```python
     canonical_root = GetFinalPathNameByHandleW(h_allowed_root, FILE_NAME_NORMALIZED | VOLUME_NAME_DOS)
     canonical_leaf = GetFinalPathNameByHandleW(h_leaf, FILE_NAME_NORMALIZED | VOLUME_NAME_DOS)
     ```
   - If either API call fails or returns an empty path, the engine **fails closed** immediately with `ForbiddenPathError` (`GQE-060`).
2. **Resolution of `SUBST` Aliases as Trust-Boundary Limitation:**
   - Authoritative Microsoft documentation defines `GetFinalPathNameByHandleW` as returning a fully resolved final path for a file or directory handle according to its documented contract (resolving links and normalizing path format to `\\?\` DOS device paths or volume GUID paths).
   - However, Microsoft documentation does not explicitly establish or guarantee the exact resolution behavior for session-local `SUBST` virtual drive letters.
   - The exact behavior of `GetFinalPathNameByHandleW` when resolving handles opened through session-local `SUBST` aliases has not been established by cited documentation and has not been empirically validated on the target Windows build.
   - Therefore, alias resolution under `SUBST` remains an unverified assumption (**SPECIFIED / NOT VERIFIED**). The engine relies on the configured-drive trust assumption; pre-launch session device-table manipulation remains out of scope.
3. **Component-Boundary Matching:**
   - Normalize case via `os.path.normcase`.
   - Ensure `canonical_root` terminates with a trailing directory separator (`\\`):
     `canonical_root_dir = canonical_root if canonical_root.endswith('\\') else canonical_root + '\\'`
   - Match condition:
     `canonical_leaf.startswith(canonical_root_dir)`
   - This mathematically prevents substring breakouts (e.g. `C:\GoldQuant2_fake\payload.bin`).

---

## 8. Adversarial Test Plan (Status: PLANNED / NOT EXECUTED)

All adversarial tests are design specifications for Sub-Phase 3A test execution. In accordance with read-only review boundaries, **zero tests have been executed**. Hypothesized outcomes are marked as expected targets to be validated, not guaranteed runtime behavior.

| Test ID | Category | Injected Attack Scenario | Hypothesized Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **ADV-TOCTOU-01** | Intermediate Junction Swap | Intermediate directory `data/synthetic/bars` replaced with junction to `data/real/bars` between anchor open and child walk. | Target: Child `NtOpenFile` with `FILE_OPEN_REPARSE_POINT` opens junction; `FileAttributeTagInfo` detects `IO_REPARSE_TAG_MOUNT_POINT`; raises `ForbiddenPathError` (`GQE-060`); zero bytes read. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-02** | Intermediate Symlink Injection | Intermediate directory replaced with NTFS directory symlink pointing to `holdout/`. | Target: Traversal halts with `FileAttributeTagInfo` reparse tag detection; raises `ForbiddenPathError` (`GQE-060`). | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-03** | Ordinary Directory Reparse Target | Reparse point redirects lookup to an ordinary, non-reparse directory target. | Target: Component-by-component walk opens link itself with `FILE_OPEN_REPARSE_POINT`; reparse tag detected before entering target; raises `ForbiddenPathError` (`GQE-060`). | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-04** | Hard-Link Injection (`NumberOfLinks > 1`) | Unprivileged attacker creates NTFS hard link in `data/synthetic/` pointing to `data/real/secret.bin`. | Pre-read link-count query detects `NumberOfLinks == 2`; raises `ForbiddenPathError` (`GQE-060`); admission rejected. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-05** | Transient Hard-Link Addition & Removal | External process adds a second hard link while Reader is open and removes it before `finalize()`. | Target: Pinned handle preserves file-object identity; reader reads from original file object; test evaluates data integrity under §13.4 chunk re-hashing. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-06** | Intermediate Directory Rename Lock | External process attempts to rename `data/synthetic/` while reader holds pinned directory handles. | Target: OS denies external rename with `ERROR_SHARING_VIOLATION`; directory handle pinning validated. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-07** | Handle-Based No-Overwrite Collision | Aggregator or sink attempts handle-based rename when target `D` already exists. | Target: Rename fails; `check_rename_result()` raises `StreamIOError` (`GQE-034`) with original Win32 error code preserved; zero overwrite; exact collision code classification (`ERROR_ALREADY_EXISTS`/`ERROR_FILE_EXISTS` → specific exception type) is **NOT VERIFIED** pending empirical validation. `OutputExistsError` (`GQE-051`) is **not** raised until collision code mapping is confirmed. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-08** | Post-First-Rename Interruption | Injected error during manifest rename after data file was successfully renamed. | Target: First-rename evidence boundary enforced; zero partial or final files deleted; triggers §15.9 quarantine. | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-09** | Ancestor Junction Injection | Ancestor directory `C:\GoldQuant2` replaced with junction to external volume. | Target: Volume-root bootstrap halts on ancestor link; raises `ForbiddenPathError` (`GQE-060`). | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-10** | Unsupported Filesystem Rejection | Traversal invoked on FAT32/exFAT/SMB volume lacking handle-relative or FileID support. | Target: Locality/filesystem check fails; raises `StreamIOError` (`GQE-034`). | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-11** | Path Prefix Collision Attack | Attacker creates sibling folder `C:\GoldQuant2_malicious\data.bin`. | Target: Component-boundary-aware check rejects non-boundary prefix; raises `ForbiddenPathError` (`GQE-060`). | **PLANNED** (Not Executed) |
| **ADV-TOCTOU-12** | Post-Admission Hard-Link Retention | External process adds a hard link while Reader is actively reading and leaves it in place. | Finalize re-check detects `NumberOfLinks == 2`; raises `DatasetCorruptionError` (`GQE-032`); quarantined. | **PLANNED** (Not Executed) |

---

## 9. Guarantee Classification: Specified vs. Documented vs. Observed vs. Not Verified

To ensure rigorous auditing transparency, every security claim is classified strictly by its empirical basis:

### 9.1 Classification Categories
- **DOCUMENTED:** Standard behavior explicitly guaranteed by official Microsoft documentation or Windows API specifications.
- **SPECIFIED:** Architectural requirements defined in this proposal to be implemented and enforced in Sub-Phase 3A.
- **OBSERVED:** Empirical behavior directly executed and verified on the local host runtime environment (e.g. CPython 3.12.3 win_amd64 structure layouts).
- **PLANNED (Not Executed):** Test suites designed to validate security claims during Phase 3A implementation.
- **NOT VERIFIED:** System behavior or API interactions that have not been proven on the target production build.

### 9.2 Audit Categorization Table

| Security Mechanism / Claim | Classification | Technical Evidence & Basis |
| :--- | :--- | :--- |
| CPython 3.12.3 64-bit Struct Layouts | **OBSERVED** | 25 assertions executed in CPython 3.12.3 win_amd64 (§6.2, exit code 0). Validates struct sizes/offsets; does not validate runtime kernel behavior. |
| Component-by-component `FILE_OPEN_REPARSE_POINT` traversal | **SPECIFIED / NOT VERIFIED** | Primary architecture specified; target Windows runtime kernel behavior remains NOT VERIFIED. |
| Hard-Link `NumberOfLinks == 1` checks | **PASS WITH RESIDUAL RISK** | Point-in-time checks specified pre-read and at `finalize()`. Does not detect transient links; ACLs do not isolate same-identity processes. |
| Handle invariance preserving file object | **DOCUMENTED** | NTFS file object handle binding semantics. |
| Ordinary sharing compatibility denial | **DOCUMENTED** | Windows bidirectional sharing rules (Handle 2 denies Handle 1 write access). |
| Writable mapped section denial on open | **DOCUMENTED** | Windows memory manager sharing compatibility rules. |
| Handle-based publication rights (`0x001000A2`) & no-overwrite | **DOCUMENTED / SPECIFIED** | `FILE_ADD_FILE \| FILE_READ_ATTRIBUTES \| FILE_TRAVERSE \| SYNCHRONIZE`. `SetFileInformationByHandle` with `ReplaceIfExists = FALSE`. |
| SetFileInformationByHandle exact collision Win32/NTSTATUS | **NOT VERIFIED** | Collision rejection (`ReplaceIfExists = FALSE`) is documented as guaranteed. Exact status code mapping (`ERROR_ALREADY_EXISTS`/`ERROR_FILE_EXISTS` → specific exception type) on target pending runtime test. All rename failures fail closed as `StreamIOError` (`GQE-034`) with original numeric Win32 error code preserved until mapping is empirically verified; `OutputExistsError` (`GQE-051`) is **not** raised until classification is confirmed. |
| Canonical path comparison containment & SUBST resolution | **SPECIFIED / NOT VERIFIED** | Resolves virtual drive aliases and enforces trailing-separator prefix match on canonical paths; target runtime behavior NOT VERIFIED. |
| Physical local volume verification | **NOT VERIFIED** | `GetDriveTypeW == DRIVE_FIXED` verifies fixed-media classification, not physical hardware locality. Physical locality verification remains unverified. |
| Native API Prototypes & Calling Conventions | **DOCUMENTED** | Standard Microsoft x64 calling conventions and function signatures; runtime calls NOT VERIFIED. |
| Adversarial test plan (ADV-TOCTOU-01..12) | **PLANNED** | 12 tests designed; 0 executed in accordance with read-only review limits. |
| Pre-approval feasibility spike (§11) | **PROPOSED / NOT AUTHORIZED** | Protocol specified; execution strictly NOT AUTHORIZED pending separate Project Owner approval. |

---

## 10. Owner Risk Acceptance Determination

- **Is Owner Risk Acceptance Still Required?** **YES.**
- **Owner Decision Scope:**
  1. **Runtime API Scope:** Authorizing the use of Windows native `ntdll.dll` handle-relative APIs (`NtOpenFile`, `NtCreateFile`) via standard library `ctypes` in the core engine runtime (previously restricted to test harnesses in Revision 23 §5).
  2. **Filesystem Constraint:** Authorizing the operational restriction that GoldQuant v2.0 datasets must reside strictly on local NTFS or ReFS filesystems (FAT32 and network SMB shares are formally unsupported and rejected).
  3. **Threat Model Scope:** Formally confirming that defenses against local users with Administrator or SYSTEM privileges remain out of scope for the single-user workstation threat model (`PROJECT_CHARTER.md`).

---

## 11. Proposed Pre-Approval Feasibility Activity (Separately Authorized Spike)

To break the circular dependency between requiring empirical Windows API evidence and Phase 3A approval, the following isolated, pre-approval feasibility spike is proposed:

### 11.1 Proposed Scope & Authorization Boundary
- **Status:** **PROPOSED SPECIFICATION ONLY — NOT EXECUTED — NOT AUTHORIZED.**
  - Approval of this document as a design specification does **not** authorize execution of the feasibility spike or any test scripts.
  - The feasibility spike requires separate, explicit Project Owner authorization prior to creating or executing any harness.
- **Isolated Harness Specification (Proposed):** A standalone scratch script (`docs/spikes/win_toctou_feasibility_spike.py`) to be executed on the target Windows build, completely independent of GoldQuant engine code.
- **Target Empirical Inquiries:**
  1. Validate the component-by-component `FILE_OPEN_REPARSE_POINT` traversal design: does opening an intermediate directory junction with `NtOpenFile` and `FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT` open the junction itself without following it to the target, allowing immediate detection via `FileAttributeTagInfo`?
  2. Does `SetFileInformationByHandle(FileRenameInfo)` with `ReplaceIfExists = FALSE` against an existing target reliably return `ERROR_ALREADY_EXISTS` (`183`) or `ERROR_FILE_EXISTS` (`80`) without clobbering the destination?
  3. Does holding an open directory handle with `FILE_SHARE_READ | FILE_SHARE_WRITE` (and no `FILE_SHARE_DELETE`) reliably block external directory rename attempts with `ERROR_SHARING_VIOLATION`?
- **Strict Guardrails:** The activity shall not touch real data, holdout data, brokers, MT5, or application code. It does not constitute Phase 3A approval.
