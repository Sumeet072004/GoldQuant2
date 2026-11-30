# GoldQuant v2.0 — Phase 4 Readiness Tracker and Critical Path

**Document status:** TRACKING DOCUMENT. NOT AN APPROVAL. Prepared 30 November 2026.
**Phase 4 readiness: NOT READY. DEC-4-06 remains NOT AUTHORIZED.** No gate below is marked READY because of documentation edits. A gate is READY only when its evidence or owner approval exists.

## 0. Status after Batch C (30 November 2026, based on actual evidence)

**Phase 4 readiness: NOT READY. DEC-4-06 remains NOT AUTHORIZED.** Sections 1 to 4 below were written before Batch C and are **historical** where they conflict with this section: for example, §1.2 lists items that Batch C approved (all of P-01 to P-04 and P-06 to P-10), §1.4 and §1.5 list governance and test items that were authorized and carried out (P-12, P-14, P-15 narrowed, P-17), §2 shows gates G1 to G5 as proposals (their actual status is the table below), and §3 says the register was not edited (errata P-17 were applied as notes in register §6 and §10). This section governs.

| Gate | Status | Evidence |
|---|---|---|
| **G1** (decisions P-01 to P-10) | **MET for decision approval and recording** (batch of 2026-11-30). P-01 to P-10 and P-16 are approved and recorded in register §2 Batch C, including P-05 with a 60-second maximum period-opening snapshot valuation age (configurable, no default). The *application* of P-09's module layout depends on the D5 route and is tracked under G2, not G1 | Register §2 Batch C |
| **G2** (governance applied) | **NOT MET, only because A16 is deferred.** Done: G-01 record (`docs/ADR_001_RECONCILIATION_RECORD.md`), D13 supplement (`docs/PHASE3A_COMPLETION_RECORD_SUPPLEMENT.md`), register errata, **and, in Batch D (2026-11-30), the D14 addendum rows A1 to A15 (`docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md`), the Architecture amendments B1.1 to B1.9 with the Rule 11 correction, and the Project State amendments B2.1 to B2.5 (exceptions to B2.1 and B2.4)**. **Not applied: D14 row A16 (deferred by the owner, no replacement text exists).** Whether G2 counts as met without A16 is the owner's call. **Charter: E1 adopted on 2026-11-30, no Charter change is made, so the Charter is no longer part of the G2 work.** The exact wording for owner review is in `docs/PHASE4_P11_P13_OWNER_REVIEW.md` | Governance batch; review document |
| **G3** (Phase 3B gate) | **MET (owner acceptance recorded 2026-11-30).** Owner acceptance, exact wording: *"I accept the full Phase 3B run of 30 November 2026 (68 passed, 1 skipped, 0 failed; evidence file `docs/evidence/PHASE3B_FULL_GATE_20261130.txt`) as satisfying G3. I understand that the cause of the 27 November failures remains unproven."* One authorized full run on 2026-11-30 gave **68 passed, 1 skipped, 0 failed** (69 accounted for, exit code 0). The skip is `tests\unit\test_phase3b_session1.py:340`, reason "Symlinks not supported on this host without elevated privileges", reported directly by `-rs` in that run. That the 27 November skip was the same test remains an inference from run order, and the cause of the 27 November failures stays unproven because that run's context was not recorded. Earlier record: The 3-test diagnostic passed both previously failing tests and showed that `test_symlink_raw_file_rejected` skips with the reason "Symlinks not supported on this host without elevated privileges" in that context. That this was also the skipped test of 2026-11-27 remains an inference. The full 69-test gate was not re-run and the original cause is unproven | `docs/evidence/PHASE3B_FULL_GATE_20261130.txt` (SHA-256 `4a95acd48cd6d8bcb0d1cd6bfdb10486074b63cad65e9470389c88ec12406f92`); `docs/evidence/PHASE3B_DIAGNOSTIC_20261130.txt` |
| **G4** (evidence, or approved fail-closed scoping) | **NOT MET.** **[Batch D: E-07 evidence acquired and verified (`docs/evidence/E07_ENVIRONMENT_20261130.txt`). E-01 to E-06 are outstanding.]** No new authoritative broker artifact received. The owner has **not** yet approved a fail-closed scoping statement. Proposed scoping is below and is not in force | Evidence checklist |
| **G5** (consistency recheck) | **NOT SATISFIED for the current document set (Batch G status).** Historical record, before Batches D to G: **PERFORMED, with limits.** Earlier independent reviews were run after Batch C and their findings were addressed. The last reviewer ("Final post-fix read verification") never delivered a report, and a second late reviewer (packet, checklist, contracts) also delivered none, so those areas have **no independent review of the final state**. In the final bulk-fix batch (2026-11-30, second pass) the reports of the three last reviewers that did deliver (register/catalog/state machine/matrix; batch D sets 1 and 2) were recovered from the reviewer transcripts, every finding was re-checked against the current files, and the dispositions are stored in `docs/PHASE4_FINAL_REVIEW_DISPOSITION.md`. The assistant also ran its own manual and scripted consistency checks (P-05 wording, stale status cells, Charter phrase, test counts and IDs, manifest hashes). **This is a documentation check, not an independent confirmation of the final state and not a readiness approval** | This tracker; `docs/PHASE4_FINAL_REVIEW_DISPOSITION.md`; the final bulk-fix report |

