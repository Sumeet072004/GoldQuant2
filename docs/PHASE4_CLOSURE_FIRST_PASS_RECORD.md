# Phase 4 Closure-First Pass Record

**Date:** 30 November 2026. **DOCUMENTATION RECORD. NOT AN OWNER DECISION. NOT IMPLEMENTATION AUTHORIZATION. NO RECOMMENDATION BELOW IS APPROVED.**
G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED. **DEC-4-06 NOT AUTHORIZED.** No source, test, config, dependency, MT5/broker or Git action. Frozen Phase 1 to 3B files, the Phase 4 baseline and the D14 addendum are untouched.

## 1. Result of this pass, stated plainly
The register's dispositions for the 104 OPEN issues (`PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` section 4) were reviewed, and the three Session 2 documents were checked for issues that approval alone could close. **The original sources behind each of the 104 issues were not individually re-read in that pass; they were checked in the later verification (`PHASE4_OWNER_DECISION_HANDOFF.md` section 1) for the 54 owner-decision issues and the conflicts.** **No further issue was found to meet its acceptance criteria on existing approved decisions and evidence, so none is closed.** The register's second pass already took every issue that could be closed from approved sources. What is left needs an owner decision (54), a drafted specification that depends on such decisions (41), a governed reconciliation (4), external evidence (4), or a verification that depends on other items (1).

One authorised correction was made: the Contracts draft now carries the approved D14 row A3 status set (section 5). It does not close OI-10, because the field-versus-sub-state question is still open.

| Category | Count |
|---|---:|
| Open issues | 104 |
| Resolved issues | 4 |
| Reopened issues | 0 |

## 2. Consolidated Session 2 decision section: Q9a, Q1a/Q1b, Q11c
Sources: owner package (`PHASE4_SESSION2_OWNER_DECISION_PACKAGE.md`), technical review (`..._TECHNICAL_REVIEW.md`), evidence addendum (`..._EVIDENCE_ADDENDUM.md`, which is the later view where they differ). All recommendations are engineering views, **PENDING OWNER APPROVAL**.

### Q9a. Who owns `calculate_adverse_bar_pnl` (R1-D3a)
- **Decision required:** assign the adverse bar evaluator (Math Spec Eq. 6, feeding Eq. 13 adverse equity) to Session 2 or Session 3.
- **Recommended:** Option A, Session 2.
- **Supporting evidence (the Runbook, Contracts and RTM are drafts, not approved; R1-D2 is approved):** Runbook sections 3.2/3.3 and Contracts 4.1 and RTM REQ-011 already say Session 2; baseline line 477 gives Session 2 equity tracking; R1-D2 (approved) orders Session 2 before Session 3 and bars an independently designed Session 3 from importing Session 2. Phase 3A/3B files constrain nothing here (keyword search only).
- **Conflicting or unapproved wording:** baseline line 482 (evaluator in Session 3) and line 443 (adverse test in `test_triggers.py`). The baseline section 10 is labelled "Design Proposal Only". The Round 1 package named line 482 only; line 443 is a new addition the owner must confirm. `TC-ADV` appears in no Session 3 acceptance list.
- **Documents needing amendment:** baseline lines 482 and 443 only, through a **new supplement row** (route M2, the D14 Option A route). Route M1 (decision record with a precedence note) is enough only if the owner states section 10 is non-governing. The baseline and D14 addendum stay unedited either way.
- **Issue IDs affected:** S3-OI-01 (valuation part), S2-OI-03 (not affected; R1-D3b owns `TC-ADV-003`), S3-OI-19 (indirect).
- **If approved:** Session 2 function list fixed; `TC-ADV-001/002/004/005/006` follow to Session 2. S3-OI-01 can close only after the governance record exists **and** the owner says whether it closes for the valuation only, with `TC-ADV-003` left to R1-D3b.
- **If rejected (Session 3):** line 482 stands. Session 2 is built first and cannot call a Session 3 function, so its Adverse Equity aggregation (Eq. 13) would have to accept per-position adverse P&L as a supplied value, with a later component computing it (technical review section 3.5). Runbook, Contracts and RTM would need correcting to Session 3. **[Corrected in the verification pass: this bullet previously said Session 3 would need an interface to receive Session 2 inputs, which reversed the direction.]**

