# GoldQuant v2.0 — Phase 4 Final Review: Findings and Dispositions

**Document status:** RECORD OF FINDINGS AND HOW EACH WAS HANDLED. NOT AN APPROVAL. Prepared 30 November 2026.
**Phase 4 readiness: NOT READY. DEC-4-06 remains NOT AUTHORIZED.** This record decides nothing and changes no approved decision.

## 1. Where these findings came from

The last independent review of the Phase 4 documents did not hand its report back. The reviewer labelled "Final post-fix read verification" stopped before it wrote anything, and a second late reviewer (packet, checklist, contracts) also returned nothing. Nothing from those two is recorded here, and nothing was made up on their behalf.

Three reviewers did deliver reports, and their text survives in the reviewer transcripts. Those are the reports handled below:

- **Reviewer A** — decision register, test catalog, state machine, traceability matrix.
- **Reviewer B** — packet, P-11/P-13 review, tracker, register and related files (batch D, set 1).
- **Reviewer C** — ten files including the closure register, runbook, state machine and ADR-001 reconciliation (batch D, set 2).

Many of their line numbers pointed at text that earlier batches had already corrected. Each finding was therefore checked against the **current** file before anything was changed. "Already fixed" below means the current text was read and found correct.

**Limit.** The areas the two silent reviewers covered (packet, checklist, contracts, tracker) have no independent review of their final state. They were read and checked by the assistant instead, which is not the same thing.

## 2. Findings and what was done