**Batch D (2026-11-30, owner-approved bulk batch).** **APPLIED AND VERIFIED:** D14 addendum A1 to A15 (new file `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md`, A6 kind 2); `docs/ARCHITECTURE.md` B1.1 to B1.9 and the Rule 11 correction; `docs/PROJECT_STATE.md` B2.1 to B2.5 with the named exceptions to B2.1 (unsupported "138 is a static count" sentence removed) and B2.4 ("are recorded as existing locally in", no verification claimed). **DEFERRED:** D14 row A16 and `TC-LIQ-007`. **ACCEPTED DIVERGENCE:** Architecture now says close-only while the frozen `SECURITY.md` and `PERMISSIONS.md` still say existing-position handling is unresolved. **TEST PASSED, G3 MET:** the authorized full Phase 3B run gave 68 passed, 1 skipped, 0 failed, and the owner accepted it as satisfying G3 (see G3). **EVIDENCE VERIFIED:** E-07, interpreter and package versions: system Python 3.12.3 has tzdata 2026.2, pytest 8.3.3 and pytest-asyncio 0.24.0, while the project `.venv` Python 3.12.3 has no tzdata and no pytest, and `ZoneInfo('UTC')` itself fails there. SHA-256 of the E-07 file: `fa433ea1f6296f1b363d157010992f23e22db8352ae96469dcfe9a8c89f85b25`. **EVIDENCE OUTSTANDING:** E-01, E-02, E-03, E-04, E-05, E-06. E-02 needs the owner to run the MT5 script in the owner's own terminal. The assistant did not connect to MT5 or Exness, because automated MT5 connections are prohibited before Phase 12 (Architecture section 8) and no stored dump exists in the repository. **Residuals at Batch D (historical; resolved in Batch E, see below):** Project State still had the line "Duration: ~4.2s" without a supporting log, and Architecture's section 5 diagram still labels Alerts "Circuit Breakers & Ruin Alerts".

**Batch E (2026-11-30, outstanding-issues remediation).** **Current status:** G1 MET; G2 NOT MET (A16 deferred); G3 MET; G4 NOT MET (E-01 to E-06 outstanding, E-07 verified); G5 NOT SATISFIED (the earlier limited documentation check is historical; a final recheck of the current document set remains, after G2); DEC-4-06 NOT AUTHORIZED. Documentation reconciled: stale G3 passages marked as dated history; unsupported `~4.2s` duration removed from `PROJECT_STATE.md`; Architecture's Alerts diagram label and directory comment aligned with approved B1.2; stale tracker hash in the disposition record annotated. **No new evidence exists in the repository for E-01 to E-06.** The owner package `docs/PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` holds the A16 proposal (not applied), the G4 evidence status, one consolidated collection instruction, the environment resolution proposal and the TC-LIQ-007 input list.

**Batch F (2026-11-30, owner-authorized documentation preparation; not implementation authorization and not owner acceptance).** (1) Stale current-status G3 statements were reconciled in the Runbook, Acceptance Gate, Contracts and Test Catalog; dated records and the frozen D14 addendum were not changed. (2) New: `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` (conflicts recorded, none resolved). (3) New: `docs/PHASE4_TEST_FIXTURE_SHEET.md`. (4) New: `docs/PHASE4_ENVIRONMENT_DOCUMENT_DRAFT.md` (both interpreter alternatives; none selected). (5) New: `docs/PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md` (dependency graph and staged-authorization text). Gate status is unchanged: G1 MET, G2 NOT MET (A16), G3 MET, G4 NOT MET, G5 NOT SATISFIED (the earlier limited documentation check is historical; a final recheck of the current document set remains, after G2), DEC-4-06 NOT AUTHORIZED.

