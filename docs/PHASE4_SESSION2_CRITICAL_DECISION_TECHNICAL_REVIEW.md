# GoldQuant v2.0: Phase 4 Session 2 Critical Decision Technical Review

**Date:** 30 November 2026.
**Document status:** TECHNICAL REVIEW, PREPARATION ONLY. **Every recommendation in this document is an engineering view and is marked PENDING OWNER APPROVAL. Nothing here is an approval, a decision, an amendment or an implementation authorization.** It is not DEC-4-06. It changes no gate, no issue status, no frozen baseline text and no owner decision.

**Governance baseline (unchanged):** G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open issues 104, resolved 4, reopened 0.

**Scope.** Three decision areas from `docs/PHASE4_SESSION2_OWNER_DECISION_PACKAGE.md`: Q9a (who owns the adverse bar evaluator, R1-D3a), Q1a/Q1b (posting output, `AccountingEntry` and `RiskSnapshot`), and Q11c (whether DEC-4-02 still gates Session 2, and the Session 2 test-scope boundary). The other questions in the package are touched only where these three depend on them.

**How to read the labels.** "Quote" means exact source wording. "Paraphrase" means a summary. "Inference" means my reading, which a source does not state. File references use `file §section` and line numbers from the files as they stood when read (hashes in section 2). Line numbers in documents that were edited on 30 November (Runbook, Contracts) were checked against the current text.

---

## 1. Executive findings

