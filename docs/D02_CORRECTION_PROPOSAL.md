# GoldQuant v2.0 — Final Hardened `D-02` Correction Proposal (Based on Revision 23)

**Status:** Documentation-only proposal. Does **not** modify `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md` or authorize implementation.

---

## 1. Affected Sections
- **§13.6 (`Consumer protocol` / `AtomicDatasetSink`):** Defines the first-rename boundary between disposable current-sink scratch and publication/recovery evidence, governs validation/abort cleanup, specifies `CompletionReceipt` count/identity checks, and discloses non-atomic pair semantics.
- **§15.9 (`Output publication`):** Formulates source-stability as an integrity-consistency check under `L-09` without mathematical continuous immutability claims, explicitly defines the normal committed state, defines quarantine copy verification using documented `GQE-059`, quarantine capacity/availability fail-closed rules, and the uniform 10-case recovery matrix.

---

## 2. Exact Proposed Wording

### 2.1 Proposed Addition to §13.6 (`AtomicDatasetSink.commit(receipt)`)
> **Artifact Classification & Deletion Boundary:**
> - *Pre-Rename Current-Sink Scratch:* `.partial` files actively created and tracked by the current in-process `AtomicDatasetSink` instance before any publication rename is attempted. Prior to the first publication `os.replace()` call, if validation fails or the sink aborts, the engine unlinks **only** these verified current-sink-owned `.partial` scratch files. Pre-existing files are never unlinked.
> - *First-Rename Transition Boundary:* The moment the first publication rename (`os.replace` of the dataset file) is attempted, the operation transitions irrevocably from scratch generation to publication/recovery.
> - *Post-Attempt Evidence Rule:* Once the first rename is attempted—whether it raises an exception (e.g. `WinError 5` / `WinError 32` / `PermissionError`), succeeds leaving final `D` but crashes/fails before the second rename, or fails during the second `os.replace` of `manifest.json`—the sink is **strictly prohibited from automatically unlinking or deleting any remaining partial or final artifact**. All surviving artifacts are classified as *publication/recovery evidence*.
> - *Recovery Governance:* All recovery from that point forward must follow §15.9 and `D-01` quarantine-before-owner-cleanup requirements.
> - *Source/Input Files:* Never moved or deleted by the engine under any condition (`D-01`).
>
> Inside `commit(receipt)`, prior to the first `os.replace()` call, `AtomicDatasetSink` must verify:
> 1. **Record-count invariant:** `written_count == receipt.record_count` (1:1 sink), OR `receipt.record_count % 3 == 0` and `written_count * 3 == receipt.record_count` (M1→M3 sink, §16.3). *(Standalone generator §15.9 verifies `written_count == generator_config.bar_count`.)*
> 2. **Dataset identity invariant:** `receipt.dataset_id == expected_source_dataset_id` (when bound to an input reader).
>
> On either validation failure before the first rename, `commit()` raises `IncompleteConsumptionError` (`GQE-040`) or `DatasetCorruptionError` (`GQE-032`), performs **zero** `os.replace()` calls, and unlinks **only** pre-rename current-sink scratch.
> Two separate `os.replace()` calls (data first, manifest second) are **not** an atomic transaction. A dataset is committed **only** after `D.manifest.json` is published and validates (`§12.5`). Neither transactional atomicity, power-loss durability (`L-10`), nor publication from a matching hash alone is claimed.

