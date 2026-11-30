# GoldQuant v2.0 — Phase 4: Implementation Session Engineering Runbook

- **Document Path**: `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: Engineering Execution Plan for `goldquant.core`
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment)**: This draft was aligned with `docs/PHASE4_DECISION_REGISTER.md` (the policy source). Corrected passages are marked **[CORRECTED]**. Earlier "CLOSED" and "UNBLOCKED" claims for DEC-4-01, GAP-01 and DEC-4-03 broker evidence are withdrawn because the Exness Support artifacts are not in the repository (register REG-STALE-01, U-10.9). Estimated hours are unvalidated engineering estimates. This runbook authorizes nothing. DEC-4-06 remains NOT AUTHORIZED, and no source module or test listed below may be created until it is given.

---

## 1. Governance & Execution Notice

> [!IMPORTANT]
> **PHASE 4 IMPLEMENTATION REMAINS STRICTLY NOT AUTHORIZED**  
> This runbook is an engineering preparation deliverable. Authoring, testing, or executing any of the planned source files below is strictly prohibited until the Project Owner provides explicit authorization typed in ChatGPT.

---

## 2. Implementation Dependency Graph

```mermaid
flowchart TD
    DEC401["Owner Decision DEC-4-01\n(Tick Size & Tick Value)"] --> Session1["Session 1: Models & Profile\n(goldquant.core.models)"]
    DEC407["Owner Decision DEC-4-07\n(Monetary Rounding)"] --> Session2["Session 2: Accounting Engine\n(goldquant.core.accounting)"]
    DEC402["Owner Decision DEC-4-02\n(Commission Scope)"] --> Session2

    Session1 --> Session2
    Session1 --> Session3["Session 3: Sizing & Triggers\n(goldquant.core.sizing, triggers)"]

    Session2 --> Session4["Session 4: Risk & ADR-001\n(goldquant.core.risk)"]
    Session3 --> Session4

    Session4 --> Gate4["Phase 4 Test Gate Review\n(100% Pass, Zero Regression)"]
```

---

**[CORRECTED] Dependency graph notes (second pass).** The graph above is the original draft and is incomplete. DEC-4-01 is not a prerequisite of Session 1 coding: the tick and point fields are schema inputs, and it blocks only price-grid validation and tick-based valuation. The graph omits **DEC-4-06** (the absolute gate for every session), **DEC-4-03** (schedule evidence, Session 2), **U-14 and U-15** (Session 4 risk logic), U-05, U-06, U-07, U-08c, U-11 and the OD-9 residual. The current dependency view is in `docs/PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`. **[Batch F: an extended replacement dependency graph (not exhaustive; its section 2 lists the decisions drawn and not drawn) is in `docs/PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md` section 2. It is preparation only and does not authorize implementation. The graph above is kept as the original draft.]**

> **[Dated note, 30 November 2026: S-5(b): the extended dependency graph in `docs/PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md` section 2 is adopted as the authoritative replacement for the original graph above, for what it draws (it is not exhaustive; an undrawn dependency is not absent). Session order is R1-D2 and R1-D1 section 2C. S-6: no Session 5 is created; the Gate 4 audit stays the Regression & Test Gate Audit stage. S-7: `TC-REG-001..004` belong to that audit, subject to `AMB-08`. See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`.]**

