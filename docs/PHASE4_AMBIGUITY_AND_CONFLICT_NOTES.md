# Phase 4 Ambiguity and Conflict Notes (Batch F)

**Date:** 30 November 2026. **Status:** RECORD OF CONFLICTS FOR THE OWNER. Nothing here is a decision. No interpretation is chosen, no OPEN item is closed, and no approved decision, frozen artifact or baseline wording is changed. Quotes are exact as found on 30 November 2026. Line numbers are those of the files on that date and may move. Documentation preparation is not owner acceptance and does not authorize implementation. **DEC-4-06 remains NOT AUTHORIZED.**

Prepared from targeted reads and searches, not a full read of every cited file. **Batch G (2026-11-30):** the quoted passages and line references were re-checked against the cited files by search and targeted reads. Corrections made in Batch G are marked in the entries (AMB-01, AMB-08, AMB-10, AMB-12). New entries AMB-16 to AMB-18 were added.

## AMB-01 · G4 has three different evidence lists

**[Resolution, 1 December 2026, AMB-01 RESOLVED: AMB-01: the existing G4 criterion is List A, the Tracker section 2 gate-table G4 Condition (also option 1 and Tracker item (5)): E-01, E-02 and E-04 either received, or the owner accepts in writing that Sessions proceed with those inputs as fail-closed schema fields (price-grid and swap accrual stay blocked). The Tracker option 2 wording (List B) is a proposed form of that written acceptance and is not accepted (R1-D7a; stale as to E-07). The status inventory E-01 to E-06 (List C) is not a criterion. E-03, E-05 and E-06 are not G4 conditions (R1-D7a). This changes no G4 criterion, adds none, accepts no fail-closed scoping, and leaves G4 NOT MET. The entry below is kept as history.]**
- **Wording A** (`PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`, section 2 gate table, G4 row, Condition cell): "Evidence: E-01, E-02, E-04 either received **or** you accept in writing that Sessions proceed with those inputs as fail-closed schema fields (price-grid and swap accrual stay blocked)". [Batch G: quote completed and the cell identified.]
- **Wording B** (same file, owner wording for G4 option 2): "...disabled or fail-closed, with non-zero commission rejected and non-UTC zones rejected if tzdata is unverified, until E-01, E-02, E-04, E-05 and E-07 are supplied."
- **Wording C** (status cell and checklist): E-01 to E-06 are outstanding; E-07 is verified.
- **Implication:** E-03 and E-06 appear in neither A nor B, and B names E-07, which is already verified. An evidence delivery or a scoping sentence could be read as satisfying G4 under one wording and not another.
- **Owner decision required:** which exact list defines G4.

## AMB-02 · The ID "E-01" and "E-02" mean two different things

**[Closure sprint, 30 November 2026: AMB-02 RESOLVED (R1-D7b: qualify identifiers, no rename). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2. The entry below is kept as history.]**
- `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` section 1 uses audit IDs: "E-01 | Multi-Position Liquidation Ordering" and "E-02 | Restart Recovery in PENDING_EXECUTION".
- `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` uses evidence IDs: "E-01 | Written Exness confirmation... of tick size" and "E-02 | Fresh MT5 property dump".
- **Implication:** a reference to "E-01" without a document name is ambiguous.
- **Owner decision required:** whether to rename one set. No rename was made.

## AMB-03 · `Trade` record: split OPEN, but P-07 approved
- Tracker (`PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`) section 4: "The Contracts `Trade` record mixes fill-level and trade-level fields. The split is flagged OPEN (U-04)."
- Register P-07: "I approve the U-04 implementation-detail package P-07 as recommended (items 1 to 4)."
- **Implication:** it is not stated whether P-07 items 1 to 4 close the split. The Contracts still treat it as OPEN.
- **Owner decision required:** confirm whether P-07 closes the `Trade` split, or leave it OPEN with a stated route.

## AMB-04 · State naming for a ruin-floor breach (OD-9 residual)
- State machine, line 24: "*[CORRECTED] Naming note (OPEN, register OD-9 residual)*"; catalog `TC-RUIN-003`: "The state naming is OPEN".
- `TC-RUIN-002`: "Transitions immediately to `LIQUIDATING_RUIN_FLOOR` $\rightarrow$ `FAILED_RUIN_FLOOR`." `TC-RUIN-003` says "terminal state" means the restriction is active and positions stay `PENDING_EXECUTION` until confirmed.
- **Implication:** tests cannot assert exact state names until the wording is fixed. Also, a "terminal" label could be read as "positions closed".
- **Owner decision required:** the final state names and transition wording.