1. **Q9a: recommend Session 2 owns `calculate_adverse_bar_pnl` (Option A). PENDING OWNER APPROVAL.** The package reaches this answer, and I agree, but two of its supports need correcting (items 2 and 3 below), and it left out one piece of counter-evidence that the owner should see (item 4).
2. **The package says "Architecture line 482". That label is wrong.** `docs/ARCHITECTURE.md` has 254 lines and assigns no work to sessions. Line 482 is in the frozen design baseline `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §10 (Proposed Session 3 scope). Any correction route concerns the baseline, not Architecture. The task wording and the package's own text ("Baseline line 482") disagree; I use "baseline line 482".
3. **R1-D2 is narrower than the package states.** The package says "Under R1-D2 Session 3 may not import Session 2". The record says Session 3 *may* be designed independently against Session 1 only, and *if* it is, it must not import Session 2 (Round 1 record §2, lines 25 to 27). Whether Session 3 may import Session 2 when it is not designed independently is still open (`S3-OI-19`, issue register line 133). The stronger argument for Option A is ordering: Session 2 is built before Session 3, and Session 2 owns the Adverse Equity aggregation (Math Spec Eq. 13) that consumes the evaluator's result.
4. **Counter-evidence the package does not cite.** Baseline §9.1 item 4 (line 443) lists "Adverse extreme equity evaluates at Low_bid for longs and High_ask for shorts" under the test file `tests/unit/core/test_triggers.py` (lines 439 to 443). Together with line 482 that is two baseline signals for Session 3. Against them: baseline §4.2 B (lines 257 to 264) puts the formula in the accounting mathematics, and line 477 gives Session 2 "realized/unrealized P&L, balance, and equity tracking". The baseline is internally mixed, and the whole §10 is labelled "Design Proposal Only" (lines 463 to 467).
5. **Q1a: the posting output and `AccountingEntry` should not be the same type, and `AccountingEntry` should not be treated as a journal-side, persistence-only type. PENDING OWNER APPROVAL.** I recommend "separate but related types with a defined derivation", which differs from the package in one respect (sections 4.2 and 4.3). The package's wording "the journal-side record built through the persistence session's mapping" is the part I would not adopt as written.
6. **Q1b: `AccountingEntry` definition (semantics and domain-level shape) belongs to Session 2; the persistence session owns only the mapping to journal events and the adapter. `RiskSnapshot` belongs to Session 4. PENDING OWNER APPROVAL.** This differs from the package's `AccountingEntry` recommendation (persistence session). Reasons are in section 4.4: R1-D6b treats domain semantics and persistence as separate parts; Test Catalog `TC-REC-006` ("Ledger entries sum exactly to final account balance") needs ledger entries visible to core recovery logic; and `goldquant.persistence` is not an import for `engine` or the other layers (Architecture lines 58 to 66). Defining a type is separate from hosting its dataclass and from serializing it. Those two are left as sub-decisions.
7. **Q11c: recommend Option B, "DEC-4-02 blocks only the specific unresolved fee behavior", made effective through a governed clarification, with Option A (the literal baseline wording) staying in force until that clarification exists. PENDING OWNER APPROVAL.** What the package describes is mostly already approved: P-07 item 4 (register line 90) approves "only the Standard Demo owner-confirmed zero-commission observation is used" and "any non-zero commission input fails closed unless a schedule entry is supplied". What is not approved is the *label change* from "blocks fee accounting in Session 2" (baseline line 498) to "does not gate Session 2". The baseline row also names its own way out ("or confirmation that target demo account is Standard tier"), which the package does not surface (section 5.1). DEC-4-02's status is not touched.
8. **The three areas are close to independent.** Q9a and Q11c can each be approved on their own. Q1a's relationship principle can be approved without Q2 and Q3, but the shape of the settlement record needs them. Q1b `RiskSnapshot` is independent. Formal baseline text is touched by Q9a (line 482) and Q11c (line 498) only. No protected file mentions `AccountingEntry` or `RiskSnapshot`, so Q1 needs no baseline amendment (section 6).
9. **Nothing closes now.** If all three areas were approved, `S3-OI-01`, `S2-OI-16` and `OI-07` could become closable, each only under the issue register's own verification and, for the first two, only after a governance record exists. Counts stay 104 open, 4 resolved, 0 reopened.

---

## 2. Source inventory and verification quality

### 2.1 Hashes recorded before any analysis (SHA-256, first 16 hex digits; protected files in full)

| File | Lines | SHA-256 |
|---|---:|---|
| `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (frozen baseline, protected) | 513 | `a6c66be77c37eeb6667b93acb7a8bd2280b02ddbc737b0408217ad425a8f769d` |
| `PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` (protected) | 65 | `2a66eb63e3925b0a9e21aad5f829dfecc2be95835239acb4e8fbbd6d49c7af49` |
| `ARCHITECTURE.md` | 254 | `e75fbd117775dd87` |
| `PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | 140 | `b8ea19004e1f39477` |
| `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | 383 | `a352dd6da577dd23` |
| `PHASE4_SESSION1_EXECUTION_BLUEPRINT_DRAFT.md` | 334 | `c14f66735977d3b5` |
| `PHASE4_SESSION2_EXECUTION_BLUEPRINT_DRAFT.md` | 536 | `0959bde313c85377` |
| `PHASE4_SESSION3_EXECUTION_BLUEPRINT_DRAFT.md` | 424 | `9f26f4d4e98ce85f` |
| `PHASE4_SESSION4_EXECUTION_BLUEPRINT_DRAFT.md` | 500 | `a2faa6a56c7e48416` |
| `PHASE4_DECISION_REGISTER.md` | 545 | `e5e0506d7cf3db81` |
| `PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md` | 163 | `b16482db087c71f7` |
| `PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` | 256 | `6f5667a29c941481` |
| `PHASE4_SESSION2_CONTRACT_GAP_ANALYSIS.md` | 151 | `68ce1a0f1b52ea57` |
| `PHASE4_SESSION2_OWNER_DECISION_PACKAGE.md` | 298 | `472a315ebb99599e` |
| `PHASE4_ROUND1_OWNER_DECISION_RECORD.md` | 227 | `af57d83298bdbb96` |
| `PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` | 406 | `6e6c7415d20be8c4` |
| `PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` | 220 | `623a4ef2c275fb12` |
| `PROJECT_STATE.md` (hashed, not read) | 134 | `854dda049c34e782` |
| `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | 263 | `11f8988d244e8e18` |
| `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` | 188 | `f537a5ff3ceb7da1` |
| `PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md` | 308 | `b4af6b7fe17476b6` |
| `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` | 72 | `6fffef47e72ada0f` |
| `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md` | 412 | `9538c5390fb108b7` |
| `PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` | 118 | `f030f2a8ed9f7487` |
| `PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` | 310 | `425c7da580574d06` |
| `PHASE4_TEST_FIXTURE_SHEET.md` | 188 | `5cb4bcfd9507aaac` |

The baseline hash equals the value recorded in the D14 addendum §1 (line 9), so the baseline matched its recorded hash when read. A full SHA-256 snapshot of every file under `docs/` (97 files) was taken before writing, to prove after writing that nothing else changed. Line counts for the first 18 rows come from PowerShell and for the rest from `wc -l`; the two can differ by one.

### 2.2 What was read, and how

| Source | Coverage |
|---|---|
| Owner decision package, gap analysis, Round 1 record, remaining Round 1 decisions, issue register | Read in full |
| Frozen baseline, D14 addendum, Architecture, Runbook, Contracts, Test Catalog, Traceability Matrix | Read in full |
| Session 1, 2, 3 and 4 blueprints | Read in full (Session 4 in two passes) |
| Decision Register | Lines 1 to 200 and 401 to 511 read in full. **Lines 200 to 400 (items U-07 remainder through §3 and the middle of §3B) and the revision notes (512 to 545) were not read.** Section 2 (the approved rows) was read in full |
| Math Specification | Lines 60 to 264 read (Equations 4 to 15 and §2.1). **Lines 1 to 59 not read** |
| Closure Register | Lines 55 to 84 only (DEC-4-01 to DEC-4-03 entries) |
| Acceptance Gate | Lines 212 to 281 only (§10 and §12.2) |
| Evidence Checklist | Rows E-05 and E-06 and the lines found by search for "E-05"; not read end to end |
| Ambiguity Notes | Lines 20 to 31 (AMB-03, AMB-04) and search hits |
| Integration review | Search hits only (rows for IX-OI-02, 04, 05, 06, 18 and the OI-07 lines). **Not read in full** |
| Test Fixture Sheet | Search hits only (DEC-008, 009, 010, ADV-003 rows). **Not read in full** |
| Readiness audit | Lines 348 to 357 and search hits |

### 2.3 Not inspected, or not fully inspected

- **Not opened:** `PHASE4_SESSION5_EXECUTION_BLUEPRINT_DRAFT.md`, `PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` (its §8 is known only through quotations in the Round 1 record and the remaining-decisions file), `PHASE4_OWNER_DECISION_RECORD.md` and its addenda, `PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md`, ADR-001, the Readiness Tracker, the Staged Authorization Package, `PROJECT_STATE.md`, `PROJECT_CHARTER.md`.
- **Phase 1 to 3B design references:** I read only Architecture and the Phase 4 baseline. I did not open the Phase 3A or 3B design documents. They concern the data engine, and the only link I found to adverse evaluation is DEC-3B-16 (two-sided quotes), which Contracts §5 (lines 379 to 381) and the baseline §8 (lines 410 to 413) quote. I judged them low relevance, but I did not verify that.
- **Gate labels.** I did not read the Readiness Tracker. G1 to G5 statuses are taken from the task statement, the Round 1 record header (line 10) and the blueprint headers. "Gate 4" in baseline §9.2 (line 455, the test gate) and "G4" in the tracker (evidence readiness) look like different things with similar names. I did not confirm that against the tracker.
- **Repository state.** `src/goldquant/core/` contains no files (Glob returned nothing). I did not check `tests/`.
- **No test, tool or Git command was run.**

---

## 3. Q9a: adverse evaluator ownership (R1-D3a, `S3-OI-01`)

### 3.1 The question

Who owns `calculate_adverse_bar_pnl`, the function that values a position at the bar's adverse extreme (Math Spec Eq. 6)? Package position: Session 2, recommended, PENDING OWNER APPROVAL (package Q9a, lines 63 to 76). R1-D3a is OPEN (Round 1 record §3, line 169).

### 3.2 Exact existing ownership in the frozen baseline

| Baseline location | Quote or paraphrase | Points to |
|---|---|---|
| §10, line 482 (Proposed Session 3) | Quote: "Proposed Scope: Implements fixed $100 risk sizing function, volume step flooring, min-lot budget rejection, stop/target trigger evaluators, same-bar stop-first resolver, and adverse bar extreme evaluator." | Session 3 |
| §10, line 477 (Proposed Session 2) | Quote: "Implements adverse fill pricing, spread accounting, fee/swap deduction, realized/unrealized P&L, balance, and equity tracking." Names no adverse bar evaluator | Silent. "equity tracking" could include adverse equity (inference) |
| §10, line 476 (Session 2 tests) | `tests/golden_vectors/test_accounting_golden_vectors.py` | Session 2 (that file is frozen and withdrawn from the Runbook plan, Runbook line 77) |
| §4.2 B, lines 257 to 264 | "Intra-Bar Adverse Floating-Equity Valuation" with the Low_bid and High_ask formulas and the Adverse Equity formula, inside "Accounting Mathematics" | Accounting mathematics, no session named |
| §9.1 item 3, lines 435 to 438 | `tests/unit/core/test_accounting.py`: fill prices, "separation of commission and swap accounting" | Session 2 file, adverse extremes not listed |
| §9.1 item 4, lines 439 to 443 | `tests/unit/core/test_triggers.py`: stops, targets, same-bar ambiguity, and line 443 "Adverse extreme equity evaluates at Low_bid for longs and High_ask for shorts." | Session 3 file (this is the one the package does not cite) |
| §10 header, lines 463 to 467 | "Design Proposal Only", "proposed logical implementation sequence only" | The whole session split is a proposal, not a governing requirement |
| D14 addendum A5 (line 31) | Rewrites the Adverse Equity formula at baseline line 264 | Formula only. The Round 1 record says it "is not evidence of session ownership" (§3, line 169) |

**Result.** The frozen baseline gives no single owner. Two lines point to Session 3 (482, 443), one formula sits in the accounting section, and Session 2's scope line ("equity tracking") is ambiguous. `ARCHITECTURE.md` assigns nothing to sessions: Rule 8 (lines 106 to 109) states the valuation rule, and the module table (lines 56 to 68) names only packages.

### 3.3 Other documents

| Source | Position | Standing |
|---|---|---|
| Runbook §3.2 (lines 72, 79) | Objective "adverse bar extreme valuation"; function `calculate_adverse_bar_pnl()`; acceptance `TC-ADV-001..006` (line 83) | Session 2, draft |
| Runbook §3.3 (lines 88 to 105) | Session 3 functions are `calculate_position_size`, `evaluate_tick_triggers`, `resolve_bar_ambiguity`. No adverse evaluator | Session 3 does not list it |
| Contracts §4.1 (lines 296 to 302) | The function sits in the `goldquant.core.accounting` interface | Session 2 module, draft |
| Traceability Matrix `REQ-011` (line 36) | `calculate_adverse_bar_pnl`, `TC-ADV-001 .. 006`, Session 2. §5.2 line 147 also maps `TC-ADV-003` to `REQ-014` | Session 2, draft |
| Math Spec Eq. 6 (lines 94 to 100) | "Used exclusively for evaluating worst-case intra-bar excursion against circuit breakers"; invariant adverse P&L ≤ floating P&L | No owner named |
| Session 3 blueprint (§2.2 line 69, `S3-OI-01` line 306) | Records the conflict and follows the Runbook | Draft |
| Session 4 blueprint (§3.1, line 121) | Lists the function as "proposed", ownership "preserved" as `S3-OI-01` | Draft |
| Issue register (line 115) | `S3-OI-01`: OPEN, "conflict between authoritative documents" | |

Neither assignment is owner-approved (Remaining decisions §2, line 257).

### 3.4 Current Session 2 and Session 3 scopes, and who needs the result

- **Session 2 (Runbook §3.2):** adverse execution pricing, floating P&L, realized P&L, commission, swap, adverse bar valuation; invariants include "economic and adverse equity follow the approved P4 formulas" (line 80). Session 2 blueprint A9 (lines 149 to 155) says Adverse Equity is the same sum as Economic Equity "with Σ AdverseUnrealized", and that no aggregation function is named (`S2-OI-11`).
- **Session 3 (Runbook §3.3):** sizing and trigger evaluators. None of the three functions needs a P&L at a bar extreme. The Session 3 blueprint lists no consumption of the evaluator. Its only link to Session 2 arithmetic is an observation that sizing math "repeats the Session 2 floating P&L structure" (line 145) and `S3-OI-19` (line 324).
- **Consumers of the evaluator's result:** (a) Session 2's own Adverse Equity aggregation (Eq. 13, Math Spec lines 192 to 195); (b) Session 4, which receives Adverse Equity as a value (Contracts §4.4 takes `adverse_equity` as an argument, line 355; Session 4 blueprint §3.1 line 121 and §3.3 line 142). **No document makes Session 3 a consumer.**

### 3.5 R1-D2 and the independence restriction

Quote (Round 1 record §2, lines 25 to 27): "Sessions are authorized and reviewed **sequentially: Session 1, then Session 2, then Session 3, then Session 4.** Session 3 may be **designed independently, against Session 1 outputs only.** If independent design is used, **Session 3 must not import Session 2 modules.**" Parallel implementation is not authorized (line 30). The record says it addresses the ordering part of `S3-OI-19` only (line 34).

Consequences for each option:

- **Option A (Session 2 owns).** Session 3 needs nothing from the evaluator, so R1-D2 is not engaged at all. Session 4, which comes after both, consumes Session 2's output. No prohibited dependency.
- **Option B (Session 3 owns).** Session 4 can consume Session 3's function, which is allowed. But Session 2 comes first in the approved order and depends on Session 1 only (Runbook §2 graph, line 28), so Session 2's Adverse Equity aggregation (Eq. 13) cannot call a Session 3 function. It would have to accept the per-position adverse P&L as a supplied value, and something later (Session 4 or the engine) would have to compute and pass it. That splits Eq. 13 across sessions. Whether Session 3 could instead import Session 2 is the open `S3-OI-19` question, and does not help here anyway, because the direction needed is Session 2 importing Session 3.

### 3.6 What kind of logic is it?

Eq. 6 is Eq. 5 (floating P&L) evaluated at the bar's Bid Low or Ask High instead of the current quote. It uses the same inputs (`Position`, price, volume, contract size, conversion rate). It is a **valuation calculation**, which the Math Specification places among the accounting equations. Detecting that Adverse Equity is at or below $8,000 and entering `FAILED_RUIN_FLOOR` is **risk logic** (`evaluate_risk_limits`, Session 4, `REQ-014`). So there is one natural authoritative owner for the calculation (accounting), and a separate consumer for the trigger (risk). Inference: it is neither "shared" nor a risk calculation in itself.

### 3.7 Does moving it duplicate, relocate or alter existing behavior?

- **Nothing is implemented.** `src/goldquant/core/` has no files; every session blueprint says the same. Nothing exists to duplicate or alter.
- **Against the Runbook, RTM and Contracts (the more recent drafts),** Option A is no change at all: all three already say Session 2.
- **Against baseline line 482,** Option A relocates one list item from Session 3's proposed scope to Session 2's. Baseline §10 is labelled "proposed only".
- **Behavior is unchanged under every option.** Eq. 6 is the same formula wherever it lives. The package's test counts hold: Option A leaves `TC-ADV-001..006` in Session 2 (32 tests); Option B would give Session 2 = 26 and Session 3 = 30 (Remaining decisions §2, lines 264 to 267; Session 3 currently has 24 tests, Session 3 blueprint §2.2 line 65).
- **Effort:** the Runbook's Session 2 estimate (6 to 8 hours, line 84) already includes the evaluator. Option B would move work into a 4 to 6 hour session (line 105). Both are unvalidated estimates.

### 3.8 Options compared

| | A: Session 2 owns | B: Session 3 keeps it | C: separate shared pure-domain component | D: defer |
|---|---|---|---|---|
| Matches approved decisions | Yes (R1-D1, R1-D2, R1-D4 untouched) | Yes | Needs a new owner no source defines | Yes |
| Matches drafts | Runbook, RTM, Contracts, blueprints 2 to 4 | Baseline line 482 and line 443 | None | n/a |
| Matches frozen baseline text | Differs at line 482 (and 443) | Matches | Differs | Matches until decided |
| Eq. 13 aggregation | One owner, one session | Split: Session 2 takes values in, a later component computes them | Both sessions would import the shared piece, which has no home | Open |
| R1-D2 | Not engaged | Session 2 cannot import Session 3 | Needs an owner and an order before Session 2 | Open |
| Where it would live | `goldquant.core.accounting` (Contracts §4.1) | `triggers.py` or a new Session 3 module; Contracts §4.1 loses a function | Session 1 is the only existing candidate and its scope excludes formulas (Session 1 blueprint §2, lines 58 to 59), so it would need a widened Session 1 or a new session | Unchanged |
| Governance cost | One owner decision plus a baseline-line-482 route (3.10) | One owner decision plus amendments to Runbook §3.2 and §3.3, RTM `REQ-011`, Contracts §4.1 | Highest: new component, scope amendment, probably Runbook structure change | None now; Session 2 contract cannot be final (gap analysis line 41) |
| Test impact | None | Six tests move; `TC-ADV-004/005` need Session 2 aggregation plus a Session 3 function across sessions | New home for six tests | Session 2 test list stays provisional |
| Main risk | Contradicts two baseline lines until a record exists | Arithmetic duplicated or Eq. 13 split | Adds structure for one formula | Blocks the Session 2 domain contract and Q9b and Q11 final list |

### 3.9 Recommendation (PENDING OWNER APPROVAL)

**Option A: Session 2 owns `calculate_adverse_bar_pnl`.** Reasons, in order of weight:
1. Session 2 owns the Adverse Equity aggregation (Eq. 13) that uses the result, and Session 2 is built before Session 3.
2. It is accounting mathematics, next to Eq. 5, with one authoritative owner and a different owner (Session 4) for the trigger.
3. Three drafts and every blueprint already say Session 2, so no document other than the baseline's two lines needs a change.
4. It keeps `TC-ADV-001..006` with the code they exercise.

Trade-offs the owner should accept knowingly: the frozen baseline says otherwise in two places; the support is draft documents, not an approved assignment; and Option A does not settle `TC-ADV-003` (R1-D3b), which stays open.

Option D is acceptable in the short term, because nothing can start without DEC-4-06, but it has to be settled before Session 2 is authorized, since the Session 2 contract cannot be final without it (gap analysis line 41).

### 3.10 Exact change needed and the minimum approval route

**Changes the decision would imply (none is made here):**

| Target | Under Option A | Frozen? |
|---|---|---|
| Baseline line 482 | Would need the item "adverse bar extreme evaluator" treated as superseded for Session 3 | **Frozen.** Route below |
| Baseline line 443 (§9.1 item 4) | Same point in the test list (adverse extreme test under `test_triggers.py`) | **Frozen.** The task and package mention only 482; this line needs the same treatment |
| `ARCHITECTURE.md` | **No change.** It names no session | Governed, but not affected |
| Runbook §3.2, §3.3 | No change (already Session 2) | Draft |
| Contracts §4.1 | No change | Draft |
| RTM `REQ-011` and `REQ-014` | No change | Draft |
| Test Catalog `TC-ADV-001..006` | No change | Draft |
| Session 3 blueprint `S3-OI-01` text | A dated note that the decision settles the ownership question | Draft |

**Is a governed baseline amendment necessary?** I cannot tell from the sources, so I give the two routes and say what each buys.

- **Route M1: decision record plus precedence note, baseline untouched.** The owner approves R1-D3a with one sentence, using the template in Remaining decisions §2 (line 281): "R1-D3a: the adverse bar extreme evaluator (`calculate_adverse_bar_pnl`) is owned by Session 2. This decides ownership only; it edits no document." A dated record states that this approved decision governs over baseline §10 lines 482 and 443 for the Phase 4 build, because the Decision Register is the policy source and the addendum governs over the baseline (Session 2 blueprint §1.1, lines 15 to 19; D14 addendum §1 line 11: where they differ the addendum governs). Precedent: R1-D4 reconciled the Runbook without editing the baseline (Round 1 record line 42), though there the baseline already agreed. Closure precedent for an "approved owner decision" basis: `AMB-13` (issue register lines 40 to 45).
- **Route M2: a kind-3 "Supersedes" row in a new addendum or supplement.** This is the route the remaining-decisions file names (lines 261 to 262). It would need owner-approved exact wording and a separate authorization, and it would not edit the baseline or the existing D14 addendum, which are protected. It is the heavier route, and the one that leaves a reader of the baseline alone with a pointer to the correction.

**Minimum approval route:** the owner approves R1-D3a (one sentence). Whether M1 alone is enough, or M2 is wanted so that `S3-OI-01` can be treated as a resolved document conflict, is a governance judgment for the owner. My view is that M1 is the minimum, and M2 is advisable if the owner wants the baseline text itself to point at the correction. **PENDING OWNER APPROVAL.**

---

## 4. Q1a/Q1b: posting output, `AccountingEntry`, `RiskSnapshot`

### 4.1 Facts that bound the answer

| Source | What it says |
|---|---|
| Contracts §3.8 B (lines 252 to 254) | `RiskSnapshot`: "Point-in-time evaluation of all circuit breakers": `timestamp_ns, equity, adverse_equity, daily_loss_pct, weekly_loss_pct, drawdown_pct, breach_flags` |
| Contracts §3.8 C (lines 256 to 259) | `AccountingEntry`: "Double-entry bookkeeping record for financial auditability": `entry_id, timestamp_ns, account_id, position_id, entry_type ("BALANCE","EQUITY","TRADE_NET"), debit, credit, balance_after`. `"EQUITY"` is a draft value with no approval. Note: only a final `TRADE_NET` posting moves Balance; "Entries are appended to the D7 journal with unique event IDs and idempotency"; event identifiers and storage fields are OPEN |
| R1-D6b (Round 1 record lines 66 to 80; Contracts line 261) | Four parts: (1) domain semantics, (2) journal interface, (3) "Mapping `AccountingEntry` records onto journal events", (4) persistence implementation and session ownership. No field, event ID, idempotency format or storage detail is invented |
| R1-D1 and §2C (record lines 105 to 160) | Session 2: "Accounting semantics and posting shape". Session 1: journal interface. Persistence session: "Mapping Session 2 accounting outputs to journal operations" and the SQLite adapter. Session 4: integration and recovery orchestration. Session 2 "must not finalize journal mapping or depend on persistence implementation". Persistence stays outside `goldquant.core` (line 111) |
| Record §2C last paragraph (lines 158 to 160) | "Session 2's 'approved domain-level output contract' does not yet exist"; `OI-07` stays OPEN; this does not say which session defines `RiskSnapshot` and `AccountingEntry` |
| Session 1 blueprint (C13, lines 149 to 150; `OI-07` line 324) | Both types are excluded from Session 1 scope until assigned |
| Session 2 blueprint A10 (lines 157 to 161) | "posting to a journal is D7 and outside core. Core is a pure calculator. How 'posting' is expressed without I/O ... is not specified" (`S2-OI-05`) |
| Architecture lines 58, 60, 64, 66 | `core`: standard library only, no `goldquant.*` import. `engine` may import `core`, standard library. `persistence` may import `core`. `paper` may import `core`, `engine`, `data`, `alerts`. **No row in the table lists `persistence` as a permitted import** |
| Test Catalog lines 206 and 208 | `TC-REC-004`: "Replaying trade log does not double-credit balance". `TC-REC-006`: "Ledger entries sum exactly to final account balance". Both are Session 4 tests (Runbook §3.4, line 125) |
| Runbook §3.4 line 118 | `reconstruct_account_state()` is a Session 4 function in `goldquant.core.risk` |
| Contracts §3.6 (lines 199 to 217) | `Trade` mixes fill-level and trade-level data. "A per-fill record never carries its own quantized net (DEC-4-07)" |
| Session 4 blueprint `S4-OI-02` (line 372) | `RiskAssessment` is undefined and its relation to `RiskSnapshot` "is not stated" |
| Gap analysis §4 (lines 68 to 74) | The exact `OI-07` gap: R1-D1 does not say whether the posting shape *is* `AccountingEntry`, or whether `AccountingEntry` is a journal-side record the persistence session defines |

### 4.2 Q1a: how the posting output and `AccountingEntry` relate

What each thing is, from the sources:

- **Session 2 posting output** (package Q1 table, lines 129 to 137, an engineering reading): the domain result of settling one completed trade. Per the approved accounting rules (Math Spec Eq. 10, register P4 invariant, P-03, P-04) it must be able to carry the gross, commission, signed swap, the full-precision net, the posted amount, and whether it is posted or left unposted because swap is unresolved. A later correction is a separate adjustment against the original.
- **`AccountingEntry` (draft):** a ledger line with debit, credit and a running balance. It exists only when something posts. It has no place for components, a full-precision net, an unposted status or a link to an original settlement.

Comparison by the five dimensions requested:

| Dimension | (a) Same type | (b) Separate types, defined mapping | (c) Related types, one-way derivation | (d) Defer |
|---|---|---|---|---|
| Semantic responsibility | One type does two jobs: trade settlement facts and a ledger line. The draft fields cannot carry the settlement facts the approved rules require (P-03 marker, P-04 original net, components) | Each has one job | Same as (b), and states who derives what | Leaves the Session 2 contract incomplete (`S2-OI-05`) |
| Lifecycle | A ledger line exists only after posting, but Session 2 must also report an unposted settlement (P-03) and an adjustment (P-04) | Settlement result exists whether or not it posts. The ledger line exists only on posting | Same as (b) | n/a |
| Dependency direction | Forces Session 2 to supply `entry_id` and `balance_after`. `entry_id` follows P-07 identifiers that need a run ID, and no core model has one (`S4-OI-16`). That pulls journal identity rules into Session 2 (R1-D1 forbids depending on unfinished journal rules) | Session 2 stays self-contained | Session 2 derives the ledger line from its own output, with no journal input | n/a |
| Ownership | Session 2 would own both | Split owners | Settlement result and ledger-line semantics with Session 2; event mapping with the persistence session | Unassigned |
| Journal coupling | Tight: the posting output carries journal-facing fields | Loose | Loose, with two distinct steps: (i) settlement to ledger line (accounting semantics, no journal), (ii) ledger line or settlement to journal event (persistence session) | n/a |

**Where I differ from the package.** The package presents (b) as "AccountingEntry, if kept, is the journal-side record built from it through the persistence session's mapping" (Q1, line 139). I would not adopt that last part, for three reasons that come from the sources, not from taste:

1. **R1-D6b names two different steps.** Part 1 is the *domain semantics* of `AccountingEntry`. Part 3 maps `AccountingEntry` records *onto* journal events. A record that is mapped onto events is not itself the event, and its semantics are defined before the mapping. R1-D1 §2C gives accounting semantics to Session 2. The two statements fit together if `AccountingEntry` semantics are Session 2's, and the persistence session maps that record and the other Session 2 outputs onto events. (Inference, because no source states it.)
2. **Recovery needs ledger entries in core.** `TC-REC-006` asserts that "ledger entries sum exactly to final account balance", and `reconstruct_account_state()` is in `goldquant.core.risk` (Session 4). Core may not import `goldquant.persistence` (Architecture line 58). A ledger-line type that only the persistence package defines could not be named by that core code.
3. **The journal event type already exists as an interface.** Session 1 defines the broker-independent journal interface (R1-D1 item 1), which per the register's engineering list includes an event model (id, type, version, timestamp, sequence, payload; register §4A, line 406). A second "journal-side record" for accounting would repeat what the event type already is, unless it is the payload's domain meaning, which is the same as saying it is a domain type.

Not assumed: I do not treat `AccountingEntry` as persistence-only just because the persistence session owns the mapping, and I do not treat it as settled that `AccountingEntry` must exist in its draft form. Whether it stays, changes or is retired in favor of the settlement record plus the journal event payload is an open owner question (4.6).

### 4.3 Q1a recommendation (PENDING OWNER APPROVAL)

**Separate domain types with a defined derivation (column (c) above; this is the package's option (b) with the one change explained in 4.2).**
- The Session 2 posting output and `AccountingEntry` are **not the same type**.
- `AccountingEntry` (if retained) is a **core domain type**, not a persistence-side type. Its semantics are accounting semantics (Session 2). Its field list stays OPEN under R1-D6b's limits (`"EQUITY"` value, `entry_id`, `balance_after`, storage fields).
- Deriving a ledger line from a posted settlement is pure accounting, needs no journal input, and is Session 2's to specify. Mapping to journal events is the persistence session's, as already approved.
- The settlement result carries every fact the mapping needs (components, full-precision net, posted amount, status or marker, link to an original for an adjustment). Names and fields are the owner's and are not proposed here.

What this does not decide: the fields of either type, whether `entry_id` is a domain identifier or the event ID, the Q2 split of `Trade`, or the Q3 settlement function shape. The relationship principle can be approved before Q2 and Q3. The shape of the settlement result cannot.

### 4.4 Q1b: who defines and owns `AccountingEntry` and `RiskSnapshot`

**Defining versus implementing.** Three separate jobs, which the package partly merges:
- **Define:** the semantics and domain-level shape of the type.
- **Host:** the module in which the dataclass lives. Under R1-D6a, changes to Session 1 models are "governed and additive"; the package's own Q2 puts a new settlement record into Session 1's shapes (package line 102).
- **Serialize and persist:** converting to a journal event, and storing it. This is the persistence session for Session 2's outputs (R1-D1 §2C).

Evaluation of candidates (definition only):

| Candidate | `AccountingEntry` | `RiskSnapshot` |
|---|---|---|
| Session 1 | Its scope is primitives, exceptions and profile; formulas and accounting are explicitly outside it (Session 1 blueprint lines 58 to 59). It has no accounting semantics owner role. It can *host* the dataclass through an R1-D6a addition. Not recommended as definer | Same. It has no risk-evaluation role |
| Session 2 | Accounting semantics and posting shape are Session 2's (R1-D1 §2C). Natural definer | Does not produce or use it (package line 35) |
| Session 4 | Does not produce it. It consumes ledger entries on recovery (`TC-REC-006`), so it is a *consumer* with a say on shape, not the owner | Produces breaker evaluations (R2) and the period snapshots (R3). Natural definer, subject to `S4-OI-02` |
| Persistence session | Has no scope, tests or estimate yet (record line 158). Its code is outside `goldquant.core`, and `engine` and `paper` do not list it as an import (Architecture lines 60, 66). It maps; it should not be the definer of a core domain record | Not a producer or consumer |

**Recommendation (PENDING OWNER APPROVAL):**
- **`AccountingEntry`: definition by Session 2.** The persistence session owns mapping and the adapter only. Hosting the dataclass in Session 1's `models.py` (as a governed additive change) or in Session 2's `accounting.py` is a separate, smaller sub-decision. Sources do not settle it. The Contracts file lists both shared types in its domain-model section, and the Runbook's Session 1 list does not include them (Runbook line 61).
- **`RiskSnapshot`: definition by Session 4,** with the dataclass added through R1-D6a if shared. The package agrees on this half.

Two cautions on `RiskSnapshot`:
1. The Session 4 blueprint calls the period-opening equity capture a "snapshot" (R3) and the Contracts `RiskSnapshot` is a point-in-time breaker evaluation. They are different things with a shared word. The Contracts also name an undefined `RiskAssessment` as the return of `evaluate_risk_limits` (Contracts §4.4, line 357) with no stated relation to `RiskSnapshot` (`S4-OI-02`). Session 4 may find that `RiskSnapshot` and `RiskAssessment` are one type, or that `RiskSnapshot` is not needed. Assigning ownership to Session 4 leaves that question where it belongs.
2. Deferring `RiskSnapshot` (the package says that half may be deferred) keeps `OI-07` open, because `OI-07` asks for a session assignment for both types. It costs nothing to decide it together.

### 4.5 Preserving the approved R1-D1 split

| R1-D1 assignment | Effect of this recommendation |
|---|---|
| Session 1 defines the broker-independent journal interface | Unchanged. Session 1 may host shared dataclasses by R1-D6a. It does not define accounting semantics |
| Session 2 defines accounting semantics and domain-level posting shape | Unchanged, and it explicitly includes the semantics of the ledger record. No journal mapping, no persistence dependency, no journal identity fields |
| Persistence session maps Session 2 outputs to the finalized interface and implements the adapter | Unchanged. It maps and persists; it does not define core domain types |
| Session 4 owns integration and recovery orchestration | Unchanged. It defines `RiskSnapshot`. It consumes ledger records on recovery |

Nothing in the four assignments is contradicted. One reading in section 4.2 (point 1) is my inference about how R1-D6b part 1 and R1-D1 §2C fit together; the owner should confirm it rather than let it pass as an approved reading.

### 4.6 The exact decision that would close `OI-07`, and related gaps

`OI-07` (issue register line 94): "Session assignment for RiskSnapshot and AccountingEntry", OPEN, owner decision required.

**Proposed wording (not approved, to be given by the owner if wanted):**
"Q1a: the Session 2 posting output and `AccountingEntry` are separate domain types. Deriving a ledger record from a posted settlement is accounting semantics defined by Session 2. The persistence session maps Session 2 outputs, including that record if retained, onto journal events. Q1b: Session 2 defines the semantics and domain-level shape of `AccountingEntry`; Session 4 defines `RiskSnapshot`. Where each dataclass is hosted is decided separately under R1-D6a. This decides ownership only; it defines no field, event ID, idempotency rule or storage detail."

What this would and would not close:
- **`OI-07` could become closable**, subject to the register's own verification. The sources do not say what verification the register would want; the Session 1 blueprint's wording of the issue ("appear in the Contracts but not in the Runbook's Session 1 list or any other session list", line 324) suggests a documentation record in the Runbook or Contracts may be needed, which is a governed edit made outside this review.
- **Stay open:** `S2-OI-05` (settlement function and posting shape), `S2-OI-06` (P-03 and P-04 representation), `IX-OI-05` and `S4-OI-05` (interface, identifiers, persistence scope), `IX-OI-06` (event ID, sequence, run ID owner), `S4-OI-16` (run ID in core), `S4-OI-02` (`RiskAssessment` and `RiskSnapshot`), `IX-OI-02` (owners of the other shared result types: `SizingResult`, `TriggerEvent`, `RiskAssessment`, register line 156), `AMB-03` (`Trade` split), `AMB-09` (equity precision), `AMB-10` (exceptions).

### 4.7 How `Trade`, fills and the posting output relate

The package's Q2 recommends splitting `Trade` into a per-fill record and a completed-trade settlement record (package lines 99 to 103). Contracts §3.6 already states the principle. On that split, the **completed-trade settlement record is the trade-level half and is the natural Session 2 posting output**. Fill-level data (price, volume, slippage, per-fill commission) is separate and carries no quantized net. `AccountingEntry` is the ledger consequence of a posted settlement and not a third name for either. I list this because Q1a cannot be fully shaped until Q2 and Q3 are decided, not because I am deciding Q2 here (AMB-03 is not decided).

---

## 5. Q11c: DEC-4-02 and the Session 2 test-scope boundary

### 5.1 Exact wording and status

| Source | Text or status |
|---|---|
| Baseline §11 row, line 498 (frozen) | Quote of the row's cells (table separators shown here as " / "): "DEC-4-02 / Exness Commission Schedule / Partially Evidenced; Live/Tier Scope Unresolved / Owner confirmed zero commission on Standard Demo account. This is a demo observation only; commission schedule for live account tiers (or confirmation that target demo account is Standard tier) remains required. / YES (Blocks fee accounting in Session 2)" |
| Baseline §11 intro, line 493 | The listed items "must be resolved or provided by the Project Owner prior to authorizing Phase 4 implementation" |
| Baseline line 71 | `commission_schedule`: "Zero commission observed on Standard Demo only (DEC-4-02)", "Unverified for live accounts; blocks DEC-4-02" |
| Baseline line 513 | Replaced by D14 addendum row A10 (addendum line 36): "DEC-4-02 and DEC-4-03 (owner-provided Standard Demo information, evidence outstanding)". Addendum §4 (line 47): "DEC-4-01, DEC-4-02 and DEC-4-03 stay unresolved for closure" |
| D14 addendum A9 (line 35) | Corrects the DEC-4-07 blocker cell (to `NO`). **No row touches the DEC-4-02 blocker cell at line 498**, so the "YES (Blocks fee accounting in Session 2)" wording stands as written |
| Register U-10.10 (line 247) | DEC-4-02 and DEC-4-03: "Unresolved"; later evidence "has not been inspected in the repository" |
| Register §7 (line 466) | Commission schedule and account tier: the Standard Demo zero commission "is an owner-confirmed demo observation only" |
| Closure Register (lines 63 to 69) | "OWNER-CONFIRMED DEMO OBSERVATION ONLY; commission-leg and commission-bearing-fill evidence OPEN". Affected sessions: "Non-blocking for Standard Demo research simulation". Live tiers: "future scope not yet scheduled" |
| Acceptance Gate §10 (line 222) and §12.2 (line 275) | The 27 November "Resolved for Demo ... NO blocker" is corrected to "An owner-confirmed Standard Demo observation only. Commission-bearing fills and entry/exit leg evidence are outstanding" |
| Readiness audit (lines 315, 354, 388) | Asked the owner to confirm that Phase 4 targets the Standard Demo profile with live tiers deferred ("Condition 3"). Its later correction says Condition 3 "is only partly met (owner-confirmed demo observation, commission-leg evidence outstanding)" |
| Runbook §2 graph (line 26) | `DEC402["Owner Decision DEC-4-02 (Commission Scope)"] --> Session2`. The graph is marked incomplete (line 39) |
| Runbook §3.2 hard blockers (line 81) | Does **not** list DEC-4-02. Lists DEC-4-07, DEC-4-01, GAP-01, DEC-4-03, U-04, U-07 |
| Checklist E-05 (line 14) | Commission schedule and leg evidence. "Only the zero-commission demo observation is used. Non-zero input fails closed." G4 table (line 63): E-05 NOT SATISFIED |
| Register P-07 item 4 (line 90, **approved**, Batch C) | "Commission-bearing fills come only from owner-approved broker or profile schedule data. Until commission evidence exists, only the Standard Demo owner-confirmed zero-commission observation is used, and any non-zero commission input fails closed unless a schedule entry is supplied." |
| Session 2 blueprint `S2-OI-16` (line 379); issue register (line 114) | OPEN: whether DEC-4-02 still gates Session 2 |

**Approval status of DEC-4-02.** It is an open item in the baseline's §11 table, not an approved decision with a selected option. D14 A10 states it remains unresolved for closure. I found no row in Decision Register §2 that records an owner decision closing DEC-4-02 or confirming the Standard Demo target scope. The "Condition 3" confirmation appears only in drafts (the audit, the Closure Register, the original Gate text), which are assistant-prepared, and the audit itself later says it is only partly met.

### 5.2 What Session 2 is scoped to deliver on fees (Runbook draft plus approved policy)

- Runbook §3.2 (lines 72, 80, 83): the objective names commission and swap; the invariants say commission "accrues per OD-1 and reconciles into the single net settlement"; acceptance includes `TC-FEE-001..007` and `TC-FEE-009` (conditional) and proposed `TC-COM`.
- Approved policy that already shapes it: OD-1 (register line 57, accrual timing), the P4 invariant (line 80, items 5 to 7 and 10), DEC-4-07 (one quantization), P-07 item 4.
- Math Spec Eq. 8 (lines 111 to 126): `F_comm = V × rate × X`. "Standard Demo Scope: rate = 0.00". Which fills are commission-bearing and the entry/exit leg split are OPEN (line 120).

### 5.3 What depends on DEC-4-02 and what does not

| Fee accounting piece | Depends on DEC-4-02 / E-05? | Why |
|---|---|---|
| Commission formula shape (Eq. 8), as a function of a supplied rate | No | Arithmetic over an input |
| Accrual timing (OD-1), accrued commission once in equity, no second deduction (P4 items 5 to 7) | No | Approved policy |
| Commission as a component of the single net settlement (Eq. 10) | No | Approved policy. The commission term is an explicit input; with no silent defaults (R1-D6a) a zero is passed explicitly |
| Standard Demo zero commission (`TC-FEE-001`) | Partly | Uses the owner-confirmed observation, isolated to that profile (Math Spec line 126; P-07 item 4) |
| Fail-closed rejection of non-zero commission without a schedule entry | No | Already approved: P-07 item 4 |
| A non-zero commission value used as a test fixture (`TC-FEE-002`, proposed `TC-COM-001`, the $3.50 figure) | No for the arithmetic, yes for any claim that it is a broker value | The catalog labels the figure a hypothetical fixture (`TC-COM-001`, catalog line 240) |
| Which fills are commission-bearing; entry versus exit legs; allocation of entry commission by leg | **Yes** | Evidence E-05 (checklist line 14), register §7 (line 466), U-04 |
| Commission values for any account other than Standard Demo; tier scope | **Yes** | DEC-4-02 "Live/Tier Scope Unresolved" (baseline line 498) |

### 5.4 Does the recommendation narrow the dependency legitimately, or change an approved requirement?

My reading, in two parts:
- **The behavior it describes is already approved.** P-07 item 4 covers the zero-observation use and the fail-closed rejection. Nothing new is being approved in substance.
- **The label change is not approved anywhere.** The frozen text says DEC-4-02 "Blocks fee accounting in Session 2" (all of it) and the addendum did not change that cell. Saying DEC-4-02 "no longer gates Session 2" (package Q11c) is a reinterpretation of frozen wording unless a governed amendment or an explicit owner statement makes it. The package itself says so ("a genuine owner call, not an obvious reading", package line 214). There is also a difference between "DEC-4-02 is satisfied for Session 2" (which changes its status) and "DEC-4-02 stays open but blocks only X" (which does not). The package's option (i) reads as the first; I prefer the second, because the task does not allow changing DEC-4-02 status and the evidence (E-05) is still missing.
- **The baseline row names its own path.** The "Required Owner Action / Evidence" cell says the live-tier commission schedule "(or confirmation that target demo account is Standard tier) remains required." So the baseline itself allows the owner to resolve the item by confirming that the target is the Standard tier. The package does not surface this. An owner statement of that kind would be use of the baseline's own condition, not a reinterpretation. I found no record that the owner has given it as a decision (5.1).

### 5.5 Options compared

| | A: DEC-4-02 blocks all fee accounting | B: it blocks only the unresolved fee behavior | C: defer all fee accounting, keep the restriction | D: owner gives the confirmation the baseline row names |
|---|---|---|---|---|
| Fit with frozen wording | Exact | Differs from "blocks fee accounting" unless a governed clarification exists | Exact | Within the row's own required-action cell |
| Fit with approved policy | Conflicts with P-07 item 4 and Runbook §3.2 scope, which already treat Standard Demo zero and fail-closed non-zero as usable | Matches P-07 item 4, OD-1, DEC-4-07 | Same conflict as A, and removes commission from settlement | Matches |
| Session 2 effect | Commission accrual cannot be specified; `TC-FEE-001/002/006/007` and `TC-COM` stall; settlement (which includes the commission term) is arguably stalled | Commission accrual, settlement and equity terms specified. Non-zero evidence-dependent parts stay blocked | Same as A, and no commission term in settlement | Same as B for the owner's confirmed scope |
| Changes DEC-4-02 status | No | No (status stays "partially evidenced; unresolved for closure") | No | Possibly: the baseline row would then be satisfied for that scope. That is the owner's act, not this review |
| Governance cost | None | One governed clarification of line 498, or an owner scope statement | None | One recorded owner statement, plus a note if the row's blocker cell is to be updated |
| Safety | Safest against wording risk, but over-blocks | Safe on money: fail-closed rejection of non-zero commission is already approved | As A | Safe if the statement is recorded and scoped to the Standard Demo profile |

### 5.6 Effects on `TC-DEC-008`, `TC-DEC-009`, Session 2 acceptance, traceability and gates

- **`TC-DEC-008` and `TC-DEC-009`** (catalog lines 80 to 91): pure rounding vectors, "posted to ledger" values with no commission or swap in the inputs. They do not depend on DEC-4-02 under any option. They depend on the settlement function shape (Q3) and on `S2-OI-01` (11a, assignment). The fixture sheet marks both COMPLETE, "checked" (search hit, lines 47 to 48). If the settlement function takes commission as an explicit input, the tests pass an explicit zero, which is a fixture value, not a broker claim.
- **`TC-DEC-010`** (lines 92 to 94): no fee involved. Blocked by missing inputs (`S2-OI-09`), not by DEC-4-02.
- **`TC-FEE-001`:** the Standard Demo zero case, owner-confirmed observation, "COMPLETE" (Session 2 blueprint line 397). **`TC-FEE-002`:** hypothetical $3.50, "HYPOTHETICAL". **`TC-FEE-006`:** commission 0.00, but the swap term comes from the conditional `TC-FEE-004` fixture, so it is evidence-blocked for swap, not DEC-4-02. **`TC-FEE-007`:** INCOMPLETE (no numbers). Proposed `TC-COM-001/002` (catalog lines 240 to 241) are NOT APPROVED (`AMB-08`).
- **Traceability:** `REQ-07` (RTM line 32) lists "OPEN: ... commission-bearing fills (U-04)". `REQ-027` (line 52) is DEC-4-07 and unaffected. RTM line 61 states DEC-4-02 is "an owner-confirmed Standard Demo observation ($0 commission) only". No RTM row would need to change under Option B or D unless the owner wants the "OPEN" cell updated. IX-OI-18 (RTM rows for commission and the other approved policies) stays open either way.
- **Gates:** G4 stays NOT MET: E-05 is one of the outstanding items (checklist line 63) and R1-D7a preserved the existing G4 criteria with "no fail-closed scoping ... recorded as accepted" (record lines 82 to 91). A Session 2 scope decision on DEC-4-02 cannot change G4. G2, G3 and G5 are unaffected. DEC-4-06 stays NOT AUTHORIZED.

### 5.7 Review of the Session 2 test-scope boundary (package line 216)

The package keeps these **out** of Session 2: journal mapping and persistence tests (persistence session), `TC-REC-001..006`, `TC-DUR` and `TC-LIQ-009/010` (Session 4), `TC-REG-001..004` (Gate 4 review), `TC-SNP` and `TC-RST` (Session 4).

Checked against sources:
- `TC-REC` and `TC-LIQ` are in Session 4's acceptance list (Runbook §3.4 line 125). `TC-DUR`, `TC-SNP`, `TC-RST`, `TC-SIM` are named for Session 4 "once approved" (same line). `TC-REG-001..004` are proposed for the Gate 4 regression review (Runbook line 43). Consistent.
- **One gap:** `TC-DUR-001` (duplicate event ID is an idempotent no-op) and `TC-DUR-004` (sequence gaps and corruption fail closed) test journal behavior (OD-9), which is adapter behavior. The Runbook names the `TC-DUR` family for Session 4 (line 125), and my reading (an inference) is that it did so before a persistence session existed. Which of the `TC-DUR` tests belong to the persistence session and which to Session 4 is not decided, and the persistence session has no test list (record line 158). It is related to `IX-OI-14` and `IX-OI-15` (issue register lines 168 to 169). The package's boundary is a reasonable default for Session 2 but does not settle that split.
- **`TC-FEE-007`** (cash balance parity) stays in Session 2 only if the balance step is a pure function returning a new value (package Q3 option (a)); it then needs no journal. That depends on Q3.
- The Session 2 list also depends on Q9a and on Q9b (`TC-ADV-003`). The final list cannot be fixed until those are decided (package line 220).

### 5.8 Recommendation (PENDING OWNER APPROVAL)

**Option B, as a clarification of what DEC-4-02 blocks, not a change of its status,** effective through a governed route, with Option A (the literal frozen wording) remaining the position until that route exists. If the owner prefers to use the baseline's own wording, Option D (a recorded owner confirmation that Phase 4 research accounting targets the Standard Demo profile, live tiers deferred) is a clean way to make B effective without reinterpreting text.

In both cases the Session 2 fee scope would be: commission formula, accrual timing, commission as a settlement and equity component, the Standard Demo zero case, and fail-closed rejection of any non-zero commission that lacks an owner-approved schedule entry (already P-07 item 4). Blocked until E-05 evidence: commission-bearing fill identification, entry/exit leg split, any non-zero value claimed as broker-verified, any non-Standard-Demo account. DEC-4-02 stays "partially evidenced, unresolved for closure" and E-05 stays outstanding.

Why this is the safest: it keeps financial behavior inside decisions the owner has already approved, it does not alter frozen wording by interpretation, and it fails closed on every unevidenced commission value. Option A is safest for wording but contradicts approved policy and over-blocks; Option C is the same with a missing settlement term.

---

## 6. Cross-decision dependency analysis

| Decision | Must come after | Independent of | Needs formal baseline amendment | Can defer without blocking the Session 2 domain contract | Shapes |
|---|---|---|---|---|---|
| **Q9a** adverse evaluator owner | Nothing | Q1, Q11c, Q2, Q3 | Optional but advisable: baseline lines 482 and 443 (route M1 or M2, section 3.10) | No. The contract cannot be final without it (gap analysis line 41) | Session 2 function list, Q9b, the final Q11 test list, Contracts §4.1 (no change under A) |
| **Q11c** DEC-4-02 scope | Nothing | Q9a, Q1 | Optional but advisable: baseline line 498 (a governed clarification) or an owner scope statement (Option D) | Yes for the formula-level contract; no for authorizing Session 2 | Session 2 fee scope, `TC-FEE`, `TC-COM`, Session 2 acceptance list |
| **Q1a** relationship | The principle needs nothing. The shape needs Q2 and Q3 | Q9a, Q11c | No (no protected file mentions `AccountingEntry` or `RiskSnapshot`, checked by search) | No | Q1b, Q6 (marker and adjustment), persistence-session input contract |
| **Q1b** `AccountingEntry` | Q1a | Q9a, Q11c | No | Yes if Q1a is decided; `OI-07` stays open until decided | `OI-07`, mapping scope of the persistence session |
| **Q1b** `RiskSnapshot` | Nothing | Everything else | No | **Yes** (Session 2 does not use it) | `OI-07`, `S4-OI-02` |
| Hosting of new shared dataclasses | Q1b | | R1-D6a governed additive change | Yes | Session 1 acceptance (`IX-OI-16`) |

**Issues that could become closable after approval** (each only after the issue register's own verification and the documentation step noted):

| Issue | Closable by | Condition |
|---|---|---|
| `S3-OI-01` | Q9a | A governance record for baseline lines 482 and 443 must exist (M1 or M2). `S2-OI-03` is not affected |
| `S2-OI-16` | Q11c | The decision plus its governance record. `S2-OI-01`, `S2-OI-09`, `S2-OI-10`, `AMB-08` are not affected |
| `OI-07` | Q1b (both types) | Both assignments approved and recorded in a non-frozen document |

**Issues that stay open after these three** (missing fields, functions, tests or evidence):
`S2-OI-05` and `S2-OI-06` (no settlement function, marker or adjustment shape), `S2-OI-02`, `S2-OI-11` (functions, aggregation), `S2-OI-03` (R1-D3b, `TC-ADV-003`), `S2-OI-09` and `S2-OI-10` (fixture inputs), `AMB-03`, `AMB-09`, `AMB-10`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `S4-OI-16`, `S4-OI-02`, `IX-OI-02`, `IX-OI-04`, `IX-OI-18`, `S3-OI-19`, and the evidence items E-01 to E-06 (E-05 for Q11c).

---

## 7. Recommended owner decision sequence (PENDING OWNER APPROVAL)

1. **Q9a** (one sentence), together with the route for baseline lines 482 and 443 (M1 or M2). Reason: it fixes the Session 2 function list and has no prerequisites.
2. **Q11c**, independent of step 1 and can be taken in either order. Choose B (clarification) or D (owner confirmation of the Standard Demo target), and say whether a governed clarification of baseline line 498 is wanted.
3. **Q1a relationship principle** (not identical; derivation direction; `AccountingEntry` remains a core domain type with its field list still open). It does not need Q2 or Q3.
4. **Q1b**: `AccountingEntry` definition to Session 2, `RiskSnapshot` to Session 4, decided together so that `OI-07` can close. Hosting is a separate small decision.
5. **Later, outside this review:** Q2 and Q3 (settlement record and function), which fix the shape that Q1a describes, then Q9b, then the final Session 2 test list (Q11a, Q11b).

None of these approves implementation. DEC-4-06 stays NOT AUTHORIZED.

---

## 8. Exact approvals and amendments required

| # | What is needed | Kind | Document affected | Frozen or protected? | Status |
|---|---|---|---|---|---|
| 1 | Owner approval of Q9a: Session 2 owns `calculate_adverse_bar_pnl` | Owner decision | None edited by the decision itself | n/a | PENDING OWNER APPROVAL |
| 2 | Governance record for baseline lines 482 and 443 | M1: dated precedence record; or M2: kind-3 supersession in a new supplement | Baseline §10 line 482 and §9.1 line 443 (not edited) | Baseline and D14 addendum are protected; M2 is a new document | PENDING OWNER APPROVAL |
| 3 | Dated notes in the Session 3 blueprint (`S3-OI-01`) and the decision register | Documentation | Drafts and working register | Not frozen | PENDING OWNER APPROVAL |
| 4 | Owner approval of Q11c: B, or D | Owner decision | None edited by the decision itself | n/a | PENDING OWNER APPROVAL |
| 5 | If wanted: a governed clarification of baseline line 498 stating what DEC-4-02 blocks | Supplement (kind to be chosen by the owner) | Baseline §11 row (not edited) | Protected | PENDING OWNER APPROVAL |
| 6 | Owner approval of Q1a principle | Owner decision | Contracts §3.8 C note (a later governed edit) | Contracts is a draft | PENDING OWNER APPROVAL |
| 7 | Owner approval of Q1b assignments | Owner decision, then a recorded assignment in Runbook or Contracts | Runbook §3.2 and §3.4 or Contracts §3.8 | Drafts | PENDING OWNER APPROVAL |
| 8 | Hosting of new shared dataclasses | R1-D6a governed additive change | Session 1 models (not yet written) | Not frozen | PENDING OWNER APPROVAL |
| 9 | Runbook structural amendment for the persistence session (already prepared, unapplied) | Governed amendment | Runbook §2 to §4 | Draft | Not requested by this review |

No item here has been done. Nothing is recorded as approved.

---

## 9. Remaining unresolved issues

- **Document conflict that stays until decided:** baseline lines 482 and 443 against Runbook, RTM and Contracts (`S3-OI-01`).
- **Wording conflict that stays until decided:** baseline line 498 against P-07 item 4 and the Runbook scope (`S2-OI-16`).
- **`TC-ADV-003`** (R1-D3b) is still open and still decides whether Session 2 has 32 or 31 tests.
- **`AccountingEntry` field list, the `"EQUITY"` type and `entry_id`** stay open under R1-D6b, together with run ID ownership (`S4-OI-16`).
- **Whether `AccountingEntry` is kept at all** (4.2): an open owner question.
- **`RiskSnapshot` against `RiskAssessment`** (`S4-OI-02`).
- **Split of the `TC-DUR` tests** between the persistence session and Session 4 (5.7).
- **E-05** (commission schedule and legs) and the rest of E-01 to E-06: evidence, not decisions.
- **Gate naming:** "Gate 4" (baseline §9.2) and "G4" (tracker) should be kept apart; I did not verify this against the tracker.

Issue counts (unchanged by this review):

| Category | Count |
|---|---:|
| Open issues | 104 |
| Resolved issues | 4 |
| Reopened issues | 0 |

---

## 10. Final recommendation summary

| Area | Recommended option | Status |
|---|---|---|
| Q9a | **Option A: Session 2 owns the evaluator.** Route for baseline lines 482 and 443: M1 as the minimum, M2 if the owner wants the baseline text itself corrected | PENDING OWNER APPROVAL |
| Q1a | **Separate domain types with a defined derivation.** Not identical. `AccountingEntry` stays a core domain type, not journal-side only. Field list still open | PENDING OWNER APPROVAL |
| Q1b `AccountingEntry` | **Defined by Session 2.** Persistence session maps and persists only. Hosting decided separately | PENDING OWNER APPROVAL |
| Q1b `RiskSnapshot` | **Defined by Session 4.** Decide with `AccountingEntry` so `OI-07` can close | PENDING OWNER APPROVAL |
| Q11c | **Option B as a clarification (or D), not a status change.** Option A wording stands until a governed route exists | PENDING OWNER APPROVAL |

Corrections to the package that the owner should know about: "Architecture line 482" is baseline line 482; R1-D2 is conditional; baseline line 443 is further evidence for Session 3; the package's `AccountingEntry` owner (persistence session) conflicts with the R1-D6b and recovery-test evidence; and the baseline's DEC-4-02 row contains its own "confirmation that target demo account is Standard tier" path.

**Preserved:** G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. No decision, issue status, gate or protected file was changed by this document. The SHA-256 of this file is given in the hand-over message, not inside the file.
