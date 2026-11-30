# GoldQuant v2.0 — Phase 3 Revision 23 Project Owner Decision Package

**DESIGN REVIEW ONLY — OWNER DECISIONS REQUIRED BEFORE SUB-PHASE 3A APPROVAL.**

---

## 1. D-01: Copy-Only Quarantine Policy (Blocks Sub-Phase 3A: **YES**)
- **Current Proposal:** Quarantine **copies** the corrupted/failing data file and manifest to `data/quarantine/<id>/` and **never moves, renames, or deletes** the source file (`§18.1`).
- **Available Alternatives:**
  1. *Copy-only (proposed):* Source remains untouched; engine never deletes files under `data/quarantine/`.
  2. *Move/unlink source:* Move source into quarantine or delete source on failure.
- **Security & Technical Consequences:** Copy-only preserves `DATA_GOVERNANCE.md` §3.2 raw-file immutability and prevents evidence loss if a copy fails mid-transfer, at the cost of extra disk space (up to 5 GiB quota) and manual owner cleanup. Moving/unlinking risks destroying the sole copy of evidence.
- **Recommended Option:** **Confirm copy-only** (`D-01`), with owner retaining manual cleanup/retention responsibility.

---

## 2. D-02: `AtomicDatasetSink` Consumer Protocol (Blocks Sub-Phase 3A: **YES**)
- **Current Proposal:** Consumers persisting derived outputs must use `AtomicDatasetSink(target_path, manifest_path, fs_ops)`, writing to `.partial` files and committing (`os.replace`) only after `reader.finalize()` returns `CompletionReceipt` (`§13.6`).
- **Available Alternatives:**
  1. *Consumer protocol via `AtomicDatasetSink` (proposed):* Bounded $O(1)$ working memory; if source mutates post-admission, consumer receives a verified prefix then `SourceMutatedError`, and `AtomicDatasetSink` discards `.partial` files.
  2. *All-or-nothing engine API:* Buffer entire dataset in RAM or stage a second full copy before yielding any record.
- **Security & Technical Consequences:** An all-or-nothing API requires `O(N)` memory (~800 MB for 1,000,000 bars) or ~430 MB temp disk. The consumer protocol keeps memory bounded, but relies on every persisting consumer using `AtomicDatasetSink` (non-compliant consumers could persist a partial verified prefix on post-admission mutation).
- **Recommended Option:** **Confirm `AtomicDatasetSink` consumer protocol** (`D-02`).

---

## 3. D-03: Memory Ceilings & Measurement-First Approach (Blocks Sub-Phase 3A: **YES**)
- **Current Proposal:** Treat `<= 8 MiB` `tracemalloc` working memory and `<= 64 MiB` process RSS as **provisional, unmeasured, and unenforced** acceptance targets (`§19.2`–`§19.3`), measured via `RES-02`–`RES-05` during 3A testing.
- **Available Alternatives:**
  1. *Measurement-first with `64 MiB` provisional RSS target (proposed):* Measure CPython 3.12.3 baseline (`RES-05`) and peak RSS (`RES-04`) in 3A; adjust threshold if baseline exceeds expectations.
  2. *Drop RSS target:* Enforce only `tracemalloc` (`<= 8 MiB`) and structural caps.
  3. *Hard OS enforcement:* Use Windows Job Objects via `ctypes` at runtime.
- **Security & Technical Consequences:** CPython 3.12.3 baseline RSS on Windows is unmeasured (`L-02`). Structural caps (`1M` bars, `64 KiB` chunk, `1,000` tick group) already prevent unbounded heap growth. Missing `RES-02`–`RES-05` measurements yield `REVIEW`, never `PASS`.
- **Recommended Option:** **Approve measurement-first approach** and provisional `<= 64 MiB` RSS / `<= 8 MiB` `tracemalloc` targets (`D-03`).

---

## 4. D-11: Phase 2 Governance Housekeeping (Blocks Sub-Phase 3A: **NO**)
- **Current Proposal:** Leave frozen Phase 2 files untouched during Phase 3 design (`§3.4`).
- **Available Alternatives:**
  1. *Owner housekeeping:* Owner updates `PROJECT_STATE.md` (currently says `PENDING OWNER TEST GATE APPROVAL` despite `phase-2-frozen`) and either commits or discards the 1 uncommitted blank line in `docs/ARCHITECTURE.md`.
  2. *Defer:* Leave as-is until Phase 3A gate.
- **Security & Technical Consequences:** Does not alter the frozen commit `28a6161cd291044abb08a689aaa14042a8e5c60f`, but leaves `git status` non-clean and `PROJECT_STATE.md` stale.
- **Recommended Option:** **Owner housekeeping** to reconcile `PROJECT_STATE.md` and `docs/ARCHITECTURE.md` before 3A coding.

---

## 5. D-17: `report.json` Project-Relative Path Policy (Blocks Sub-Phase 3A: **NO**)
- **Current Proposal:** Store project-relative POSIX paths (`source_relpath`, `manifest_relpath`) in quarantine `report.json` (`§18.6`) rather than raw OS paths (`C:\Users\<username>\...`).
- **Available Alternatives:**
  1. *Project-relative POSIX paths (proposed).*
  2. *Full absolute OS paths.*
- **Security & Technical Consequences:** Project-relative paths prevent leaking host usernames/directory structures in exported quarantine reports while remaining unambiguous within `C:\GoldQuant2`.
- **Recommended Option:** **Confirm project-relative POSIX paths** (`D-17`).

---

## 6. REV23-F04: Windows `realpath`-to-`open` TOCTOU Boundary (Blocks Sub-Phase 3A: **NO**, requires owner acceptance)
- **Current Proposal:** Explicitly document that hostile concurrent local filesystem manipulation (a local attacker swapping a junction/symlink between `os.path.realpath` and `open`) is **out of scope** for stdlib-only path containment (`§26` item 5).
- **Available Alternatives:**
  1. *Accept stdlib TOCTOU boundary for 3A (proposed):* Assumes non-hostile local filesystem during path resolution; post-admission data tampering is still caught by §13.4 per-chunk SHA-256 re-hashing.
  2. *Require `CreateFileW` with `FILE_FLAG_OPEN_REPARSE_POINT` via `ctypes` in engine code:* Breaks stdlib-only simplicity (`ctypes` is currently test-harness-only).
- **Security & Technical Consequences:** Race-free containment is not claimed on Windows stdlib. On a dedicated single-user research PC (`PROJECT_CHARTER.md`), local concurrent symlink-swap attacks are outside the threat model.
- **Recommended Option:** **Accept the stdlib `realpath`-to-`open` TOCTOU boundary** for Sub-Phase 3A.