## AMB-05 · Provenance of approved decisions

**[Closure sprint, 30 November 2026: AMB-05 RESOLVED (R1-D7c: typed approval process retained). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2. The entry below is kept as history.]**
- Tracker section 1.1: "Owner-approved in conversation. **Not yet recorded in the repository** (no date or transcript). The register states this."
- Register, for example U-03 (iii): "approval communicated in the conversation that produced this register update; no date, transcript or signed artifact is established".
- **Implication:** G1 is recorded as MET on these approvals, but the repository holds no signed artifact for several of them.
- **Owner decision required:** whether a provenance record is wanted, and if so in what form. None was created.

## AMB-06 · Session schedule and rollover times disagree across documents
- Design baseline (`PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`) lines 85–89: Monday to Wednesday "Daily rollover break: 21:58 – 23:00"; Thursday "Extended maintenance / holiday session closure: 19:30 – 23:01"; Friday "Weekend close at 19:45".
- Same file, line 397: "in rollover break (21:58–23:01 UTC)". Line 278: swap "Accrues daily at the server rollover boundary (21:58–22:01 UTC)".
- `PROJECT_STATE.md` line 90: "21:58 rollover break, 23:01 Thursday/Sunday openings, 19:45 Friday close".
- `TC-PRF-006`: "Tuesday rollover break session boundaries (21:58 - 23:00)". `TC-PRF-007`: "Thursday maintenance window session boundaries (19:30 - 23:01)". Math Specification and profile: reported swap rollover "21:00 / 22:00 GMT+0", marked OPEN and unconfirmed.
- **Implication:** the break ends at 23:00 in one place and 23:01 in another; the swap rollover is 21:58–22:01 in one place and 21:00/22:00 in another. These are reported or unevidenced values (E-04). The baseline is frozen and was not edited.
- **Owner decision required:** which values are authoritative once E-04 evidence exists. `TC-PRF-006/007` stay hypothetical until then.

## AMB-07 · Friday swap multiplier
- Design baseline line 75: "Multipliers: M=1, T=1, W=3, Th=1, F=1" (also line 499, DEC-4-03).
- `TC-FEE-008`: the earlier expectation "Rollover on Friday does not charge swap" is "withdrawn as unsupported"; the test is BLOCKED.
- **Implication:** the Friday result cannot be specified.
- **Owner decision required:** the schedule entry (E-04, D11).

## AMB-08 · Total test count: 105, 109, 119, 138 (and stale 135)
- Acceptance Gate (`PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md`, original 27 November body): **105** in section 2 (inventory row: "105 Test Scenarios & Golden Vectors"), section 9 (Gate 4 row: "Complete test suite execution, 105 tests") and section 11 (item 3: "All 105 test scenarios were individually reviewed"); **109** in section 6 ("Total Tests Audited: **109**" and "109 Scenarios (100.0%)"). Section 12.2 (30 November supplement): the counts are "Inconsistent" and "The catalog sums to **119**".
- Test catalog (`PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md`): **119** listed; 119 + 19 = **138** only if the 19 proposed additions are approved; the earlier 109 is called an arithmetic error and "135" is called stale.
- **Implication:** the pass criterion for the Phase 4 test gate is ambiguous. The Gate body is preserved as written, and a note is in its new section 12.5. [Batch G: the 109 figure and all four locations of 105 are now recorded; the Batch F annotation that had been placed in the body (section 9) was removed from the body.]
- **Owner decision required:** the authoritative count, which depends on approving the 19 additions.

## AMB-09 · Rounding of equity for persistence or reporting

**[Closure sprint, 30 November 2026: AMB-09 RESOLVED (S-2: full precision stored). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2. The entry below is kept as history.]**
- Math Specification Equation 12: "No approval exists for quantizing equity itself... Any rounding of equity for persistence or reporting is **OPEN** and needs an owner decision."
- **Implication:** `TC-REC-005` (serialization round-trip "identical `Decimal` fields") and journaling of equity cannot state a precision.
- **Owner decision required:** the persistence and reporting precision of equity, or confirmation that full precision is stored.

