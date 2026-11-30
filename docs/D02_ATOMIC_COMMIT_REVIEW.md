# GoldQuant v2.0 — Read-Only Review of `D-02` (`AtomicDatasetSink` Commit Protocol)

## 1. Analysis of Separate `os.replace()` Operations (§13.6, §15.9)

1. **Crash Between the Two `os.replace()` Calls:**  
   `AtomicDatasetSink.commit(receipt)` replaces the data file `D` first, then `D.manifest.json`. A crash between them leaves `D` published and `D.manifest.json.partial` unpublished. Because readers require both files (`§12.1`) and reject a missing manifest with `ManifestBindingError`, `D` is an **orphan file** that no reader will admit.
2. **Existing Target Files:**  
   `§15.9` checks for `D`, `D.manifest.json`, `D.partial`, and `D.manifest.json.partial` before writing and raises `OutputExistsError` if any exists. If `D` or `D.manifest.json` is held open without `FILE_SHARE_DELETE` on Windows during `os.replace`, `PermissionError` (`WinError 5`/`32`) is caught, `.partial` files are unlinked, and `StreamIOError` (`GQE-034`) is raised.
3. **Partial Commit Recovery:**  
   A crash before `commit(receipt)` leaves `.partial` files; readers never open them, and a subsequent generator/aggregator run refuses to start (`OutputExistsError`) until the owner removes them. A crash between the two renames leaves an orphan `D` + `D.manifest.json.partial`, which also blocks re-runs until owner cleanup.
4. **Dataset/Manifest Consistency After Restart:**  
   Because `D` is never paired with an old manifest (target existence is rejected upfront) and `D` alone is rejected (`ManifestBindingError`), **no inconsistent `(D, manifest)` pair can be admitted** after restart, assuming single-writer use (`L-09`). On Windows, missing directory `fsync` (`L-10`) means power-loss durability of the rename itself is not guaranteed.
5. **Whether `CompletionReceipt` Prevents Incomplete Publication:**  
   `CompletionReceipt` (from `reader.finalize()`) **prevents premature `commit()`** if the source stream was truncated, mutated, or abandoned before all `N` records were delivered. It does **not** make the two-file `os.replace()` pair atomic across a process crash between the two renames.

## 2. Recommended Safe, Deterministic Commit / Recovery Protocol

1. **Keep Data-First, Manifest-Second Rename Order:** Manifest is the commit marker; an orphan `D` without `D.manifest.json` is never admitted.
2. **Pre-Commit Verification:** Require `receipt.record_count == written_count` and `receipt.dataset_id == source_dataset_id` inside `commit(receipt)` before any `os.replace`.
3. **Explicit Owner Recovery Rule:** Document that any leftover `.partial` or orphan `D` without `D.manifest.json` requires manual owner inspection/removal (consistent with `OutputExistsError` and `G3` no-silent-delete).
