# Phase 4 OPEN Issue Reconciliation Register (bulk pass, updated by the second pass)

**Second-pass update (30 November 2026).** Sections 1a, 2, 3, 3A, 4 and 7 below carry the second pass. The first-pass text is kept as history. The first pass recorded 2 resolved and 106 OPEN. After the second pass: **4 resolved and 104 OPEN, 0 reopened.**

**DOCUMENTATION RECORD. NOT AN OWNER DECISION. NOT IMPLEMENTATION AUTHORIZATION.** Date: 30 November 2026. **DEC-4-06 remains NOT AUTHORIZED.** G1 to G5 are unchanged (G1 MET, G2 NOT MET because A16 is deferred, G3 MET, G4 NOT MET, G5 NOT SATISFIED). A16 is not applied. No source, test, configuration, dependency or environment change, no Git, no tests, no installs. No frozen file, frozen baseline or D14 addendum is edited.

## 1. Method and limits
All 108 numbered issues and the separate items below were classified one by one against what the records say. **Read directly in this pass:** `PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` (AMB-03 to AMB-18 in full, AMB-01, 02, 12 earlier), `PHASE4_DECISION_REGISTER.md` (section headings, section 8 blockers, rows U-10.8 and U-10.10), the Runbook, the Contracts (account-currency passages, interfaces), the Traceability Matrix (GAP-03 line and requirement table), the Acceptance Gate (GAP-03 passages), the readiness tracker, staged authorization package and outstanding-items package (G5 lines, by search), and the earlier blueprint and integration-review documents. **Not read in full:** the Decision Register body (about 120 KB; only the parts above), the Math Specification, the frozen baseline, the D14 addendum rows A1 to A15, ADR-001 and the Test Catalog bodies. The request asked for these to be read. They were not, so **a closure was granted only where a cited passage directly satisfies the issue**. Where an unread section might hold a resolution, the issue stays OPEN, and a repeat pass over those documents could change some dispositions. Register section 8 lists most Session 2 and Session 4 items as implementation details awaiting the owner, which matches the classifications below.