## AMB-10 · Core exception types: names listed in the catalog, hierarchy not defined
- The catalog names `InvalidSpreadError`, `BarStructureError`, `VolumeQuantizationError`, `VolumeOutOfBoundsError`, `InvalidSlippageError`, `InvalidStopDistanceError`, `InvalidStopLossDirectionError`, `MissingBrokerSpecificationError`, `CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError`, `UnsupportedCurrencyError`. A search found none of them in `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` and none in `src/`. Only `BrokerProfileValidationError` and `InvalidTwoSidedQuoteError` appear in the Contracts.
- `InvalidPriceBoundsError`, `FieldTypeError` and `DecimalNonCanonicalError` exist in the frozen `goldquant.data` package (Phase 3B).
- **Governing constraint (added in Batch G).** `ARCHITECTURE.md` module table (line 58): `goldquant.core` depends on "Standard Library only" and must not use "Any `goldquant.*` module". Contracts section 1.2, invariant 1: core imports "exclusively from the Python Standard Library" with "Zero imports from... sibling `goldquant.*` packages (`goldquant.data`...)". The Runbook (3.1) plans `src/goldquant/core/exceptions.py` for the Session 1 exceptions. **Therefore core cannot import the Phase 3B exception classes.** That part is settled by the governing documents and is not an open question.
- **What stays OPEN:** the exact set of exception names, their base classes and hierarchy for `core`, and whether core defines same-named types as the Phase 3B ones. No authoritative source defines them beyond the names in the catalog. None was invented.
- **Owner decision required:** the core exception hierarchy (names, base classes).

## AMB-11 · "Total Equity" / "Account Equity" wording against the approved Adverse Equity basis (A16)
- Design baseline lines 364, 381 and 449 say "total equity", "Account Equity" and "Equity" for the ruin trigger. `TC-RUIN-001` to `003` say "Total Equity", with a note that it is "read as Adverse Equity".
- Approved: register P-02 (U-15). A16, which would supersede the three passages, is deferred.
- **Implication:** the frozen baseline text and the approved basis differ until A16 is approved. Not resolved here.
- **Owner decision required:** A16 (see `PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md`).

## AMB-12 · Tick size: 0.01 (earlier drafts) against 0.001 (MT5 report)
- **Where the Support-confirmation claim comes from (checked in Batch G).** The original claim is in the Acceptance Gate body: section 1 item 2 ("Exness Support provided direct written confirmation of: `SYMBOL_POINT = 0.001`, `SYMBOL_TRADE_TICK_SIZE = 0.01`"), and again in sections 4, 10 and 11 item 6. The literal phrase "verified by Exness Support" appears in `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` line 73 (describing the earlier `Decimal("0.01")` claim as unsupported) and in `PHASE4_DECISION_REGISTER.md` line 438 (describing the earlier Math Specification Eq. 9 claim). `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` row C-01 quotes the earlier claim as "closed on 2026-11-27 via Exness Support written confirmation ($0.01$ tick size)" and marks it unsupported. No Support artifact is in the repository. [Batch G: the earlier text attributed the quoted phrase to the closure register, which was inaccurate.]
- MT5 reported `SYMBOL_TRADE_TICK_SIZE = 0.001` (owner-provided, not independent confirmation). `TC-SIZ-004` depends on it.
- **Implication:** price-grid tests cannot be fixed until E-01.
- **Owner decision required:** none until E-01 evidence arrives.

## AMB-13 · ADR-001 audit-record fields against the example schema (E-11)
**[Second reconciliation pass, 30 November 2026: status RESOLVED — approved owner decision (ADR-001 section 3 field list and register OD-10 synthetic ticket reference). E-11 and `TC-LIQ-007` stay OPEN separately. Basis in `docs/PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` section 3.]**
- Checklist E-11: "The categories were read on 2026-11-30. The example schema omits the trade ticket reference." `TC-LIQ-009`: the earlier "8-field" count "is not verified... and is not asserted".
- **Implication:** whether the audit record carries a ticket reference in backtests, and what value, is undefined.
- **Owner decision required:** the audit-record field list (also raised for `TC-LIQ-007`).

## AMB-14 · The engineering drafts are "NOT OWNER APPROVED"

