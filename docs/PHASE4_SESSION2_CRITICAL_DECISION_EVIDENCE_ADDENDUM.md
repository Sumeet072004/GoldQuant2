# GoldQuant v2.0: Phase 4 Session 2 Critical Decision Evidence Addendum

**Date:** 30 November 2026.
**Document status:** EVIDENCE ADDENDUM AND CITATION AUDIT, PREPARATION ONLY. **Every recommendation here is an engineering view marked PENDING OWNER APPROVAL.** Nothing here is an approval, a decision, an amendment or an implementation authorization. It changes no gate, no issue status and no owner decision, and it is not DEC-4-06.

**Governance baseline (unchanged):** G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open 104, resolved 4, reopened 0.

**What this is.** A second pass on `docs/PHASE4_SESSION2_CRITICAL_DECISION_TECHNICAL_REVIEW.md` (the "review"). It reads the sources the review had not fully read, audits the review's citations, and reassesses the three issue closures it proposed. Where this addendum disagrees with the review, section 8 says so and this addendum is the later view.

---

## 1. Previously missing sources now inspected

Hashes (SHA-256, first 16 hex digits) were taken before this pass's analysis.

| Source | Lines | Hash | Coverage this pass |
|---|---:|---|---|
| `PHASE4_DECISION_REGISTER.md` | 545 | `e5e0506d7cf3db81` | Lines 200 to 400 read in full (U-07 remainder through §3C). Lines 1 to 200 and 401 to 511 were read in the review. Lines 512 to 545 (revision notes) still not read |
| `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | 263 | `11f8988d244e8e18` | Lines 1 to 60 read now. Whole file now read |
| `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` | 188 | `f537a5ff3ceb7da1` | Read in full |
| `PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md` | 308 | `b4af6b7fe17476b6` | Read in full (lines 1 to 211, 212 to 281, 282 to 309) |
| `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` | 72 | `6fffef47e72ada0f` | Read in full |
| `PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` | 310 | `425c7da580574d06` | Read in full |
| `PHASE4_TEST_FIXTURE_SHEET.md` | 188 | `5cb4bcfd9507aaac` | Read in full |
| `PHASE4_SESSION5_EXECUTION_BLUEPRINT_DRAFT.md` | 156 | `5f38dd75432f586c` | Read in full |
| `PHASE4_ROUND1_OWNER_DECISION_RECORD.md` | 227 | `af57d83298bdbb96` | Read in full (in the review, re-checked by script now) |
| `PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` | 397 | `ca55a4bae32ef3a6` | Read in full |
| `PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` | 191 | `643eb26a206d9b3b` | Read in full |
| `ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` | 118 | `b1c02469a9589d36` | Read in full |
| `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` | 138 | `a659716c012db804` | Read in full |
| `PROJECT_STATE.md` | 134 | `854dda049c34e782` | Read in full |
| `PHASE3A_COMPLETION_RECORD.md` | 91 | `a85bae9613f0dee2` | Read in full by a delegated reader |
| `PHASE3A_COMPLETION_RECORD_SUPPLEMENT.md` | 24 | `55e197b14077051f` | Read in full by a delegated reader |
| `PHASE3B_COMPLETION_RECORD.md` | 74 | `0c2ece64de496624` | Read in full by a delegated reader |
| `PHASE3B_COMPLETION_RECORD_SUPPLEMENT.md` | 48 | `987ead5b7b762ff3` | Read in full by a delegated reader |
| `PHASE3B_GATE_REMEDIATION_PLAN.md` | 98 | `3d0cd40f1c149fcd` | Read in full by a delegated reader |
| `PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md` | 678 | `ddc9bc7cb3333b59` | **Not read in full.** Lines 20 to 26, 645 to 678 and a keyword search of the whole file |
| `PHASE3_DATA_ENGINE_DESIGN_REVISION23.md` | 2119 | `00db232eae474dac` | **Not read in full.** Keyword search only |
| `PHASE3_DATA_ENGINE_DESIGN_REVISION19..22.md` | n/a | not recorded | **Keyword search only** |

Protected files, unchanged before and after: baseline `a6c66be77c37eeb6667b93acb7a8bd2280b02ddbc737b0408217ad425a8f769d`, D14 addendum `2a66eb63e3925b0a9e21aad5f829dfecc2be95835239acb4e8fbbd6d49c7af49`.

**Limits of the Phase 3 reading.** The five completion and remediation files were read in full by a delegated reader, whose report I rely on for them and did not re-read. The 3B design package and Revisions 19 to 23 were searched by keyword for: accounting, ledger, journal, recovery, commission, fee, adverse, `AccountingEntry`, `RiskSnapshot`, DEC-4-02, DEC-3B-16, two-sided, Phase 4. A keyword search can miss material that uses other words, so "found nothing" below means "found nothing by search", not "proved absent".

---

## 2. Findings for Q9a (adverse evaluator ownership)

**Verified, no change to the review.**
- Baseline line 482 assigns the "adverse bar extreme evaluator" to proposed Session 3, and line 443 lists the adverse-extreme test under `tests/unit/core/test_triggers.py` (lines 439 to 443). Line 477 gives Session 2 "equity tracking". §10 is "Design Proposal Only" (lines 463 to 467).
- Math Spec Eq. 6 (lines 94 to 100) says it is "used exclusively for evaluating worst-case intra-bar excursion against circuit breakers". Eq. 13 (lines 192 to 195) is the Adverse Equity sum over per-position adverse P&L.
- R1-D2 (Round 1 record lines 25 to 27, 30, 34): Session 3 "may be designed independently, against Session 1 outputs only", and "if independent design is used" must not import Session 2; parallel implementation is not authorized. The review's reading (conditional, ordering-based) stands.
- Phase 3A and 3B documents: by search, none mentions the adverse evaluator, `Low_bid`, `High_ask`, accounting posting, commission or DEC-4-02. They give only data-contract facts (the bar carries bid and ask OHLC fields) and "Phase 4 not authorized" boundary lines. The only DEC-3B-16 text found is design package §14.5 (lines 661 to 676), a data rule about the M1 adapter. **No Phase 3A/3B frozen dependency found that constrains moving the evaluator**, subject to the search limit in section 1.

**New evidence bearing on the baseline's mixed signals.**
1. The original Acceptance Gate report (§9, line 207) lists "adverse bar extremes" under Session 2's unblocked work, and not under Session 3 (line 208). Its §4 matrix (line 108) treats intra-bar adverse equity as an accounting capability. This is an assistant-prepared 27 November report whose §9 blocker matrix is marked superseded (§12.2, line 285), so I give it low weight. It points the same way as the Runbook.
2. Register U-15 (line 365) records that baseline line 258 and `TC-ADV-003` both evaluate the ruin floor on worst-case equity across the bar. That ties the adverse valuation to the equity and ruin-floor discussion, and names no session.
3. **`test_triggers.py` conflicts with the Runbook, not only with Session 2.** Runbook §3.3 lists `test_triggers.py` as a Session 3 test module (lines 93 to 95) but its acceptance list is `TC-SIZ`, `TC-TRG`, `TC-AMB` only (line 104). `TC-ADV` is in no Session 3 acceptance list. So baseline line 443 (adverse test in `test_triggers.py`) disagrees with the Runbook on two points: the session and the file. Under Option A the adverse tests would sit in `test_accounting.py`, as the Runbook's Session 2 acceptance implies (line 83).
4. The Round 1 package (line 116) treats baseline line 476 (Session 2 golden-vector file) as consistent with Session 2 and not needing correction. It names only line 482 as needing a governed correction (line 120). **Line 443 is not named there**, so the review's addition of line 443 is new and is the owner's to confirm.

**Option A remains defensible. PENDING OWNER APPROVAL.** The ordering argument (Session 2 precedes Session 3 and owns Eq. 13) is unchanged. One caution: whether code inside `goldquant.core` may import other `goldquant.core` modules at all is itself open (`IX-OI-11`, integration review line 239; Architecture line 58 lists "Any goldquant.* module" as prohibited for core). The statement "Session 2 cannot import Session 3" rests on ordering, not on a settled import rule.

**What exact amendment is needed.** Baseline line 482 and line 443 (not 482 alone). `ARCHITECTURE.md` needs no change, since it assigns no session. Runbook §3.2, §3.3, Contracts §4.1 and RTM `REQ-011` already say Session 2.

**Route for the baseline text: I am changing my earlier weighting.** The review called a decision record with a precedence note (M1) "the minimum". Reading the register again, D14 Option A (register line 72) says: "The design baseline stays unchanged. Future approved changes go through separately governed addenda." D14 kinds are defined at register lines 229 to 232: kind 3 is changing an approved design choice and "needs the owner's explicit approval of the substantive change". A move of a scope item is a change to design text, so the prescribed route is an addendum or supplement row (M2). M1 is adequate only if the owner states that baseline §10 is a non-governing proposal (its own label supports this, lines 463 to 467). **So: M2 is the route D14 describes; M1 is acceptable only with that owner statement.** Either way the baseline and the existing D14 addendum stay unedited, and an M2 row would live in a new supplement. PENDING OWNER APPROVAL.

---

## 3. Findings for Q1a/Q1b (`AccountingEntry`, `RiskSnapshot`)

**Where each term appears (search of all `docs/*.md`).** `AccountingEntry` and `RiskSnapshot` appear in the Contracts (§3.8 B and C), the Decision Register (**only** the R1-D6b row, line 106, and only `AccountingEntry`), the Round 1 record and package, the remaining-decisions file, the issue register, the integration review, and the Session 1 to 4 blueprints, gap analysis and owner package. They do **not** appear in the baseline, D14 addendum, Architecture, Runbook, RTM, Math Spec, Test Catalog, State Machine, ADR-001, Tracker, Closure Register, Acceptance Gate, Fixture Sheet or `PROJECT_STATE.md`.

**Consequences of that.**
- **`RiskSnapshot` has no approved decision behind it.** Its only definition is the draft Contracts §3.8 B. The State Machine and Math Spec use "snapshot" only for the period-opening snapshot (State Machine §3.1, Math Spec Eq. 15). The review's caution about the name collision is confirmed.
- **No protected file needs amending for Q1.** Confirmed.

**R1-D6b, directly verified (record lines 66 to 80).** Four parts: (1) domain semantics, (2) journal interface, (3) "Mapping `AccountingEntry` records onto journal events", (4) persistence implementation and session ownership. Approved semantics preserved: only a final `TRADE_NET` settlement moves Balance, commission and swap are components, provisional amounts post no cash. No field, event ID, idempotency format or storage detail is invented. Verified.

**`TC-REC-006`, directly verified, and my earlier use of it is weaker than stated.** The catalog text is only "State reconciliation: Ledger entries sum exactly to final account balance" (line 208); the fixture sheet marks it INCOMPLETE, "no numbers stated" (line 153). The State Machine uses "ledger journal" for the journal (§6.1 item 4, line 172). So "ledger entries" in `TC-REC-006` can be read as journaled records in general, not necessarily `AccountingEntry` objects. **The review's argument that recovery needs `AccountingEntry` visible in core (review §4.2, reason 2, and §1 item 6) is an inference, and a weak one. I withdraw it as a main reason.** What remains is that Session 4's `reconstruct_account_state()` is in `goldquant.core.risk` (Runbook line 118) and core may not import `goldquant.persistence` (Architecture line 58), so whatever record type recovery reads back must be visible in core. That is true of the journal event payload as well as of `AccountingEntry`.

**What still supports the review's ownership view (all structural; no source states it).**
- Architecture line 64: `goldquant.persistence` "implements the journal interface defined in `core`". The persistence package implements; it does not define core types.
- Round 1 record lines 111 to 112 (R1-D1 item 2): the persistence session implements the adapter "behind the Session 1 interface", and persistence implementation "stays outside `goldquant.core`".
- Round 1 record §2C (lines 142 to 150): Session 2 owns "accounting semantics and posting shape"; the persistence session owns mapping Session 2 outputs and the adapter.
- Contracts §3.8 C draft fields (lines 256 to 259) cannot carry the settlement facts P-03, P-04 and Eq. 10 require (components, full-precision net, unposted status). So the posting output and `AccountingEntry` cannot be the same type without adding fields, which R1-D6b forbids inventing here.

**Verdicts. PENDING OWNER APPROVAL.**
- **Separate Session 2 posting output and `AccountingEntry` types: consistent with the approved architecture.** Supported.
- **Session 2 defines `AccountingEntry` semantics: supported as the reading that fits R1-D1 §2C and R1-D6b best.** It is an inference, not a stated assignment. The owner should confirm it.
- **Persistence owns only mapping and storage: supported** (Architecture line 64; record lines 111 to 112, 142 to 150).
- **Session 4 defines `RiskSnapshot`: supported only by scope** (Session 4 draft blueprint R2 and R3, S4-OI-02, line 372). No approved decision mentions the type, and Session 4 may find it is the same as `RiskAssessment` or unneeded.
- **Hosting is separate.** Whether the dataclass is hosted in Session 1's `models.py` or a producer module is an R1-D6a question the sources do not settle.

**Everything that could still prevent `OI-07` closure.**
1. Both types must be assigned and the assignment recorded in a non-frozen document. The Runbook §3.1 to §3.4 name neither (line 61 lists the Session 1 types without them), and the Round 1 record says the mapping clarification "does not say which session defines" them (line 160).
2. `RiskSnapshot` versus `RiskAssessment` (`S4-OI-02`): assignment can proceed, but the shape question stays.
3. Whether `AccountingEntry` is kept, changed or retired.
4. Whether the owner accepts my inference about R1-D6b part 1 and §2C.
5. Hosting under R1-D6a (and `IX-OI-16`, whether Session 1 may be accepted with deferred fields).
6. The persistence session still has no name, scope, tests or estimate, and the structural Runbook amendment is unapplied (Remaining decisions §1.10, lines 231 to 240). That does not block an assignment, but it blocks any claim that the mapping is specified.
7. `S2-OI-05`, `S2-OI-06`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `S4-OI-16`, `IX-OI-02`: not preconditions of the assignment itself, but they keep the surrounding contract unfinished.

No field or interface is added by this addendum.

---

## 4. Findings for Q11c (DEC-4-02)

**Current status of DEC-4-02.** An open item in the baseline §11 table ("Partially Evidenced; Live/Tier Scope Unresolved", line 498), still unresolved for closure after D14 A10 (addendum line 36 and 47). Register U-10.10 (line 247): unresolved. No Decision Register §2 row records an owner decision about it. The Closure Register (lines 63 to 69) calls it an accepted Standard Demo observation, non-blocking for Standard Demo research. That is a draft, and the Closure Register says it is not the authoritative record (its header, line 8). Verified.

**The baseline's blocking wording.** Line 498: blocker cell "YES (Blocks fee accounting in Session 2)". Its "Required Owner Action" cell names an alternative to the live-tier schedule: "or confirmation that target demo account is Standard tier". D14 A9 (addendum line 35) corrected only the DEC-4-07 blocker cell. Verified.

**Behavior already approved.** P-07 item 4 (register line 90): non-zero commission fails closed unless an owner-approved schedule entry is supplied, and until evidence exists only the Standard Demo zero observation is used. OD-1 (line 57) and the P4 invariant (line 80) fix accrual timing and the single deduction. DEC-4-07 fixes the single quantization. Verified.

**New caution: do not let Q11c be read as the G4 fail-closed scoping.** The Tracker lists "Non-zero commission: fails closed unless a schedule entry is supplied (E-05)" under "proposed scoping, not yet approved" (Tracker line 33). Its G4 option 2 wording names five evidence items including E-05 (line 47), and R1-D7a recorded that "no fail-closed scoping is recorded as accepted" and that G4 stays NOT MET (record lines 82 to 91). P-07 item 4 is approved behavior policy; the Tracker's scoping is a proposed way of *satisfying G4 without evidence*. They are different. Any owner decision on Q11c should say that it decides Session 2's fee scope only and is not an acceptance of the G4 option 2 scoping. Otherwise it could be read as accepting the scoping that R1-D7a left unaccepted.

**What remains undecided.** Which fills are commission-bearing and the entry/exit leg split (checklist E-05, line 14; register §7, line 466; Math Spec line 120); any non-zero value or non-Standard-Demo account; whether the baseline's "blocks fee accounting in Session 2" wording stands.

**Independent work that can be specified without that decision.** Commission formula shape, OD-1 accrual timing, commission as a component of the single settlement, the explicit-zero Standard Demo case, and fail-closed rejection of non-zero commission. `TC-DEC-008/009` (catalog lines 80 to 91, fixture sheet COMPLETE, lines 47 to 48) and `TC-DEC-010` contain no fee input. `TC-FEE-001` is the zero-commission case (fixture sheet line 85). `TC-FEE-002` is a hypothetical $3.50 fixture (line 86).

**Option B: explicit governed clarification, or a broader amendment?** A narrow clarification is enough. The precedent is D14 A9: a one-row addendum item that corrected one blocker cell (kind 2 there, because the status was stale). A row for line 498 would state what DEC-4-02 blocks and leave its status and its other wording alone. It would need an owner-chosen kind: kind 2 if the owner regards the cell as stale given P-07 item 4, kind 3 if it is a substantive narrowing (register lines 229 to 232). It does not need a broader amendment of baseline §11. Baseline line 71 ("blocks DEC-4-02") and the Runbook graph edge (line 26) would stay as written unless separately corrected. The alternative that touches no frozen text is Option D, a recorded owner confirmation that the target is the Standard tier, which is the baseline's own stated alternative (line 498). Option D by itself leaves the "YES" cell textually unchanged, so whether it flips the blocker would still need the owner to say. **PENDING OWNER APPROVAL.** DEC-4-02's status and wording are not changed by this addendum.

---

## 5. Critical citation audit

**Method.** I extracted every line-numbered citation in the review that supports Q9a, Q1a/Q1b and Q11c (133 file-and-line claims, across 20 files) and checked, by script, that the cited line contains the quoted or paraphrased subject. I then re-read the context for each mismatch.

| Result | Count | Detail |
|---|---:|---|
| Line matched the cited subject | 126 | |
| Terminal encoding artifact only | 2 | Runbook lines 84 and 105 ("6 – 8", "4 – 6"): the file's en dash prints garbled in this terminal. Content correct |
| Citation range, not a single line | 3 | Session 1 blueprint lines 58 to 59 (heading at 58, content at 59), gap analysis §4 lines 68 to 74 (heading at 68, `OI-07` text at 70), Round 1 record line 42 (the R1-D4 sentence is there; my search term was wrong). All correct as written |
| **Wrong line, corrected in the review** | 2 | (1) "Parallel implementation is not authorized (line 31)" is line 30 of the Round 1 record. (2) The package quotation "AccountingEntry, if kept, is the journal-side record..." is at package line 139, not 140 |

**Corrections made to the review (the only edits to it).** Both are factual line-number fixes that alter no decision, no recommendation and no meaning.

| | Before | After |
|---|---|---|
| Review §3.5 | "Parallel implementation is not authorized (line 31)" | "... (line 30)" |
| Review §4.2 | "(Q1, line 140)" | "(Q1, line 139)" |

Hashes of the review: **before** `9c3e4825ded558b2bc919d66e3cc9c0d472ea0143e9ff5c12b77f368b4e8fe5a`, **after** `d278b7a00ff5963db7cda9a5148fc986ab1fa99570b8d6b0209c652dbc8c8d9c`.

**Unsupported or weak inferences found in the review (flagged, not edited in the review).**

| # | Review passage | Status |
|---|---|---|
| 1 | §1 item 6 and §4.2 reason 2: `TC-REC-006` shows recovery needs `AccountingEntry` in core | **Weak inference.** "Ledger entries" is undefined and the State Machine calls the journal the "ledger journal" (section 3 above). Withdrawn as a main reason |
| 2 | §3.10: M1 is "the minimum" route | **Reweighted.** D14 Option A points to an addendum route (section 2 above) |
| 3 | §3.5 and §3.9: "Session 2 cannot import Session 3" | Rests on ordering. Intra-core imports are themselves open (`IX-OI-11`) |
| 4 | §4.2 point 1: R1-D6b part 1 and R1-D1 §2C fit together if `AccountingEntry` semantics are Session 2's | **Inference**, already labelled as such. No source states it |
| 5 | §5.7: the Runbook named `TC-DUR` for Session 4 before a persistence session existed | **Inference**, already labelled |
| 6 | §2.3: "Gate 4" and "G4" may be different | **Now verified.** Round 1 package line 212: the Gate report's "Gate 4" is the Regression and Audit stage, "a different thing from the G4 readiness gate". Gate report §9 line 210 confirms |
| 7 | §3.4: "No document makes Session 3 a consumer of the evaluator" | Re-checked against Runbook §3.3, the Session 3 blueprint and the Phase 3 files by search. Still true |

**Fact, approved decision, historical interpretation, recommendation.** The review keeps these apart in its labels. The additional classification from this pass: the Gate report's Session 2 listing of adverse extremes is historical interpretation (superseded in part); the Tracker's fail-closed scoping list is a proposal; P-07 item 4, R1-D2, R1-D6b and R1-D1 §2C are approved decisions; everything about ownership of `AccountingEntry` and `RiskSnapshot` is recommendation or inference.

---

## 6. Issue-closure reassessment

No status is changed. Full entries read: issue register lines 94, 114, 115 and the closure method in its §1 to §3; Session 2 blueprint line 379; Session 3 blueprint line 306; integration review §5 (line 168) and §7.

### `S3-OI-01` (register line 115: "OPEN — conflict between authoritative documents")

- **The issue as written** (integration review line 168): "Decision needed: which session owns adverse bar valuation **and its tests**."
- **Would Q9a satisfy it?** For the valuation, yes. For "its tests", only partly: under Option A, `TC-ADV-001/002/004/005/006` follow the evaluator to Session 2, but `TC-ADV-003` is R1-D3b (`S2-OI-03`), which stays open. So Q9a alone answers half of the issue as written.
- **What else is needed:** the governance record for baseline lines 482 and 443 (route M2, or M1 with the "non-governing" statement); and either R1-D3b decided, or an owner statement that the issue is closed for the valuation only and `TC-ADV-003` stays under `S2-OI-03`.
- **When:** documentation only. It needs no implementation evidence. It can be closable after the approval and the record, subject to the register's own verification, but not on Q9a alone.

### `S2-OI-16` (register line 114: "OPEN — owner decision required"; blueprint line 379)

- **The issue as written:** the Runbook graph makes DEC-4-02 feed Session 2; register U-10.10 lists it as unresolved; "whether DEC-4-02 still gates Session 2 beyond the commission-bearing-fill evidence is not clear".
- **Would Q11c satisfy it?** Yes, if the owner states what DEC-4-02 gates (Option B) or records the target-scope confirmation (Option D). That answers the question the issue asks.
- **What else is needed:** the governance record for baseline line 498 if Option B is chosen; a note on the Runbook graph edge (the graph is already marked incomplete, `AMB-15` open); the wording that keeps this separate from the G4 scoping (section 4). `S2-OI-01`, `S2-OI-09`, `S2-OI-10` and `AMB-08` are unaffected.
- **When:** documentation only. No implementation evidence is required for the question asked. E-05 evidence stays outstanding and is a separate matter.

### `OI-07` (register line 94: "OPEN — owner decision required: Session assignment for RiskSnapshot and AccountingEntry")

- **The issue as written** (Session 1 blueprint line 324): the two types "appear in the Contracts but not in the Runbook's Session 1 list or any other session list".
- **Would Q1b satisfy it?** Yes for the assignment, if both types are assigned together.
- **What else is needed:** the seven items in section 3 above. The one that matters most is a recorded assignment in the Runbook or Contracts, because the issue's wording is about the absence of the types from the session lists. Nothing else about shapes, fields or persistence is part of this issue's own condition.
- **When:** documentation only, after approval and the recording step. It does not depend on implementation. It does not depend on `S2-OI-05` or `S2-OI-06`, but those keep the contract unfinished.

**Summary.** None closes immediately on approval alone. `S3-OI-01` additionally depends on `TC-ADV-003` (R1-D3b). `S2-OI-16` and `OI-07` can close on approval plus a governance or documentation record. None needs implementation or specification evidence for the question it asks.

---

## 7. Remaining uncertainty

- Decision Register lines 512 to 545 (revision notes) not read.
- The 3B design package (678 lines) and Phase 3 Revisions 19 to 23 were searched, not read. Material using other vocabulary could exist.
- The delegated reader's report on five Phase 3 files was relied on without re-reading.
- Whether the register's own verification method would accept route M1 for `S3-OI-01` is not stated in any source I read.
- Which kind (2 or 3) a line 498 clarification would be is the owner's call.
- Whether `AccountingEntry` stays at all.
- `TC-REC-006`'s "ledger entries" is undefined.
- I did not check `tests/` or run anything.

---

## 8. Updated recommended owner-decision sequence (PENDING OWNER APPROVAL)

Changes from the review's section 7 are marked.

1. **Q9a**, with the owner stating the route for baseline lines 482 **and 443**. **Changed:** M2 (supplement row) is the route D14 Option A describes; M1 only if the owner states §10 is non-governing. Say separately whether `S3-OI-01` is meant to close for the valuation only, with `TC-ADV-003` left to R1-D3b.
2. **Q11c**, in either order with step 1. **Changed:** word it so it is not an acceptance of the Tracker's G4 fail-closed scoping (Tracker lines 33 and 47; R1-D7a). Choose Option B (narrow clarification of line 498) or Option D (recorded Standard-tier confirmation).
3. **Q1a principle** (separate types; derivation direction; `AccountingEntry` stays a core domain type with its field list open). **Changed:** the owner should confirm the R1-D6b/§2C reading explicitly, since it is an inference, and should not rely on `TC-REC-006`.
4. **Q1b**: `AccountingEntry` semantics to Session 2, `RiskSnapshot` to Session 4, decided together, plus a recorded assignment in the Runbook or Contracts. Hosting separately under R1-D6a.
5. **Later, outside this review:** Q2, Q3, Q9b (R1-D3b), then the final Session 2 test list.

Recommendations that are unchanged: Q9a Option A, Q1a separate types, Q1b `AccountingEntry` to Session 2 and `RiskSnapshot` to Session 4, Q11c Option B (or D).

**Preserved:** G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open 104, resolved 4, reopened 0. No decision, issue status or gate changed. The SHA-256 of this file is given in the hand-over message.