## 1a. Second pass: documents read in full
Read directly and completely in this pass (all lines, in sequence): `docs/PHASE4_DECISION_REGISTER.md` (524 lines), `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` (264 lines), `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (the frozen baseline, 514 lines, read only), `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` (66 lines, rows A1 to A15 and section 5), `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` (119 lines), `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` (257 lines), this register, and `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` (lines 1 to 95 and 96 to 118 across two reads; nothing skipped). The Decision Register states that it is a working register maintained by the assistant and not an owner-signed record (its section 0). Approvals it records as "conversation-approved" are treated here as approved decisions only to the extent the register itself treats them so (its section 0, lines 14 to 20), and every closure that relies on one says so. **Not re-read in this pass:** the Runbook, Contracts, State Machine, Traceability Matrix, Architecture, tracker and Acceptance Gate (read in earlier steps; cited passages were re-checked by search where used). **Limitation:** the Acceptance Gate and the State Machine were not re-read end to end in this pass.

## 2. Totals (second pass)
Reviewed: **108** numbered issues (AMB 18, OI 11, S2-OI 16, S3-OI 20, S4-OI 20, IX-OI 18, S5-OI 5).

| Disposition | Count |
|---|---|
| OPEN — owner decision required | 54 |
| OPEN — conflict between authoritative documents | 4 |
| OPEN — external evidence required | 4 |
| OPEN — specification or interface gap | 41 |
| OPEN — insufficient verification | 1 |
| RESOLVED — approved owner decision | 1 (AMB-13) |
| RESOLVED — authoritative specification | 1 (S3-OI-07) |
| RESOLVED — verified evidence (recorded in pass 1 as "authoritative evidence") | 2 (AMB-17, AMB-18) |
| RESOLVED — duplicate fully covered by another primary issue | 0 |
| RESOLVED — explicitly superseded by an approved replacement | 0 |
| **Total** | **108** (4 resolved + 104 OPEN) |

Closed by category (cumulative): approved owner decision **1**; authoritative specification **1**; verified evidence **2** (the first pass called this "authoritative evidence"; the category list for the second pass renames it "verified evidence", the basis is unchanged); duplicate 0; superseded 0. Reopened during verification: 0. Reclassified while still OPEN: 3 (section 3A).

## 3. Closure records (2)

**AMB-17: Account-currency wording in the Contracts.** Previous status OPEN. New status **RESOLVED — authoritative evidence.** Problem: the Contracts called deposit currency "UNRESOLVED / UNKNOWN" while the Acceptance Gate treated GAP-03 as closed. Basis, verified by reading: (a) Acceptance Gate section 1 item 1 and section 3.1 record that the Project Owner confirmed the Standard Demo deposit currency as USD on 2026-11-27, and its section 12.2 row (line 276) accepts this "as an owner-confirmed demo observation" and "not generalized to other accounts"; (b) Traceability Matrix line 63: "GAP-03: owner-confirmed USD deposit currency ... for the Standard Demo account only"; (c) the Contracts carry a Batch G annotation at both the Account Currency row (line 50) and the `account_currency` field (line 67) stating this. The issue's stated condition was a wording reconciliation with no owner decision needed, and it is present in all three places. **Remaining scope, tracked separately:** whether `"UNKNOWN"` stays an accepted profile value and the exception type for an unsupported currency stay with **AMB-16** (OPEN). USD itself has no stored MT5 artifact (E-02 outstanding), so this closure covers the wording only and does not verify the account currency. Related: AMB-16, E-02, S2-OI-12, S3-OI-08.

**AMB-18: G5 status recorded two ways.** Previous status OPEN. New status **RESOLVED — authoritative evidence.** Problem: the tracker said G5 "PERFORMED, with limits" while other documents said "not started". Basis, verified by search of all `docs/*.md` in this pass: the tracker G5 row (line 16) and Batch E paragraph (line 20), the staged authorization package (lines 15, 31, 181) and the outstanding-items package (line 5) all state G5 NOT SATISFIED for the current document set and keep the earlier check as history. The only remaining use of the older wording is the AMB-18 entry that quotes it. The issue's stated owner decision was "none". **Remaining scope, tracked separately:** the G5 final recheck is still undone, and **G5 stays NOT SATISFIED** (readiness blocker, unchanged). Related: AMB-01.

### Second-pass closure records (2 new)

**AMB-13: ADR-001 audit-record fields against the example schema (E-11).**
- **Original issue statement:** "Whether the audit record carries a ticket reference in backtests, and what value, is undefined." Owner decision required: "the audit-record field list". Cause: the State Machine's example JSON omits the trade ticket reference that ADR-001 section 3 requires.
- **Previous status:** OPEN (specification or interface gap). **New disposition: RESOLVED — approved owner decision.**
- **Sources and exact requirement relied upon.** (1) `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` section 3, lines 85 to 96 ("Mandatory Audit Record Schema for Forced Closures", Status OWNER APPROVED, line 4): eight numbered categories, the first being "Position & Instrument Identifiers: `position_id`, `symbol` (`XAUUSDm`), and trade ticket references". This is the approved field list. (2) `docs/PHASE4_DECISION_REGISTER.md` section 2, row "OD-10 simulated ticket reference (F-41)" (line 66, owner-approved in conversation): "A deterministic synthetic ticket reference built from run ID, position ID and liquidation sequence, marked `SIMULATED`. The broker ticket reference stays null until a genuine broker ticket exists." (3) `docs/PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` section 5 (line 152): the example JSON is "an illustrative, non-normative example", so it does not override ADR-001 section 3.
- **Why it fully resolves the issue.** The issue asks which fields the record must carry and whether and with what value a ticket reference appears in backtests. ADR-001 section 3 fixes the field categories (including ticket references). OD-10 fixes the backtest value (synthetic, marked SIMULATED, broker ticket null). The example schema's omission is therefore a defect in a non-normative illustration, not an unresolved requirement.
- **Remaining scope, tracked separately:** (a) **E-11** (checklist, still OPEN): the final audit-record design must be checked to list all eight categories; (b) `TC-LIQ-007` (still OPEN); (c) exact field names and storage representation are implementation details (register section 4A) and fall under **S4-OI-03** and **IX-OI-09** (both still OPEN). Caveat: OD-10 is a conversation-approved decision with no signed artifact (AMB-05, still OPEN), and this closure relies on the register's own statement (section 0, lines 14 to 20) that such approvals are the established record.

**S3-OI-07: `TC-SIZ-004` expects a clamp to the maximum volume, but the scope text does not say clamp or reject.**
- **Original issue statement:** "`TC-SIZ-004` expects a clamp to the maximum volume. Neither the Runbook scope text nor Rules 9 and 10 mention clamp or reject. A clamp lowers risk below budget and changes semantics. The test is BLOCKED (E-01)."
- **Previous status:** OPEN (owner decision required). **New disposition: RESOLVED — authoritative specification.**
- **Source and exact requirement relied upon.** `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (frozen, owner-approved governing design baseline, status line 7, approved 2026-11-27) section 5.2 "Quantization & Trade Rejection Rules", item 3 "Ceiling Clamping" (lines 329 to 330): "If Floored Volume > Max Volume => Volume = Max Volume". Item 2 (lines 326 to 328) separately keeps rejection for the minimum-lot budget breach, so the baseline states clamp for the maximum and reject for the minimum. Checks for contradiction: the D14 addendum rows A1 to A15 do not touch section 5; the Decision Register has no entry on maximum-volume handling; Architecture Rules 9 and 10 (as quoted in earlier steps) are silent on the maximum, not contrary; Catalog `TC-SIZ-004` (line 135) already expects a clamp.
- **Why it fully resolves the issue.** The issue's question is which behavior is specified at the maximum volume. The approved baseline specifies clamping. A clamp reduces risk below the budget, which the baseline accepts by stating it.
- **Remaining scope, tracked separately:** the `TC-SIZ-004` fixture stays **BLOCKED** (its stop distance depends on the tick size, E-01, **AMB-12**, both still OPEN; the catalog entry at line 135 says so). Which volume bound value applies is **OI-01** (still OPEN). This closure does not approve any value, any code, or the test.

## 3A. Partially resolved, kept OPEN (reclassified, not closed)
Each item below had part of its problem answered by an authoritative source this pass. The rest is still open, so each stays OPEN and the part answered is recorded here without closing anything. All three move from "owner decision required" to "specification or interface gap", because the owner-level question is answered and what is left is drafting or interface work.

| ID | Part now answered (source) | What remains OPEN | Remaining tracked by |
|---|---|---|---|
| S3-OI-11 | "Penetrated" for bars: the baseline section 6.2 (lines 345 to 350) gives inclusive conditions, long `Low_bid <= StopLoss` and `High_bid >= TakeProfit`, short `High_ask >= StopLoss` and `Low_ask <= TakeProfit`, which also fixes the Bid side for longs and the Ask side for shorts | `TC-AMB-003..005` give no prices (catalog lines 156 to 158, confirmed); the contract text (Contracts 4.3) and the return shape do not carry the rule | S3-OI-11 itself, S3-OI-12 |
| OI-10 | The literal set: D14 addendum row A3 (approved 30 November 2026, addendum section 2) lists `NONE`, `PENDING_EXECUTION`, `LIQUIDATED`, `LIQUIDATED_SIMULATED` and the three pending reasons `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, `EXECUTION_UNCERTAIN` | The Contracts draft still shows the old three-value set (not edited in this pass); whether the reason is a field or a sub-state in code is not specified | OI-10 itself, S4-OI-07 |
| S4-OI-13 | Pricing rule: D12 and U-08a (register section 2, lines 71 and 78) fix the trigger bar extreme (Bid Low long, Ask High short), detection point unknown, labelled simulated; P-16 (line 94) fixes slippage from the versioned D2 configuration, missing value fails closed | The only fill interface takes a `Tick` (Contracts 4.1); how a bar extreme is passed to it, and which bar counts as the trigger bar, are not defined | S4-OI-13 itself, S2-OI-07, S3-OI-15 |

**Also partially answered, left unchanged in disposition:** S3-OI-15 (baseline section 6.1 gives tick fills at Bid minus slippage or Ask plus slippage, and section 6.2 gives "recorded as a loss at the stop price" for the both-levels bar; a single-level bar with no executable quote, and gaps on bar data, are not covered; protected item stays OPEN, owner decision required); S4-OI-07 (A3 supplies the pending reasons; `INDETERMINATE` and the liquidating state still have no representation); S4-OI-11 (the 60-second snapshot age, the timezone and D2 are configuration by P-05, D10 and D2; the fixed percentages and the $8,000 floor are not stated as constants or configuration); S3-OI-17 (register section 8 lists the dynamic tick-value resolver under "safe deferrals" for paper or live, but that list is the assistant-maintained register, not an owner decision, so the issue stays OPEN).

## 4. Per-issue disposition (all 108)
Previous status of every row was OPEN (first-pass rows). For closed rows see section 3 (AMB-17, AMB-18 in the first pass; AMB-13 and S3-OI-07 in the second pass). Rows not marked as changed were re-reviewed in the second pass against the documents in section 1a and keep their first-pass reason. For the others, the last column names the missing decision, evidence or specification.

| ID | Previous status | New disposition | Missing item |
|---|---|---|---|
| AMB-01 | OPEN | OPEN — owner decision required | Which exact evidence list defines G4 |
| AMB-02 | OPEN | OPEN — owner decision required | Whether to rename one set of E-xx IDs |
| AMB-03 | OPEN | OPEN — owner decision required | Whether P-07 items 1 to 4 close the Trade split |
| AMB-04 | OPEN | OPEN — owner decision required | Final ruin-floor state names and transition wording |
| AMB-05 | OPEN | OPEN — owner decision required | Whether a provenance record is wanted, and in what form |
| AMB-06 | OPEN | OPEN — conflict between authoritative documents | Which schedule and rollover values are authoritative; frozen baseline differs from other documents; E-04 evidence |
| AMB-07 | OPEN | OPEN — external evidence required | E-04 Friday swap schedule evidence and D11 entry |
| AMB-08 | OPEN | OPEN — owner decision required | Authoritative test count (119 vs 138), depends on approving the 19 additions |
| AMB-09 | OPEN | OPEN — owner decision required | Persistence and reporting precision of equity |
| AMB-10 | OPEN | OPEN — owner decision required | Core exception hierarchy (names, base classes) |
| AMB-11 | OPEN | OPEN — owner decision required | A16 wording approval (deferred) |
| AMB-12 | OPEN | OPEN — external evidence required | E-01 and E-02: tick size, Point, Digits for the target account |
| AMB-13 | OPEN | **RESOLVED — approved owner decision** (second pass, see section 3) | — (E-11 and TC-LIQ-007 stay OPEN separately) |
| AMB-14 | OPEN | OPEN — owner decision required | What status the drafts need before DEC-4-06 can be considered |
| AMB-15 | OPEN | OPEN — owner decision required | Whether to adopt the extended dependency graph as authoritative |
| AMB-16 | OPEN | OPEN — owner decision required | Which exception type applies to an unsupported currency (part of AMB-10) |
| AMB-17 | OPEN | **RESOLVED — authoritative evidence** (see section 3) | — |
| AMB-18 | OPEN | **RESOLVED — authoritative evidence** (see section 3) | — |
| OI-01 | OPEN | OPEN — owner decision required | Source of truth for volume bounds (constants vs profile) |
| OI-02 | OPEN | OPEN — specification or interface gap | Order stop-loss invariant refers to a non-field |
| OI-03 | OPEN | OPEN — specification or interface gap | SessionInterval and is_trading_open() definitions |
| OI-04 | OPEN | OPEN — specification or interface gap | CanonicalTick/Bar to core Tick/Bar mapping |
| OI-05 | OPEN | OPEN — owner decision required | Whether core re-implements the canonical decimal grammar |
| OI-06 | OPEN | OPEN — owner decision required | Decimal context precision |
| OI-07 | OPEN | OPEN — owner decision required | Session assignment for RiskSnapshot and AccountingEntry |
| OI-08 | OPEN | OPEN — specification or interface gap | AuditEvent.details immutability design |
| OI-09 | OPEN | OPEN — specification or interface gap | Package exports and structure |
| OI-10 | OPEN | OPEN — specification or interface gap (reclassified, section 3A) | Contracts draft still shows the old literal set; field versus sub-state representation |
| OI-11 | OPEN | OPEN — specification or interface gap | Timestamp range versus Tick > 0 rule |
| S2-OI-01 | OPEN | OPEN — owner decision required | Approval of TC-DEC-008..010 session assignment |
| S2-OI-02 | OPEN | OPEN — specification or interface gap | Functions and signatures for equity, partial close, commission, settlement, swap |
| S2-OI-03 | OPEN | OPEN — owner decision required | Owner of TC-ADV-003 |
| S2-OI-04 | OPEN | OPEN — owner decision required | Session for modeled/actual execution paths and U-12 fields |
| S2-OI-05 | OPEN | OPEN — specification or interface gap | Settlement and posting function shape |
| S2-OI-06 | OPEN | OPEN — specification or interface gap | Function, field and test for P-03/P-04 |
| S2-OI-07 | OPEN | OPEN — specification or interface gap | How a closing side is expressed to calculate_fill_price |
| S2-OI-08 | OPEN | OPEN — owner decision required | Decimal context behavior |
| S2-OI-09 | OPEN | OPEN — specification or interface gap | TC-DEC-010 inputs and expected sum |
| S2-OI-10 | OPEN | OPEN — specification or interface gap | Complete inputs/expected values for listed Session 2 tests |
| S2-OI-11 | OPEN | OPEN — specification or interface gap | Aggregation function for several positions and equity |
| S2-OI-12 | OPEN | OPEN — specification or interface gap | Conversion-rate input and non-USD behavior |
| S2-OI-13 | OPEN | OPEN — owner decision required | Freshness limit for valuation quotes |
| S2-OI-14 | OPEN | OPEN — specification or interface gap | reason constraint versus Trade.reason_code |
| S2-OI-15 | OPEN | OPEN — owner decision required | Remainder rule for non-terminating allocation ratios |
| S2-OI-16 | OPEN | OPEN — owner decision required | Whether DEC-4-02 still gates Session 2 |
| S3-OI-01 | OPEN | OPEN — conflict between authoritative documents | Frozen baseline vs Runbook/RTM on adverse bar evaluator session |
| S3-OI-02 | OPEN | OPEN — specification or interface gap | SizingResult and TriggerEvent definitions |
| S3-OI-03 | OPEN | OPEN — specification or interface gap | Side input to sizing |
| S3-OI-04 | OPEN | OPEN — owner decision required | Meaning of entry_price for sizing |
| S3-OI-05 | OPEN | OPEN — owner decision required | Budget/reference equity relationship and who supplies it |
| S3-OI-06 | OPEN | OPEN — specification or interface gap | Rejection mechanism for RISK_EXCEEDS_BUDGET |
| S3-OI-07 | OPEN | **RESOLVED — authoritative specification** (second pass, see section 3) | — (TC-SIZ-004 fixture BLOCKED by E-01; OI-01 open) |
| S3-OI-08 | OPEN | OPEN — specification or interface gap | Conversion rate input in sizing |
| S3-OI-09 | OPEN | OPEN — owner decision required | How floor is applied to an inexact quotient |
| S3-OI-10 | OPEN | OPEN — specification or interface gap | Definition of "unvalidated" profile |
| S3-OI-11 | OPEN | OPEN — specification or interface gap (reclassified, section 3A) | Fixture prices for TC-AMB-003..005; contract text and return shape |
| S3-OI-12 | OPEN | OPEN — specification or interface gap | Return shape and audit-flag carrier |
| S3-OI-13 | OPEN | OPEN — owner decision required | Behavior for invalid or missing levels |
| S3-OI-14 | OPEN | OPEN — owner decision required | Stop-limit and pending entry order scope |
| S3-OI-15 | OPEN | OPEN — owner decision required | Execution price for a fired trigger |
| S3-OI-16 | OPEN | OPEN — external evidence required | E-02/E-06 values and a decision on using stops/freeze levels |
| S3-OI-17 | OPEN | OPEN — owner decision required | Whether the dynamic tick value requirement is in scope |
| S3-OI-18 | OPEN | OPEN — owner decision required | Stale/duplicate/out-of-order tick rule and freshness limit |
| S3-OI-19 | OPEN | OPEN — owner decision required | Session 2/3 order and S3 use of S2 arithmetic |
| S3-OI-20 | OPEN | OPEN — owner decision required | Sizing and trigger behavior under restriction and PENDING_EXECUTION |
| S4-OI-01 | OPEN | OPEN — conflict between authoritative documents | Runbook liquidation.py vs frozen baseline/RTM/Architecture core.risk |
| S4-OI-02 | OPEN | OPEN — specification or interface gap | Signatures for process_ruin_liquidation, reconstruct_account_state; RiskAssessment |
| S4-OI-03 | OPEN | OPEN — specification or interface gap | Functions/fields/tests for snapshots, INDETERMINATE, reset, HWM, idempotency, serialization |
| S4-OI-04 | OPEN | OPEN — specification or interface gap | Entry gate component and error raising |
| S4-OI-05 | OPEN | OPEN — owner decision required | Session or component that defines the journal and persistence |
| S4-OI-06 | OPEN | OPEN — specification or interface gap | Dispatch and confirmed-execution interface and evidence record shape |
| S4-OI-07 | OPEN | OPEN — specification or interface gap | Enum/field representation for INDETERMINATE, liquidating state, pending reasons |
| S4-OI-08 | OPEN | OPEN — owner decision required | Evaluation order within a market event |
| S4-OI-09 | OPEN | OPEN — specification or interface gap | Where snapshot acceptance is decided given Tick/Bar lack metadata |
| S4-OI-10 | OPEN | OPEN — owner decision required | Boundary comparison semantics (divide vs cross-multiply) |
| S4-OI-11 | OPEN | OPEN — specification or interface gap | Source of thresholds and configuration |
| S4-OI-12 | OPEN | OPEN — owner decision required | Owner of live account state and concurrency rule |
| S4-OI-13 | OPEN | OPEN — specification or interface gap (reclassified, section 3A) | Interface for passing a bar extreme to fill pricing; definition of the trigger bar |
| S4-OI-14 | OPEN | OPEN — specification or interface gap | Run-mode input |
| S4-OI-15 | OPEN | OPEN — owner decision required | Path for U-03 (iv) owner authorization into core |
| S4-OI-16 | OPEN | OPEN — specification or interface gap | Run ID in core models |
| S4-OI-17 | OPEN | OPEN — owner decision required | Equity basis for closed trade with unposted settlement |
| S4-OI-18 | OPEN | OPEN — specification or interface gap | Stale/inconsistent test wording (TC-RSK-005/008, TC-LIQ-005, TC-RUIN) |
| S4-OI-19 | OPEN | OPEN — owner decision required | Test file placement for liquidation, recovery, proposed tests |
| S4-OI-20 | OPEN | OPEN — specification or interface gap | Time source, timezone configuration, tzdata recording |
| IX-OI-01 | OPEN | OPEN — owner decision required | Where later-session exceptions are defined |
| IX-OI-02 | OPEN | OPEN — specification or interface gap | Owner and definitions of shared result/event types |
| IX-OI-03 | OPEN | OPEN — owner decision required | Owner of closure orchestration |
| IX-OI-04 | OPEN | OPEN — specification or interface gap | Equity aggregation function and owner |
| IX-OI-05 | OPEN | OPEN — owner decision required | Owner of journal interface across sessions |
| IX-OI-06 | OPEN | OPEN — owner decision required | Owner of event ID, sequence and run ID rules |
| IX-OI-07 | OPEN | OPEN — owner decision required | Which bar rule governs when several apply to one bar |
| IX-OI-08 | OPEN | OPEN — specification or interface gap | Component and order for entry-eligibility composition |
| IX-OI-09 | OPEN | OPEN — specification or interface gap | Execution-mode fields on Trade, LiquidationEvent, audit |
| IX-OI-10 | OPEN | OPEN — specification or interface gap | One shared model for verified/unverified profile fields |
| IX-OI-11 | OPEN | OPEN — conflict between authoritative documents | Architecture literal "any goldquant.* module" vs intra-core imports |
| IX-OI-12 | OPEN | OPEN — owner decision required | Owner of shared time/calendar helper |
| IX-OI-13 | OPEN | OPEN — external evidence required | E-02 Digits and a 2-decimal fixture review |
| IX-OI-14 | OPEN | OPEN — owner decision required | Owner of cross-session scenario tests |
| IX-OI-15 | OPEN | OPEN — owner decision required | Session ownership of 8 catalog tests |
| IX-OI-16 | OPEN | OPEN — owner decision required | Whether Session 1 may be accepted with deferred fields |
| IX-OI-17 | OPEN | OPEN — owner decision required | Whether margin fields are in Phase 4 scope |
| IX-OI-18 | OPEN | OPEN — specification or interface gap | RTM rows and module/session corrections for approved policies |
| S5-OI-01 | OPEN | OPEN — owner decision required | Owner definition or rejection of Session 5 |
| S5-OI-02 | OPEN | OPEN — owner decision required | Owner definition of the Gate 4 audit |
| S5-OI-03 | OPEN | OPEN — owner decision required | Gate 4 audit failure path |
| S5-OI-04 | OPEN | OPEN — owner decision required | Whether any Phase 5 item belongs to a Phase 4 session |
| S5-OI-05 | OPEN | OPEN — not verified / insufficient evidence | Validated estimates; depends on S5-OI-01 and unassigned items |

## 5. Duplicate groups considered and not closed
No issue qualifies for "RESOLVED — duplicate": in each group below the other item is either not an authoritative primary that fully covers the first, or is a draft finding of mine.
- S2-OI-01 and IX-OI-15 (3 of the 8 tests overlap). IX-OI-15 is a draft finding.
- S4-OI-05 with IX-OI-05, and S4-OI-16 with IX-OI-06. The IX items extend the originals. S4-OI-05 is on the preserve list.
- S2-OI-12, S3-OI-08, AMB-16 and AMB-17 (conversion rate and currency). Each has a distinct interface scope. Only the AMB-17 wording part is closed.
- OI-06, S2-OI-08, S3-OI-09, S4-OI-10 (Decimal context). One root cause, four consumers. Kept separate.
- S3-OI-02, S4-OI-02 and IX-OI-02 (undefined result types). IX-OI-02 is wider but not authoritative.
- S2-OI-04, S4-OI-14 and IX-OI-09 (execution mode).

## 6. Separate items reviewed (no status changed)
| Item | Status after this pass | Reason |
|---|---|---|
| A16 | OPEN, deferred, not applied | Owner approval of its wording (D14 addendum section 5) |
| E-01 | OPEN | Written Exness confirmation or specification of tick size, tick value and volume basis. The recorded email is partial and conditional |
| E-02 | OPEN | Stored MT5 property dump from the target account |
| E-03 | OPEN | Exact symbol string from the live platform |
| E-04 | OPEN | Written swap schedule |
| E-05 | OPEN | Commission schedule (only the zero-commission demo observation exists) |
| E-06 | OPEN | Freeze-level value and enforcement. The email is qualitative only |
| TC-LIQ-007 | OPEN | Required inputs and a supported expected value; deferred by the owner |
| E-07 to E-11 | Unchanged | E-07 verified for versions (interpreter choice undecided); E-08 owner-accepted as G3; E-09 deferred to Phase 11/12; E-10 resolved earlier; E-11 open |
| DEC-4-06 | NOT AUTHORIZED | Owner authorization |
| G2, G4, G5 | NOT MET, NOT MET, NOT SATISFIED | A16; evidence or accepted fail-closed scoping (AMB-01); final recheck |
| Interpreter decision, the 19 proposed tests, route for new golden vectors, stale D14 section 4 statement, `TC-SIZ-004` and `TC-FEE-008` BLOCKED | Unchanged OPEN | Register section 8 and the checklist |
| Register section 8 blockers 1 to 8 | Unchanged | Authoritative list, not edited |

## 7. Count reconciliation
First-pass baseline: 108 numbered issues, 2 resolved, 106 OPEN, 0 reopened.
Second pass: 2 further issues resolved (AMB-13, S3-OI-07), 0 reopened, 0 added. 2 + 2 resolved = 4; 106 - 2 = 104 OPEN; 4 + 104 = 108. Reason counts after the second pass: owner decision 54 (58 minus S3-OI-07 minus the three reclassified), specification or interface gap 41 (39 minus AMB-13 plus the three reclassified), conflict 4, external evidence 4, insufficient verification 1: 54 + 41 + 4 + 4 + 1 = 104.
Issues whose disposition changed during verification and were later reopened: none.

## 8. Round 1 cross-reference (30 November 2026; no status or count changed)
Eight Round 1 decisions were recorded for documentation (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`): R1-D2, R1-D4, R1-D5, R1-D6a, R1-D6b, R1-D7a, R1-D7b and R1-D7c. **Recording a decision did not close, reopen or reclassify any issue.** Related issues and their unchanged statuses: S3-OI-19 (R1-D2, OPEN), AMB-15 (R1-D2, OPEN), S4-OI-01 (R1-D4, OPEN), IX-OI-17 (R1-D5, OPEN), OI-07 (R1-D6b and R1-D1, OPEN), S4-OI-05 and IX-OI-05 (R1-D1, OPEN), S3-OI-01 (R1-D3a, OPEN), S2-OI-03 (R1-D3b, OPEN). R1-D1, R1-D3a, R1-D3b and R1-D8 / A16 are not approved. Counts unchanged: **104 open, 4 resolved, 0 reopened.** Any closure would need its own verification under this register's method. **S4-OI-01 stays OPEN after R1-D4:** the issue (integration review, section 5) asks for the module layout **and the test file layout**; R1-D4 decides only the module location (`risk.py`), and the liquidation test file layout is not decided (test file placement for liquidation is also tracked by S4-OI-19, OPEN). Its full acceptance condition is therefore not demonstrated. **S3-OI-19 stays OPEN after R1-D2:** R1-D2 decides the order, and that Session 3, if designed independently, must not import Session 2, but it does not decide whether Session 3 may import Session 2 when it is not designed independently.

## 9. R1-D1 cross-reference (30 November 2026; no status or count changed)
R1-D1 (journal interface and persistence ownership) was approved for documentation recording (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` §2A): interface by Session 1, persistence adapter by a separate scoped session after Session 3 and before Session 4, integration and recovery orchestration by Session 4, earliest dependent session Session 4. **Recording it did not close, reopen or reclassify any issue.** Related issues stay OPEN: `S4-OI-05` and `IX-OI-05` (the owner question is answered, but no interface, identifier rule, mapping or Runbook amendment exists, so the acceptance condition of defining and building the journal is not met), `OI-07` (session for `RiskSnapshot` and `AccountingEntry` is not decided by it), and `IX-OI-06`, `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `AMB-10` (not decided). The Session 2 distinction between domain-level posting shape and journal mapping is in the record §2B; whether Session 2 or Session 4 performs the mapping stays an OPEN clarification. R1-D3a, R1-D3b and R1-D8 / A16 remain open. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 10. R1-D1 mapping clarification cross-reference (30 November 2026; no status or count changed)
The owner additionally approved that the separate persistence session owns mapping Session 2's accounting outputs to the finalized journal interface (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` §2C). **`IX-OI-05`, `S4-OI-05` and `OI-07` were reassessed against their full conditions and stay OPEN:** no journal interface, identifier or idempotency rule, accounting-to-journal field mapping, dispatch and receipt contract or persistence-session scope exists, and Session 2's domain-level output contract (`S2-OI-05`, `S2-OI-06`) is itself undefined. `OI-07` (which session defines `RiskSnapshot` and `AccountingEntry`) is not decided by it. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 11. Session 2 contract audit cross-reference (30 November 2026; no status or count changed)
`docs/PHASE4_SESSION2_CONTRACT_GAP_ANALYSIS.md` audited the Session 2 domain-level output contract against 14 areas and found it **incomplete**. Every Session 2-related issue was reviewed against its full acceptance condition, and **none was closed or reopened**: `S2-OI-01` to `S2-OI-16`, `OI-07`, `IX-OI-05`, `S4-OI-05`, `OI-06`, `AMB-03`, `AMB-09`, `AMB-10` and `AMB-16` each need an owner decision, a specification, a function or field name, or evidence that does not yet exist. Their exact gaps are in that document's section 6, and the owner-decision package is its section 7. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 12. Closure-first pass cross-reference (30 November 2026; no status or count changed)
`docs/PHASE4_CLOSURE_FIRST_PASS_RECORD.md` re-checked all 104 OPEN issues against their acceptance conditions. **None met them on existing approved decisions and evidence; none was closed, reopened or reclassified.** One authorised documentation correction was made: Contracts line 188 now carries the D14 row A3 status set (OI-10 stays OPEN: field versus sub-state, `INDETERMINATE` and the liquidating state are undecided). The Q9a, Q1a/Q1b and Q11c decision section, the consolidated owner-decision list and the evidence requests are in that record. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 13. A-1 cross-reference (30 November 2026; no status or count changed)
The Project Owner's explicit approval of A-1 was recorded (Decision Register section 2; `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`): Session 2 owns `calculate_adverse_bar_pnl`, and baseline lines 482 and 443 are superseded by the M2 supplement. **`S3-OI-01`: the valuation-ownership part of its acceptance condition ("which session owns adverse bar valuation and its tests") is SATISFIED. The issue is NOT marked RESOLVED and stays OPEN, because the "and its tests" part depends on `TC-ADV-003` placement (R1-D3b, `S2-OI-03`, still OPEN).** No other issue changed. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 14. A-2 cross-reference (30 November 2026; no status or count changed)
The Project Owner's explicit approval of A-2, Option B, kind 3, was recorded (Decision Register section 2; `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A2.md`, row M2-3). **`S2-OI-16` stays OPEN.** The owner question it asks (what DEC-4-02 gates for Session 2) is now answered, but recording the decision does not by itself demonstrate closure: the register's own verification of the issue's acceptance conditions has not been performed (the Runbook graph edge was annotated; whether that and the supplement satisfy the register's method is for that verification to decide). DEC-4-02 stays partially evidenced and unresolved for closure; E-05 OPEN; G4 NOT MET; this is not acceptance of the G4 fail-closed scoping. `S2-OI-01`, `S2-OI-09`, `S2-OI-10` and `AMB-08` are unaffected. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 15. I-3 cross-reference (30 November 2026; no status or count changed)
The I-3 decision was recorded (`docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`; Decision Register section 2). **`OI-07` stays OPEN:** the `AccountingEntry` assignment is recorded (Session 2 defines; the persistence session maps and persists), but the `RiskSnapshot` half is conditional on its being distinct from `RiskAssessment`, and that reconciliation is unresolved, so the issue's assignment is not complete, and its full acceptance criteria were not verified as met. **`S4-OI-02` stays OPEN** (reconciliation attempted; the relationship cannot be shown because `RiskAssessment` is undefined). `S2-OI-05`, `S2-OI-06`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `IX-OI-02`, `IX-OI-16` are not decided. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 16. I-1 cross-reference (30 November 2026; no status or count changed)
The partial I-1 numeric policy decision was recorded (`docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`; Decision Register section 2). **`OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10` and `OI-05` stay OPEN.** `OI-06` and `S2-OI-08` ask for the Decimal context, and its precision is undecided. `S3-OI-09` has the floor direction answered (never round up; Rule 9, baseline 5.2) but not the floor-on-exact-quotient method or the raw-lot inputs. `S4-OI-10` has threshold comparisons without division fixed as exact, but not the drawdown comparison form. `OI-05` has the existing frozen price grammar identified as the contract, but not whether core duplicates it, the non-price grammars, or the exception names. The earlier statement that approval of Q4 would make `OI-06` and `S2-OI-08` closable no longer holds. `S2-OI-15` and `AMB-09` depend on this group and stay OPEN. Counts unchanged: **104 open, 4 resolved, 0 reopened.**

## 17. I-2 closure record and cross-reference (30 November 2026)
**AMB-03: `Trade` record: split OPEN, but P-07 approved.**
- **Original issue statement:** "It is not stated whether P-07 items 1 to 4 close the split. The Contracts still treat it as OPEN." Owner decision required: "confirm whether P-07 closes the `Trade` split, or leave it OPEN with a stated route."
- **Previous status:** OPEN (owner decision required). **New disposition: RESOLVED, approved owner decision.**
- **Sources and requirement relied upon.** (1) `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` items 1 to 3 and section 5: P-07 items 1 to 4 (register row P-07, read in full) concern identifiers, exact remaining volume, the provisional reporting view and commission sourcing, and do not decide a record split; the split itself is decided by I-2 as two separate concepts with Session 2 owning the semantics and the settlement function in `goldquant.core.accounting`. (2) Decision Register section 2, row I-2. (3) Contracts 3.6 (the principle that a per-fill record never carries its own quantized net, and the flag that the split was OPEN), now annotated by I-2.
- **Why it fully resolves the issue.** The issue asks only whether P-07 closes the split or whether it stays open with a route. Both parts are answered: P-07 does not close it, and the owner decision closes it as a principle. The Contracts and Session 2 blueprint now say so. Names, fields, hosting, and representation are not part of this issue.
- **Remaining scope, tracked separately:** `S2-OI-05`, `S2-OI-02`, `S2-OI-06`, `S2-OI-11`, `S2-OI-14`, `S2-OI-15`, `IX-OI-16`, `OI-07`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `S4-OI-16` (all still OPEN).
- **Caveat:** this closure relies on a decision recorded under the standing authorization with no signed artifact (`AMB-05`, still OPEN), the same basis as `AMB-13`.
**Other issues reviewed, no status change:** `S2-OI-05` and `S2-OI-02` are partly addressed and stay OPEN (home of the settlement function and separation of balance posting decided; no function names, signatures, return types or I/O-free posting form). All others unchanged.
**Counts after this pass: 103 open, 5 resolved, 0 reopened** (104 open and 4 resolved before). One status change: `AMB-03`.

## 18. I-2 clarification cross-reference (30 November 2026; no status or count changed)
The clarification (`docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A; Decision Register section 2) fixes that the completed-trade settlement record is the settlement posting output, that `AccountingEntry` is a separate journal-facing type derived from it, and that the fill record stays separate. **No issue was closed, reopened or reclassified.** `S2-OI-05` stays OPEN: still no named function, signature or return-type detail, and no definition of the I/O-free form of balance posting. `S2-OI-02` stays OPEN. `OI-07` stays OPEN (its `RiskSnapshot` half is unresolved; the derivation operation and field correspondence for `AccountingEntry` are also undefined). `AMB-03` remains RESOLVED as recorded in section 17; this clarification does not change that closure or its basis. `S2-OI-06`, `IX-OI-16`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `S4-OI-16` unchanged. Counts unchanged: **103 open, 5 resolved, 0 reopened.**

## 19. Closure sprint (30 November 2026): 14 issues resolved
Each closure record, with the acceptance criterion and exact evidence, is in `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2. Method as in sections 3 and 17: the full criterion was checked against its source text; evidence is an approved decision, an approved supplement, or an approved decision recorded in this sprint under the Project Owner's standing authorization (no signed artifact; `AMB-05` itself closed on R1-D7c).
| Issue | Previous status | New disposition | Basis |
|---|---|---|---|
| `AMB-02` | OPEN | RESOLVED, approved owner decision | R1-D7b |
| `AMB-05` | OPEN | RESOLVED, approved owner decision | R1-D7c |
| `AMB-09` | OPEN | RESOLVED, approved owner decision | S-2 |
| `AMB-15` | OPEN | RESOLVED, approved owner decision | S-5(b) |
| `IX-OI-15` | OPEN | RESOLVED, approved owner decision | S-7 |
| `IX-OI-16` | OPEN | RESOLVED, approved owner decision | S-3, R1-D6a |
| `IX-OI-17` | OPEN | RESOLVED, approved owner decision | R1-D5 |
| `S2-OI-01` | OPEN | RESOLVED, approved owner decision | S-7 |
| `S2-OI-03` | OPEN | RESOLVED, approved owner decision | S-4 |
| `S2-OI-15` | OPEN | RESOLVED, approved owner decision | S-1 |
| `S2-OI-16` | OPEN | RESOLVED, approved owner decision | A-2, M2-3 (verified, see section 14) |
| `S3-OI-01` | OPEN | RESOLVED, approved owner decision (conflict reconciled by supplement) | A-1, M2-1, M2-2, S-4 |
| `S3-OI-19` | OPEN | RESOLVED, approved owner decision | R1-D2, S-5(a) |
| `S5-OI-01` | OPEN | RESOLVED, approved owner decision | S-6(b) |
Where a row in section 4 still reads OPEN for these IDs, this section supersedes it (the table is kept as history). **Reasons for the others not closed:** `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 3.
**Counts after this sprint: 89 open, 19 resolved, 0 reopened** (103 open and 5 resolved before). Open by reason: owner decision 40, conflict 3, external evidence 4, specification or interface gap 41, insufficient verification 1.

## 20. AMB-01 and AMB-14 closure records (1 December 2026)
**AMB-01: G4 has three different evidence lists.** Previous status OPEN. New disposition **RESOLVED, approved owner decision.** Criterion (Ambiguity Notes): "Owner decision required: which exact list defines G4." Evidence: Decision Register section 2 row G4-D1 records that List A, the Tracker section 2 Condition (restated by option 1 and item (5)), is the existing G4 criterion; List B is a proposed, unaccepted form of the written acceptance, stale as to E-07 (R1-D7a); List C is a status inventory, not a criterion. The Tracker carries a dated note, and the Ambiguity Notes entry and Staged Authorization Package row are annotated. R1-D7a (existing criteria preserved, no six-item interpretation) is consistent. Remaining scope, tracked separately: none for this issue. G4 stays NOT MET (E-01, E-02, E-04 outstanding); no fail-closed scoping is accepted; no G4 criterion was changed.
**AMB-14: the engineering drafts are NOT OWNER APPROVED.** Previous status OPEN. New disposition **RESOLVED, approved owner decision.** Criterion: "Owner decision required: the status the drafts need before DEC-4-06 can be considered." Evidence: Decision Register row G5-D1: drafts need no separate owner approval, must be consistent with approved decisions, G5 must verify that before DEC-4-06 can be considered, and the typed owner authorization (baseline decision table; R1-D7c) remains mandatory. Consistent with Tracker section 2 (G5 is the final consistency recheck; DEC-4-06 only after G1 to G5). Remaining scope: G2 and G5 themselves are NOT MET and NOT SATISFIED; DEC-4-06 NOT AUTHORIZED.
Basis for both: the Project Owner's explicit approval of 1 December 2026, no signed artifact (R1-D7c). **Counts after this pass: 87 open, 21 resolved, 0 reopened.** Open by reason: owner decision 38, conflict 3, external evidence 4, specification or interface gap 41, insufficient verification 1.

## 21. Validation of four closures (1 December 2026; no status or count changed)
`AMB-15`, `IX-OI-15`, `IX-OI-16` and `S5-OI-01` were re-checked against their exact criteria and current evidence (`docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 7.1). **All four closures are retained; none reopened.** The numerical-bounds sources and dependencies are tabulated in `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 7.2 (precision, equity ceiling, position cap, tick value, swap, slippage, commission): the equity ceiling, position cap and slippage values need an owner decision; tick value, swap and non-zero commission need evidence (E-01, E-02, E-04, E-05). Counts unchanged: **87 open, 21 resolved, 0 reopened.**

## 22. Recommendations and evidence checklist cross-reference (1 December 2026; no status or count changed)
**[Revised 1 December 2026]** In `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 8: R-1 (numerical safety ceiling) and R-2 (maximum concurrent positions) are **UNRESOLVED**; the earlier 10^12 and 20 figures were withdrawn and nothing replaces them. R-3 (slippage policy, no numerical maximum or default; D2 and P-16 preserved) is **APPROVED** (Decision Register R3-D1). The 34-digit precision is **not finalized** and not recommended at this time. The E-01, E-02, E-04 collection checklist is unchanged, and `docs/PHASE4_E01_E02_E04_EVIDENCE_COLLECTION_PACKAGE.md` is the practical package. These could contribute to `OI-06`, `S2-OI-08`, `IX-OI-08`, `S4-OI-08`, `S4-OI-13`, `S3-OI-15`, `AMB-12`, `S3-OI-16`, `IX-OI-13`, `OI-01`, `AMB-07`, `AMB-06` but **no issue was closed or reclassified**; each keeps its own acceptance criteria. Counts unchanged: **87 open, 21 resolved, 0 reopened.**
