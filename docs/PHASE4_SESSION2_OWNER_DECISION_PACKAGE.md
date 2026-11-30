# GoldQuant v2.0: Phase 4 Session 2 Owner Decision Package

**Date:** 30 November 2026.
**Document status:** OWNER DECISION PACKAGE, PREPARATION ONLY. **Every recommendation below is an engineering view, marked PENDING OWNER APPROVAL. Nothing here is an approval, a decision or an amendment to any authoritative project decision.** It changes no gate and no issue status. It is not DEC-4-06 and not implementation authorization.

**Governance baseline (unchanged):** G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open issues 104, resolved 4, reopened 0.

**Fixed boundaries this package preserves (approved, not reopened).** R1-D1 (record §2A and §2C): Session 2 owns accounting semantics and posting shape; Session 1 owns the broker-independent journal interface; the separate persistence session (after Session 3, before Session 4) owns mapping Session 2's outputs to the finalized interface and the SQLite adapter; Session 4 owns integration and recovery orchestration; Session 2 must not finalize journal mapping or depend on persistence. DEC-4-07: `ROUND_HALF_EVEN` to USD 0.01 applies only to the single final net settlement of a completely closed trade; this package does not change it. R1-D2 (Session 3 independence), R1-D6a (governed additive model changes, no silent defaults) and R1-D6b (four-part `AccountingEntry` separation) also stand. R1-D3a, R1-D3b and A16 are OPEN and are not decided here. No journal method, event ID, idempotency rule, storage schema, dispatch or receipt contract is designed.

**Source of the 11 questions.** The 11 rows of `docs/PHASE4_SESSION2_CONTRACT_GAP_ANALYSIS.md` §7, kept under their source numbers and wording. Two source rows hold more than one decision (question 1 has two parts, 1a and 1b; question 9 names two decisions, 9a for R1-D3a and 9b for R1-D3b). They are kept as single questions and answered by part. Question 11 also has three parts (11a to 11c).

---

## 1. Decision dependency map and recommended order

```
Independent of other Session 2 decisions (decide first):
  Q4  Decimal context ──────────────┐
  Q9a R1-D3a adverse evaluator      │ (fixes Session 2 scope)
  Q7  Conversion and currency       │

Record and function shape (a chain):
  Q2  Trade split ──> Q3  Settlement function ──> Q1a Posting output vs AccountingEntry
                                                         │
Depends on the chain and on Q4:                          v
  Q5  Remainder rule (needs Q4, Q2)        Q6  Unresolved-swap marker and adjustment (needs Q1a, Q2, Q3)
  Q8  Equity precision (needs Q4; principle independent of Q1a)

Depends on scope and shape:
  Q9b TC-ADV-003 (needs Q9a answer if Session 3 is chosen; touches the aggregation observation, §6)
  Q11 Session 2 test scope (needs Q3, Q9a, Q9b; 11b and 11c are independent)

Can be deferred without blocking the Session 2 domain contract:
  Q10 accrue_daily_swap signature and schedule data model (waits for evidence)
  Q1b RiskSnapshot ownership (Session 2 does not consume it)
```

**Recommended order:** 4, 9a, 7, 2, 3, 1 (1a first), 5, 6, 8, 9b, 11, 10. This order minimizes rework because (i) the Decimal context fixes the arithmetic that allocation, settlement and every fixture rely on; (ii) the adverse-evaluator owner fixes the function list before any signature is written; (iii) the record split precedes the settlement function, which precedes the posting output, so no shape is written twice; (iv) the marker and adjustment record can only be shaped once the settlement value exists; and (v) test scope is decided last, when the function list is known.