**[Resolution, 1 December 2026, AMB-14 RESOLVED: AMB-14: engineering drafts do not require separate owner approval. They must be consistent with the approved decisions; G5 (the final consistency recheck of the current document set, after G2) must verify that before DEC-4-06 can be considered. A typed owner authorization for DEC-4-06 (baseline decision table; R1-D7c) remains mandatory and is not given. The drafts' headers (NOT OWNER APPROVED, zero implementation authorized) stay unchanged. G2 NOT MET and G5 NOT SATISFIED are unchanged. The entry below is kept as history.]**
- Document Status of the Contracts, Math Specification, State Machine, Traceability Matrix and others: "DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED". The register says it, not these drafts, is the policy source.
- **Implication:** no document states whether the drafts must be owner-approved before implementation, or whether the register plus the approved baseline suffices.
- **Owner decision required:** the status the drafts need before DEC-4-06 can be considered.

## AMB-15 · Runbook dependency graph is known to be incomplete

**[Closure sprint, 30 November 2026: AMB-15 RESOLVED (S-5(b): extended graph adopted for what it draws). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2. The entry below is kept as history.]**
- Runbook: "The graph above is the original draft and is incomplete." It still lists DEC-4-01 as a prerequisite of Session 1.
- **Status:** an extended replacement graph is in `PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md` section 2 (corrected in Batch G; it states which decisions are drawn and which are not, and is not claimed to be complete). The original is kept. Adopting the replacement as the authoritative graph is an owner decision.

## AMB-16 · Error type for an unsupported account currency (OPEN, added in Batch G)
- `TC-PRF-005` (catalog): "`BrokerProfile` with unsupported account currency (`"EUR"`). Expected: raises `UnsupportedCurrencyError`."
- Contracts, `BrokerProfile` invariants: `account_currency in ("USD", "UNKNOWN")`; "Failure Behavior: Any invariant violation during `BrokerProfile.validate()` raises `BrokerProfileValidationError`."
- No decision in the register, the Traceability Matrix or the State Machine names `UnsupportedCurrencyError` or says which type applies (search of `docs/PHASE4_*.md` before the Batch G additions: the name appeared only in the catalog; Batch G documents now cite it only to record this conflict).
- **Implication:** the two documents give different expected exception types for the same input. A test cannot be written without choosing one, and no authoritative source chooses.
- **Owner decision required:** which exception type applies, or whether `UnsupportedCurrencyError` is a subtype of `BrokerProfileValidationError` (part of the AMB-10 hierarchy decision). Neither document was changed.

## AMB-17 · Account-currency wording in the Contracts (reconciled by annotation, added in Batch G)
**[Reconciliation batch, 30 November 2026: status RESOLVED — authoritative evidence, wording only. Basis and remaining scope (AMB-16, E-02) in `docs/PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` section 3.]**
- Contracts section 2 (Account Currency row) and `BrokerProfile` `account_currency` field: "Unverified" and "**UNRESOLVED / UNKNOWN**... deposit currency of trading account is not verified".
- Acceptance Gate section 12.2: GAP-03 "Accepted as an owner-confirmed demo observation (the MT5 output also shows account currency USD). It is not generalized to other accounts." Traceability Matrix line 63: "**GAP-03**: owner-confirmed USD deposit currency ($X=1.0$) for the Standard Demo account only." Decision Register line 257 (the owner-transcribed MT5 output table; the script source and raw output are not stored): "Account currency | not applicable | USD".
- **Disposition:** this is a stale status label, not a decision conflict. Both Contracts places were annotated in Batch G with the supported status. The invariant `account_currency in ("USD", "UNKNOWN")` and the "if non-USD, conversion is required" rule were not changed. The Math Specification (line 84, "Case 3 (Deposit Currency is UNKNOWN)") describes the unknown-currency scenario and was not edited.
- **Owner decision required:** none for the wording. Whether `"UNKNOWN"` remains an accepted profile value is part of AMB-16 and the profile-validation design.

## AMB-18 · G5 status was recorded two ways (reconciled, added in Batch G)
**[Reconciliation batch, 30 November 2026: status RESOLVED — authoritative evidence. G5 itself stays NOT SATISFIED. Basis in `docs/PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` section 3.]**
- Tracker G5 row (section 0): "**PERFORMED, with limits.**" (earlier reviews plus assistant checks; "not an independent confirmation of the final state and not a readiness approval"). Batch E and Batch F paragraphs, the owner package and the Session 1 package: "G5 not started".
- **Disposition:** the G5 criterion is "Final consistency recheck of changed documents against the approved decisions" (tracker section 2). The earlier check predates the Batch D to G changes and was limited, so G5 is **NOT SATISFIED for the current document set**. All places now say so, and keep the earlier check as history. G5 was not marked MET and no G5 evidence was created.
- **Owner decision required:** none. The recheck remains to be done. The tracker places it as "Stream E (assistant): G5 recheck once streams A and D finish"; "after G2" in the other documents is this batch's reading of that sentence, not a separate rule.

## Not an ambiguity, recorded for completeness
- Phase 3B gate result: the 27 November result is history; the 30 November run is accepted (G3 MET). The cause of the 27 November failures remains unproven.