**Batch G (2026-11-30, owner-authorized documentation correction; not implementation authorization and not owner acceptance).** Corrected stale current-status statements found by the Batch F verification in the Runbook, Acceptance Gate (a Batch F annotation was moved out of the preserved body into new section 12.5), Test Catalog and this tracker (G5 and `TC-REG-004`); annotated the account-currency wording and aligned the exception-import wording; extended the dependency graph; replaced two unsupported environment claims with log-based statements; re-verified cited sources. Open conflicts were recorded, not resolved (AMB-16 and the others in `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`). G5 is not satisfied by this batch: it is a documentation check, not the G5 recheck. Gate status: G1 MET, G2 NOT MET (A16), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED.

**Round 1 record (2026-11-30, documentation only; not implementation authorization).** **R1-D7a (Option A):** the existing G4 criteria in this tracker are **preserved**. No new six-item interpretation is created. The option 2 wording quoted in the owner-wording section below is **not accepted** (it is stale as to E-07, which is verified for versions), and **no fail-closed scoping is recorded as accepted.** `Checklist E-03` and `Checklist E-06` are **not** added to any alternative route. The corrected option 2 wording in `docs/PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` §9.5 remains a **proposal, not an approval.** **G4 stays NOT MET.** **R1-D2:** sessions are authorized and reviewed sequentially (Session 1, 2, 3, 4); no session is authorized and parallel implementation is not established. Gate table above is unchanged: G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.

**Dated note, 1 December 2026 (AMB-01 and AMB-14 recorded; the gate table above is unchanged).** AMB-01: the existing G4 criterion is List A, the Tracker section 2 gate-table G4 Condition (also option 1 and Tracker item (5)): E-01, E-02 and E-04 either received, or the owner accepts in writing that Sessions proceed with those inputs as fail-closed schema fields (price-grid and swap accrual stay blocked). The Tracker option 2 wording (List B) is a proposed form of that written acceptance and is not accepted (R1-D7a; stale as to E-07). The status inventory E-01 to E-06 (List C) is not a criterion. E-03, E-05 and E-06 are not G4 conditions (R1-D7a). This changes no G4 criterion, adds none, accepts no fail-closed scoping, and leaves G4 NOT MET. AMB-14: engineering drafts do not require separate owner approval. They must be consistent with the approved decisions; G5 (the final consistency recheck of the current document set, after G2) must verify that before DEC-4-06 can be considered. A typed owner authorization for DEC-4-06 (baseline decision table; R1-D7c) remains mandatory and is not given. The drafts' headers (NOT OWNER APPROVED, zero implementation authorized) stay unchanged. G2 NOT MET and G5 NOT SATISFIED are unchanged. G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED.