### Q1a/Q1b. `AccountingEntry`, `RiskSnapshot`
- **Decision required:** (Q1a) is the Session 2 posting output the same type as `AccountingEntry`, and which way does derivation run; (Q1b) which session defines each of the two types.
- **Recommended (technical review and evidence addendum, the later view):** Q1a separate types with a defined derivation; `AccountingEntry` stays a core domain type (not journal-side only), field list still open. Q1b `AccountingEntry` to Session 2, `RiskSnapshot` to Session 4, decided together. **This differs from the owner decision package, which recommends the persistence session for `AccountingEntry` (package Q1b, line 142) and describes it as the journal-side record (line 139). [Added in the verification pass; this divergence was not stated here before.]**
- **Supporting approved evidence:** R1-D6b parts 1 to 4; R1-D1 section 2C (Session 2 owns accounting semantics and posting shape; the persistence session maps and persists); Architecture line 64 (persistence implements an interface defined in core); Contracts 3.8 C draft fields cannot carry the settlement facts P-03, P-04 and Eq. 10 need.
- **Conflicting or unapproved wording:** no approved source names an owner for either type. The ownership reading is an **inference** from R1-D6b and section 2C; the owner should confirm it explicitly. `TC-REC-006` must not be relied on (its "ledger entries" is undefined). `RiskSnapshot` has no approved decision at all and may duplicate `RiskAssessment` (S4-OI-02). Contracts 3.8 B/C are draft.
- **Documents needing amendment:** none protected. Record the assignment in Runbook sections 3.1 to 3.4 or Contracts 3.8 (non-frozen drafts). Hosting in Session 1 `models.py` versus a producer module is a separate R1-D6a decision.
- **Issue IDs affected:** OI-07 (closable on approval plus the recorded assignment). Not decided by it: S2-OI-05, S2-OI-06, IX-OI-05, S4-OI-05, IX-OI-06, S4-OI-16, IX-OI-02, S4-OI-02, IX-OI-16.
- **If approved:** OI-07 can close after the assignment is recorded and verified; Q1b `RiskSnapshot` also feeds S4-OI-02. Settlement shape still needs Q2/Q3.
- **If rejected:** OI-07 stays open; Session 2 contract and the persistence session input contract stay undefined.