| ID | Finding (short) | Check against current files | Outcome |
|---|---|---|---|
| A-1 | Register row 82 and §3B line "No numerical freshness limit is set" carry no inline "historical" label | Confirmed; the later P-05 text supersedes them but the sentences themselves were unmarked | **Fixed.** Inline historical labels added, pointing to P-05 |
| A-2 | Register §9 and the route table still show U-02 (D13 supplement) and G-01 (ADR-001) as pending | Confirmed | **Fixed.** Both now say completed 30 November 2026, with the file names. Also fixed the stale "supplement has not been created" in the D13 route row |
| A-3 | Test catalog lines for `TC-ADV-003`, `TC-RSK-006`, `TC-RUIN-001..003` and `TC-LIQ-007` still read BLOCKED/OPEN on U-14 and U-15 | Confirmed (section 3A overrides them, but inline text was stale) | **Fixed** inline. Those tests are not blocked by a decision. They still need numeric inputs |
| A-4 | Traceability matrix cells for REQ-011, 014, 018, 019, 020, 022, 024, section 3, section 4, REQ-039 and the reverse map still say OPEN or BLOCKED for U-14, U-15, U-05, U-06, U-08c | Confirmed | **Fixed** (13 cells). `REQ-012`, `REQ-015` and the evidence-dependent cells are unchanged on purpose, because that evidence is still missing |
| A-5 | Register still describes a Charter amendment as pending (U-10.15, route table lines 422 and 423, blocker item 5, U-03 context) | Confirmed | **Fixed.** E1 (no Charter change) is now stated at each place. The packet's P-13 row got the same note. The Charter file was not touched |
| A-6 | Test count consistency | 119 re-added; arithmetic holds | **No defect** |
| A-7 | Any claim that Phase 4 is ready, or that a Phase 4 test passed | None found | **No defect** |
| B-1 | Packet lines 8 and 109 still show an unfilled `[N]` | Current text already marks both as historical (60 seconds supplied 2026-11-30) | **Already fixed.** No change |
| B-2 | P-11/P-13 review: table cells with nested backticks do not render | Confirmed in 19 cells (A4, A12, A16, B1.1, B1.4 to B1.7, B2.1 to B2.4, B3.x and others) | **Fixed.** Re-wrapped in double-backtick spans. **Wording unchanged.** B1.1 split into two spans. No B1.10 row exists in the current file |
| B-3 | Tracker G1/G5 lean on reports that are not in the repository | G1 cell already cites only the register; G5 cell did overstate | **Fixed.** G5 rewritten to say what was and was not independently reviewed |
| B-4 | Register header says "DRAFT… Prepared 29 November", and provenance wording differs between line 83 and line 514 | Header confirmed stale. Lines 83 and 514 agree (both say dated by the owner's statement, no transcript) | **Fixed** (header). Lines 83 and 514 left as they are |
| B-5 | Stale "U-05 OPEN" in closure register, state machine, catalog, runbook, math spec | State machine, catalog and closure register already corrected. Runbook lines and math spec line 206 were still stale | **Fixed** (runbook, math spec). Others already fixed |
| C-1 | State machine line 73 says U-05 and U-06 are OPEN | Current text says APPROVED (P-05, P-10) | **Already fixed** |
| C-2 | State machine section 7 table cells still read OPEN | Section 7 intro marks them historical and the cells now show APPROVED | **Already fixed** |
| C-3 | Catalog lines 170, 37, 245 say U-05 is OPEN | Current text says approved (60 s, configuration, no default, fail closed) | **Already fixed** |
| C-4 | Catalog `TC-RST-001` and `TC-SIM-001` still say OPEN | Current text says approved (P-10, P-06) | **Already fixed** |
| C-5 | Closure register GAP-02 says basis OPEN (U-14) | Current text says resolved (Batch C) | **Already fixed** |
| C-6 | Closure register table rows for U-14, U-15, A6/A7, U-08c read OPEN | Current rows read APPROVED | **Already fixed** |
| C-7 | Runbook lines 117, 118, 120, 133 treat U-05/U-06/U-07/U-08c and U-14/U-15 as open or blocking | Confirmed in 117, 118, 120, 133 and also lines 76, 78, 114 | **Fixed** (all of them) |
| C-8 | Matrix lines 43, 44, 64, 115 | See A-4 | **Fixed** |
| C-9 | Matrix line 70 says 105, catalog says 109 | Matrix line already reads "from 105 here (the catalog's own earlier figure was 109)" | **No defect.** Both numbers are history, 119 is current |
| C-10 | Register line 207 not marked historical | It starts with "[Batch C: resolved, P-06; historical wording]" | **No defect** |
| C-11 | Closure register names `Account.realized_equity` as a posting target | Confirmed. Line 160 already flagged it; line 133 had no flag | **Fixed.** Inline correction added |
| C-12 | Runbook "authorization typed in ChatGPT" looks stray | It is the approval protocol in the Charter (lines 64, 87, 116) | **No defect.** No change |
| C-13 | ADR reconciliation record cites the wrong ADR line | The record cites §2.1 item 3, which is right. The register's G-01 entry wrongly pointed at the note on line 81 | **Fixed** in the register. The record itself is unchanged |
| C-14 | State machine says "example below" but the example is above | Current text says "example above" | **Already fixed** |

## 3. Things that could not be checked

- Whether the Phase 3A supplement's commit and tag claims match Git. Reviewer C could not check this, and the assistant did not verify tag or commit objects, because that was not needed for this batch. They stay as written and unverified. (Section 7 lists exactly which read-only Git commands were run.)
- Anything the two silent reviewers might have found.

## 4. What this record does not do

It does not approve P-11 or P-13, does not close any evidence item, does not change G1 to G4, and does not authorize DEC-4-06.

## 5. Hash discrepancy investigation (added 2026-11-30, remediation batch)

**Question raised:** a later audit report listed hashes for some files that equal the earlier BEFORE values instead of the AFTER values.

**What was checked.** The SHA-256 of every file in `docs/` was recomputed from the working files and compared with two snapshots taken in the previous batch: BEFORE (taken before the first edit) and AFTER (taken after the last edit).

**Result.** For all 10 changed files and the one new file, the **current hash equals the AFTER hash**. None equals the BEFORE hash. No file reverted. The 62 other files in `docs/` equal their BEFORE and AFTER hashes (they never changed).

**What Git can and cannot say.** Every `docs/PHASE4_*` file, the reconciliation record and the supplements are **untracked** (`??`). Git has no committed copy of them, so Git cannot show a revert or a stale inventory for these files. The only tracked docs with changes are `ARCHITECTURE.md` and `PROJECT_STATE.md`, which were already modified before the previous batch and were not touched by it. File modification times for the 10 changed files fall between 01:19 and 01:23 on 2026-11-30, consistent with the edits.

**Conclusion.** The working files are authoritative and match the AFTER values. The cause of the report that showed BEFORE-looking values is **not established**. The most likely reading is that it quoted a different or earlier snapshot, but that is an inference and could not be tested: the source report was not available to this batch. No file was restored or overwritten to make hashes match.

Full hashes are in section 8.

## 6. Test blockers, one by one

None of these four tests has been executed, and none is marked passed. The catalog (`PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md`) agrees with this section.

| Test | Exact missing prerequisite | Status | What would unblock it | Is an expected result supported? |
|---|---|---|---|---|
| `TC-SIZ-004` (maximum-lot clamp) | The tick size of `XAUUSDm` (E-01). MT5 reported 0.001 (owner-provided, unconfirmed). The vector uses a stop distance of 0.004, which fits a 0.001 grid but not a 0.01 grid | **BLOCKED**, and may need redesign | Authoritative tick size (E-01). If the grid is 0.001 the vector can stay. If 0.01, replace it, because no grid-valid stop could produce that clamp | The arithmetic is sound (100.00 / (0.004 × 100) = 250.00 lots, clamped to the 200.00 maximum), but the maximum of 200 is an owner-supplied profile value with no stored artifact (E-02), and whether 0.004 is a valid stop is unknown. So the result is conditional, not supported |
| `TC-FEE-008` (Friday swap) | The Friday multiplier and weekend and holiday handling from an owner-approved schedule entry (E-04). The design baseline says Friday is 1, which contradicts the old expectation of "no Friday swap" | **BLOCKED**. The old expected value is **withdrawn** and the test needs redesign as a schedule-driven vector | Written broker schedule (E-04) and an owner-approved dated schedule entry (D11 A1) | **No.** No Friday result is supported |
| `TC-REG-004` (Phase 3B regression) | A passing full Phase 3B gate, or the owner's written acceptance of the failed gate (G3). Recorded result: 69 tests, 66 passed, 1 skipped, 2 failed. The 3-test diagnostic passed 2 tests and skipped 1, and did not re-run the gate | **BLOCKED** by G3. The old "135 pass" expectation is **withdrawn** as unsupported | An authorized full run that passes, or the owner's acceptance wording in the tracker. After that the test can be restated against the accepted result | **No.** "Zero failures" is not supported by any log |
| `TC-LIQ-007` (sub-$8,000 settlement) | Stated inputs: balance, position, entry and exit prices, volume, commission and swap. None were ever given. The old figure of 7,965.20 had no inputs. Swap would need a verified schedule or the P-03 unresolved marker | **Withdrawn expected value; needs redesign.** It is **not** blocked by U-15, which was approved (P-02, Adverse Equity) | A new vector built from stated inputs under the P4 formulas and labelled as a hypothetical fixture, which the owner approves. Standard Demo commission is the owner-confirmed 0.00 | **No.** The old value is withdrawn. Any new value must be calculated from stated inputs |

Correction made in this batch: the readiness tracker's blocker table had still said `TC-LIQ-007` and several other tests were blocked by P-01 and P-02. Both are approved. The rows were corrected.

## 7. Activity record, by batch and by category

This section keeps three batches apart. Do not read a command from one batch as having been run in another. Scratch files for scripts and snapshots were kept outside the repository, in the session scratchpad.

### 7.1 Earlier audit batch (the batch that created this record and fixed the findings in section 2)

- **File edits (documentation only):** 10 existing docs edited and 1 new doc created, all under `docs/`. No source, test, manifest, frozen or evidence file was edited.
- **Read-only file inspection:** reading files, text searches, listing directories, reading the reviewers' saved transcripts.
- **Documentation validation (scripts, no tests):** a script that recomputed SHA-256 hashes against the three manifests, and a script that checked P-05 wording, the Charter phrase, test IDs, internal `docs/` references, table structure and the 119 count. These are documentation checks. They are not test-gate acceptance and not G5 independent confirmation.
- **Test execution:** **none.** No pytest or any other test run. The frozen Phase 2 tests were not run, so the Charter phrase was verified by text search only.
- **P-15:** the stored diagnostic log was read. It was not rerun.
- **Git, read-only:** `git status`, `git diff` (including `--stat`), and `git show HEAD:<file>` for three files, used only to compare working files with committed bytes. Another read-only `git status --short` confirmed nothing outside `docs/` changed.
- **Git mutation:** **none.** No add, commit, tag, push, reset, restore or checkout.

### 7.2 Remediation batch (hash investigation, test-blocker reconciliation, owner wording)

- **File edits (documentation only):** exactly two files were edited, `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` (test-blocker table, two heading notes, owner wording for G3 and G4) and this record (the appended sections 5 to 9 and the section 3 wording). No other file was edited.
- **Read-only inspection:** reading files and text searches; recomputing SHA-256 hashes of every file in `docs/` with `sha256sum`; comparing them with the two snapshots from the earlier batch.
- **Documentation validation (scripts, no tests):** the manifest-check script (reads files and compares hashes) and the documentation-check script (P-05 wording, Charter phrase by lowercase text search, test IDs, internal references, table structure, the 119 count). Both only read files. They are not test-gate acceptance and not G5 independent confirmation.
- **Test execution and test discovery:** **none.**
- **P-15:** **not rerun.** The stored diagnostic log was not reopened in this batch. The G3 wording in the tracker relies on the inspection recorded in 7.1.
- **Git, read-only:** `git status` (plain and `--short`), `git diff --stat`, `git ls-files`, `git ls-files --error-unmatch <file>` and `git log --oneline -1 -- <file>`. They were used to find out which `docs/` files Git tracks (the `docs/PHASE4_*` files are untracked) and to confirm nothing outside `docs/` changed.
- **Git mutation:** **none.**
- **Frozen artifacts:** none modified. The Charter, the three manifests, ADR-001, the design baseline and the Phase 3A and 3B records are unchanged.

### 7.3 Final read-only verification batch (between the remediation batch and the correction that edited section 7)

- **File edits:** **none.**
- **Activity:** read this record in full; recomputed SHA-256 hashes; reran the manifest-check script; read the frozen Phase 2 test source (`tests/unit/test_phase2_documentation.py`) as text, without running it.
- **Test execution and test discovery:** **none.** **P-15:** not rerun. **Git commands:** **none.** **Git mutation:** none.

### 7.4 Correction batch (the owner-authorized edit of this record)

- **File edits:** this record only (section 7 above, and sections 8 and 9). The tracker and every other file were not edited.
- **Activity:** `sha256sum` snapshots of every file in `docs/` before and after the edit; one run of the read-only manifest-check script after the edit; one read-only `git status --short` after the edit, to confirm that nothing outside `docs/` had changed. No other Git command was run.
- **Not done:** no tests, no test discovery, no P-15 rerun, no Git mutation, no frozen-artifact changes.

## 8. Hash table (SHA-256, complete; verified from the working files on 2026-11-30)

The last column is the hash recomputed at the **start of the remediation batch** (7.2). It is a snapshot from that moment. For the tracker and this record it is superseded, because both were edited afterwards: see section 9 for their final hashes. For the other nine files it equals the "After" value and was re-confirmed in the verification batch (7.3) and the correction batch (7.4).

| File (`docs/`) | Before | After | At remediation start |
|---|---|---|---|
| PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md | 9b89bb705abe315c7e2fa2e344a6d24fb71bc782d11d67c1545982e5f6f651d9 | 11f8988d244e8e1857920a29e8ccd69bb2642f2226886facee595a243686ec05 | = After |
| PHASE4_DECISION_REGISTER.md | b0a2f0e3402b166cb3c4758f487e7bd0515b4cf5d03b7f34fec3740362445680 | 07932aef00c0a143b96d423a9ad629578617b31218c049711c58f998974fb52b | = After |
| PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md | e79787b7d457f90e5899e3dc9dae442de4d9e40b57898f6b16ca89acef4cba35 | f537a5ff3ceb7da188e4b28f2a40560fad40db5129f87ec4aa186db1fae3d130 | = After |
| PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md | 110b3f3aa2a3e20e4085cca8a642d32f674fc791834674be294d97104e3fc4c5 | a79fba56909a17ebc5d96d1e7e91a79f9e74ddeb2ac82ecb408e77144ebb013c | = After |
| PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md | b2598799f645e8ac9aa2afc1f594223b458ded1dec8e733847164e8f55186887 | e4d2040d1a63027c3245f66128f4648b850b8f4a9f166484546750e64c05a58e | = After |
| PHASE4_OWNER_DECISION_PACKET.md | 659bd07b23373c77e2adf1933c4f3eba53c54c34d65563c3d617e2bc0c50306c | 18975cb83c798e634adc7935d4e5c009d4afc331dd349a1669dbf112760a9306 | = After |
| PHASE4_P11_P13_OWNER_REVIEW.md | f16c0160ad00825827a87411cba8ffc5d747f29cc40831d9d58b89d789cb176f | e9d130da45ab66c888bf4ca90ad92e930c60029947f36dfa6d8b4e093621fd9e | = After |
| PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md | a759b701d6471823c67c2647909e534692f92462c71fe625eaed015cf1b4ea9e | af044d05567c528cb3ef3d68d496c4fce9786481d02300dd193eab095864ed3d | = After; **superseded**, final hash in 9.1 |
| PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md | af448ff350359678d6b1693289c0d053cb622b24ab37be4d8a5b32fc64a69df3 | b16482db087c71f777d4ec42de5ae4fd9424c8548ce6e34ded4036551e92fd9b | = After |
| PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md | 63329f4f9dd37e33f5e89ffd4eec80d125de46115d9f4cade76c2b6357ea1ecb | f4986b845155e90f2504aca2cddf5ad150a3b97241ca97fdf26490307fa846d5 | = After |
| PHASE4_FINAL_REVIEW_DISPOSITION.md (new) | none | 9d14c4310856d931215706da73b5991347240328e86176602934effd2c53ac01 | = After; **superseded**, see 9.2 |

## 9. Later edits, and final hashes of the tracker and this record

The tracker and this record were both edited after the "After" snapshot in section 8, in the remediation batch (7.2): the tracker got the test-blocker table, two heading notes and the G3 and G4 owner wording, and this record got sections 5 to 9. This record was edited once more in the correction batch (7.4). The "After" values in the section 8 table for those two files are therefore **historical snapshots, not current hashes.**

### 9.1 Tracker: final hash

The tracker has not been edited since the remediation batch. Its hash was recomputed from the working file at the start of the correction batch (7.4) and matched the value reported at the end of the remediation batch.

| File | Status of this hash | SHA-256 |
|---|---|---|
| `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` | **Current** (recomputed at the start of the correction batch; the tracker was not edited in that batch) | `aa9f539977b60e9bf03c37f7808a143366b788d02922afbc3ff2b3ad51fec9c3` |
| same file | **[Batch E note: the "Current" hash above is also historical. The tracker was edited later (Batch D and Batch E). Recompute its hash from the file; the final hash is in the Batch E completion report, not written here, for the reason in 9.2.]** Historical: earlier-batch "After" snapshot, superseded | `af044d05567c528cb3ef3d68d496c4fce9786481d02300dd193eab095864ed3d` |

### 9.2 This record: why its final hash is not written here

A file's SHA-256 depends on every byte of the file. If this record contained its own final hash, writing that hash into it would change the bytes and so change the hash, and the written value would be wrong the moment it was saved. This record therefore does **not** state its own current hash. Its final hash is given in the completion report of the correction batch, which sits outside this file.

The only hashes of this record that appear here are earlier snapshots, and they are not current:

| Snapshot | Meaning | SHA-256 |
|---|---|---|
| Earlier-batch "After" | The record as first created, before the remediation batch | `9d14c4310856d931215706da73b5991347240328e86176602934effd2c53ac01` |
| Prior snapshot, before the correction batch | The record after the remediation batch, as reported at the end of that batch and recomputed at the start of the correction batch. **Superseded: this file has been edited since.** | `400cbd6841786a9ecb90725d2560797cf29d34e89a570d63899c1bd28917bcc6` |

Anyone checking this record's integrity should compare the file's recomputed hash with the value in the correction batch's completion report, not with either value above.
