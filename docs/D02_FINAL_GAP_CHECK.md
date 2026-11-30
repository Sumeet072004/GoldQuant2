# GoldQuant v2.0 — `D-02` Final Gap Check & Technical Validation

**Status:** Final read-only technical validation of `docs/D02_CORRECTION_PROPOSAL.md` against `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION23.md`.

---

## 1. Compliance Matrix

| # | Verification Focus | Verdict | Revision 23 Reference | Proposal Reference | Details / Technical Reasoning |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **`QuarantineVerificationError` Verification**<br>Verify name, code (`GQE-059`), base class (`GoldQuantDataError`), and semantics in §17.2 | **PASS** | §17.2 (line 1091), §18.4 (lines 1155, 1168), §20 `QUA-08` (line 1651) | §2.2 (item 2) | Registered exactly as `GQE-059` \| `QuarantineVerificationError` \| `GoldQuantDataError` \| "Evidence copy hash or size differs from what was written". Code, name, and semantics match Revision 23 verbatim. No code invented or duplicated. |
| **2** | **Normal Committed State Definition**<br>Explicit definition of normal committed state outside the 10 recovery cases | **PASS** | §12.5, §13.4, §15.9 (lines 942–946) | §2.2 (first section) | Explicitly defines that: (1) final `D` exists, (2) final manifest exists, (3) manifest passes §12.5 validation, and (4) zero unexpected `.partial` artifacts exist. Confirms this is a valid committed state, eligible for admission, and NOT a recovery condition. |
| **3** | **Source-Stability Claim Scope**<br>Integrity-consistency check under `L-09`; no continuous immutability claim; no OS locks | **PASS** | §15.9 (line 944), §18.4 (lines 1153–1155), `L-09` (line 2080), §26 | §2.2 (item 1) | Replaced continuous immutability claims with dual-pass integrity-consistency check across the copy read window under `L-09`. Discloses unprevented hostile concurrent modifications outside the window. |
| **4** | **First-Rename Cleanup Boundary**<br>First `os.replace()` attempt marks irrevocable transition from scratch to evidence; pre-rename unlinks only sink scratch; post-attempt forbids all auto-deletion | **PASS** | §13.6 (lines 784–786), §15.9 (lines 944–946), `D-01`, `D-02` | §2.1 | Pre-rename validation failures unlink only verified active sink scratch. The instant the first rename is attempted (covering failure during first rename, crash between renames, or second rename failure), all remaining artifacts become recovery evidence and auto-deletion is strictly forbidden. |
| **5** | **Uniform 10-Case Recovery Matrix**<br>Mutually exclusive, exhaustive coverage; uniform preservation; zero auto-promotion; Case 7 unambiguous | **PASS** | §12.5, §15.9 | §2.2 (Cases 1–10) | All 10 cases strictly enforce fail-closed quarantine-before-cleanup. Case 7 isolates malformed/unreadable manifest partials from matching (Case 5), mismatching (Case 6), and anomalous mixtures (Case 10). |
| **6** | **Consistency with D-01, L-09, L-10**<br>No-silent-delete / copy-only (`D-01`); single writer (`L-09`); missing directory fsync (`L-10`) | **PASS** | `D-01`, `L-09` (line 2080), `L-10` (lines 945, 2081), §13.6, §15.9 | §2.1, §2.2 | Zero silent deletes of pre-existing or source files (`D-01`). Assumes single writer per target (`L-09`). Discloses non-atomic dual rename and lack of directory fsync across power loss on Windows (`L-10`). |

---

## 2. Verification of the Two Specific Mandated Points

### Point 1: `QuarantineVerificationError (GQE-059)` Verification
- **Audit in Revision 23 §17.2:**
  - Table line 1091: `| GQE-059 | QuarantineVerificationError | GoldQuantDataError | Evidence copy hash or size differs from what was written | R | already FAILED | See §18.4 |`
  - §18.4 line 1155: Step 5 explicitly uses `QuarantineVerificationError` when copy size or digest differs from what was written.
  - §18.4 line 1168: Table row "Copy hash mismatch" maps to `QF, QuarantineVerificationError`.
  - §20 line 1651: Test `QUA-08` (REQ-QUA-02) verifies bit flip during write raises `QuarantineVerificationError`.
- **Verdict:** **PASS**. The error code `GQE-059`, class name `QuarantineVerificationError`, base class `GoldQuantDataError`, and semantics are 100% authentic and documented in Revision 23.

### Point 2: Definition of the Normal Committed State
- **Audit Requirement:** Explicitly distinguish the normal valid committed state from the 10 failure/recovery conditions.
- **Resolution in Proposal (§2.2):**
  > *"Normal Committed State (Non-Recovery Condition):*
  > *A dataset publication is in a valid, normal committed state when and only when:*
  > *1. Final dataset D exists.*
  > *2. Final manifest D.manifest.json exists.*
  > *3. The manifest successfully passes complete §12.5 validation (canonical schema, digest bindings, file_sha256, and chunk table).*
  > *4. Zero unexpected .partial artifacts exist for this dataset or manifest.*
  > *This represents a normal, valid committed dataset eligible for admission by readers (§13.4). It is not a recovery condition and requires no recovery action."*
- **Verdict:** **PASS**. Normal publication and recovery conditions are now cleanly and explicitly bifurcated.

---

## 3. Recheck of Full Proposal for Contradictions & Unresolved Requirements

1. **Pre-Rename Scratch vs. Post-Rename Evidence:** Strict boundary at first `os.replace()` attempt. No ambiguity remains regarding when files become recovery evidence.
2. **Quarantine Invariants:** Before any owner-authorized cleanup of recovery evidence, artifacts must be copied to `data/quarantine/` and verified with source-stability (`L-09`) and copy integrity (`GQE-059`). If quarantine fails or quota is exceeded (`GQE-057`, `GQE-058`), fail closed without deleting anything.
3. **Recovery Matrix Exhaustiveness:** The 10 recovery cases partition all possible anomaly states (missing files, orphan data, partial pairs, malformed manifests, validation failures, mixed states). None overlap with the normal committed state.