### Q11c. Does DEC-4-02 still gate Session 2
- **Decision required:** what DEC-4-02 blocks (baseline line 498 says "YES, blocks fee accounting in Session 2").
- **Recommended (technical review and addendum):** Option B, a narrow governed clarification of line 498 (a one-row supplement item; kind 2 if stale given P-07 item 4, kind 3 if a substantive narrowing, the owner's call). Until a governed route exists, the literal baseline wording stands. **The owner package instead recommends option (i): DEC-4-02 is satisfied for Session 2 (package line 214); the review prefers B because (i) reads as a status change and the package itself calls it a genuine owner call. [Divergence added in the verification pass.]** Alternative Option D: a recorded owner confirmation that the target is Standard tier, which is the baseline's own stated alternative.
- **Supporting approved evidence:** P-07 item 4 (non-zero commission fails closed without an owner-approved schedule; only the Standard Demo zero observation is used meanwhile); OD-1 and P4 (accrual timing and single deduction); DEC-4-07 (single quantization); D14 A9 as the precedent for a one-row correction.
- **Conflicting or unapproved wording:** baseline line 498 and line 71, and the Runbook graph edge (line 26), still read as a block. The Tracker's "fail-closed scoping" (Tracker lines 33 and 47) is a **proposal** that R1-D7a left unaccepted. **The Q11c wording must state that it decides Session 2 fee scope only and is not acceptance of the G4 fail-closed scoping.** E-05 stays outstanding either way.
- **Documents needing amendment:** baseline line 498 (supplement row, Option B only). Option D alone leaves the cell textually "YES", so the owner must also say whether the blocker flips. Runbook graph edge gets a note (graph already incomplete, AMB-15).
- **Issue IDs affected:** S2-OI-16 (closable on decision plus record). Not affected: S2-OI-01, S2-OI-09, S2-OI-10, AMB-08. Related but separate: AMB-01 (G4), E-05.
- **If approved:** Session 2 can specify commission formula shape, the explicit-zero case and fail-closed handling without waiting for E-05. DEC-4-02 status is unchanged.
- **If rejected:** the "blocks Session 2 fee accounting" reading stands and Session 2 fee scope stays unsettled.

**Suggested order:** Q9a, Q11c (either order), Q1a, then Q1b. Q2, Q3 and Q9b follow, then the final Session 2 test list.

## 3. Owner decisions required: consolidated list (54 issues)
Grouped so each owner answer can clear several issues. IDs are from register section 4.
- **A. Session 2 package above:** S2-OI-16 and OI-07 are in the 54. S3-OI-01 is a conflict issue, **not** one of the 54.
- **B. Numeric and decimal policy (7):** OI-05, OI-06, S2-OI-08, S3-OI-09, S4-OI-10 (one root: Decimal context and inexact-quotient handling), AMB-09 (equity precision), S2-OI-15 (remainder rule).
- **C. Ownership and session assignment (19):** OI-07, S2-OI-01, S2-OI-03 (R1-D3b), S2-OI-04, S2-OI-16, S3-OI-19, S4-OI-05, S4-OI-12, S4-OI-15, S4-OI-19, IX-OI-01, IX-OI-03, IX-OI-05, IX-OI-06, IX-OI-12, IX-OI-14, IX-OI-15, AMB-10 (exception hierarchy), AMB-16 (unsupported-currency exception).
- **D. Sizing, trigger and evaluation semantics (13):** OI-01, S2-OI-13, S3-OI-04, S3-OI-05, S3-OI-13, S3-OI-14, S3-OI-15, S3-OI-17, S3-OI-18, S3-OI-20, S4-OI-08, S4-OI-17, IX-OI-07.
- **E. Governance and gates (11):** AMB-01 (G4 evidence list), AMB-02, AMB-03, AMB-04, AMB-05, AMB-08, AMB-11 (A16), AMB-14, AMB-15, IX-OI-16, IX-OI-17.
- **F. Session 5 (4):** S5-OI-01 to S5-OI-04.
(Groups B to F add to 7 + 19 + 13 + 11 + 4 = 54. Group A repeats S2-OI-16 and OI-07, already counted in C, and S3-OI-01 is outside the 54. **Correction:** an earlier version said group A held three of the 54. Also, IX-OI-17 (margin) sits in group E and is listed as needing a decision, but R1-D5 (approved for documentation recording) already defers margin to Phase 11/12; the register keeps it OPEN, so it is a candidate for re-verification, not a fresh question. The consolidated groups are in `PHASE4_OWNER_DECISION_HANDOFF.md`.)

Each answer must come from the owner. Nothing in this list is inferred as approved. Several items (B, C) can be answered in one sentence each; B is a single root decision.

## 4. Conflicts (4): exact statements and the governed route
| ID | Conflicting statements | Route |
|---|---|---|
| S3-OI-01 | Baseline line 482 (adverse evaluator in Session 3) and line 443 (`test_triggers.py`) versus Runbook 3.2/3.3, Contracts 4.1, RTM REQ-011 (Session 2) | Q9a decision, then a supplement row (M2) |
| S4-OI-01 | Session 4 blueprint: Runbook planned `risk.py` and `liquidation.py`; baseline lines 484 to 487, RTM REQ-21 to 23, the State Machine and Architecture line 58 place liquidation in `core.risk`; the Runbook names no liquidation test module | R1-D4 fixed the module as `risk.py`, and the Runbook already strikes `liquidation.py` (Runbook line 113). **Module conflict is reconciled in the Runbook; what remains is the liquidation test-file layout (also S4-OI-19).** Needs an owner statement on test placement, then a Runbook note |
| IX-OI-11 | Architecture line 58 lists "Any `goldquant.*` module" as prohibited for `goldquant.core`, while the Session 2 and 3 blueprints have core modules import Session 1 modules (integration review IX-OI-11). This is a literal-reading conflict; no source states whether intra-core imports are permitted | Owner clarification of the rule's scope, recorded through a governed Architecture amendment (the working tree shows Architecture as already modified; its route was not checked here) |
| AMB-06 | Ambiguity notes AMB-06: baseline lines 85 to 89 give the break to 23:00 and line 397 to 23:01; baseline line 278 gives the swap rollover at 21:58 to 22:01 UTC; `PROJECT_STATE.md` line 90 and `TC-PRF-006/007` agree with the 23:01 variants; the Math Specification reports 21:00/22:00 GMT+0 as OPEN | The values are unevidenced (E-04). The notes require an owner choice of authoritative values once E-04 evidence exists; any change to baseline text needs a supplement row |

## 5. Partial work done (authorised portions)
- **OI-10:** Contracts line 188 now notes that D14 row A3 supersedes the three-value status set, and lists the added status and three pending reasons. Remaining: field versus sub-state for the reason, plus `INDETERMINATE` and the liquidating state (S4-OI-07). Stays OPEN.
- S3-OI-11, S4-OI-13 reclassified earlier (register 3A); unchanged here.
- **Considered and left as is:** OI-02 (`Order` invariant uses `entry_price`, but `Order` has only `price`, which is None for MARKET). Choosing the reference price is a design decision, not a typo fix, so it stays OPEN. OI-11 (timestamp 0 versus `Tick > 0`) needs the owner's choice of which rule other models follow.

## 6. External evidence requests (4 issues: AMB-07, AMB-12, S3-OI-16, IX-OI-13; plus checklist items)
| Item | Exact request | From |
|---|---|---|
| E-01 | Written Exness confirmation of tick size, tick value and volume basis for the target account (existing email is partial and conditional) | Owner / broker |
| E-02 | Stored MT5 `symbol_info` dump (Digits, Point, tick size, volume bounds, currencies) from the target account | Owner (MT5 access) |
| E-03 | Exact live symbol string | Owner |
| E-04 | Written swap and rollover schedule including Friday triple-swap | Owner / broker |
| E-05 | Commission schedule (only the zero Standard Demo observation exists) | Owner / broker |
| E-06 | Freeze-level and stops-level values and enforcement (email is qualitative) | Owner / broker |
Item to issue mapping: AMB-07 <- E-04; AMB-12 <- E-01, E-02; S3-OI-16 <- E-02, E-06; IX-OI-13 <- E-02. None of this can be collected without an MT5 or broker connection, which this pass is not permitted to make.

## 7. Specification gaps (41) and the one verification item (1)
Specification gaps are listed per ID in register section 4. They are drafting work gated by the decisions in section 3 (for example, the Session 2 function signatures S2-OI-02/05/06/11 wait on Q1a, Q2, Q3). Drafting them now would mean inventing accounting rules or interface shapes, which the directive forbids, so none was drafted. S5-OI-05 (insufficient verification) depends on S5-OI-01.