### 2.2 Proposed Replacement in §15.9 (Publication, Committed State & Recovery)
> **Normal Committed State (Non-Recovery Condition):**
> A dataset publication is in a valid, normal committed state when and only when:
> 1. Final dataset `D` exists.
> 2. Final manifest `D.manifest.json` exists.
> 3. The manifest successfully passes complete §12.5 validation (canonical schema, digest bindings, `file_sha256`, and chunk table).
> 4. Zero unexpected `.partial` artifacts exist for this dataset or manifest.
>
> This represents a normal, valid committed dataset eligible for admission by readers (§13.4). It is **not** a recovery condition and requires no recovery action.
>
> A crash or interrupted run can leave `.partial` files or inconsistent final artifacts; readers never open `.partial` files and reject an orphan `D` (`ManifestBindingError`). A later generator or aggregator run refuses to start (`OutputExistsError`) until the Project Owner completes recovery.
>
> **Hardened Quarantine-Copy Verification (`D-01`, `§18.4`):** Before any separately authorized owner cleanup, each present evidence file must be copied to `data/quarantine/` and verified:
> 1. **Source integrity-consistency check (`L-09`):** Hash the original file during the streaming copy read (`h_copy`), then immediately re-read and hash the original file post-copy (`h_post`). If `size` or `SHA-256` of the original changed during copying (`h_copy != h_post`), **stop recovery and preserve the original**. This check verifies consistency across the copy read window under the documented `L-09` single-writer assumption; it does **not** mathematically prove continuous source immutability, nor does it prevent or detect every possible hostile concurrent modification (no OS-level byte locks are claimed or introduced).
> 2. **Copy integrity:** Verify `SHA-256(quarantined_copy) == h_copy` and `size(quarantined_copy) == size(original)`. Mismatch raises `QuarantineVerificationError` (`GQE-059`, base `GoldQuantDataError`, §17.2 line 1091).
> 3. **Failure / Capacity:** If verification fails, `data/quarantine/` is unavailable (`QuarantineFileSystemError`, `GQE-057`), or the 5 GiB quota is exceeded (`QuarantineStorageExhaustedError`, `GQE-058`), **fail closed**, preserve all original artifacts, **never** bypass quarantine or delete files to free space, and **forbid cleanup** until Project Owner intervention.
>
> **Uniform 10-Case Recovery Matrix** (every case follows the same preservation, quarantine-before-cleanup, and no-auto-delete rules):
>
> | Case | State Found | Required Verification & Fail-Closed Action |
> | :--- | :--- | :--- |
> | 1 | `D.partial` only | Uncommitted data scratch; fail closed, copy & verify in quarantine, await owner cleanup. |
> | 2 | `D.manifest.json.partial` only | Uncommitted manifest scratch; fail closed, copy & verify in quarantine, await owner cleanup. |
> | 3 | Both `D.partial` and `D.manifest.json.partial` (zero final files) | Uncommitted pair; fail closed, copy & verify both in quarantine, await owner cleanup. |
> | 4 | Final `D` without final manifest (no `manifest.partial`) | Unverifiable orphan; fail closed, copy & verify `D` in quarantine, require owner investigation. |
> | 5 | Final `D` with matching `D.manifest.json.partial` (`SHA-256(D) == file_sha256`, never `dataset_id`) | **Automatic publication, promotion, or commitment is strictly prohibited.** Copy & verify `D` and `manifest.partial` in quarantine; await explicit owner authorization to archive or manually re-run after cleanup. |
> | 6 | Final `D` with mismatching `D.manifest.json.partial` (`SHA-256(D) != file_sha256`) | Integrity mismatch; fail closed, copy & verify both in quarantine, require owner investigation. |
> | 7 | Final `D` with malformed, truncated, or unreadable `D.manifest.json.partial` (invalid JSON / decode error) | Unverifiable manifest partial; fail closed, copy & verify both in quarantine, require owner investigation. |
> | 8 | Final `D.manifest.json` without final `D` | Missing data file; fail closed (`ManifestBindingError` / `OutputExistsError`), copy & verify manifest in quarantine, require owner investigation. |
> | 9 | Final `D` and final `D.manifest.json` present, manifest validation fails | Invalid published pair (`§12.5`); fail closed, copy & verify both in quarantine, require owner investigation. |
> | 10 | Any other unexpected combination of final and partial artifacts (e.g., `D.partial` + final manifest, or multiple partials) | Ambiguous state; fail closed (`OutputExistsError`), copy & verify all present artifacts in quarantine, require owner investigation. |
>
> Single-writer use (`L-09`) and Windows missing directory `fsync` (`L-10`) remain unchanged.