**Decisions that prevent a complete Session 2 domain contract if left open:** Q1a, Q2, Q3, Q4, Q5, Q6, Q7, Q9a. **May be deferred without blocking it:** Q1b, Q8 (the principle matters to the persistence session, not to Session 2's formulas), Q9b (it blocks the test list, not the semantics), Q10, and parts 11b and 11c.

---

## 2. Questions

Each question has twelve fields: (1) decision required, (2) sources, (3) current status, (4) options, (5) recommended option, (6) reasoning, (7) architecture and module consequences, (8) data-contract consequences, (9) test and traceability consequences, (10) dependencies, (11) issues that could be closed if approved, (12) issues that stay open. "Could be closed" means the owner decision would satisfy the issue's stated decision, **subject to the issue register's own verification method**. This package closes nothing.

### Q4. Decimal context: precision, traps, rounding, local versus caller context (`OI-06`, `S2-OI-08`)

1. **Decision required.** Which Decimal context accounting uses (precision, traps, rounding) and whether it sets a local context or relies on the caller's.
2. **Sources.** Math Specification §1.1 ("full available Decimal precision"); Session 2 blueprint §6 and §9; Contracts §1.2 (Decimal everywhere, no `float`); issue register `OI-06`, `S2-OI-08`; the same root appears in `S3-OI-09` and `S4-OI-10`.
3. **Status.** Not decided. The rounding rule for the final settlement is approved (DEC-4-07).
4. **Options.** (a) Each public accounting function runs in an explicit local context with an owner-chosen precision, with rounding and inexact conditions trapped so silent rounding is detected, and the only rounding being the explicit settlement quantization (and the allocation step in Q5, if adopted). (b) A local context with the owner-chosen precision and no trapping. (c) Rely on the caller's ambient context. (d) Defer.
5. **Recommended (pending owner approval): (a).** The precision value is the owner's choice. This package supplies inputs only: price at most 100000 with scale at most 5 (baseline §8), volume at most 200.00 in 0.01 steps, contract size a profile input (the owner-reported value is 100), and an exchange rate of unknown scale (Q7).
6. **Reasoning.** The specification forbids intermediate rounding while Python's default context silently rounds past 28 significant digits. Option (c) makes results depend on the caller, which breaks the replay determinism the journal design needs (D7, OD-9). Option (b) fixes the ambient dependence but still allows silent rounding. Option (a) is the only one that turns a violation of "no intermediate rounding" into a detectable error.
7. **Architecture.** A rule for all of `goldquant.core` (Sessions 1, 2, 3, 4). It needs one owner for the rule; Session 1 is the natural place for the shared helper, but no document says so.
8. **Data contracts.** None. No field changes.
9. **Tests.** Needs a test that the result is identical under different ambient contexts, and that an out-of-precision case raises. `TC-DEC-010` (1,000 fractional ticks) depends on it. These tests are proposals and are not in the catalog.
10. **Dependencies.** None. Q5 and Q8 depend on it.
11. **Could be closed.** `OI-06`, `S2-OI-08`.
12. **Stay open.** `S3-OI-09` and `S4-OI-10` (their own questions: floor on an inexact quotient, boundary comparison), `S2-OI-09` (`TC-DEC-010` inputs).

### Q9a. R1-D3a: adverse bar evaluator ownership (`S3-OI-01`)

1. **Decision required.** Whether `calculate_adverse_bar_pnl` is owned by Session 2 or Session 3.
2. **Sources.** Baseline line 482 (Session 3, "proposed only"); Runbook §3.2, Traceability `REQ-011`, Contracts §4.1 (Session 2, drafts); Math Specification Equation 6; D14 addendum A5 (formula only, no ownership); `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` §2.
3. **Status.** **OPEN.** Neither assignment is owner-approved.
4. **Options.** (a) Session 2 (needs a governed correction of baseline line 482, by addendum or supplement). (b) Session 3 (needs amendments to the Runbook, Traceability Matrix and Contracts). (c) Defer.
5. **Recommended (pending owner approval): (a) Session 2.**
6. **Reasoning.** Equation 6 is Equation 5 evaluated at the bar extreme instead of the current quote, and D14 A5 puts its result into Adverse Equity, which Session 2 owns. Under R1-D2 Session 3 may not import Session 2, so option (b) would write the same arithmetic twice with a risk that the two diverge. The support for (a) is draft documents, not an approved assignment.
7. **Architecture.** (a): `goldquant.core.accounting` keeps the function; no change to Sessions 1, 3 or 4. (b): the function moves to `goldquant.core.triggers` or a new Session 3 module, and the accounting interface loses one function.
8. **Data contracts.** None either way (`Position`, `Bar`, `BrokerProfile` are inputs).
9. **Tests.** (a): `TC-ADV-001..006` stay in Session 2 (32 tests). (b): they move, Session 2 becomes 26 and Session 3 becomes 30. Traceability `REQ-011` changes only under (b).
10. **Dependencies.** None. Q9b depends on it if (b) is chosen.
11. **Could be closed.** `S3-OI-01` (an ownership conflict between authoritative documents; the correction of baseline line 482 is a further governed step).
12. **Stay open.** `S2-OI-03` (Q9b), `S2-OI-11` (aggregation, §6).

### Q7. Conversion-rate input, accepted currency set and the exception for an unsupported currency (`S2-OI-12`, `AMB-16`, `AMB-10`)

1. **Decision required.** How Session 2 handles currency conversion, which account currencies it supports, and which exception is raised otherwise.
2. **Sources.** Math Specification Equations 5 to 9 (the factor $X$; 1.0 for a confirmed USD account); Acceptance Gate §3.1 and the Contracts annotation (USD confirmed for the Standard Demo account only, `AMB-17` closure scope); Contracts §3.7 (`currency: "USD"`); issue register `S2-OI-12`, `S3-OI-08`, `AMB-16`.
3. **Status.** Not decided. USD is an owner-confirmed observation for the Standard Demo account only, not a general rule.
4. **Options.** (a) Phase 4 supports a USD account only. When the profile's account currency is USD the factor is the identity; any other value (including `"UNKNOWN"`) raises a named unsupported-currency error. (b) Add an explicit required rate input to every function, accepted only when supplied with an approved source and freshness rule. (c) Support non-USD accounts now. (d) Defer.
5. **Recommended (pending owner approval): (a).**
6. **Reasoning.** No project document names an exchange-rate source, a supported currency list, a freshness limit (`S2-OI-13`) or a fallback rate, and none may be invented. Option (c) cannot be specified without them. Option (b) adds an input whose only valid value today is 1. Option (a) matches the confirmed evidence, fails closed for everything else, and leaves a governed additive path (R1-D6a) when a currency and a rate source are approved. The identity factor for USD is stated in the Math Specification, so it is not a silent default.
7. **Architecture.** Accounting reads the account currency from the profile; no rate provider is introduced and none belongs in `goldquant.core`.
8. **Data contracts.** No new field now. A later rate input would be a governed addition.
9. **Tests.** Needs tests that a non-USD or `"UNKNOWN"` profile fails closed. Currently none exist in the catalog (proposals only). Equations 5 to 9 fixtures remain USD.
10. **Dependencies.** The exception name depends on the hierarchy decision (`AMB-10`). Whether the profile may hold `"UNKNOWN"` is a Session 1 question (`AMB-16`).
11. **Could be closed.** `S2-OI-12`.
12. **Stay open.** `AMB-16` and `AMB-10` (hierarchy), `S3-OI-08` (sizing), `S2-OI-13` (quote freshness).

### Q2. How the `Trade` record splits fill-level and trade-level data, and where the settlement function lives (`AMB-03`, `S2-OI-05`)

1. **Decision required.** Whether the draft `Trade` (Contracts §3.6) is split into a fill record and a completed-trade settlement record, and which module owns the settlement function.
2. **Sources.** Contracts §3.6 (the draft "mixes fill-level and trade-level data"; "a per-fill record never carries its own quantized net"); register P-07 items 1 to 4, U-04, DEC-4-07; Math Specification Equations 7, 10, 11; issue register `AMB-03` ("Whether P-07 items 1 to 4 close the Trade split").
3. **Status.** Not decided. The Contracts themselves flag the split as open.
4. **Options.** (a) Keep one `Trade` record that carries both fill and settlement data. (b) Split into a per-fill record and a completed-trade settlement record. (c) Defer.
5. **Recommended (pending owner approval): (b), with the settlement function in `goldquant.core.accounting` (Session 2).**
6. **Reasoning.** One trade may span several fills and partial closes, but DEC-4-07 allows only one quantized net per completed trade. A single record that carries a quantized net on a per-fill basis invites summing rounded amounts, which the approved model forbids. The Contracts already state the principle. Accounting is Session 2's module (Runbook §3.2), so the function belongs there.
7. **Architecture.** Session 2 owns the settlement logic. No persistence dependency.
8. **Data contracts.** Splits `Trade` into two Session 1 shapes (governed addition under R1-D6a). Names, and whether the fill record keeps `trade_id`, are the owner's; none is proposed here.
9. **Tests.** `TC-PNL-005..008` return types and Traceability rows REQ-07 and REQ-027 change. Proposed `TC-PCL` needs the settlement record.
10. **Dependencies.** None. Q3, Q1a, Q5 and Q6 depend on it.
11. **Could be closed.** `AMB-03` (an owner decision).
12. **Stay open.** `S2-OI-05` (needs Q3 and Q1a), `S2-OI-02`.

### Q3. Where the single quantization happens and what it returns (`S2-OI-05`, `S2-OI-02`)

1. **Decision required.** Whether the one `ROUND_HALF_EVEN` quantization lives in a dedicated settlement function or inside `calculate_realized_trade`, and what it returns.
2. **Sources.** DEC-4-07; Math Specification Equations 10 and 11; Contracts §3.6, §3.7, §4.1; Session 2 blueprint A4, A7, A10; `TC-DEC-008/009` (catalog lines 80 to 91).
3. **Status.** The rule is approved; the function home and return type are not.
4. **Options.** (a) A dedicated pure settlement function that takes the accumulated gross, commission and signed swap of a completely closed trade, requires remaining volume exactly zero (P-07), quantizes once, and returns the settlement value of Q2; applying the posted amount to the balance is a separate pure step returning a new `Account` value. (b) Quantize inside `calculate_realized_trade`. (c) Defer.
5. **Recommended (pending owner approval): (a).**
6. **Reasoning.** A separate function makes the one quantization point directly testable (`TC-DEC-008/009` exercise exactly that step) and keeps `calculate_realized_trade` at full precision per close. It also keeps cash balance changes separate from valuation, matching Equation 11. The balance step returns a value and does no I/O; the live-state owner question belongs to Session 4 (`S4-OI-12`).
7. **Architecture.** All in `goldquant.core.accounting`. No I/O.
8. **Data contracts.** Needs the Q2 settlement record. The completed-trade settlement must carry the **full-precision net** as well as the posted amount, because P-04 requires the original full-precision net to be kept; this is a consequence of approved policy, not a new field proposal. Names are the owner's.
9. **Tests.** `TC-FEE-006/007`, `TC-DEC-008/009`, `TC-PNL-005..008` map to it; proposed `TC-PCL-001` uses it.
10. **Dependencies.** Q2.
11. **Could be closed.** None alone.
12. **Stay open.** `S2-OI-05` (also needs Q1a and the aggregation observation in §6), `S2-OI-02`.

### Q1. Posting output shape and the relationship to `AccountingEntry`; ownership of `AccountingEntry` and `RiskSnapshot` (`OI-07`, `S2-OI-05`)

The source question has two parts: **1a** (is the posting shape the `AccountingEntry` of Contracts §3.8 C, or a different I/O-free value) and **1b** (which session defines `AccountingEntry` and `RiskSnapshot`).

**Comparison (the two types must not be assumed identical).**

| Aspect | Session 2 posting output | `AccountingEntry` (Contracts §3.8 C) |
|---|---|---|
| Purpose | Domain result of settling one completed trade: components, net, posted amount, status | Double-entry bookkeeping record "for financial auditability", appended to the D7 journal |
| Owner (R1-D1) | Session 2 (semantics and shape) | Not assigned (`OI-07`); R1-D6b separates its semantics, interface, mapping and persistence |
| Identity | None required by the semantics | `entry_id`; identifiers derive from run ID, position ID and sequence (P-07), and no core model has a run ID (`S4-OI-16`) |
| State | Pure value from pure inputs | Carries `balance_after`; whether stored or derived is open (Round 1 package §8) |
| Structure | Not specified | `debit` and `credit`, with `entry_type` values `"BALANCE"`, `"EQUITY"`, `"TRADE_NET"`; `"EQUITY"` has no approval |
| Lifecycle | Produced and consumed in memory | Created at journaling time, immutable once appended |
| Mapping | Consumed by the persistence session | Produced by the mapping |

**1a. Options.** (a) Identical: Session 2 returns `AccountingEntry`. (b) Separate but related: Session 2 returns a settlement value (Q2/Q3); `AccountingEntry`, if kept, is the journal-side record built from it through the persistence session's mapping. (c) Defer.
**1a. Recommended (pending owner approval): (b).** Reasoning: option (a) forces Session 2 to define identity and balance-state fields, which need run ID and event-ID rules that belong to the Session 1 interface and the persistence mapping. That would make Session 2 depend on unfinished journal rules, which R1-D1 forbids. Option (b) keeps Session 2's contract self-contained, lets the persistence session own the mapping it was assigned, and requires only that the Session 2 value carry every fact the mapping needs (components, full-precision net, posted amount, marker status). Whether `AccountingEntry` stays in its draft form is then a persistence-session specification matter.
**1b. Options.** `AccountingEntry`: (i) Session 1, (ii) Session 2, (iii) the persistence session, (iv) defer. `RiskSnapshot`: (i) Session 1, (ii) Session 4, (iii) defer.
**1b. Recommended (pending owner approval):** `AccountingEntry`: (iii) the persistence session, as the journal-side record. `RiskSnapshot`: (ii) Session 4, which produces and consumes it, with the type added through R1-D6a; Session 2 does not use it, so this half may be deferred.
7. **Architecture.** (b) keeps `goldquant.core` free of journal identity; the mapping and journal-side record sit in the persistence session. `RiskSnapshot` under (ii) lives with Session 4's `core.risk`.
8. **Data contracts.** No `AccountingEntry` field is defined or removed by this recommendation; the draft field list and the `"EQUITY"` type stay unresolved (R1-D6b limits). The Session 2 settlement value is the Q2/Q3 record.
9. **Tests.** Session 2 unit tests cover the settlement value only. Mapping tests belong to the persistence session. `RiskSnapshot` tests (`TC-SNP`, proposed) belong to Session 4. Traceability needs rows (`IX-OI-18`).
10. **Dependencies.** 1a depends on Q2 and Q3. 1b `AccountingEntry` depends on 1a. 1b `RiskSnapshot` is independent.
11. **Could be closed.** `OI-07` (session assignment) if both assignments are approved.
12. **Stay open.** `S2-OI-05`, `IX-OI-05`, `S4-OI-05`, `IX-OI-02`, `IX-OI-06`.

### Q5. Remainder rule for non-terminating allocation ratios (`S2-OI-15`)

1. **Decision required.** How a proportional allocation of commission and swap to closed volume handles a ratio such as 0.01 of 0.03 lots so that allocations reconcile exactly with the trade totals.
2. **Sources.** D8; U-04 Option A; P4 invariant item 13 (allocations and totals reconcile exactly); `TC-PCL-003` (catalog line 238, proposed); Math Specification Equation 10; issue register `S2-OI-15`.
3. **Status.** Not decided.
4. **Options.** (a) Compute each allocation by multiplication then division at the Q4 context, and assign the residue (total minus the allocations already made) to the final closing allocation, in per-position sequence order (P-07). (b) Use exact rational arithmetic for the ratio. (c) Defer allocation until the position is completely closed. (d) Defer the decision.
5. **Recommended (pending owner approval): (a).**
6. **Reasoning.** The posted settlement is computed from the trade **totals** (Equation 10), not from a sum of allocations, so allocation affects attribution and reporting, not Balance. The residue rule makes the allocations sum to the total exactly by construction and is reproducible because the order is fixed by the approved sequence number. Option (b) conflicts with the "Decimal everywhere" rule (Contracts §1.2). Option (c) removes the reporting that `TC-PCL-003` requires. The choice of which allocation takes the residue is arbitrary, so it must be fixed by decision.
7. **Architecture.** Inside `goldquant.core.accounting`.
8. **Data contracts.** Allocations need a representation (Q2). No field is proposed.
9. **Tests.** `TC-PCL-003` needs inputs that include a non-terminating ratio. The catalog has none. They are proposals.
10. **Dependencies.** Q4 (division at a fixed context), Q2.
11. **Could be closed.** `S2-OI-15`.
12. **Stay open.** `S2-OI-02` (function list), `S2-OI-10`.

### Q6. Representation of the unresolved-swap marker and the A7 adjustment record (`S2-OI-06`)

1. **Decision required.** How P-03 (unresolved swap marker, settlement left unposted) and P-04 (separate visible adjustment) are represented in the domain contract.
2. **Sources.** P-03, P-04 (Decision Register §2); D11 A6 and A7; D14 addendum A7; Math Specification Equations 9 and 10; Session 2 blueprint A11; `S4-OI-17` for the equity basis.
3. **Status.** Policy approved. Representation is not.
4. **Options.** (a) An explicit settlement status carried on the Q2/Q3 settlement value (posted, or unposted because swap is unresolved), never encoded as a zero swap, plus a separate adjustment record that references the original settlement, carries the recomputed full-precision net and the difference. (b) Represent "unresolved" as a missing swap (`None`) on the existing record. (c) Leave representation to the persistence mapping.
5. **Recommended (pending owner approval): (a).** Names are the owner's.
6. **Reasoning.** P-03 forbids zero or invented swap and requires the marker to be explicit. A missing value (b) cannot be told from simply absent data and risks the silent default the approved policy forbids. Option (c) puts a domain fact in the persistence layer, while the domain must be able to say "unposted" on its own. The adjustment must exist in the domain so that Balance is changed only by finally posted amounts (Equation 11).
7. **Architecture.** Session 2. The persistence session maps the status and adjustment to journal events.
8. **Data contracts.** Governed additions (R1-D6a) to the Q2 records. The equity basis of an unposted settlement is a Session 4 question (`S4-OI-17`) that this does not decide.
9. **Tests.** P-03 and P-04 have no function or test (the catalog notes a P-03 vector not in the proposed list). New tests are proposals.
10. **Dependencies.** Q1a, Q2, Q3.
11. **Could be closed.** None alone; `S2-OI-06` also asks for a function and a test.
12. **Stay open.** `S2-OI-06`, `S4-OI-17`, swap evidence items.

### Q8. Persisted and reported equity precision (`AMB-09`)

1. **Decision required.** What precision persisted or reported equity has.
2. **Sources.** Math Specification Equation 12 ("No approval exists for quantizing equity itself ... Any rounding of equity for persistence or reporting is OPEN"); DEC-4-07; register §4A event model (Decimal-as-string payload); `TC-REC-005` (open precision); issue register `AMB-09`.
3. **Status.** Not decided. Three precisions must be kept apart: **calculation precision** (Q4), **persistence precision** (storage), and **final ledger quantization** (DEC-4-07, USD 0.01 on the net settlement only).
4. **Options.** (a) Domain equity stays at full calculation precision; persistence stores it losslessly as Decimal text; any rounding exists only for display and never feeds back. (b) Quantize equity to a fixed scale at the persistence boundary. (c) Defer to the persistence session's specification.
5. **Recommended (pending owner approval): (a).**
6. **Reasoning.** Quantizing persisted equity (b) would make a replayed equity differ from the live value, which the recovery design (deterministic replay, OD-9) cannot tolerate. It would also quietly extend DEC-4-07 beyond the net settlement. Lossless storage has no determinism cost.
7. **Architecture.** The principle is stated in the Session 2 contract; the representation is the persistence session's work.
8. **Data contracts.** Equity fields remain `Decimal`. The text grammar of persisted Decimals is a persistence matter (`OI-05`).
9. **Tests.** `TC-REC-005` (Session 4) needs the answer; Session 2 only needs that no function quantizes equity.
10. **Dependencies.** Q4. Independent of Q1.
11. **Could be closed.** `AMB-09` (an owner decision), though `TC-REC-005` inputs stay open.
12. **Stay open.** `OI-05`, `S4-OI-05`.

### Q9b. R1-D3b: `TC-ADV-003` meaning and assignment (`S2-OI-03`)

1. **Decision required.** What `TC-ADV-003` asserts and which session it belongs to.
2. **Sources.** Test Catalog line 164; Traceability `REQ-011` and `REQ-014`; Math Specification Eq. 6; Architecture Rules 8 and 11; remaining-decisions package §3; Session 2 blueprint §13.
3. **Status.** **OPEN.** Assigned to Session 2 today (counts: Session 2 = 32, Session 4 = 30).
4. **Options.** (a) Keep in Session 2. (b) Move to Session 4. (c) Split it into a valuation and aggregation test and a trigger test (new catalog items, which need separate approval). (d) Defer.
5. **Recommended (pending owner approval): (b), with the assertion read as the intrabar ruin trigger.** Session 2's adverse-equity coverage would come from `TC-ADV-001/002/004/005/006` and the proposed `TC-EQ-002` (catalog line 243).
6. **Reasoning.** The test title is "Circuit breaker evaluation timing: Ruin floor triggers intra-bar". Detecting a breach and entering `FAILED_RUIN_FLOOR` is `evaluate_risk_limits` in `risk.py` (Session 4, `REQ-014`). The valuation and aggregation part is already covered by other tests. The test still needs numeric inputs.
7. **Architecture.** (b) puts the trigger assertion with the risk code that implements it. Session 4 can use Session 2's equity output.
8. **Data contracts.** None.
9. **Tests.** (b): Session 2 = 31, Session 4 = 31; Runbook §3.2 and §3.4 and Traceability need amendment; numeric inputs still required.
10. **Dependencies.** Q9a (only if Session 3 were chosen). The aggregation observation in §6.
11. **Could be closed.** `S2-OI-03` (an owner decision).
12. **Stay open.** `S2-OI-10` (inputs), `S2-OI-11`.

### Q11. Session 2 acceptance list: `TC-DEC-008..010` assignment; modeled versus actual split; whether DEC-4-02 still gates Session 2 (`S2-OI-01`, `S2-OI-04`, `S2-OI-16`)

**11a. `TC-DEC-008..010` assignment (`S2-OI-01`).** Sources: Runbook note (proposal only); catalog lines 80 to 94; Session 2 blueprint §13.2. Options: (i) assign all three to Session 2; (ii) assign `TC-DEC-008/009` now and `TC-DEC-010` after its inputs exist; (iii) leave unassigned. **Recommended (pending owner approval): (ii).** The first two test the single quantization with complete inputs (Q3); `TC-DEC-010` has no tick values or expected sum (`S2-OI-09`).
**11b. Modeled versus actual execution split (`S2-OI-04`).** Sources: register D2, U-12; Runbook §3.2 title "Adverse Execution"; baseline §11. Options: (i) Session 2 covers the modeled path only (computing a fill from a supplied slippage); (ii) Session 2 also defines the U-12 actual-execution fields; (iii) leave the U-12 fields unassigned. **Recommended (pending owner approval): (i), with the U-12 field definition left as a separate, later assignment.** U-12 evidence handling is deferred to Phase 11/12 (`Checklist E-09`), so nothing in Phase 4 needs it to settle Session 2.
**11c. Does DEC-4-02 still gate Session 2 (`S2-OI-16`).** Sources: baseline §11 DEC-4-02 row ("Blocks fee accounting in Session 2"); register U-10.10; P-07 item 4; `Checklist E-05`. Options: (i) the owner-confirmed Standard Demo zero-commission observation plus fail-closed rejection of non-zero commission satisfies DEC-4-02 for Session 2; (ii) DEC-4-02 still blocks fee accounting until E-05 evidence exists; (iii) defer. **Recommended (pending owner approval): (i).** Commission accrual logic can be specified and tested without a broker value, and non-zero input is rejected until an approved schedule entry exists. The frozen baseline row says "YES (Blocks fee accounting in Session 2)", so this is a genuine owner call, not an obvious reading, and no non-zero commission vector would be verified.

**Test-scope separation (applies to all of Q11).** Session 2 unit tests cover domain accounting semantics only: fills, P&L, fees, settlement, equity, partial-close and correction logic. These stay **out** of Session 2: journal mapping and persistence tests (persistence session), `TC-REC-001..006`, `TC-DUR` and `TC-LIQ-009/010` (Session 4 integration and recovery, using the persistence adapter), `TC-REG-001..004` (Gate 4 review), and `TC-SNP`, `TC-RST` (Session 4).
7. **Architecture.** No module change.
8. **Data contracts.** 11b may add U-12 fields later through R1-D6a.
9. **Tests.** Session 2 acceptance list changes as above; the 8 proposed tests (`TC-PCL`, `TC-COM`, `TC-EQ`) still need their own approval (`AMB-08`, not one of the 11 questions).
10. **Dependencies.** 11a depends on Q3. The final list depends on Q9a and Q9b.
11. **Could be closed.** `S2-OI-01` (11a), `S2-OI-16` (11c), `S2-OI-04` only if 11b assigns both paths.
12. **Stay open.** `S2-OI-09`, `S2-OI-10`, `AMB-08`.

### Q10. `accrue_daily_swap` signature and the schedule data model, once swap evidence exists (`S2-OI-02`, register U-07 and U-11)

1. **Decision required.** The signature of `accrue_daily_swap` and the data model of a dated, versioned schedule entry.
2. **Sources.** D11 A1 to A7 and OD-7; D14 addendum A2 and A7; Math Specification Equation 9; `Checklist E-02` and `E-04`; Session 2 blueprint A6; Contracts §3.1 note (the schedule entry model is open).
3. **Status.** Not decided. `SYMBOL_POINT`, the schedule, rollover times and the Friday value are outstanding evidence. D11 A3 stores schedule history and watermarks in the journal.
4. **Options.** (a) Specify the signature and schedule data model now. (b) Defer both until evidence exists, but keep the approved fail-closed rules (no accrual without an owner-approved schedule entry covering the instant; points method only). (c) Defer entirely.
5. **Recommended (pending owner approval): (b).**
6. **Reasoning.** The schedule entry fields (rollover times, multipliers, effective dates) are exactly what the missing evidence determines. Specifying them now would guess broker facts, which D11 and `Checklist E-04` forbid. The failure behavior is already approved, so nothing depends on guessing.
7. **Architecture.** Accrual stays in `goldquant.core.accounting`. The schedule entry is a journaled object (D11 A3), so its representation will also touch the Session 1 interface and the persistence session.
8. **Data contracts.** Schedule entry type deferred.
9. **Tests.** `TC-FEE-003..005`, `009` stay hypothetical; `TC-FEE-008` stays blocked.
10. **Dependencies.** Evidence (`Checklist E-02`, `E-04`). Independent of the other questions.
11. **Could be closed.** None.
12. **Stay open.** `S2-OI-02`, `AMB-06`, `AMB-07`, `OI-11`.

---

## 3. Technical evaluations required by the request

- **Accounting output versus `AccountingEntry`:** see the comparison table in Q1. Recommendation: related through a defined mapping, not identical. The persistence session's responsibility for mapping is kept intact.
- **Decimal and allocation (Q4, Q5):** the recommended design is deterministic (fixed local context, fixed allocation order), conserves totals exactly (residue to the final allocation), loses precision nowhere silently (inexact conditions trapped), and posts a settlement from totals so allocation cannot alter Balance. DEC-4-07 is untouched: `ROUND_HALF_EVEN` applies only to the net settlement posting.
- **Currency (Q7):** what must be specified before any non-USD support: a rate source, a freshness limit, a supported currency list and a named error. Until then everything except USD fails closed. No rate, currency or fallback is invented.
- **Equity precision (Q8):** calculation precision, persistence precision and final ledger quantization are separate; only the last is approved.
- **Adverse evaluator (Q9a, Q9b):** recommendations are Session 2 and a Session 4 assignment of the trigger assertion. Both stay OPEN until the owner decides.
- **Session 2 test scope (Q11):** kept to domain semantics; persistence, mapping and recovery tests are not moved into Session 2.

---

## 4. Issues summary

**No issue is closed, reopened or renamed by this package.** If the recommendations were approved, these could become closable under the register's own verification: `OI-06`, `S2-OI-08` (Q4); `S3-OI-01` (Q9a); `S2-OI-12` (Q7); `AMB-03` (Q2); `OI-07` (Q1b); `S2-OI-15` (Q5); `AMB-09` (Q8); `S2-OI-03` (Q9b); `S2-OI-01`, `S2-OI-16` (Q11). **Would stay open even then:** `S2-OI-05`, `S2-OI-06`, `S2-OI-02`, `S2-OI-11`, `IX-OI-05`, `S4-OI-05`, `IX-OI-02`, `IX-OI-06`, `AMB-10`, `AMB-16`, `S2-OI-09`, `S2-OI-10`, `S4-OI-17`. Counts today: **104 open, 4 resolved, 0 reopened.**

---

## 5. Consolidated owner approval sheet

Every line is **PENDING OWNER APPROVAL**. Recommended options are engineering views, not selections.

| Q | Source issue IDs | Short question | Recommended option | Consequential impact | Approval status |
|---|---|---|---|---|---|
| 1a | `OI-07`, `S2-OI-05` | Is the posting shape `AccountingEntry` or a different value? | Separate types related by the persistence mapping | Keeps Session 2 independent of journal identity rules | PENDING OWNER APPROVAL |
| 1b | `OI-07` | Who defines `AccountingEntry` and `RiskSnapshot`? | `AccountingEntry`: persistence session. `RiskSnapshot`: Session 4 (may be deferred) | Governed additions; `OI-07` closable after verification | PENDING OWNER APPROVAL |
| 2 | `AMB-03`, `S2-OI-05` | How does `Trade` split fill and trade data? | Split into fill record and completed-trade settlement record; settlement logic in Session 2 | Session 1 model change (R1-D6a); test return types | PENDING OWNER APPROVAL |
| 3 | `S2-OI-05`, `S2-OI-02` | Where does the one quantization happen and what is returned? | Dedicated pure settlement function returning the settlement value; balance step separate | Direct tests for `TC-DEC-008/009`; full-precision net carried | PENDING OWNER APPROVAL |
| 4 | `OI-06`, `S2-OI-08` | Decimal context? | Explicit local context, owner-chosen precision, inexact conditions trapped | Cross-session rule; determinism tests | PENDING OWNER APPROVAL |
| 5 | `S2-OI-15` | Remainder rule for non-terminating ratios? | Residue to the final closing allocation, fixed order | Exact reconciliation; needs Q4 | PENDING OWNER APPROVAL |
| 6 | `S2-OI-06` | Unresolved-swap marker and A7 adjustment representation? | Explicit settlement status plus separate adjustment record | Governed additions; new tests are proposals | PENDING OWNER APPROVAL |
| 7 | `S2-OI-12`, `AMB-16`, `AMB-10` | Conversion input, currency set, unsupported-currency exception? | USD only, identity factor, others fail closed with a named error | No rate source invented | PENDING OWNER APPROVAL |
| 8 | `AMB-09` | Persisted and reported equity precision? | Full precision in domain, lossless storage, rounding for display only | No quantization of equity; replay determinism | PENDING OWNER APPROVAL |
| 9a | `S3-OI-01` | R1-D3a: who owns `calculate_adverse_bar_pnl`? | Session 2 | Governed correction of baseline line 482; no duplication | PENDING OWNER APPROVAL |
| 9b | `S2-OI-03` | R1-D3b: what does `TC-ADV-003` assert, where does it belong? | Intrabar ruin trigger, assigned to Session 4 | Counts 31 and 31; Runbook and Traceability amendments | PENDING OWNER APPROVAL |
| 10 | `S2-OI-02` | `accrue_daily_swap` signature and schedule model? | Defer until evidence; keep fail-closed rules | No broker facts guessed | PENDING OWNER APPROVAL |
| 11a | `S2-OI-01` | `TC-DEC-008..010` assignment? | Assign 008 and 009 now; 010 after inputs | Session 2 acceptance list | PENDING OWNER APPROVAL |
| 11b | `S2-OI-04` | Modeled versus actual split? | Session 2 is modeled path only; U-12 fields assigned later | Phase 4 scope boundary | PENDING OWNER APPROVAL |
| 11c | `S2-OI-16` | Does DEC-4-02 still gate Session 2? | No, given Standard Demo zero observation and fail-closed non-zero | Differs from the frozen baseline blocker wording | PENDING OWNER APPROVAL |

The 11 source questions appear as 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11, with 1, 9 and 11 shown by part.

---

## 6. Observations outside the 11 questions

Not added as questions, and not decided:
- **Equity aggregation function (`S2-OI-11`, `IX-OI-04`)** is not covered by any of the 11 questions as worded, but is part of the Session 2 contract (Equations 12 and 13 have no function) and bears on Q9b. The owner may wish to add it.
- **Closing-side expression (`S2-OI-07`), quote freshness (`S2-OI-13`), `reason` constraint (`S2-OI-14`)** are specification gaps, not in the 11.
- **The 8 proposed tests** (`TC-PCL`, `TC-COM`, `TC-EQ`) need separate approval (`AMB-08`) before Q5, Q6 and Q3 can be tested as recommended.
- **Frozen baseline line 482** needs a governed correction if Q9a is decided as recommended.

---

## 7. Verification limits

This package was written from `docs/PHASE4_SESSION2_CONTRACT_GAP_ANALYSIS.md` and the sources read in the preceding audit. Sources checked again for this package: catalog lines 80 to 94 and 236 to 243, Session 1 blueprint (`OI-05`, `OI-06` passages), Session 3 blueprint (adverse evaluator passages). **Not re-read in full:** the Test Catalog bodies beyond those lines, the fixture sheet, the Traceability Matrix beyond the rows cited earlier, and the Session 1 and Session 3 blueprints beyond the passages named. Statements about the frozen baseline §11 DEC-4-02 wording come from the baseline as read in the earlier audit.

No authoritative project decision, issue status, gate or protected file was changed by this document.