> **[Dated note, 30 November 2026: A-2 (Option B, kind 3, approved for recording, 30 November 2026): DEC-4-02 blocks only unevidenced fee behavior for Session 2; baseline line 498 blocker cell superseded by `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A2.md`. DEC-4-02 stays partially evidenced and unresolved for closure; E-05 OPEN; G4 NOT MET; not acceptance of the G4 fail-closed scoping (R1-D7a); non-zero commission still needs an owner-approved schedule (P-07 item 4); `S2-OI-16` stays OPEN. The `DEC402 --> Session2` edge above therefore means only the unevidenced fee behavior, not all of Session 2's fee work.]**

**[Batch C update, 30 November 2026]** U-14, U-15, D11 A6/A7, U-08c, U-04 principles, the OD-9 residual package, U-11 placement (subject to D5; [Batch D: B1.1 applied to `ARCHITECTURE.md` on 2026-11-30, no module created]) and the U-03/U-06 details are **approved** (register §2, Batch C). References below to them as OPEN or PROPOSED (including "equity basis OPEN", "blocked by U-14 and U-15", "decide U-14 and U-15" and U-08c as a dependency) are historical. On 30 November 2026 a 3-test Phase 3B diagnostic (2 passed, 1 skipped) was run under owner authorization; the full gate was not re-run, and the statement below that "the skipped test is not identified" is updated by that diagnostic only as an inference (see `docs/PHASE3B_GATE_REMEDIATION_PLAN.md` §5A). U-05 is approved with a 60-second maximum snapshot valuation age. **Still open:** the tick size, Point, Digits, freeze level, swap schedule and commission evidence, the D14 and D5 text approvals, the full Phase 3B gate, and DEC-4-06. **[Current status, Batch G (2026-11-30): this list is the 30 November Batch C record. Since then the full Phase 3B run was accepted (G3 MET); the D14 addendum rows A1 to A15, the Architecture amendments and the Project State amendments were applied (Batch D); D14 row A16 remains deferred; E-07 is verified; E-01 to E-06 are outstanding; DEC-4-06 is NOT AUTHORIZED.]**

**[CORRECTED] Test assignment gaps.** `TC-DEC-008` to `010` (DEC-4-07 rounding) and `TC-REG-001` to `004` are assigned to no session below. Proposed assignment, not approved: `TC-DEC-008` to `010` to Session 2 and `TC-REG-001` to `004` to the Gate 4 regression review (`TC-REG-004` was blocked by the Phase 3B gate **[current status, Batch F: G3 is MET, so the gate no longer blocks it; the test is specified and not marked passed]**). Where an acceptance list below names a test the catalog marks OPEN or BLOCKED (`TC-PRF-001`, `006`, `007`, `TC-SIZ-004`), "pass 100%" applies only once the blocker is resolved. **[Superseded, 1 December 2026: S-7 assigned these tests (`TC-DEC-008..010` to Session 2, `TC-REG-001..004` to the Gate 4 audit, subject to `AMB-08`); see `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`.]**

**[R1-D2, approved for documentation recording, 30 November 2026: session order.]** Sessions are authorized and reviewed **sequentially: Session 1, then 2, then 3, then 4.** Session 3 may be designed independently against Session 1 outputs only, and if so it **must not import Session 2 modules.** **Parallel implementation is not authorized and not established.** No session's implementation is authorized by this note, and DEC-4-06 remains NOT AUTHORIZED. The journal and persistence ownership question (R1-D1) is **unresolved**: persistence is not assigned to Session 4 and no new session is created. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`. The graph above is still the original draft; whether the extended graph is authoritative (AMB-15) is not decided here.

**[R1-D1, approved for documentation recording, 30 November 2026: journal ownership and sequence (ownership and ordering only).]** Session 1 defines the broker-independent journal interface (and the domain models) and does not implement persistence. Session 2 defines accounting semantics and posting shape, without journal mapping. Session 3 keeps its scope and the R1-D2 independence limits. **A separate persistence session, after Session 3 and before Session 4,** maps Session 2's accounting outputs to the finalized Session 1 interface and implements the SQLite-backed adapter outside `goldquant.core`. Session 4 owns risk, liquidation, integration and recovery orchestration using the completed journal boundary and does not implement persistence. **The persistence session has no name, number, scope, functions, test list or estimate here: those are pending separate specification.** The graph above, the §3 session entries and the §4 effort table are **not** amended by this note, so they still show four sessions until a governed amendment is approved (the proposed text is in `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` §1.10). This note authorizes no session and not DEC-4-06. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` §2A to §2C.

> **[Dated note, 30 November 2026: I-2 fixes that the persistence session maps approved Session 2 domain outputs (the settlement record and the posting output) to the finalized journal interface and implements persistence, and does not redefine accounting semantics. The persistence session still has no scope, tests or estimate, and the structural Runbook amendment remains unapplied. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`.]**

## 3. Detailed Session Specifications

### 3.1 Proposed Session 1: Domain Primitives & Broker Profile

> **[Dated note, 30 November 2026: I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]**
- **Objective**: Implement immutable domain models, custom exceptions, and the broker profile schema.
- **Planned Source Modules**:
  - `src/goldquant/core/__init__.py`
  - `src/goldquant/core/exceptions.py`
  - `src/goldquant/core/models.py`
- **Planned Test Modules**:
  - `tests/unit/core/test_models.py`
  - `tests/unit/core/test_broker_profile.py`
- **Scope**:
  - Dataclasses: `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, `BrokerProfile`, `ExecutionPrice`, `LiquidationEvent`, `AuditEvent`.
  - Invariants: price bounds $(0, 100000]$, volume bounds $[0.01, 200.00]$, volume step $0.01$, immutability (`frozen=True`), Standard Library only.
- **Hard Blockers** **[CORRECTED]**: GAP-03 (USD deposit currency, $X_{\text{profit}\to\text{acct}} = 1.0$) is an owner-confirmed demo observation and the MT5 reading shows USD. **DEC-4-01 broker evidence is NOT closed**: MT5 reported `SYMBOL_TRADE_TICK_SIZE = 0.001` (owner-provided platform evidence, not independent Exness confirmation), `SYMBOL_POINT` has not been retrieved, and the earlier Support-confirmation claim (`0.01`) has no artifact. The `BrokerProfile` tick size, tick value and point fields must be schema-only inputs and must not be hardcoded (register U-10.9). Hard blocker: DEC-4-06 (Owner implementation authorization). Other open items: register U-04 (commission-bearing fills and leg evidence), U-07, U-10, U-11.
- **Independent Work**: `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, exceptions, and `BrokerProfile` schemas can proceed immediately once implementation is authorized.
- **Acceptance Criteria**: `TC-MOD-001` .. `TC-MOD-010`, `TC-PRF-001` .. `TC-PRF-008`, `TC-DEC-001` .. `TC-DEC-007` pass 100%.
- **Model evolution [R1-D6a, approved for documentation recording, 30 November 2026]**: changes to the Session 1 models are governed and additive. No silent defaults, no unapproved breaking changes, and every addition or incompatible change is documented and governed before implementation. The current field list is not frozen. `margin_used` and `margin_free` stay defined in the Contracts but their implementation is deferred to Phase 11/12 (R1-D5), with no zero or fabricated default. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.
- **Estimated Engineering Effort**: 3 – 5 hours active coding.

---

### 3.2 Proposed Session 2: Accounting Engine & Adverse Execution

> **[Dated note, 30 November 2026: I-2 (approved for recording, 30 November 2026): a fill/execution record and a completed-trade settlement record are separate domain concepts; Session 2 owns their accounting semantics and the domain-level settlement posting output; a dedicated pure settlement function belongs in `goldquant.core.accounting`; balance posting is a separate operation; the persistence session maps approved Session 2 outputs and implements persistence without redefining semantics. No field, identifier, event schema, idempotency rule, storage detail or default is authorized; no precision value is selected (partial I-1 applies). See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`. The Runbook's Session 2 function list is not changed; `S2-OI-02` and `S2-OI-05` stay OPEN.]**

> **[Dated note, 30 November 2026: I-2 clarification (approved for recording, 30 November 2026): the completed-trade settlement record IS the domain-level settlement posting output, not a second value derived from another settlement-output type; the pure settlement operation produces it; `AccountingEntry` stays a separate type under I-3 (Session 2 owns its domain definition and semantics) and is the journal-facing accounting entry derived from the approved settlement output; the persistence session maps `AccountingEntry` to the finalized journal interface and persists it without redefining settlement semantics; the individual fill record stays separate from the settlement record. No field, signature, return-type detail, identifier, event schema, idempotency rule or storage detail is authorized. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A.]**

> **[Dated note, 30 November 2026: I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]**

> **[Dated note, 30 November 2026: I-3 (approved for recording, 30 November 2026): Session 2's posting output and `AccountingEntry` are separate types; Session 2 owns the domain definition and accounting semantics of `AccountingEntry`; the separate persistence session owns mapping it to journal events and persistence and does not define the type; `RiskSnapshot` is assigned to Session 4 only if distinct from `RiskAssessment`, and that reconciliation is unresolved and OPEN (S4-OI-02). R1-D6a applies; no field, default, identifier, schema or storage detail is authorized. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. `OI-07` stays OPEN. Session 2's scope now includes defining the domain semantics of `AccountingEntry` (no journal mapping, no persistence dependency, no journal identity fields).]**

> **[Dated note, 30 November 2026: A-1 (approved for recording, 30 November 2026): Session 2 owns `calculate_adverse_bar_pnl`; baseline lines 482 and 443 are superseded by `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`. `TC-ADV-003` (R1-D3b) is not decided. No Runbook scope, function or acceptance entry changed: this section already assigns the evaluator to Session 2.]**
- **Objective**: Implement adverse execution pricing, mark-to-market floating P&L, realized P&L, commission, swap accrual, and adverse bar extreme valuation.
- **Planned Source Modules**:
  - `src/goldquant/core/accounting.py`
- **Planned Test Modules**:
  - `tests/unit/core/test_accounting.py`
  - ~~`tests/golden_vectors/test_accounting_golden_vectors.py`~~ **[CORRECTED]** Withdrawn from the plan: that file is frozen (Phase 2 manifest). New golden vectors need a separately authorized route (OPEN).
- **Scope**:
  - Functions: `calculate_fill_price()`, `calculate_unrealized_pnl()`, `calculate_adverse_bar_pnl()`, `calculate_realized_trade()`, `accrue_daily_swap()`.
  - Invariants **[CORRECTED]**: modeled adverse fills (Buys at Ask + Slip, Sells at Bid - Slip; exits at Bid - Slip for longs, Ask + Slip for shorts) apply to the modeled path only. Phase 4 records actual execution and Phase 5 applies configurable slippage (D2). Adverse bar extremes ($Low_{\text{bid}}$ / $High_{\text{ask}}$). Economic and adverse equity follow the approved P4 formulas. Balance changes only through finally posted settlements. Partial closes create provisional realized P&L, which affects economic equity and does not post cash. Commission accrues per OD-1 and reconciles into the single net settlement. Swap is signed. DEC-4-07 rounding applies once to the single net settlement per trade.
- **Hard Blockers** **[CORRECTED]**: DEC-4-07 is **OWNER APPROVED** (27 November 2026). DEC-4-01 and GAP-01 are **NOT closed** (see Session 1: `SYMBOL_POINT` not retrieved; tick size and tick value unconfirmed). DEC-4-03 is **NOT closed**: the Wednesday multiplier of 3 and the 21:00 / 22:00 GMT+0 rollover are owner-provided or reported values without independent broker confirmation, the Friday value disagrees across drafts, and DST dates are unknown and must not be invented. Weekday multipliers are schedule data (D11). Other open items: register U-04 (commission-bearing fills, leg evidence, close identifiers), U-07 schedule evidence (E-04). The D11 A6 forced-closure swap treatment and A7 correction posting (P-03, P-04) and the U-14 HWM basis (P-01) are approved (Batch C). Hard blocker: DEC-4-06 (Owner implementation authorization).
- **Independent Work** **[CORRECTED]**: Fill pricing, gross realized P&L, mark-to-market floating P&L, adverse bar extremes, the P4 equity formulas and the single net settlement posting with one `ROUND_HALF_EVEN` quantization are specified in the draft Mathematical Specification. Swap accrual is **conditional** on `SYMBOL_POINT` evidence and an approved schedule entry. Independent fee postings are not an interchangeable option and require separate owner authorization. Confirmed zero commission is strictly isolated to the Standard Demo profile (owner-confirmed observation).
- **Acceptance Criteria** **[CORRECTED]**: `TC-PRC-001` .. `TC-PRC-008`, `TC-PNL-001` .. `TC-PNL-010`, `TC-FEE-001` .. `TC-FEE-007` and `TC-FEE-009` (conditional fixtures), `TC-ADV-001`, `TC-ADV-002`, `TC-ADV-004` .. `TC-ADV-006` **[S-4, 30 November 2026: `TC-ADV-003` moved to Session 4, section 3.4]**, `TC-DEC-008` and `TC-DEC-009`, and `TC-DEC-010` once its inputs exist (`S2-OI-09`) **[S-7]**, plus the proposed `TC-PCL`, `TC-COM` and `TC-EQ` coverage once approved. `TC-FEE-008` is **BLOCKED** (Friday disagreement). No test has been run, so no pass status is claimed. The Phase 2 golden-vector file `tests/golden_vectors/test_accounting_golden_vectors.py` is **frozen** (Phase 2 manifest) and this runbook does not authorize writing to it. New golden vectors need a separately authorized route (**OPEN**).
- **Estimated Engineering Effort**: 6 – 8 hours active coding.

---

### 3.3 Proposed Session 3: Unified Position Sizing & Trigger Evaluators

> **[Dated note, 30 November 2026: S-5 (approved for recording under the standing authorization): Session 3 is designed independently against Session 1 outputs only and does not import Session 2. No shared arithmetic helper is introduced across sessions except by a governed Session 1 addition (R1-D6a). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`.]**

> **[Dated note, 30 November 2026: I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]**
- **Objective**: Implement the single unified position sizing function, volume step flooring, minimum-lot budget breach rejection, and stop/target trigger evaluators.
- **Planned Source Modules**:
  - `src/goldquant/core/sizing.py`
  - `src/goldquant/core/triggers.py`
- **Planned Test Modules**:
  - `tests/unit/core/test_sizing.py`
  - `tests/unit/core/test_triggers.py`
- **Scope**:
  - Functions: `calculate_position_size()`, `evaluate_tick_triggers()`, `resolve_bar_ambiguity()`.
  - Invariants: $10,000 reference equity, $100 risk budget, volume floored to 0.01 step, rejection if min volume risk > $100, Long stops trigger on Bid, Short stops trigger on Ask, conservative same-bar Stop-First ambiguity resolution.
- **Hard Blockers** **[CORRECTED]**:
  - Broker evidence for DEC-4-01 is **NOT closed** (register U-10.9). Discrete price-grid validation is **BLOCKED** until the tick size is established. The earlier "$0.01$ confirmed, UNBLOCKED" claim is withdrawn. MT5 reported $0.001$ (owner-provided platform evidence, not independent Exness confirmation).
  - Direct monetary risk sizing ($V = \frac{\$100}{\Delta P_{\text{stop}} \times 100}$) does not need tick size or tick value and is not blocked by them.
  - Runtime Engineering Requirement: tick value must never be hardcoded. Whether it varies is not established, and any runtime tick-based calculation must resolve tick value through an authoritative method.
- **Independent Work** **[CORRECTED]**: Stop/target trigger evaluators, conservative same-bar stop-first ambiguity resolvers and direct monetary risk sizing can proceed once authorized. Price-grid increment validation waits for the tick size.
- **Acceptance Criteria**: `TC-SIZ-001` .. `TC-SIZ-010`, `TC-TRG-001` .. `TC-TRG-008`, `TC-AMB-001` .. `TC-AMB-006` pass 100%.
- **Estimated Engineering Effort**: 4 – 6 hours active coding.

---

### 3.4 Proposed Session 4: Risk Circuit Breakers & ADR-001 Liquidation Engine

> **[Dated note, 30 November 2026: I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]**

> **[Dated note, 30 November 2026: I-3 (approved for recording, 30 November 2026): Session 2's posting output and `AccountingEntry` are separate types; Session 2 owns the domain definition and accounting semantics of `AccountingEntry`; the separate persistence session owns mapping it to journal events and persistence and does not define the type; `RiskSnapshot` is assigned to Session 4 only if distinct from `RiskAssessment`, and that reconciliation is unresolved and OPEN (S4-OI-02). R1-D6a applies; no field, default, identifier, schema or storage detail is authorized. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. `OI-07` stays OPEN. Session 4's `RiskSnapshot` assignment is conditional and OPEN; its breaker-evaluation result type (`RiskAssessment`) is undefined and must be reconciled with `RiskSnapshot` first.]**
- **Objective**: Implement daily/weekly loss breakers, max drawdown monitor, ruin floor hard stop ($8,000), and the ADR-001 forced liquidation engine with `PENDING_EXECUTION` and audit trail logging.
- **Planned Source Modules**:
  - `src/goldquant/core/risk.py`
  - ~~`src/goldquant/core/liquidation.py`~~ **[R1-D4, approved for documentation recording, 30 November 2026]** Withdrawn from the plan. Liquidation (`process_ruin_liquidation()` and the ADR-001 liquidation engine) belongs in `goldquant.core.risk` / `risk.py`, as in the frozen baseline (lines 484 to 487), the Traceability Matrix (REQ-021) and Architecture line 58. **No separate `liquidation.py` is added.** The frozen baseline is not edited, because it already names `risk.py` only. Test module placement for liquidation is not decided here. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.
- **Planned Test Modules**:
  - `tests/unit/core/test_risk.py`
  - `tests/fault_injection/test_ruin_floor.py`
- **Scope**:
  - Functions: `evaluate_risk_limits()`, `process_ruin_liquidation()`, `reconstruct_account_state()`.
  - Invariants **[CORRECTED]**: 2% daily loss ($200 USD) and 4% weekly loss ($400 USD), measured as `max(0, E_period_open − AdverseEquity_current)` with persisted period-opening snapshots (OD-3, P1). Drawdown trigger of 15% of the HWM ($1,500 only illustrates a $10,000 HWM, U-01). Close-only restrictions (OD-2). D3, D10 and OD-5 reset and clearing rules. Permanent `FAILED_RUIN_FLOOR` ($8,000 USD, triggered on Adverse Equity, U-15 approved) with immediate entry prohibition. All-or-nothing forced liquidation (D8-B): a position closes only on confirmed full execution, otherwise it stays `PENDING_EXECUTION`. D1 ordering. A durable `LIQUIDATION_INTENT` before dispatch (OD-9). No fabricated fills. `LIQUIDATED_SIMULATED` for backtest-only simulation. The audit record content is checked against ADR-001 §3, and the earlier "full 8-field" count is not verified. Slippage fills are not computed on the actual-execution path, because Phase 4 records actual execution and Phase 5 applies configurable slippage (D2).
- **Hard Blockers** **[CORRECTED]**:
  - DEC-4-06: Absolute governance blocker (Owner implementation authorization).
  - Owner decisions **approved in Batch C**: **U-14** (HWM from Economic Equity, drawdown from Adverse Equity) and **U-15** (ruin floor on Adverse Equity). GAP-05 is **no longer open**: D1 is approved.
  - **[Batch C, historical list replaced]** Approved: U-05 (accepted-data and freshness criteria, including the 60-second maximum period-opening snapshot valuation age with explicit configuration and no code default), U-06 (DST details, P-10), U-07 (D11 A6 and A7, P-03 and P-04), U-08c (P-06), the OD-9 residual package (P-08) and U-11 placement (P-09, subject to D5). **Still open:** the application of the D5 amendment routes in register §6 (P-13 wording not approved), the D14 addendum (P-11), and evidence items E-01 to E-07. **[Current status, Batch G: the P-13 wording was approved and applied in Batch D, so only D14 row A16 (P-11) remains open on the governance side. E-07 is verified; E-01 to E-06 are outstanding.]**
- **Independent Work** **[CORRECTED]**: Only the items not touched by the open decisions above are structurally unblocked once implementation is authorized. Logic that needs tick-size, Point, schedule or commission evidence is not, and snapshot validity depends on dataset fidelity and evidence grades being available at run time.
- **Acceptance Criteria** **[CORRECTED]**: `TC-RSK-001` .. `TC-RSK-008`, `TC-RUIN-001` .. `TC-RUIN-006`, `TC-LIQ-001` .. `TC-LIQ-010`, `TC-REC-001` .. `TC-REC-006`, `TC-ADV-003` (intra-bar ruin-floor trigger assertion, **S-4**), plus the proposed `TC-SNP`, `TC-RST`, `TC-DUR` and `TC-SIM` coverage once approved. `TC-RSK-006`, `TC-RUIN-001` to `003` and `TC-ADV-003` are no longer blocked by U-14 or U-15 (approved, Batch C) but need numeric inputs, and `TC-LIQ-007` has no supported expected value. These tests have not been run, so no pass status is claimed.
- **Phase 3B regression gate (statement of record)**: the Phase 3B suite result is **69 tests: 66 passed, 1 skipped, 2 failed**. Both failures were `PermissionError` accessing `trusted_keys.json`, with the cause unverified, and the skipped test is not identified. The gate did not pass. Any claim of 135 Phase 3B tests is stale. Remediation and any re-run need separate authorization. **[Current status, Batch F (2026-11-30): the text above is the dated 27 November record and is kept as history. The authorized full run of 30 November 2026 gave 68 passed, 1 skipped, 0 failed (`docs/evidence/PHASE3B_FULL_GATE_20261130.txt`), and the owner accepted it as satisfying G3. G3 is MET. The cause of the 27 November failures remains unproven. The skipped test is the symlink test, skipped for a host privilege limitation, not a failure.]**
- **Estimated Engineering Effort**: 6 – 8 hours active coding.

---

## 4. Total Effort & Timeline Summary

| Work Phase | Active Engineering Hours | Owner Action Required | Hard Dependencies |
|---|:---:|---|---|
| **Session 1 (Primitives & Profile)** | 3 – 5 hrs | Review Session 1 plan & authorize | DEC-4-06 (Auth) |
| **Session 2 (Accounting Engine)** | 6 – 8 hrs | Review Session 2 code upon completion | DEC-4-06 (Auth), Session 1 |
| **Session 3 (Sizing & Triggers)** | 4 – 6 hrs | Review dynamic tick value architecture requirement | DEC-4-06 (Auth), Session 1 |
| **Session 4 (Risk & ADR-001)** | 6 – 8 hrs | **[CORRECTED]** Authorize Session 4 implementation (U-14 and U-15 are approved, Batch C). (GAP-05 ordering is resolved by approved D1.) | DEC-4-06 (Auth), Sessions 1–3. U-14, U-15, U-05, U-07 and U-08c are approved (Batch C). Evidence E-01 to E-07 as applicable **[Batch G: E-07 is verified; E-01 to E-06 are outstanding]** |
| **Regression & Test Gate Audit** | 4 – 6 hrs | Review Gate 4 report & sign off | Full test suite completion |
| **TOTALS** | **23 – 33 active hrs** | **Owner review at each gate** | Sequential |
