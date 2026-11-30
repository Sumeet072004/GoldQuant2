# Phase 4 Session 2 Execution Blueprint

**DRAFT — NOT OWNER-APPROVED — NOT IMPLEMENTATION AUTHORIZATION.** Date: 30 November 2026. Engineering preparation and planning only.

**This document does not authorize implementation, does not approve readiness and is not owner acceptance. DEC-4-06 remains NOT AUTHORIZED.** The Session 1 blueprint (`docs/PHASE4_SESSION1_EXECUTION_BLUEPRINT_DRAFT.md`) is also a draft. It is not approved and not implemented, and nothing here treats it as settled. No source file, test file, package or environment setting is created or changed by this document. Every statement that is not an approved decision is labelled a recommendation, an observation or an OPEN item. Nothing here closes, downgrades or resolves an existing OPEN issue.

**Gate state as recorded in the Session 1 draft (copied, not re-derived here):** G1 MET. G2 NOT MET (A16 deferred). G3 MET. G4 NOT MET (E-01 to E-06 outstanding, E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED. The tracker itself was not re-read for this blueprint.

**Labels used throughout:** **VERIFIED** = stated in a repository document that was read. **ASSUMPTION** = needed to keep writing, not established. **RECOMMENDATION** = engineering suggestion, not approved. **OPEN** = unresolved, owner or evidence needed. **NOT APPROVED** = proposed addition with no owner approval.

---

## 1. Baseline established

### 1.1 Precedence used (same order as the Session 1 draft)
1. `docs/PHASE4_DECISION_REGISTER.md` is the policy source.
2. The D14 addendum (rows A1 to A15) governs over the frozen design baseline. A16 is deferred and is not applied here.
3. `docs/ARCHITECTURE.md` governs module boundaries (core is standard library only, no `goldquant.*` imports).
4. The Phase 4 drafts (Contracts, Math Specification, State Machine, Runbook, Test Catalog) are DRAFT and "NOT OWNER APPROVED" (AMB-14). Where a draft conflicts with an approved decision, the approved decision is used and the conflict is listed in section 12.

### 1.2 Sources and how much of each was read (hash = first 16 hex digits at the time of reading)
| File | Hash | Read |
|---|---|---|
| `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | `9aea6f54d3dd9b9c` | in full |
| `docs/PHASE4_SESSION1_EXECUTION_BLUEPRINT_DRAFT.md` | `c14f66735977d3b5` | in full |
| `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | `11f8988d244e8e18` | in full |
| `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` | `5280736e8aab67a7` | in full |
| `docs/PHASE4_TEST_FIXTURE_SHEET.md` | `5cb4bcfd9507aaac` | in full |
| `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | `f09c9d7893780f7b` | sections 1, 2, 3.5 to 3.8, 4 and 5 (not 3.1 to 3.4) |
| `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` | `6f5667a29c941481` | Categories 3 (DEC-008 to 010), 4, 5, 6, 7, 8, 9, 10 and section 4 (proposed additions) |
| `docs/PHASE4_DECISION_REGISTER.md` | `691ab7e346b08903` | targeted reads: section 2 rows quoted below, U-04, U-12, and searches for DEC-4-02 and DEC-4-03 |

Not read for this blueprint: the State Machine, the Readiness Tracker, the Acceptance Gate, the Traceability Matrix, the D14 addendum and the frozen design baseline. Facts taken from them are second-hand through the documents above, and each is flagged where it matters. Any Session 2 requirement that relies only on a second-hand fact should be re-checked against its source before the owner relies on it.

### 1.3 Facts observed in the repository (read-only)
- `src/goldquant/core/` exists and is empty. `tests/unit/core/` does not exist. No `docs/PHASE4_SESSION2*` file existed before this one.
- No accounting source file exists. Nothing in Session 2 has been written or run.

---

## 2. Verified Session 2 scope

### 2.1 What the Runbook says (VERIFIED, Runbook section 3.2)
- **Title:** "Proposed Session 2: Accounting Engine & Adverse Execution". It is a *proposed* session, not an approved one.
- **Objective:** adverse execution pricing, mark-to-market floating P&L, realized P&L, commission, swap accrual and adverse bar extreme valuation.
- **Planned source module (one only):** `src/goldquant/core/accounting.py`.
- **Planned test module:** `tests/unit/core/test_accounting.py`. The golden-vector file `tests/golden_vectors/test_accounting_golden_vectors.py` is withdrawn from the plan because it is frozen by the Phase 2 manifest. A route for new golden vectors is OPEN.
- **Named functions:** `calculate_fill_price()`, `calculate_unrealized_pnl()`, `calculate_adverse_bar_pnl()`, `calculate_realized_trade()`, `accrue_daily_swap()`.
- **Invariants listed in the Runbook scope text:** modeled adverse fills apply to the modeled path only (Phase 4 records actual execution, Phase 5 applies configurable slippage, D2); adverse bar extremes; economic and adverse equity follow the approved P4 formulas; balance changes only through finally posted settlements; partial closes create provisional realized P&L that affects economic equity and does not post cash; commission accrues per OD-1 and reconciles into the single net settlement; swap is signed; DEC-4-07 rounding applies once to the single net settlement per trade.
- **Acceptance criteria (VERIFIED):** `TC-PRC-001..008`, `TC-PNL-001..010`, `TC-FEE-001..007` and `TC-FEE-009` (conditional fixtures), `TC-ADV-001..006`, "plus the proposed `TC-PCL`, `TC-COM` and `TC-EQ` coverage once approved". `TC-FEE-008` is BLOCKED. No test has been run, so no pass status is claimed.
- **Hard blockers (VERIFIED):** DEC-4-06; Session 1; DEC-4-03 not closed; DEC-4-01 and GAP-01 not closed (`SYMBOL_POINT` not retrieved); register U-04 and U-07 evidence. DEC-4-07 is approved (27 November 2026).
- **Effort estimate:** 6 to 8 hours active coding. This is an unvalidated engineering estimate.

### 2.2 Verification of the "TC-DEC-008 through TC-DEC-010" note (VERIFIED, with a finding)
- The Runbook (the paragraph headed "[CORRECTED] Test assignment gaps", just above section 3) says `TC-DEC-008` to `010` are "assigned to no session below" and gives a **proposed assignment, not approved**, to Session 2.
- The Runbook's own Session 2 acceptance list in section 3.2 does **not** name `TC-DEC-008` to `010`. So the planning note is confirmed as *proposed*, and the Runbook is internally split: the proposal sits in the correction note and the acceptance list omits them.
- The Session 1 draft (section 8.2) also records them as "proposed for Session 2, not approved".
- **Conclusion:** `TC-DEC-008..010` belong to Session 2 only as a proposal. They are treated here as **proposed Session 2 tests (NOT APPROVED assignment)**. They are in the 119-test catalog, so they are not "new" tests, but their session assignment is not approved. This is recorded as S2-OI-01.

### 2.3 Verification that the test names do not set the full scope (as the owner instructed)
The test list alone would understate the scope. The Runbook scope text and the Math Specification require capabilities that have **no named function and no test in the acceptance list**:
- Economic Equity and Adverse Equity (Equations 12 and 13). Only `TC-ADV` touches the adverse side, and `TC-EQ-001/002` are proposed.
- Partial-close provisional accounting and proportional allocation (D8, U-04, PC-EQUITY). Only proposed `TC-PCL-001..004` cover it.
- Commission accrual timing (OD-1). Only proposed `TC-COM-001/002` cover it.
- Single net settlement and the one `ROUND_HALF_EVEN` quantization (Equation 10, DEC-4-07). `TC-FEE-006/007` and `TC-DEC-008/009` exercise it, but no Runbook function is named for it.
- Balance update from posted settlements (Equation 11).
- The unresolved-swap marker (P-03) and the A7 difference-posting correction (P-04). These are approved and are in no Session 2 function or test (S2-OI-06).

Also, `TC-ADV-003` ("ruin floor triggers intra-bar") is in the Session 2 acceptance range but needs ruin-floor breach detection, which the Runbook places in Session 4 (`risk.py`). See S2-OI-03.

### 2.4 Scope boundary used in this blueprint
**In scope (as verified above, design only):** the five named functions; equity formulas; partial-close accounting; commission accrual; single net settlement; balance update rule; unresolved-swap marker and correction posting as design items.
**Out of scope (by the Runbook, Contracts and approved decisions):**
- Position sizing and trigger evaluation (Session 3).
- HWM (Equation 14), period loss and snapshots (Equation 15), circuit breakers, ruin floor and liquidation (Session 4).
- Journal and SQLite persistence (D7, `goldquant.persistence`, P-09).
- Conversion of Phase 3B data to core objects (D15, `goldquant.adapters`).
- Event queues, replay engines, matching, backtest harness (Phase 5).
- Applying configurable slippage to a run (Phase 5, D2). Session 2 would only *compute* a fill from a supplied slippage value.
- Actual-execution evidence handling (U-12, Phase 11/12). The U-12 flags and fields are described by the register as defined by "Phase 4 core" but no session is assigned (S2-OI-04).
- Broker connections (Phase 12).

**Hard preconditions (none met today):** DEC-4-06; a working interpreter for tests (environment draft is OPEN); Session 1 design and eventual implementation; gates G1 to G5 as the tracker defines them. Planning continues without them.

---

## 3. Components, responsibilities and governing decisions

Classification codes (the owner's six classes, plus a code-status letter):
**IND** independently designable. **S1** depends on Session 1 design. **OD** depends on an OPEN owner decision. **BE** depends on broker evidence. **ENV** depends on environment configuration. **X** blocked by DEC-4-06.
Every component is **X** for code. The other letters describe design status only. "Design status" says whether the design text can be completed now.

Planned location for every component below is `src/goldquant/core/accounting.py` (Runbook). If the owner wants a split into several modules, that is a design change for the owner (RECOMMENDATION: decide before Session 2 begins, because the number of capabilities in 2.3 is larger than one file of five functions suggests).

### A0. Shared numeric guard (reused from Session 1 C2)
- **Responsibility:** reject `float`, `bool`, NaN, infinity and non-`Decimal` values at every accounting entry point. Enforce price domain (0, 100000] where a price is an input.
- **Governing:** Contracts 1.2 (no `float`, Decimal everywhere); register U-10.9 (broker values are inputs).
- **Classification:** **S1** (shares Session 1 C2), **OD** (OI-05, OI-06 below), **X**.

### A1. Fill pricing — `calculate_fill_price(quote, side, slippage) -> ExecutionPrice`
- **Responsibility:** Equations 1 to 4. Buy: Ask + slippage. Sell: Bid − slippage. Long exit equals the Sell form, short exit equals the Buy form (OBSERVATION: Equation 3 is numerically Equation 2 and Equation 4 is Equation 1; the exit case only needs the correct *side* argument, and how a caller expresses "closing a long" is not specified).
- **Governing:** D2 (deterministic adverse slippage, explicit price units, never silently zero); P-16 (missing slippage configuration fails closed, for simulated liquidation); U-12 (negative slippage is rejected on the modeled path only); Math Spec Eq. 1 to 4.
- **Validity (VERIFIED, Math Spec):** Ask > 0; slippage ≥ 0; for a sell, Bid > slippage.
- **Failure:** negative modeled slippage raises `InvalidSlippageError` (name from the catalog; core exception hierarchy OPEN, AMB-10). Missing slippage fails closed (P-16, D2). A bid-only quote raises `InvalidTwoSidedQuoteError` (Contracts section 5, `TC-REG-003`).
- **Classification:** formula is **IND**. Dependence on `Tick`, `ExecutionPrice` and `OrderSide` is **S1**. Exception names and the "modeled vs actual" path split are **OD** (AMB-10, S2-OI-04). **X**.

### A2. Floating P&L — `calculate_unrealized_pnl(position, current_quote, profile) -> Decimal`
- **Responsibility:** Equation 5. Long uses current Bid, short uses current Ask. Result = price difference × volume × contract size × conversion rate. Applies to **remaining open volume** only.
- **Governing:** Math Spec Eq. 5; P4 accounting invariant (item 3 as cited in the catalog: unrealized P&L decreases with remaining open volume); Contracts 3.7.
- **Inputs from profile:** `contract_size`, account currency. Conversion rate is 1.0 for a USD account. Non-USD or UNKNOWN currency requires a conversion rate; missing, stale or unavailable conversion quotes must fail closed (Math Spec Eq. 5 Case 2 and 3).
- **Classification:** formula **IND**. Needs `Position` with a remaining-volume representation (**S1**, **OD**: field names open, U-04). `contract_size` value is evidence-dependent (**BE**: E-02; the MT5 reading matches 100 but the profile value is an input and not a core constant). Currency handling **OD** (AMB-16, AMB-17, S2-OI-12). **X**.

### A3. Adverse bar valuation — `calculate_adverse_bar_pnl(position, bar, profile) -> Decimal`
- **Responsibility:** Equation 6. Long uses the bar's Bid low, short uses the bar's Ask high. Invariant: adverse P&L ≤ floating P&L at any price inside the bar range.
- **Governing:** Math Spec Eq. 6; Architecture §4.1 Rule 8 (cited by the Math Spec); U-13 (OHLC-only valuation uses Bid Low and Ask High, labelled OHLC-derived, no fabricated intrabar sequence).
- **Failure:** bar without a two-sided structure raises the two-sided quote error. Bar structure violations are Session 1 (`BarStructureError`).
- **Classification:** formula **IND**. `Bar` shape and the Phase 3B mapping are **S1** and **OD** (OI-04). **X**.

### A4. Gross realized P&L (inside `calculate_realized_trade`)
- **Responsibility:** Equation 7. Long: (exit − entry) × volume × contract size × rate. Short: (entry − exit) × ... .
- **Governing:** Math Spec Eq. 7; U-10.1 (gross is signed, full precision).
- **Classification:** **IND** for the formula. Output type depends on the `Trade` record split, which is **OD** (AMB-03). **X**.

### A5. Commission accrual
- **Responsibility:** Equation 8 and the OD-1 timing rule. Commission accrues when each commission-bearing fill actually incurs it. Entry commission is allocated proportionally to closed volume and that allocation is attribution only (no second accrual). Exit commission accrues at the exit fill. Accrued commission is a nonnegative expense and reduces economic equity once.
- **Governing:** OD-1; P4 accounting invariant (items 5 and 7 as cited in the catalog proposals `TC-COM`); P-07 item 4 (commission-bearing fills only from approved broker or profile schedule data; non-zero commission fails closed without a schedule entry, as cited by the Session 1 draft).
- **Standard Demo:** commission is 0.00 and the zero value is isolated to the Standard Demo profile (owner-confirmed observation). It must not be generalized.
- **Classification:** formula **IND**. Which fills are commission-bearing and the entry/exit leg split are **BE** (E-05) and **OD** (U-04). Account tier and commission schedule evidence is outstanding. **X**.

### A6. Swap accrual — `accrue_daily_swap(...)`
- **Responsibility:** Equation 9, points method only. Swap = swap points × Point × contract size × volume × day multiplier × conversion rate. Result is signed (charge negative, credit positive) at full precision. Accrues to the position's accumulated swap at the active rollover. Never quantized daily.
- **Governing:** D11 and OD-7 (schedule data is dated, versioned, owner-approved; points only; no hardcoded multipliers); D14 addendum A2; U-10.1; U-07 and P-03 (forced-closure treatment); register U-10.9 (Point is an input).
- **Fail closed (VERIFIED, Math Spec):** if the active rollover schedule is not established, do not accrue and do not guess a season or calendar rule. Percentage and currency methods return "unsupported".
- **No signature exists.** `accrue_daily_swap` is named in the Runbook but is not in the Contracts section 4.1 interface list (S2-OI-02). Its inputs, return shape and the schedule-entry data model are undefined (U-07, U-11, OI-03 in the Session 1 draft).
- **Classification:** formula **IND** in shape only. Everything numeric is **BE**: `SYMBOL_POINT` not retrieved (E-02), swap schedule and rollover times (E-04), weekday attribution and rollover-boundary rule OPEN (U-10.5 part C). Friday multiplier OPEN (AMB-07). Seasonal rollover times conflict across documents (AMB-06). Schedule data model **OD**. Non-UTC handling **ENV** (tzdata, D10). **X**.

### A7. Net settlement and single quantization
- **Responsibility:** Equation 10. `net_raw = gross − commission + signed_swap` at full precision, then quantize **once** to USD 0.01 with `ROUND_HALF_EVEN`, only for a completely closed trade. Independently rounded partial-close amounts are never summed to make the settlement.
- **Governing:** DEC-4-07 (approved 27 November 2026); U-04 Option A; U-10.1; P-07 (completely closed means remaining volume exactly zero).
- **No function is named for this step in the Runbook** (S2-OI-05). `calculate_realized_trade` returns a `Trade` that carries `net_realized_pnl`, but the Contracts mark the `Trade` record split OPEN (AMB-03) and say a per-fill record must never carry its own quantized net.
- **Classification:** formula **IND** (Equation 10 and `TC-DEC-008/009` are fully stated). Where it lives and what type it returns is **OD** (AMB-03). **X**.

### A8. Partial-close provisional accounting
- **Responsibility:** a partial close reduces remaining volume, produces provisional realized P&L (signed, full precision, not a cash posting) that enters economic equity immediately, and allocates P&L, commission and swap proportionally to volume. Allocations plus the final trade totals must reconcile exactly.
- **Governing:** D8; U-04 Option A; PC-EQUITY; P-07 (identifiers from run ID, position ID and per-position sequence number; remaining volume exact; completely closed means exactly zero remaining); register U-04.
- **Classification:** policy is approved. Representation is **OD** (field names for remaining volume and provisional P&L, close identifiers and idempotency keys are implementation details, but unassigned). **S1** (needs `Position` fields). **X**.
- **New observation (S2-OI-15):** "proportional allocation with exact reconciliation" can meet a non-terminating ratio (for example, closing 0.01 of 0.03 lots). Python `Decimal` division is inexact at context precision. How a remainder is assigned so totals reconcile exactly is not stated in any approved document. Not decided here.

### A9. Equity formulas (aggregation)
- **Responsibility:** Equations 12 and 13.
  `Economic = Balance + ProvisionalRealized + Σ Unrealized + SignedAccruedSwap − AccruedCommission`.
  `Adverse = same, with Σ AdverseUnrealized`. Provisional cash settlement is a reporting view and is never added a second time. Missing values are never silently zero.
- **Governing:** the P4 accounting invariant (register section 2, quoted in the Math Spec); U-15 and P-02 (ruin trigger uses Adverse Equity); AMB-11 (frozen baseline text still says "Total Equity", A16 deferred, not applied here); AMB-09 (persistence precision of equity is OPEN).
- **No function is named.** `TC-PNL-009` (multi-position aggregation) and `TC-ADV-004/005/006` need one (S2-OI-02, S2-OI-11).
- **Classification:** formulas **IND**. Output into `Account` fields is **S1** and **OD** (provisional-realized, accrued swap and accrued commission have no `Account` field names yet, U-04). Persistence rounding **OD** (AMB-09). **X**.

### A10. Balance update rule
- **Responsibility:** Equation 11. Balance = opening balance + Σ posted net settlements. It changes only through finally posted settlements.
- **Governing:** Equation 11; DEC-4-07; Contracts 3.7 (`balance`).
- **Boundary:** posting to a journal is D7 and outside core. Core is a pure calculator. How "posting" is expressed without I/O (for example returning a new immutable account value) is not specified (S2-OI-05). `AccountingEntry` (Contracts 3.8C) has no session assignment (OI-07 carried from Session 1).
- **Classification:** **S1**, **OD** (OI-07, AMB-03, AMB-09). **X**.

### A11. Unresolved swap and correction posting (design only)
- **Responsibility:** P-03: forced liquidation is not delayed. If swap cannot be established from a verified schedule, record an explicit unresolved marker, keep the trade's final settlement unposted, and use no zero or invented swap. P-04: a correction recomputes the full-precision net, quantizes once, and posts the **difference** as a separate visible adjustment. The original full-precision net stays in the journal.
- **Governing:** P-03 and P-04 (approved, Batch C); D11 A6 and A7.
- **Gaps:** no function, no field and no test exists for either. The marker representation is declared an implementation detail (S2-OI-06). Equity treatment of an unresolved swap is a drafting clarification in the Math Spec, not an approved text.
- **Classification:** policy approved. Representation **OD**. Depends on swap evidence (**BE**). **X**.

### A12. Exceptions used by Session 2
- Names seen in the catalog and relevant here: `InvalidSlippageError`, `InvalidTwoSidedQuoteError`, `MissingBrokerSpecificationError`, `FieldTypeError`. Core cannot import the Phase 3B types (Architecture line 58; Contracts 1.2).
- **Classification:** **OD** (AMB-10, AMB-16). **S1** (shared exception module, Session 1 C1). **X**.

### A13. Not assigned to any session (recorded, not designed)
- U-12 actual-execution fields and flags (expected price, actual price, direction, evidence reference, quarantine). The register says "Phase 4 core defines the flags and fields" but the Runbook lists them in no session (S2-OI-04).

---

## 4. Proposed module structure and dependency direction

- **Single module (Runbook):** `src/goldquant/core/accounting.py`. Session 2 adds no other source file under the current plan.
- **Imports (VERIFIED rules):** standard library only (`decimal`, `dataclasses`, `typing`, `enum`). No `goldquant.*` import, no third-party package, no network module text (the repository security test scans for it, per the Session 1 draft).
- **Within core:** `accounting` imports from Session 1 modules only (`models`, `exceptions`). Session 1 must not import `accounting` (no cycle). RECOMMENDATION.
- **Who may import accounting later:** `engine`, `paper`, `execution` and `risk` (Session 4) per the Architecture table as quoted by the Session 1 draft. Session 4 consumes equity outputs. Session 3 does not depend on Session 2 in the Runbook graph.
- **Boundary to persistence:** none. Accounting does no I/O, no clock reads, no randomness and no logging side effects. The D7 journal sits behind an interface core does not own.
- **Boundary to adapters:** Phase 3B `CanonicalTick` and `CanonicalBar` never enter accounting directly. They arrive as core `Tick` and `Bar` through an adapter that does not exist yet (D15, P-09; OI-04). `TC-REG-001/002` therefore cannot run in Session 2.
- **Static guard (RECOMMENDATION, NOT APPROVED):** a test that scans `accounting.py` for non-standard imports and for the text `float(`. Same idea as the Session 1 proposal and needs the same owner approval.

---

## 5. Public interfaces and data contracts

### 5.1 Interfaces that exist as drafts (VERIFIED, Contracts 4.1)
```
calculate_fill_price(quote: Tick, side: OrderSide, slippage: Decimal) -> ExecutionPrice
calculate_unrealized_pnl(position: Position, current_quote: Tick, profile: BrokerProfile) -> Decimal
calculate_adverse_bar_pnl(position: Position, bar: Bar, profile: BrokerProfile) -> Decimal
calculate_realized_trade(position: Position, exit_price: ExecutionPrice, profile: BrokerProfile, reason: str) -> Trade
```
These are draft shapes and are not approved. The Contracts call them "Proposed Component Interfaces".

### 5.2 Interface gaps found while preparing this blueprint (OPEN)
| Gap | Detail | ID |
|---|---|---|
| `accrue_daily_swap` has no signature | Named in the Runbook, absent from Contracts 4.1. Inputs (position, schedule entry, rollover instant, profile) and return type are undefined. | S2-OI-02 |
| No conversion-rate input | Equations 5, 6, 7, 8 and 9 contain `X`. None of the draft signatures carries a rate. For USD it is 1.0. For non-USD it must come from somewhere and fail closed if missing. | S2-OI-12 |
| `calculate_realized_trade` cannot express a partial close | It takes a `Position` and returns one `Trade`. Partial close, remaining volume and the later single net settlement have no shape. | S2-OI-02, S2-OI-05 |
| No settlement, equity or aggregation function | Needed by `TC-PNL-009`, `TC-FEE-006/007`, `TC-DEC-008/009`, `TC-ADV-004..006`, proposed `TC-EQ`. | S2-OI-02, S2-OI-05, S2-OI-11 |
| `reason: str` is an unconstrained string | The `Trade.reason_code` values listed in the Contracts are four literals. Whether the function validates them is not stated. | S2-OI-14 |
| No timestamp or freshness input | The valuation functions take a quote with no age check. A freshness limit for valuation ticks is not approved; the 60-second limit (U-05) applies to the period-opening snapshot only. | S2-OI-13 |

### 5.3 Data contracts Session 2 would consume (all from Session 1, none yet designed or approved)
`Tick`, `Bar`, `ExecutionPrice`, `Position` (including remaining volume, provisional realized P&L, accumulated swap and commission), `Trade`, `Account`, `BrokerProfile`, `OrderSide`. Field names for several are OPEN (U-04, AMB-03, AMB-04). Session 2 must not invent them.

---

## 6. Decimal arithmetic and precision requirements

**VERIFIED rules:**
1. All prices, volumes and money are `decimal.Decimal`. No `float` anywhere (Contracts 1.2).
2. No intermediate quantization. Intermediate values keep "full available Decimal precision" (Math Spec 1.1, DEC-4-07).
3. One quantization only: USD 0.01, `ROUND_HALF_EVEN`, on the single net settlement of a completely closed trade (DEC-4-07).
4. Swap is accrued at full precision and never quantized daily. Equity is not quantized (no approval exists to quantize equity itself, Math Spec Eq. 12).
5. Volume is floored to the step by `ROUND_FLOOR` (Contracts section 2). That is sizing (Session 3). Accounting only validates the volume it receives.

**OPEN, not decided here:**
- **Decimal context precision (OI-06, S2-OI-08).** "Full available precision" has no number. Python's default context rounds results beyond 28 significant digits, so a chain of multiplications could round silently while the specification says no intermediate rounding is allowed. Which context (precision, traps, rounding) accounting uses, and whether it sets a local context or relies on the caller's, is an owner or reviewer decision. RECOMMENDATION: decide it once, before Session 1 writes its validators, and test it.
- **Equity persistence precision (AMB-09).**
- **Allocation remainder rule (S2-OI-15).**
- **Canonical text grammar location (OI-05).** Not Session 2 unless accounting parses strings (it should not; RECOMMENDATION).

**Quantization domain note (OBSERVATION):** `TC-DEC-008/009` use values such as 100.005 and 100.025. They test the one rounding step only. They say nothing about which function performs it (S2-OI-05).

---

## 7. Input validation and fail-closed behavior

All items below are either VERIFIED from the cited decision or marked RECOMMENDATION.

| Condition | Required behavior | Source |
|---|---|---|
| `float`, `bool`, NaN, infinity or wrong type in any numeric input | Typed error, no coercion | Contracts 1.2; Session 1 draft 5.2 (pattern is a recommendation there) |
| Negative modeled slippage | `InvalidSlippageError` (modeled path only) | Math Spec Eq. 1; U-12; `TC-PRC-007` |
| Missing slippage configuration | Fail closed, no silent zero | D2; P-16 |
| Bid-only quote or bar | `InvalidTwoSidedQuoteError` | Contracts section 5; `TC-REG-003` |
| Ask < Bid, price outside (0, 100000] | Typed error (Session 1 model) | Contracts 3.2 |
| Sell fill where slippage ≥ Bid | Reject (Bid must exceed slippage) | Math Spec Eq. 2 validity |
| Missing `contract_size`, point, or other broker value | Fail closed, no default | Architecture Rules 12 and 13; U-10.9 |
| Non-USD or UNKNOWN account currency without a conversion quote, or with a stale or unavailable one | Fail closed | Math Spec Eq. 5 |
| Swap with no established active schedule | Do not accrue, no guess | Math Spec Eq. 9; D11 A2 |
| Percentage or currency swap method | "Unsupported" | D11 / OD-7 |
| Non-zero commission with no schedule entry | Fail closed | P-07 item 4 (second-hand through the Session 1 draft) |
| Forced liquidation with unresolvable swap | Record unresolved marker, leave settlement unposted, never zero | P-03 |
| Partial-close amounts presented as a final settlement | Never; only one quantization at complete closure | DEC-4-07 |
| Unknown or missing value in equity | Never silently zero | P4 invariant; U-10.2 history |

Exception names are the catalog's. The hierarchy is OPEN (AMB-10).

---

## 8. Error handling and audit requirements

- **Errors are raised, never swallowed.** No broad `except`. No default substituted for a missing input (RECOMMENDATION, consistent with Session 1 section 5.5).
- **Audit flags that are specified:** the unresolved-swap marker (P-03); the correction as a separate visible adjustment keeping the original full-precision net in the journal (P-04); favorable actual execution flagged with expected and actual price kept separately (U-12, not assigned to a session). `TC-AMB-006` (stop-first flag) is Session 3.
- **Who writes the audit record:** core produces the data. The journal write, unique event IDs and idempotency belong to D7 and are outside Session 2. Core must not contradict them (same event ID with a different payload is an integrity failure, OD-9).
- **Audit-record field list (AMB-13)** is undecided, so Session 2 cannot define it.
- **No secrets, credentials or personal data** in model fields, error text or fixtures (RECOMMENDATION, consistent with Session 1).

---

## 9. Determinism and replay considerations

- Every accounting function is a pure function of its arguments. No clock, no randomness, no I/O, no global mutable state (RECOMMENDATION, consistent with Contracts 1.2 "deterministic mutator functions" and "zero ... replay loops").
- Same inputs and same Decimal context must give the same output. This makes the Decimal context decision (OI-06) a determinism issue as well as a precision issue.
- Identifiers derive from run ID, position ID and a per-position sequence number (P-07), never from time or random values. Simulated liquidation tickets follow the same rule (OD-10).
- Replay: core provides no replay loop (Phase 5). For recovery, the journal must be able to rebuild balance and equity by re-running the pure functions over recorded events. A replay of the same trade log must not double credit (`TC-REC-004`, Session 4, incomplete).
- Order of evaluation for several positions must not change the result for sums of exact Decimals. Floating-point-style order effects do not exist for exact addition, but any context rounding would reintroduce them (OI-06).
- Liquidation order across positions (D1: `entry_timestamp_ns`, then `position_id`) is Session 4.

---

## 10. Dependency and blocker matrix

Columns: **IND** independently designable. **S1** depends on Session 1 design. **OD** open owner decision. **BE** broker evidence. **ENV** environment. **X** DEC-4-06 (all rows).

| Component | IND | S1 | OD | BE | ENV | X | Open items it carries |
|---|:-:|:-:|:-:|:-:|:-:|:-:|---|
| A0 numeric guard | partly | yes | yes | no | tests need interpreter | yes | OI-05, OI-06 |
| A1 fill pricing | formula | yes (`Tick`, `ExecutionPrice`) | exception names, modeled/actual split | no | tests | yes | AMB-10, S2-OI-04 |
| A2 floating P&L | formula | yes (`Position`) | remaining-volume fields, currency handling | contract size value (E-02) | tests | yes | U-04, AMB-16, AMB-17, S2-OI-12 |
| A3 adverse bar P&L | formula | yes (`Bar`) | Bar mapping | contract size value | tests | yes | OI-04 |
| A4 gross realized | formula | yes (`Trade`) | `Trade` split | contract size value | tests | yes | AMB-03 |
| A5 commission | formula | yes | commission-bearing fills, leg split | E-05 | tests | yes | U-04, P-07 item 4 |
| A6 swap | shape only | yes | schedule data model, weekday attribution, Friday, rollover rule | E-02 (Point), E-04 | tzdata for non-UTC | yes | U-07, U-11, U-10.5C, AMB-06, AMB-07, OI-11 |
| A7 net settlement | yes | yes (`Trade`) | home and return type | no | tests | yes | AMB-03, S2-OI-05 |
| A8 partial close | policy approved | yes | representation, remainder rule | no | tests | yes | U-04, S2-OI-15 |
| A9 equity | formulas | yes (`Account`) | field names, persistence precision | swap and commission inputs | tests | yes | AMB-09, AMB-11, A16 |
| A10 balance rule | yes | yes | `AccountingEntry` assignment, posting shape | no | tests | yes | OI-07, S2-OI-05 |
| A11 unresolved swap, correction | policy approved | yes | marker representation | swap evidence | tests | yes | S2-OI-06 |
| A12 exceptions | no | yes | hierarchy | no | tests | yes | AMB-10, AMB-16 |

**Blocked by DEC-4-06:** every component, for code. No exception.
**Independently designable now (design text only):** the formulas in A1 to A5, A7, A9, A10. Even these cannot become code until DEC-4-06.
**Cannot be completed without owner decisions:** A6 (schedule model), A8 (representation), A10 (posting shape), A12 (hierarchy), and the interface gaps in 5.2.
**Cannot be completed without evidence:** the numeric inputs to A2 to A6 (contract size confirmation, `SYMBOL_POINT`, swap schedule, commission). Fixtures using them are conditional.

---

## 11. Approved decisions used (register references)

DEC-4-07 (one `ROUND_HALF_EVEN` to USD 0.01 on one net settlement per trade, approved 27 November 2026). D2 (adverse slippage, explicit units, never silently zero). P-16 (slippage configuration fails closed for simulated liquidation). U-12 Option A (verified favorable actual executions are accepted and flagged; modeled slippage stays adverse). U-10.1 (net P&L = gross − commission + signed swap). D8 (partial closes, proportional allocation). U-04 Option A and PC-EQUITY (provisional full-precision partial-close accounting; realized P&L enters economic equity immediately; cash provisional until complete closure). OD-1 (commission accrual timing). P-07 (identifier principles, completely closed means zero remaining volume, non-zero commission fails closed without a schedule entry). D11 and OD-7 (schedule data, points only, no hardcoded multipliers). D14 addendum A2, A6, A7. P-03 (unresolved swap marker, settlement stays unposted). P-04 (difference posting). U-13 (OHLC-only valuation, Bid Low and Ask High). U-14 and P-01 (HWM basis, referenced only as the consumer of equity outputs). U-15 and P-02 (ruin trigger uses Adverse Equity). U-10.9 (broker values are inputs, never hardcoded). The P4 accounting invariant (Economic and Adverse Equity formulas). Architecture Rules 12 and 13 and the module table (line 58). D15 and P-09 (adapters and persistence outside core). D7 (journal outside core). OD-10 (deterministic simulated ticket reference).

Provenance caveat carried forward (AMB-05): many of these are approved in conversation with no signed artifact in the repository.

Items cited second-hand (through the Math Spec, Contracts, catalog or Session 1 draft) and not re-read in the register: P4 invariant item numbers, P-07 item 4, OD-10, D14 A2/A6/A7 text. Verify before relying on a number.

---

## 12. Open issues carried forward and newly discovered

### 12.1 Session 1 items carried forward unchanged (all remain OPEN; none resolved or re-ranked)

**OI-01 to OI-11 (Session 1 draft, section 12.2), with relevance to Session 2:**
| ID | Short text | Session 2 relevance |
|---|---|---|
| OI-01 | Volume bounds hardcoded in documents vs profile fields | Accounting validates volume it receives; bound source unknown |
| OI-02 | `Order` stop-loss invariant refers to a non-field | Low |
| OI-03 | `SessionInterval` and `is_trading_open()` undefined | Indirect: schedule model for swap (A6) |
| OI-04 | `CanonicalTick`/`CanonicalBar` to core mapping undefined | High: accounting consumes `Tick` and `Bar` |
| OI-05 | Where the canonical decimal grammar lives | Low unless accounting parses text |
| OI-06 | Decimal context precision unspecified | **High** (section 6) **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-07 | `RiskSnapshot` and `AccountingEntry` have no session | **High** for A10 **[I-3 (approved for recording, 30 November 2026): Session 2's posting output and `AccountingEntry` are separate types; Session 2 owns the domain definition and accounting semantics of `AccountingEntry`; the separate persistence session owns mapping it to journal events and persistence and does not define the type; `RiskSnapshot` is assigned to Session 4 only if distinct from `RiskAssessment`, and that reconciliation is unresolved and OPEN (S4-OI-02). R1-D6a applies; no field, default, identifier, schema or storage detail is authorized. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. `OI-07` stays OPEN.]** |
| OI-08 | `AuditEvent.details` dict is mutable | Low |
| OI-09 | Package exports and structure | Low |
| OI-10 | `liquidation_status` literal set predates A3 | Low (Session 4), affects `Position` |
| OI-11 | Timestamp type allows 0, `Tick` requires > 0 | Medium: rollover timestamps |

**AMB-01 to AMB-18 (`PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`), with relevance to Session 2:**
| ID | Relevance |
|---|---|
| AMB-01 (G4 evidence lists differ) | Gate for any Session 2 start |
| AMB-02 (E-01/E-02 mean two things) | Reference hygiene: always name the document |
| AMB-03 (`Trade` split vs P-07) | **High**: return type of `calculate_realized_trade` and A7 **[I-2 (approved for recording, 30 November 2026): a fill/execution record and a completed-trade settlement record are separate domain concepts; Session 2 owns their accounting semantics and the domain-level settlement posting output; a dedicated pure settlement function belongs in `goldquant.core.accounting`; balance posting is a separate operation; the persistence session maps approved Session 2 outputs and implements persistence without redefining semantics. No field, identifier, event schema, idempotency rule, storage detail or default is authorized; no precision value is selected (partial I-1 applies). See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`. `AMB-03` RESOLVED; `S2-OI-02` and `S2-OI-05` stay OPEN (partly addressed).]** **[I-2 clarification (approved for recording, 30 November 2026): the completed-trade settlement record IS the domain-level settlement posting output, not a second value derived from another settlement-output type; the pure settlement operation produces it; `AccountingEntry` stays a separate type under I-3 (Session 2 owns its domain definition and semantics) and is the journal-facing accounting entry derived from the approved settlement output; the persistence session maps `AccountingEntry` to the finalized journal interface and persists it without redefining settlement semantics; the individual fill record stays separate from the settlement record. No field, signature, return-type detail, identifier, event schema, idempotency rule or storage detail is authorized. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A. No status changed by this clarification.]** |
| AMB-04 (state names) | Low for Session 2; affects `Position` literals |
| AMB-05 (provenance) | All approved decisions |
| AMB-06 (session and rollover times disagree) | **High** for A6, `TC-FEE-003/004/009` |
| AMB-07 (Friday multiplier) | `TC-FEE-008` blocked |
| AMB-08 (test count 105/109/119/138) | Pass criterion for the gate is ambiguous |
| AMB-09 (equity persistence precision) | A9 output, `TC-REC-005` |
| AMB-10 (exception hierarchy) | **High**: every Session 2 error |
| AMB-11 ("Total Equity" wording, A16) | A9 uses Adverse Equity per P-02; A16 not applied |
| AMB-12 (tick size 0.01 vs 0.001) | Low: swap uses Point, not tick size; Point is also unretrieved |
| AMB-13 (audit-record fields) | Audit design in section 8 |
| AMB-14 (drafts not owner approved) | All Session 2 specs are drafts |
| AMB-15 (Runbook graph incomplete) | Dependencies in section 10 are this blueprint's reading |
| AMB-16 (unsupported currency error type) | A2 currency handling, A12 |
| AMB-17 (currency wording) | Annotated; whether `"UNKNOWN"` stays valid is open |
| AMB-18 (G5 status) | G5 NOT SATISFIED |

Other existing OPEN items carried (named in the Session 1 draft, not re-verified): A16; E-01 to E-06; `TC-LIQ-007`; interpreter and installation decision; the 19 proposed tests; route for new golden vectors; the stale D14 section 4 statement.

### 12.2 New issues found while preparing this blueprint (all OPEN, none resolved)
| ID | Issue | Where found |
|---|---|---|
| S2-OI-01 | `TC-DEC-008..010` are assigned to Session 2 only by a proposal in a correction note. The Runbook's Session 2 acceptance list omits them. | Runbook above section 3 and section 3.2 **[Closure sprint, 30 November 2026: `S2-OI-01` RESOLVED (TC-DEC-008..010 assigned, Runbook 3.2 amended). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S2-OI-02 | The scope names capabilities with no function: equity, partial close, commission accrual, net settlement, balance update. `accrue_daily_swap` has no draft signature. Contracts 4.1 lists four functions and the Runbook lists five. | Runbook 3.2; Contracts 4.1 **[I-2 (approved for recording, 30 November 2026): a fill/execution record and a completed-trade settlement record are separate domain concepts; Session 2 owns their accounting semantics and the domain-level settlement posting output; a dedicated pure settlement function belongs in `goldquant.core.accounting`; balance posting is a separate operation; the persistence session maps approved Session 2 outputs and implements persistence without redefining semantics. No field, identifier, event schema, idempotency rule, storage detail or default is authorized; no precision value is selected (partial I-1 applies). See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`. `AMB-03` RESOLVED; `S2-OI-02` and `S2-OI-05` stay OPEN (partly addressed).]** |
| S2-OI-03 | `TC-ADV-003` needs ruin-floor breach detection (Session 4, `risk.py`) but sits in the Session 2 acceptance range. | Runbook 3.2 and 3.4; catalog Category 10 **[Closure sprint, 30 November 2026: `S2-OI-03` RESOLVED (TC-ADV-003 assigned to Session 4). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S2-OI-04 | The Runbook title says "Adverse Execution" while D2 says Phase 4 records actual execution and Phase 5 applies slippage. The modeled path (Session 2 computes from a supplied slippage) and the actual-execution path (U-12 flags and fields) are not assigned to any session. | Runbook 3.2; register D2, U-12 |
| S2-OI-05 | No function is named for net settlement, quantization or balance posting. Where the single `ROUND_HALF_EVEN` happens and how "posting" is expressed without I/O is undefined. Ties to the `Trade` split. | Runbook 3.2; Contracts 3.6, 3.8C **[I-2 (approved for recording, 30 November 2026): a fill/execution record and a completed-trade settlement record are separate domain concepts; Session 2 owns their accounting semantics and the domain-level settlement posting output; a dedicated pure settlement function belongs in `goldquant.core.accounting`; balance posting is a separate operation; the persistence session maps approved Session 2 outputs and implements persistence without redefining semantics. No field, identifier, event schema, idempotency rule, storage detail or default is authorized; no precision value is selected (partial I-1 applies). See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`. `AMB-03` RESOLVED; `S2-OI-02` and `S2-OI-05` stay OPEN (partly addressed).]** **[I-2 clarification (approved for recording, 30 November 2026): the completed-trade settlement record IS the domain-level settlement posting output, not a second value derived from another settlement-output type; the pure settlement operation produces it; `AccountingEntry` stays a separate type under I-3 (Session 2 owns its domain definition and semantics) and is the journal-facing accounting entry derived from the approved settlement output; the persistence session maps `AccountingEntry` to the finalized journal interface and persists it without redefining settlement semantics; the individual fill record stays separate from the settlement record. No field, signature, return-type detail, identifier, event schema, idempotency rule or storage detail is authorized. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A. No status changed by this clarification.]** |
| S2-OI-06 | P-03 (unresolved swap marker) and P-04 (difference posting) are approved but have no function, field or test. The catalog notes a "new proposed vector for P-03" that is not in the proposed list. | register P-03, P-04; catalog section 3A |
| S2-OI-07 | Equation 3 is numerically Equation 2, and Equation 4 is Equation 1. How a caller states "closing a long" or "closing a short" to `calculate_fill_price` is undefined. | Math Spec Eq. 1 to 4; Contracts 4.1 |
| S2-OI-08 | Decimal context behavior (precision, traps, rounding, local vs caller context) is undefined and bears on both "no intermediate rounding" and determinism. Same root as OI-06, with a Session 2 consequence. | Math Spec 1.1; OI-06 **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| S2-OI-09 | `TC-DEC-010` ("1,000 fractional ticks") states neither the tick values nor the expected sum. | catalog; fixture sheet DEC-010 |
| S2-OI-10 | `TC-PRC-007`, `TC-PRC-008`, `TC-PNL-009`, `TC-PNL-010`, `TC-FEE-007`, `TC-ADV-003/004/005` have no complete inputs or expected values in the catalog (fixture sheet: INCOMPLETE). | fixture sheet sections 3, 4, 5, 8 |
| S2-OI-11 | No aggregation function exists for several positions (`TC-PNL-009`, `TC-ADV-004`, equity). | catalog; Contracts 4.1 |
| S2-OI-12 | None of the draft signatures takes a conversion rate. Behavior for `account_currency == "UNKNOWN"` or non-USD is described in the Math Spec but not in any interface. The accepted profile currency set is tied to AMB-16. | Math Spec Eq. 5; Contracts 4.1 |
| S2-OI-13 | No freshness or age rule is approved for the quote used in floating or adverse valuation. The 60-second limit covers the period-opening snapshot only. | Math Spec Eq. 14, 15 text |
| S2-OI-14 | `calculate_realized_trade(..., reason: str)` accepts any string, while `Trade.reason_code` lists four values. | Contracts 3.6, 4.1 |
| S2-OI-15 | Proportional allocation with exact reconciliation has no stated remainder rule for non-terminating ratios (for example 0.01 of 0.03 lots). | register U-04; Math Spec Eq. 10 **[Closure sprint, 30 November 2026: `S2-OI-15` RESOLVED (residue-to-final-allocation rule). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S2-OI-16 | The Runbook says Session 2 depends on DEC-4-02 (commission scope) in its original graph. Register U-10.10 lists DEC-4-02 and DEC-4-03 as unresolved. Whether DEC-4-02 still gates Session 2 beyond the commission-bearing-fill evidence is not clear to this blueprint. | Runbook graph; register U-10.8, U-10.10 **[30 November 2026: owner decision A-2 recorded (`docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A2.md`). The issue stays OPEN until its full acceptance conditions are verified.]** **[Closure sprint, 30 November 2026: `S2-OI-16` RESOLVED (A-2 and M2-3 verified). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |

---

## 13. Test mapping and proposed coverage

No test was run and no expected value is invented here. "Stated" means the catalog gives the expected behavior. It does not mean the test is approved. Status labels come from the fixture sheet (COMPLETE, HYPOTHETICAL, INCOMPLETE, BLOCKED), which counts tests on 30 November 2026.

### 13.1 Existing Runbook Session 2 acceptance tests mapped to components
| Tests | Component | Fixture status | Blockers |
|---|---|---|---|
| `TC-PRC-001..006` | A1 | COMPLETE | `Tick`, `ExecutionPrice` design (S1) |
| `TC-PRC-007` | A1 | INCOMPLETE (negative value not stated) | `InvalidSlippageError` name (AMB-10) |
| `TC-PRC-008` | A1 | INCOMPLETE (quote and slippage not stated) | none beyond fixtures |
| `TC-PNL-001..004` | A2 | COMPLETE | `Position` design |
| `TC-PNL-005..008` | A4 | COMPLETE | `Trade` return type (AMB-03) |
| `TC-PNL-009` | A2 plus aggregation | INCOMPLETE | aggregation function (S2-OI-11) |
| `TC-PNL-010` | A4 | INCOMPLETE | price value not stated |
| `TC-FEE-001` | A5 | COMPLETE (zero commission, Standard Demo only) | none |
| `TC-FEE-002` | A5 | HYPOTHETICAL (3.50 per lot is not evidenced) | E-05 for real values |
| `TC-FEE-003..005` | A6 | HYPOTHETICAL, conditional on Point 0.001, swap points, Wednesday multiplier | E-02, E-04, AMB-06 |
| `TC-FEE-006` | A7 | HYPOTHETICAL (swap from FEE-004) | swap evidence; settlement function (S2-OI-05) |
| `TC-FEE-007` | A7, A10 | INCOMPLETE (no numbers) | settlement and posting shape |
| `TC-FEE-008` | A6 | **BLOCKED** (Friday) | AMB-07, E-04. Not in scope for passing. |
| `TC-FEE-009` | A6 | HYPOTHETICAL | schedule entry and rollover time |
| `TC-ADV-001/002` | A3 | HYPOTHETICAL volume (1.0 lot assumption added in the catalog) | none beyond S1 |
| `TC-ADV-003` | A3 plus Session 4 risk | INCOMPLETE | Session 4 scope (S2-OI-03) |
| `TC-ADV-004/005` | A3, A9 | INCOMPLETE | aggregation (S2-OI-11) |
| `TC-ADV-006` | A9 | COMPLETE (no open positions, adverse equity equals balance) | `Account` design |

### 13.2 Proposed Session 2 assignments already in the catalog (not counted as new)
| Tests | Component | Status |
|---|---|---|
| `TC-DEC-008` | A7 | COMPLETE, arithmetic checked in the fixture sheet. Assignment NOT APPROVED (S2-OI-01). |
| `TC-DEC-009` | A7 | COMPLETE, checked. Assignment NOT APPROVED. |
| `TC-DEC-010` | A0, A2, A9 | INCOMPLETE (S2-OI-09). Assignment NOT APPROVED. |

### 13.3 The 19 proposed additions that touch Session 2 (catalog section 4, **NOT APPROVED**)
`TC-PCL-001..004` (A8), `TC-COM-001/002` (A5), `TC-EQ-001/002` (A9). Eight tests. `TC-EQ-001/002` hold hypothetical fixtures (Economic 10206.0622 and Adverse 10156.0622 are stated in the catalog and the fixture sheet marks them checked). `TC-COM-001` uses the non-evidenced 3.50 figure. The other eleven proposals (`TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM`) belong to Sessions 3 and 4 or to persistence and are not mapped here.

### 13.4 Missing coverage — all NOT APPROVED, no expected values invented
Each line is a scenario to be specified. Where the answer follows directly from an approved formula, the owner or reviewer should state the value. This blueprint does not.

**Boundary cases**
- Price exactly 100000 and just above; price just above zero; Ask equal to Bid (zero spread).
- Sell fill where slippage equals Bid (rejected by Eq. 2 validity) and just below it.
- Volume at 0.01, 200.00 and just outside; zero open volume; remaining volume exactly zero (completely closed) versus a tiny positive remainder.
- Slippage of zero versus the smallest positive value.
- Swap points of zero for both sides; day multiplier of 1 and the schedule's other values.
- Timestamp 0, 1 and 2^63−1 for rollover logic (OI-11).

**Decimal and rounding cases**
- Net settlement exactly on a half cent for even and odd preceding digits, positive and negative (extends DEC-008/009).
- Raw net of exactly zero and of negative zero.
- Two partial closes each raw +0.005 with a net of +0.010 (the register illustration, `TC-PCL-001`); three partial closes with a non-terminating volume ratio (S2-OI-15).
- Chains of multiplications that exceed 28 significant digits to expose context rounding (OI-06, S2-OI-08).
- Decimal inputs with different exponents but equal values (for example `2650.4` and `2650.400`).
- Result of equity computation with 1,000 or more terms (completes `TC-DEC-010`).

**Invalid input cases**
- `float`, `bool`, `str`, `None`, NaN, infinity, negative zero for every numeric argument of every function.
- Negative volume, zero volume, volume with a quantization error.
- Bid-only quote and bid-only bar (also `TC-REG-003`).
- Long position passed to a short-only formula path and the reverse.
- Position with remaining volume greater than original volume.
- Missing contract size, point or conversion rate; non-USD currency without a rate; `"UNKNOWN"` currency.
- Swap schedule absent, malformed or not yet effective at the rollover instant; unsupported swap method.
- Non-zero commission without a schedule entry.
- `reason` string outside the permitted set (S2-OI-14).

**Failure and recovery cases**
- Forced closure with unresolvable swap: marker recorded, settlement unposted, equity does not treat the swap as zero (P-03).
- A7 correction: difference between a previously posted net and the corrected net, positive, negative and zero (P-04).
- Partial failure midway through a multi-fill close leaves no half-posted state (behavior depends on S2-OI-05).
- Re-running the same settlement does not double credit (idempotency, ties to D7 and `TC-REC-004`).

**Determinism and replay cases**
- Same inputs and same context twice give identical outputs.
- Different evaluation order of several positions gives identical equity.
- Replaying a recorded sequence of fills, partial closes and accruals rebuilds the same balance and equity, with no dependence on wall-clock time.
- Output independent of any ambient Decimal context change by the caller (depends on OI-06).

**Regression scenarios**
- A static check that `accounting.py` imports only the standard library and contains no `float` use.
- The repository security scan still passes on the new files.
- Frozen Phase 1 to 3B suites still pass before and after (separate test authorization, per the Session 1 draft).
- Frozen files unchanged by hash (design baseline, D14 addendum, golden-vector file, Phase 3B sources).
- `TC-REG-001/002` need an adapter and are not Session 2. `TC-REG-003` is.

---

## 14. Proposed implementation sequence (every step blocked by DEC-4-06)

Nothing below may start without DEC-4-06, a written scope naming files and interpreter, and the owner decisions noted. A failed checkpoint stops the sequence. **This sequence assumes Session 1 has been authorized, implemented and verified first.**

### 14.1 Work that can be designed now (independent of Session 1 and other open decisions, design text only)
- Formula specifications and worked examples for A1, A2, A3, A4, A5, A7 and A9 (all already in the Math Spec).
- The validation tables in section 7.
- The test-coverage lists in section 13.

### 14.2 Work blocked, and by what
- A6 swap: owner schedule data model and evidence E-02 and E-04.
- A8 partial close, A10 posting and A11 marker: owner decisions on representation and the `Trade` split (AMB-03) and on S2-OI-05, S2-OI-06, S2-OI-15.
- Any interface with `Position`, `Trade` or `Account`: Session 1 design completion.
- Any error type: AMB-10, AMB-16.

### 14.3 Ordered sequence
| Step | Work | Needs before it | Checkpoint (evidence to produce) | Failure containment and rollback |
|---|---|---|---|---|
| 0 | Preconditions: DEC-4-06 with scope, interpreter and files named; Session 1 verified; owner answers on S2-OI-01 to S2-OI-06, S2-OI-08, S2-OI-12 | owner | written authorization; list of resolved items | nothing created yet |
| 1 | Baseline: record hashes of frozen files; run frozen suites (separate test authorization) | step 0 | stored run log with interpreter path, Python version, tool versions, time (D10 recording rule) | stop on any failure; nothing to roll back |
| 2 | Decimal context and exceptions: fix the context rule; confirm Session 1 exception module covers Session 2 names | OI-06, AMB-10, AMB-16 | context rule recorded; each exception constructible | only Session 1 files touched, by Session 1 rules |
| 3 | A0 guard and A1 `calculate_fill_price` | steps 1 and 2; S2-OI-07 | `TC-PRC-001..008` once fixtures are complete | new file `accounting.py` only; rollback = delete it |
| 4 | A2 and A3 `calculate_unrealized_pnl`, `calculate_adverse_bar_pnl` | step 3; `Position`, `Bar` design; S2-OI-12 | `TC-PNL-001..004`, `TC-ADV-001/002` | same file; revert by deleting new functions and their tests |
| 5 | A4 gross realized and A7 settlement (one quantization) | AMB-03, S2-OI-05; step 4 | `TC-PNL-005..008`, `TC-PNL-010`, `TC-DEC-008/009` (if assigned), `TC-FEE-006` (hypothetical) | same |
| 6 | A5 commission | OD-1 evidence handling, U-04 | `TC-FEE-001/002`, proposed `TC-COM` (if approved) | same |
| 7 | A8 partial-close accounting | S2-OI-15, field names | proposed `TC-PCL` (if approved) | same |
| 8 | A9 equity and A10 balance rule | AMB-09, OI-07, S2-OI-11 | `TC-ADV-004..006`, `TC-PNL-009`, `TC-FEE-007`, `TC-DEC-010` (if assigned), proposed `TC-EQ` (if approved) | same |
| 9 | A6 swap (last) | E-02, E-04, schedule model, U-10.5C | `TC-FEE-003..005`, `TC-FEE-009` stay conditional, `TC-FEE-008` stays BLOCKED | same; without evidence this step stays schema-only and fail-closed |
| 10 | A11 unresolved swap and correction | S2-OI-06 | proposed vectors, once approved | same |
| 11 | Session 2 verification | all above | all owner-approved Session 2 tests pass with a stored run log; import and `float` guard; security scan; frozen hashes unchanged; frozen suites show no regression; completion report stating what was not verified | |

**Integration checkpoints:** after step 4 (valuation works against Session 1 types), after step 5 (settlement reconciles with `TC-DEC-008/009`), after step 8 (equity formulas agree with `TC-EQ` fixtures). Session 4 integration (period loss, HWM, ruin floor) happens only after Session 2 verification; Session 2 must not implement it.

**Containment (RECOMMENDATION):** all new files live only under `src/goldquant/core/` and `tests/unit/core/`. No frozen file, baseline file, dependency file or environment setting is edited. Rollback of Session 2 is deleting `accounting.py` and `test_accounting.py` (if they were created), because nothing else would be changed. If Session 1 files must change to fit Session 2, that is a separate authorization. Commit or tag points are the owner's decision and are not part of this plan.

---

## 15. Acceptance criteria and evidence for a future Session 2 completion

None is satisfied now. They describe what would have to be shown:
1. A written owner authorization naming Session 2, the interpreter, the permitted files and the resolved items from section 12.2.
2. Session 1 verified first (its own evidence per its blueprint section 10).
3. Only the planned files were created; no frozen file, baseline file or dependency file changed (hash comparison).
4. `accounting.py` imports only the standard library, uses no `float`, and has no I/O (static check output).
5. All Session 2 tests the owner approved pass, with a stored run log (interpreter path, Python version, tool versions, time). No test is reported passed without such a log.
6. Conditional tests (`TC-FEE-003..006`, `TC-FEE-009`, any other using unretrieved `SYMBOL_POINT`, unconfirmed schedule or hypothetical commission) are reported as conditional with the evidence IDs they wait for. `TC-FEE-008` is reported BLOCKED.
7. The proposed tests (`TC-DEC-008..010` assignment, `TC-PCL`, `TC-COM`, `TC-EQ` and section 13.4) are reported as approved or not approved. None is counted as passed before approval.
8. The security scan and the frozen Phase 1 to 3B suites show no regression (separate test authorization).
9. Every open item in section 12 is either closed by a recorded owner decision or listed as still open in the completion report.
10. A completion report that states what was not verified.

---

## 16. Blockers and prerequisites summary

- **Absolute:** DEC-4-06 NOT AUTHORIZED. G2, G4 and G5 not satisfied (as recorded in the Session 1 draft).
- **Session 1:** Session 2 depends on Session 1 in the Runbook. Session 1 is itself a draft with open decisions (C1, C8 and parts of C6, C7, C9, C10).
- **Owner decisions needed for a complete Session 2 design:** S2-OI-01 to S2-OI-08, S2-OI-11 to S2-OI-16; AMB-03, AMB-09, AMB-10, AMB-16; OI-06, OI-07; the schedule data model (U-07, U-11); the representation items in U-04.
- **Evidence:** E-02 (contract size confirmation, `SYMBOL_POINT`, digits), E-04 (swap schedule, rollover, weekday multipliers, Friday), E-05 (commission). Session 2 needs none of them for formula design, but swap and commission fixtures stay conditional without them.
- **Environment:** an interpreter with pytest, and tzdata for any non-UTC behavior. Per the Session 1 draft the `.venv` lacks both and the system interpreter has both. No selection is made here.
- **Tests:** several Session 2 tests have incomplete fixtures (13.1). Values need owner or reviewer sign-off. None is invented here.

---

## 17. What this document does not do

It does not authorize or begin implementation, create source or test files, run tests, install anything, change the environment, run Git commands, apply A16, authorize DEC-4-06, resolve or close any OPEN item, change any gate, edit any frozen artifact, design baseline or D14 addendum, or reorganize any canonical document. It does not invent a requirement, fixture value, broker value or expected result. Where a design choice is needed and no approved decision makes it, the choice is left open and named.