**Review batch (2026-11-30, later).** Findings of the two independent reviews were fixed (their reports were not stored in the repository). **Final bulk-fix batch, second pass (2026-11-30):** the last delivered review reports were recovered from the reviewer transcripts and their findings resolved or dispositioned (`docs/PHASE4_FINAL_REVIEW_DISPOSITION.md`). Stale OPEN, PROPOSED and BLOCKED cells for U-14, U-15, U-05, U-06 and U-08c were corrected in the register, test catalog, traceability matrix, runbook, closure register and math specification, and markdown rendering faults in `docs/PHASE4_P11_P13_OWNER_REVIEW.md` were fixed. No decision, approved wording or frozen artifact was changed. New governance finding: `PROJECT_CHARTER.md` is in the Phase 2 manifest and still matches its hash, and the frozen Phase 2 tests assert the phrase "counter reset does not automatically authorize" in the Charter and Architecture. The D5 waiver does not cover the Charter. **E1 (no Charter change now) was adopted on 2026-11-30**; E2 and E3 are not pursued. The Charter keeps its manifest hash and the phrase the frozen tests require. **G2 stays not met** because P-11 and the Architecture and Project State parts of P-13 are not approved. **[Current status, Batch G: the P-13 parts were approved and applied in Batch D; G2 is NOT MET only because D14 row A16 is deferred (see the G2 row).]** The 3-test diagnostic is not sufficient to close G3: a full 69-test run under separate authorization, or your written acceptance, is still required. **[Current status (Batch E, 2026-11-30): G3 is MET by the owner's acceptance of the 30 November 2026 full run (68 passed, 1 skipped, 0 failed). This passage is dated history and is not rewritten.]** No fail-closed scoping has been accepted in writing, so G4 stays not met.

**Features that stay blocked or fail closed until their evidence or value exists (proposed scoping, not yet approved):**
- Price-grid validation and tick-based valuation: blocked until tick size and tick value evidence (E-01).
- Swap accrual: blocked until `SYMBOL_POINT` (E-02) and an owner-approved schedule entry (E-04). A missing or uncovered schedule fails closed and does not accrue.
- Non-zero commission: fails closed unless a schedule entry is supplied (E-05).
- Non-UTC timezones, and UTC itself where `zoneinfo` is used: **E-07 verified that the project `.venv` has no tzdata and `ZoneInfo('UTC')` fails there**, while the system interpreter has tzdata 2026.2. Which interpreter Phase 4 uses is not decided. Until tzdata is present in the chosen interpreter, timezone-dependent behavior fails closed.
- Digits and freeze-level dependent validation: blocked until E-02 and E-06.
- Period-opening snapshots: the 60-second maximum valuation age is approved (E-10 resolved). The value comes from explicit configuration with no code default. A missing, invalid or unusable configuration value fails closed, and a snapshot older than the configured limit is rejected. Snapshot validity still depends on dataset fidelity and evidence grades being available at run time.

**Remaining owner approvals and evidence after the final bulk-fix batch (2026-11-30).** **[Batch D update: items (1) to (3) below were approved and applied on 2026-11-30, except D14 row A16, which is deferred. For item (4) a full run passed and the owner accepted it (G3 MET). E-07 is verified. The rest is unchanged.]** The text that follows is the earlier list.
- **Owner approvals:** (1) P-11, the exact D14 addendum wording (review document Part A, rows A1 to A16). (2) P-13 for `ARCHITECTURE.md` rows B1.1 to B1.9, as its own approval. (3) P-13 for `PROJECT_STATE.md` rows B2.1 to B2.5, as its own approval. (4) **DONE:** G3 was satisfied by a full authorized run and the owner's written acceptance of 2026-11-30 (see the G3 row). Historical wording was: either a full 69-test Phase 3B run under separate authorization, or the owner's written acceptance of the failed gate. (5) Written acceptance of the fail-closed scoping statement below, or receipt of E-01, E-02 and E-04 (G4). (6) DEC-4-06, only after G1 to G5. The Charter needs no approval because E1 is adopted.
- **Evidence:** E-01 (tick size, tick value, volume basis), E-02 (stored MT5 dump: `SYMBOL_POINT`, `SYMBOL_DIGITS`, freeze level, volume limits), E-03 (symbol case), E-04 (written swap schedule, DST dates, Friday handling), E-05 (commission legs for any non-zero account), E-06 (freeze level), E-07 (tzdata and package versions for the Phase 4 interpreter). E-10 is resolved. E-08 is partly done. E-09 is deferred to Phase 11/12.

**Exact owner wording prepared for the open gates (nothing below is approved; use only if it states what you intend).**
- **G3, option 1 (run; historical, carried out 2026-11-30 and accepted):** *"I authorize one full run of the Phase 3B test suite (69 tests) in my normal user context, with no edits to frozen files, and nothing more."* The result then decides G3: it counts as met only if the run passes with the failures and skip explained.
- **G3, acceptance of the new run (APPROVED by the owner 2026-11-30; G3 MET; wording as in the G3 row above):** *"I accept the full Phase 3B run of 30 November 2026 (68 passed, 1 skipped, 0 failed; evidence file docs/evidence/PHASE3B_FULL_GATE_20261130.txt) as satisfying G3. I understand the cause of the 27 November failures remains unproven."*
- **G3, option 2 (acceptance of the failed gate; historical and superseded because the 30 November run was accepted; not used):** *"I accept the Phase 3B test gate as not passed (69 tests: 66 passed, 1 skipped, 2 failed on 27 November 2026; the 3-test diagnostic of 30 November 2026 passed 2 and skipped 1), and I accept proceeding without a full re-run."*
- **G4, option 1 (evidence):** deliver E-01, E-02 and E-04 as stored artifacts that meet the acceptance criteria in `docs/PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`.
- **G4, option 2 (fail-closed scoping):** *"I accept that Phase 4 sessions proceed with price-grid validation, tick-based valuation and swap accrual disabled or fail-closed, with non-zero commission rejected and non-UTC zones rejected if tzdata is unverified, until E-01, E-02, E-04, E-05 and E-07 are supplied."*
- **DEC-4-06:** a separate, final sentence from you after G1 to G5. It is not requested now.

**Resolved since the earlier tracker:** U-14, U-15, D11 A6 and A7, U-08c, U-04 principles, OD-9 residual package, U-11 placement (subject to D5), U-03/U-06 details, P-16 slippage source (all Batch C), G-01 route B and record, D13 supplement, register errata.

## 1. Readiness tracker

### 1.1 Resolved and verified (by repository evidence or recorded owner approval)
| Item | Basis |
|---|---|
| DEC-4-07 rounding, ADR-001 design policy, design baseline approval | Repository records |
| D8-B Option B | Repository (`PHASE4_OWNER_DECISION_RECORD.md`) |
| D1, D2, D3, D7 to D12, D14 Option A, D15, OD-1 to OD-11, U-01, U-03 (iii, iv), U-04 Option A, U-08, U-08a, U-08b, U-12, U-13, D11 A1 to A5, A6 (ordinary), A7, D13 route, P4 invariant, P1 snapshot policy | Owner-approved in conversation. **Not yet recorded in the repository** (no date or transcript). The register states this. |
| Draft Phase 4 documents aligned to the register (Batches 2 to 4, second pass today) | Documentation only. **Does not make any gate READY.** |
| Test catalog count (119) and arithmetic | Independently recomputed |
| ADR-001 §3 has 8 numbered categories | Read 30 November 2026 |

### 1.2 Owner decision required
U-14 (P-01), U-15 (P-02), D11 A6 forced-closure swap (P-03), D11 A7 posting (P-04), U-05 criteria and the 60-second valuation age (P-05, approved), U-08c (P-06), U-04 details (P-07), OD-9 residual (P-08), U-11 (P-09), U-03 and U-06 details (P-10). Detail: `docs/PHASE4_OWNER_DECISION_PACKET.md`.

### 1.3 Evidence required
E-01 tick size and value, E-02 point, digits, freeze level and volume limits, E-03 symbol case, E-04 swap schedule, E-05 commission legs, E-06 freeze level, E-07 environment prerequisites. Detail: `docs/PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`.

### 1.4 Governance approval required
D14 addendum text and kinds (P-11), G-01 route (P-12), D5 amendments for Architecture, Project State, Charter (P-13), D13 supplement creation (P-14), register errata (section 3). Detail: `docs/PHASE4_GOVERNANCE_BATCH_PROPOSED.md`.

### 1.5 Test authorization required
Phase 3B diagnostic run (P-15): identify the cause of both `PermissionError` failures and the skipped test, then decide whether the gate is satisfied. Detail: `docs/PHASE3B_GATE_REMEDIATION_PLAN.md`. Any Phase 4 test execution is a later, separate authorization.

### 1.6 Blocked or deferred
| Item | Status |
|---|---|
| Price-grid validation, `TC-SIZ-004` | **Blocked** by E-01 (tick size) |
| `TC-FEE-008` | **Blocked** by E-04 (Friday schedule); its old expected value is withdrawn |
| `TC-RSK-006`, `TC-RUIN-001` to `003`, `TC-ADV-003` | **[Corrected 2026-11-30]** No longer blocked by P-01 or P-02 (both approved). They need numeric inputs |
| `TC-LIQ-007` | **[Corrected 2026-11-30]** Not blocked by P-02 (approved). Its old expected value is withdrawn and it needs a new vector built from stated inputs |
| `TC-REG-004` | **No longer blocked by the Phase 3B gate (G3 MET).** A full run passed on 2026-11-30 and the owner accepted it. The test is specified; it is not restated and not marked passed |

Per-test detail for `TC-SIZ-004`, `TC-FEE-008`, `TC-REG-004` and `TC-LIQ-007`: `docs/PHASE4_FINAL_REVIEW_DISPOSITION.md` section 6.
| Percentage and currency swap methods (OD-7) | Deferred (unsupported in Phase 4) |
| Phase 12 demo behavior of D3 | Deferred to its own gate |
| Slippage application, replay, U-08d reporting | Deferred to Phase 5 |
| Trusted actual-execution evidence format (E-09), live commission and swap, MT5 execution adapters | Deferred to Phase 11/12 |

## 2. Minimal critical path to a DEC-4-06 decision

I propose the following **readiness gates** for you to confirm. They are proposals and not yet your decision.

| Gate | Condition | Owner-dependent? |
|---|---|---|
| **G1** | P-01 to P-10 approved (one reply) | Yes, **true blocker** for Session 4 and for P-09 module layout |
| **G2** | Governance applied: D14 addendum (P-11), D5 Architecture amendment (P-13, needed for module placement), G-01 record (P-12) | Yes. Needs G1 for the U-14 and U-15 text |
| **G3** | Phase 3B gate: diagnostic run done and you accept the outcome (P-15) | **MET 2026-11-30** by owner acceptance of the 68 passed, 1 skipped, 0 failed run. Cause of the 27 November failures remains unproven |
| **G4** | Evidence: E-01, E-02, E-04 either received **or** you accept in writing that Sessions proceed with those inputs as fail-closed schema fields (price-grid and swap accrual stay blocked) | Yes. External wait is the longest lead item |
| **G5** | Final consistency recheck of changed documents against the approved decisions (assistant task, needs no approval) | No |
| **DEC-4-06** | Explicit Phase 4 implementation authorization | **Only after G1 to G5.** Not requested now |

**Parallel streams (can start now, no mutual dependency):**
- Stream A (you): approve the decision packet (G1) and, in the same reply, P-12, P-13, P-14, P-15 if acceptable.
- Stream B (you, external): request E-01, E-02, E-04 from Exness and run the E-02 MT5 script. Longest lead time, start first.
- Stream C (you, one command): authorize and run the P-15 diagnostic.
- Stream D (assistant, after approvals): create the D14 addendum, G-01 record and D13 supplement files, and apply the approved D5 amendments. Each needs its own approval sentence.
- Stream E (assistant): G5 recheck once streams A and D finish.

**True blockers (serial):** G1 before the U-14 and U-15 addendum text. G3 before DEC-4-06. DEC-4-06 after all gates. **Not blockers:** the swap schedule values and tick size block only the features that use them, if you choose the fail-closed scoping in G4.

**Likely partial-start option for your consideration (not a recommendation to authorize anything now):** Session 1 (models and profile schema) needs the module layout (P-09, P-13) and no broker values, so it could be authorized earlier than Session 2 to 4 if you want to stage DEC-4-06 per session. That is your decision.

## 3. Register errata found in the second-pass review (**[Completed 2026-11-30 as P-17, applied as notes; nothing further to do]**)

The Decision Register was not edited in this task, because you asked that approved register entries stay unchanged. The reviews found status text that lags the corrected drafts. None changes an approved decision:
1. §6 "Draft documents" row still describes the pre-correction drafts (equation line numbers, "GAP-01 CLOSED" claims, state machine lines). It should say the drafts were aligned in Batch 2.
2. §6 line "No edit to any file listed here is currently authorized" is out of date. §10 has no revision note for the Batch 2 to 4 alignment.
3. §8 blockers and §4B do not list U-14 and U-15. §9 and §3B do. §9 "Not open" still names the historical U-10.2 formula.
4. REG-STALE-01 cites line numbers in the math spec that moved (line 152 "GAP-01 CLOSED" no longer exists after correction).
5. Cross-reference line numbers in the register to the specs (for example spec line 37 and contracts line 89) are stale.

**Approval wording:** *"I authorize a register maintenance edit for errata 1 to 5, changing no decision, selection or approval."*

## 4. Known remaining weaknesses in the corrected drafts

- The draft Mathematical Specification, Contracts and State Machine still carry some profile-value placeholders (field names, rollover values) marked OPEN. They are not approved designs.
- The Contracts `Trade` record mixes fill-level and trade-level fields. The split is flagged OPEN (U-04).
- D2 versus D12: the register says Phase 4 records actual execution and Phase 5 applies slippage, while D12 simulated liquidation needs a "separate adverse slippage". **The source of the slippage value for a Phase 4 simulated liquidation is not stated anywhere.** It needs your answer, so I have added it as P-16 below.

## P-16 (added) · Slippage source for Phase 4 simulated liquidation (D2, D12) **[APPROVED 2026-11-30, Batch C]**

**a. Question.** For an OHLC-derived simulated liquidation in a Phase 4 backtest, where does the "separate adverse slippage" value come from?
**b. Options.** **A.** A versioned configuration value supplied by the run (D2: explicit price units, never silently zero, missing value rejected). **B.** Zero slippage, labelled. **C.** Defer simulated liquidation slippage to Phase 5.
**c. Recommendation: A.** It follows D2 exactly and avoids a silent zero.
**d. Consequences.** If C, Phase 4 simulated liquidation reports the extreme price with an explicit "slippage not applied" flag, which is a larger change to D12.
**e. Approval wording.** *"I approve P-16 Option A: simulated liquidation uses the versioned D2 slippage configuration, and a missing value fails closed."*
