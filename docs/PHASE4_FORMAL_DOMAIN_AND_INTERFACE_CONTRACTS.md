# GoldQuant v2.0 — Phase 4: Formal Domain and Interface Contracts Specification

- **Document Path**: `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: `goldquant.core` (Domain Models, Sizing, Accounting & Invariant Contracts)
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Governing Baselines Preserved**:
  - `docs/PROJECT_CHARTER.md` (Mission, Restrictions, Locked Parameters)
  - `docs/ARCHITECTURE.md` (§1–§8: Axioms, Unidirectional Layering, Accounting Conventions)
  - `docs/PROJECT_STATE.md` (Phase 3B: OWNER ACCEPTED; Phase 4 Design: OWNER APPROVED; Implementation: NOT AUTHORIZED). **[CORRECTED]** The Phase 3B test gate did not pass (69 tests: 66 passed, 1 skipped, 2 failed) and the Phase 3B freeze is local only (register §7, §8). **[Current status, Batch F (2026-11-30): the text above is the dated 27 November record and is kept as history. The authorized full run of 30 November 2026 gave 68 passed, 1 skipped, 0 failed (`docs/evidence/PHASE3B_FULL_GATE_20261130.txt`), and the owner accepted it as satisfying G3. G3 is MET. The cause of the 27 November failures remains unproven. The skipped test is the symlink test, skipped for a host privilege limitation, not a failure.]**
  - `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` (Approved 2026-11-27)
  - `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (Approved 2026-11-27)
  - `docs/PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md` (DEC-3B-08, DEC-3B-16)
- **Correction Notice (Batch 2 documentation alignment)**: This draft was aligned with `docs/PHASE4_DECISION_REGISTER.md` (the policy source). Corrected passages are marked **[CORRECTED]**. Requirements that depend on an unresolved decision are marked **OPEN** with the register entry. The field names below that already existed in this draft are kept. **Where a corrected rule needs a concept that has no field here (for example provisional realized P&L), the concept is named and its field name and representation are left OPEN.** No field name, interface, broker value, threshold or commission amount was invented. The document remains a DRAFT and authorizes no implementation. DEC-4-06 remains NOT AUTHORIZED. Broker-profile values shown as `Decimal(...)` are **profile data inputs, not approved constants and not authorization to hardcode**.
- **[R1-D6a, approved for documentation recording, 30 November 2026: model evolution.]** Changes to the models in this document are **governed and additive**. There are **no silent defaults** (a default that fills in a missing value is itself a governed change) and **no unapproved breaking changes**. Every addition or incompatible change is documented and governed before implementation. This does **not** freeze the current field list: the fields marked OPEN stay unresolved. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.

---

## 1. Scope & Architectural Boundaries

### 1.1 Package Scope
This document defines the formal, typed domain objects, invariants, serialization contracts, lifecycle transitions, and interfaces for `goldquant.core`.

### 1.2 Strict Invariants

> **[I-1, recorded 30 November 2026 (PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]**
1. **Standard Library Only (`ARCHITECTURE.md` §3)**:
   - `goldquant.core` must import **exclusively from the Python Standard Library** (`dataclasses`, `decimal`, `typing`, `enum`, `math`, `datetime`, `json`, `uuid`, etc.).
   - Zero imports from third-party packages (e.g. `pydantic`, `numpy`, `pandas`) or sibling `goldquant.*` packages (`goldquant.data`, `goldquant.engine`, `goldquant.execution`).
2. **Exclusion of Phase 5 Scope**:
   - `goldquant.core` defines data models, mathematical evaluators, sizing rules, and risk limit checks.
   - It contains **zero event queues, zero time-replay loops, zero historical backtest harnesses, and zero order-matching loops** (strictly reserved for Phase 5: `goldquant.engine`).
3. **Immutability & Determinism**:
   - All primitive value models are immutable (`frozen=True`) or state-controlled through deterministic mutator functions.
   - Floating-point types (`float`) are **strictly prohibited** in all domain models and interfaces. All prices, volumes, and monetary values are `decimal.Decimal`.
   - All timestamps are UTC nanoseconds since Unix epoch (`int`).

---

## 2. Dimensional & Type Distinctions

To prevent unit conflation and dimensional calculation defects, all domain properties are bound to explicit physical/financial units:

| Dimension / Category | Representation | Primary Unit | Allowed Range | Precision / Quantization Rule |
|---|---|:---:|:---:|---|
| **Market Price** | `Decimal` | USD / oz | $(0, 100000]$ | Digits = 3 (e.g. `2650.123`). Scale $\le 5$. Canonical grammar. |
| **Point** | `Decimal` | Price unit | $(0, 1.0]$ | **[CORRECTED]** Broker-reported value (`SYMBOL_POINT`, not yet retrieved, OPEN, register U-10.9). The relation $10^{-\text{digits}}$ is a consistency check against the profile, not a rule that sets Point. |
| **Trade Tick Size** | `Decimal` | Price unit | $(0, 1.0]$ | Minimum price fluctuation on broker server. |
| **Tick Value** | `Decimal` | Profit Currency / lot / tick | $(0, \infty)$ | Value of 1 tick movement for 1.0 standard lot. |
| **Volume / Lot Size** | `Decimal` | Lots (100 oz/lot) | $[0.01, 200.00]$ | Quantized to `volume_step = 0.01` via `ROUND_FLOOR`. |
| **Contract Units** | `Decimal` | Ounces (XAU) | $(0, \infty)$ | Invariant: $\text{Lots} \times \text{Contract Size}$ (e.g. 1.0 lot = 100 oz). |
| **Account Currency** | `str` | Currency Code | Unverified (`"USD"` required for direct accounting; if non-USD, conversion required) | Must match deposit currency of trading account. If UNKNOWN or non-USD, currency conversion is required. **[Batch G annotation (2026-11-30): for the Standard Demo profile the USD deposit currency is an owner-confirmed observation (GAP-03; `docs/PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md` section 12.2 and `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md`), and the MT5 specification reading shows USD. It is not generalized to other accounts. The invariant `account_currency in ("USD", "UNKNOWN")` below is unchanged.]** |
| **Profit Currency** | `str` | Currency Code | `"USD"` | Owner-supplied MT5 specification (not independently verified; stored evidence is OPEN). |
| **Margin Currency** | `str` | Currency Code | `"XAU"` | Owner-supplied MT5 specification (not independently verified; stored evidence is OPEN). |
| **Monetary Amounts** | `Decimal` | USD | $(-\infty, \infty)$ | Balance, Equity, P&L. Intermediate calculations retain full available Decimal precision without premature quantization. Quantized to cents (`0.01 USD`) strictly at final ledger-posting boundary via owner-approved `ROUND_HALF_EVEN` (DEC-4-07). |
| **Percentage** | `Decimal` | Fraction of 1.0 | $[0.0, 1.0]$ | e.g. 1% risk = `Decimal("0.01")`. |
| **Timestamp** | `int` | Nanoseconds UTC | $[0, 2^{63}-1]$ | Monotonic, non-negative integer. |

---

## 3. Formal Domain Model Specifications

> **[S-3, 30 November 2026: Session 1 may be accepted with the OPEN-marked field concepts below deferred. Session 1 acceptance covers only fields approved at the time; deferred concepts are added later by governed additive changes (R1-D6a: no silent defaults, no unapproved breaking changes). Hosting of new shared dataclasses is decided separately. See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`.]**

### 3.1 `BrokerProfile`
Immutable representation of the broker execution environment, contract specifications, and session schedules.

- **Purpose**: Injects authoritative broker specifications into sizing, accounting, and order validation routines without hardcoding or assumption leakage.
- **Fields**:
  - `symbol: str`: Target symbol (`"XAUUSDm"`).
  - `account_currency: str`: Deposit/settlement currency (**UNRESOLVED / UNKNOWN**: MT5 symbol spec confirms Profit=USD and Margin=XAU, but deposit currency of trading account is not verified. Default research profile expects `"USD"`; if non-USD, conversion quotes required). **[Batch G annotation (2026-11-30): for the Standard Demo profile the USD deposit currency is an owner-confirmed observation (GAP-03; `docs/PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md` section 12.2 and `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md`), and the MT5 specification reading shows USD. It is not generalized to other accounts. The invariant `account_currency in ("USD", "UNKNOWN")` below is unchanged.]**
  - `profit_currency: str`: Instrument profit currency (`"USD"`).
  - `margin_currency: str`: Instrument margin currency (`"XAU"`).
  - `contract_size: Decimal`: Contract multiplier in ounces per lot (`Decimal("100")`).
  - `digits: int`: Price decimal digits (`3`).
  - `point: Decimal`: Point size in price units. **[CORRECTED]** The value `0.001` is **not broker-verified**: `SYMBOL_POINT` has not been retrieved from MT5, and the earlier Exness Support confirmation has no artifact in the repository. **OPEN (register U-10.9, DEC-4-01)**. Must not be hardcoded.
  - `trade_tick_size: Decimal`: Minimum discrete quote increment. **[CORRECTED]** The earlier `Decimal("0.01")` "verified by Exness Support" claim is unsupported (register REG-STALE-01). MT5 reported `SYMBOL_TRADE_TICK_SIZE = 0.001` for `XAUUSDm` on `Exness-MT5Trial6`. That is owner-provided platform evidence, not independent Exness confirmation, and the published pip size of 0.01 is not necessarily the tick size. The value is **OPEN (register U-10.9, DEC-4-01)** and must not be hardcoded (`ARCHITECTURE.md` Rules 12 and 13).
  - `tick_value: Optional[Decimal]`: Tick value in profit currency per lot. **[CORRECTED]** Whether it varies with position is **not established** (the earlier Support statement has no artifact in the repository, and one MT5 reading of 0.10 USD does not settle it). Its volume basis is unconfirmed. Must not be hardcoded. **OPEN (register U-10.9)**.
  - `min_volume: Decimal`: Minimum order volume (`Decimal("0.01")`).
  - `max_volume: Decimal`: Maximum order volume (`Decimal("200.00")`).
  - `volume_step: Decimal`: Lot increment step (`Decimal("0.01")`).
  - `spread_mode: str`: Spread type (`"FLOATING"`).
  - `profit_calc_mode: str`: Calculation mode (`"FOREX"`).
  - `commission_per_lot_round_turn: Decimal`: Round-turn fee per lot (Standard Demo: `Decimal("0.00")`).
  - `swap_calc_mode: str`: Swap calculation mode (`"POINTS"`).
  - `swap_long_points: Decimal`: Long swap points per day (`Decimal("-437.8")`).
  - `swap_short_points: Decimal`: Short swap points per day (`Decimal("0.0")`).
  - `triple_swap_day: int`: Midweek triple swap day (`2` for Wednesday; 0=Mon, 6=Sun). **[CORRECTED — register D11, U-10.5]** Weekday multipliers are schedule/profile data outside the core engine, never hardcoded. Wednesday = 3 is owner-provided Standard Demo profile information (no independent broker confirmation). The Friday value and weekend and holiday handling are **OPEN (register U-10.5 part C)**. This field must not be read as a core constant.
  - `swap_rollover_summer_utc: str`: Summer rollover time in UTC (`"21:00"`). **[CORRECTED]** Reported, not verified: the Exness written confirmation is not in the repository. **OPEN (register U-10.4, §7)**.
  - `swap_rollover_winter_utc: str`: Winter rollover time in UTC (`"22:00"`). **[CORRECTED]** Reported, not verified. **OPEN (register U-10.4, §7)**.
  - `active_swap_rollover_utc: Optional[str]`: Currently active seasonal rollover schedule (`"21:00"` or `"22:00"`). An authoritative mechanism for automatic calendar DST detection is not established by Exness evidence (exact transition dates were not supplied). Therefore, the active rollover must be explicitly supplied via configuration/profile. If `active_swap_rollover_utc` is missing or not in `("21:00", "22:00")`, the system must **fail closed** (`BrokerProfileValidationError`) rather than guessing transition dates or hardcoding a static season.
  - `server_timezone: str`: Broker server timezone (`"GMT+0"`). **[CORRECTED]** Reported, not independently verified (**OPEN, register §7**). This is distinct from the calendar timezone used for daily and weekly resets, which is a separately configured IANA zone (default UTC, D10, OD-6). The calendar boundary is not equated with broker rollover.
  - **[CORRECTED] Swap schedule data (register D11 Batch A, OD-7)**: swap schedules are dated, versioned data entries prepared from stored evidence and approved by the Project Owner before activation. The `swap_*` fields above are the draft's single-profile placeholders. The schedule-entry data model, its field names and its journal persistence are **OPEN** (register U-07, U-11). Only the points method is supported. Percentage and currency methods return unsupported.
  - `stops_level_points: Decimal`: Minimum distance in points for SL/TP (`Decimal("0")`).
  - `freeze_level_points: Optional[Decimal]`: Order freeze level distance (Unresolved).
  - `session_schedule: tuple[SessionInterval, ...]`: Valid quotation and trading windows.
- **Invariants & Validation**:
  - `symbol == "XAUUSDm"`
  - `profit_currency == "USD"`
  - `account_currency in ("USD", "UNKNOWN")`  # If non-USD, currency conversion engine required
  - `contract_size > Decimal("0")`
  - `digits in (2, 3)`
  - `min_volume <= max_volume` and `min_volume > Decimal("0")`
  - `volume_step > Decimal("0")` and `min_volume % volume_step == Decimal("0")`
  - `commission_per_lot_round_turn >= Decimal("0")`
  - `0 <= triple_swap_day <= 6`
  - `server_timezone == "GMT+0"` (**OPEN**: depends on broker confirmation, register §7)
  - **[CORRECTED] OPEN placeholder, not an approved invariant** (D11: schedule-driven, dated, versioned, no broker constants in core; register U-07): `active_swap_rollover_utc in (swap_rollover_summer_utc, swap_rollover_winter_utc)`: Safe Fail-Closed Invariant. Because Exness Support did not provide authoritative DST transition dates, the engine must not guess or invent transition rules. If the active schedule is unsupplied, ambiguous, or invalid, profile validation fails closed.
- **Failure Behavior**: Any invariant violation during `BrokerProfile.validate()` raises `BrokerProfileValidationError`.

---

### 3.2 `Tick`
Represents an atomic, two-sided price quotation update from Phase 3B published datasets.

- **Purpose**: Drives adverse execution fills, intra-tick stop monitoring, and mark-to-market valuations.
- **Fields**:
  - `timestamp_ns: int`: UTC nanoseconds since Unix epoch.
  - `symbol: str`: Instrument identifier (`"XAUUSDm"`).
  - `bid: Decimal`: Best bid price (USD/oz).
  - `ask: Decimal`: Best ask price (USD/oz).
  - `volume: Decimal`: Tick volume (count or fractional lots).
  - `flags: int`: Raw vendor flags (preserved from Phase 3B `GQTICK01`).
- **Invariants**:
  - `timestamp_ns > 0`
  - `0 < bid <= Decimal("100000")`
  - `0 < ask <= Decimal("100000")`
  - `ask >= bid` (Structural spread non-negativity)
  - `volume >= Decimal("0")`
- **Immutability**: Python `@dataclass(frozen=True)`.

---

### 3.3 `Bar`
Represents a two-sided aggregated OHLC bar (e.g. M1, M5) constructed strictly from Phase 3B tick streams.

- **Purpose**: Drives strategy evaluation, same-bar ambiguity resolution, and intra-bar adverse floating-equity calculation.
- **Fields**:
  - `timestamp_ns: int`: Bar close timestamp (UTC nanoseconds).
  - `timeframe_s: int`: Duration in seconds (e.g. `60` for M1).
  - `symbol: str`: `"XAUUSDm"`.
  - `open_bid: Decimal`, `high_bid: Decimal`, `low_bid: Decimal`, `close_bid: Decimal`
  - `open_ask: Decimal`, `high_ask: Decimal`, `low_ask: Decimal`, `close_ask: Decimal`
  - `volume: Decimal`: Aggregate bar volume.
- **Invariants**:
  - `high_bid >= low_bid` and `high_bid >= open_bid` and `high_bid >= close_bid`
  - `low_bid <= open_bid` and `low_bid <= close_bid`
  - `high_ask >= low_ask` and `high_ask >= open_ask` and `high_ask >= close_ask`
  - `low_ask <= open_ask` and `low_ask <= close_ask`
  - `open_ask >= open_bid`, `high_ask >= high_bid`, `low_ask >= low_bid`, `close_ask >= close_bid`
- **Immutability**: Python `@dataclass(frozen=True)`.

---

### 3.4 `Order`
Represents an order instruction to enter, exit, or modify a position.

- **Purpose**: Immutable order contract passed to execution evaluators.
- **Fields**:
  - `order_id: str`: Unique UUIDv4 or deterministic run-scoped ID.
  - `timestamp_ns: int`: Creation timestamp (UTC nanoseconds).
  - `symbol: str`: `"XAUUSDm"`.
  - `side: OrderSide`: `"BUY"` (entry long / cover short) or `"SELL"` (entry short / close long).
  - `order_type: OrderType`: `"MARKET"`, `"LIMIT"`, or `"STOP"`.
  - `volume: Decimal`: Requested volume in lots (floored to `volume_step`).
  - `price: Optional[Decimal]`: Limit/stop threshold price (None for MARKET).
  - `stop_loss: Optional[Decimal]`: Associated stop-loss trigger price.
  - `take_profit: Optional[Decimal]`: Associated take-profit trigger price.
  - `reason: OrderReason`: `"STRATEGY_SIGNAL"`, `"RUIN_FLOOR_BREACH"`, `"RISK_CIRCUIT_BREAKER"`.
  - `status: OrderStatus`: `"PENDING"`, `"FILLED"`, `"CANCELLED"`, `"REJECTED"`, `"PENDING_EXECUTION"`.
- **Invariants**:
  - `volume > Decimal("0")` and `volume % volume_step == Decimal("0")`
  - If `stop_loss` is set: for BUY, `stop_loss < entry_price`; for SELL, `stop_loss > entry_price`.

---

### 3.5 `Position`
Represents an active, held market exposure.

- **Fields**:
  - `position_id: str`: Unique identifier.
  - `symbol: str`: `"XAUUSDm"`.
  - `side: PositionSide`: `"LONG"` or `"SHORT"`.
  - `volume: Decimal`: Position lot volume.
  - `entry_timestamp_ns: int`: Opening fill timestamp.
  - `entry_price: Decimal`: Actual fill price ($Ask + Slippage$ for Long; $Bid - Slippage$ for Short).
  - `current_stop_loss: Optional[Decimal]`: Active stop loss.
  - `current_take_profit: Optional[Decimal]`: Active take profit.
  - `accumulated_swap: Decimal`: Accrued rollover financing in USD. **[CORRECTED]** Signed (negative is a charge, positive is a credit), full Decimal precision, never quantized daily and never silently assumed zero.
  - `accumulated_commission: Decimal`: **[CORRECTED]** Accrued commission in USD (nonnegative expense). It accrues when each commission-bearing fill incurs it (OD-1). It is **not** a posted cash debit. Entry commission allocated to closed volume is attribution only and creates no second accrual. **OPEN (register U-04, §7)**: which fills are commission-bearing.
  - `liquidation_status: LiquidationStatus`: `"NONE"`, `"PENDING_EXECUTION"`, `"LIQUIDATED"`. **[CORRECTED / OPEN (register U-10.16)]** The approved status `LIQUIDATED_SIMULATED` (backtest only, never actual execution), the `JOURNAL_UNAVAILABLE` reason and an uncertain-execution sub-state are approved at policy level but are not in this literal set. Their representation is **OPEN** pending the addendum or state-machine wording. **[Closure-first pass (2026-11-30), literal set only: D14 addendum row A3 (approved 30 November 2026) sets the status values to `NONE`, `PENDING_EXECUTION`, `LIQUIDATED`, `LIQUIDATED_SIMULATED`, with the pending reasons `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, `EXECUTION_UNCERTAIN`. The three-value literal above is superseded by A3. Whether a reason is a field or a sub-state, and the representation of `INDETERMINATE` and the liquidating state, stay OPEN (OI-10, S4-OI-07).]**
  - **[CORRECTED] Concepts required by the approved partial-close and P4 rules (field names and representation OPEN, register U-04)**: remaining open volume (an exact `Decimal`), provisional realized P&L (signed gross P&L from partial closes, full precision, not a cash posting), and completely closed meaning remaining volume exactly zero (approved principle, register P-07; identifiers derive from run ID, position ID and a per-position sequence). Field names remain implementation details.
- **Lifecycle Transitions**:
  - `OPEN` $\rightarrow$ `PENDING_EXECUTION` (upon ruin floor breach via ADR-001).
  - `PENDING_EXECUTION` $\rightarrow$ `CLOSED` **[CORRECTED]** only upon **confirmed full-volume execution** (D8-B, all-or-nothing) with the result durably recorded. Otherwise the position stays open and `PENDING_EXECUTION`.
  - `OPEN` $\rightarrow$ `CLOSED` (upon normal strategy exit, SL trigger, or TP trigger).
  - **[CORRECTED]** Discretionary partial closes are supported (D8). A partial close reduces remaining volume and produces provisional realized P&L. The position counts as completely closed, and its single net settlement posts, only when no volume remains.
  - Liquidation order across positions: `entry_timestamp_ns` ASC, then `position_id` ASC (D1, approved).

---

### 3.6 `Trade`

> **[I-2, 30 November 2026: the split flagged OPEN in the paragraph below is now DECIDED as a principle: a fill/execution record and a completed-trade settlement record are separate domain concepts. Session 2 owns their accounting semantics and the domain-level settlement posting output. The names, field lists, hosting (R1-D6a), the relationship between the settlement record, the posting output and `AccountingEntry` (separate per I-3), the P-03/P-04 representation and the identifiers stay OPEN. The draft `Trade` field list below is not approved. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`.]**

> **[I-2 clarification, 30 November 2026: the completed-trade settlement record is the domain-level settlement posting output (not a second value derived from another settlement-output type) and is produced by the pure settlement operation. The individual fill record is separate from it. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A. Fields and names stay OPEN.]**
Represents an executed fill transaction generated by the accounting engine. **[CORRECTED / OPEN (register U-04)]** The draft mixes fill-level and trade-level data. Fill-level fields (`price`, `volume`, `slippage`, per-fill `commission`) belong to a fill. The quantized `net_realized_pnl` belongs to the **completely closed trade**, which may span several fills and partial closes. A per-fill record never carries its own quantized net (DEC-4-07). The record split and names are implementation details and are OPEN.

- **Fields**:
  - `trade_id: str`: Unique execution fill ID.
  - `order_id: str`: Parent order ID.
  - `position_id: str`: Parent position ID.
  - `timestamp_ns: int`: Execution timestamp.
  - `symbol: str`: `"XAUUSDm"`.
  - `side: OrderSide`: `"BUY"` or `"SELL"`.
  - `volume: Decimal`: Executed lot volume.
  - `price: Decimal`: Execution fill price.
  - `slippage: Decimal`: Slippage distance from quote price ($Price_{fill} - Price_{quote}$).
  - `commission: Decimal`: **[CORRECTED]** Commission incurred by this fill (USD, nonnegative expense), accrued at the fill (OD-1). It is not posted to cash separately.
  - `swap: Decimal`: Signed swap (negative charge, positive credit) attributed to the trade (USD). **APPROVED (register P-03)**: forced liquidation is not delayed. An unresolvable swap is recorded with an explicit unresolved marker and the trade's final settlement stays unposted until resolved under A7.
  - `realized_pnl: Decimal`: Gross realized profit/loss (USD, signed, full precision).
  - `net_realized_pnl: Decimal`: **[CORRECTED]** Net profit/loss of the completely closed trade: $\text{Gross} - \text{Commission} + \text{Signed Swap}$ (signed swap; the earlier form `− Swap` is superseded, register U-10.1). It is the single net settlement, quantized once with `ROUND_HALF_EVEN` to USD 0.01 (DEC-4-07). Partial-close amounts are provisional at full precision and reconcile exactly into it.
  - `reason_code: str`: Reason code (`"STRATEGY_SIGNAL"`, `"STOP_LOSS"`, `"TAKE_PROFIT"`, `"RUIN_FLOOR_BREACH"`).
- **Immutability**: Python `@dataclass(frozen=True)`.

---

### 3.7 `Account`
Tracks portfolio-level financial state, equity, margin, and risk limits.

- **Fields**:
  - `account_id: str`: Account instance ID.
  - `currency: str`: `"USD"`.
  - `reference_equity: Decimal`: Locked capital baseline ($10,000.00 USD).
  - `balance: Decimal`: **[CORRECTED]** Cash from completely closed, finally posted settlements only. It changes only through authorized, finally posted ledger entries, each completed trade contributing its single posted net settlement. It excludes provisional realized P&L and all other provisional amounts.
  - `floating_pnl: Decimal`: Mark-to-market unrealized P&L across **remaining open volume**.
  - `equity: Decimal`: **[CORRECTED]** Economic Equity = Balance + Provisional Realized P&L + Unrealized P&L + Signed Accrued Swap − Accrued Commission. The provisional realized, signed accrued swap and accrued commission terms have no field here yet (names OPEN, register U-04).
  - `adverse_equity: Decimal`: **[CORRECTED]** Adverse Equity = Balance + Provisional Realized P&L + Adverse Unrealized P&L + Signed Accrued Swap − Accrued Commission, using Bid Low for longs and Ask High for shorts.
  - `margin_used: Decimal`: Margin required by open positions (USD).
  - `margin_free: Decimal`: Available free margin ($Equity - MarginUsed$).
  - **[R1-D5, approved for documentation recording, 30 November 2026: margin scope.]** `margin_used` and `margin_free` stay defined here and are **not removed**. Their implementation is **deferred to the broker-integration stage (Phase 11/12)** through a governed scope amendment. **No margin formula, authoritative input or default (including zero) is defined for Phase 4**, and the fields stay explicitly unresolved for Phase 4 until their future scope is governed. The descriptive text on the two lines above (including the `margin_free` expression) is draft wording kept for reference. It is **not** an approved formula or approved semantics for Phase 4. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.
  - `realized_daily_loss: Decimal`: **[CORRECTED / OPEN]** The approved daily and weekly loss measure is `max(0, E_period_open − AdverseEquity_current)` (OD-3), not a cumulative realized counter. Period-opening snapshots (economic equity at the scheduled boundary) are persisted and recovered. The snapshot field representation is an implementation detail (register OD-3, P1). The accepted-data and freshness criteria are approved (U-05, P-05: 60-second maximum period-opening snapshot valuation age, explicit configuration, no code default, fail closed).
  - `realized_weekly_loss: Decimal`: Same as above for the weekly period.
  - `peak_equity: Decimal`: **[CORRECTED]** The high-water mark (HWM), preserved across bars and restarts and never reset at period boundaries (U-13). **APPROVED (register U-14, Batch C)**: it is updated from Economic Equity, and current drawdown compares it with Adverse Equity.
  - `status: AccountStatus`: `"ACTIVE"`, `"CIRCUIT_BREAKER_HALTED"`, `"FAILED_RUIN_FLOOR"`. **[CORRECTED]** The halted state is a close-only restriction (OD-2). Clearing follows D3, OD-5 and U-03. `FAILED_RUIN_FLOOR` never auto-resumes. The ruin-floor trigger uses Adverse Equity (register U-15, approved Batch C).
- **Invariants**:
  - **[CORRECTED]** `Equity == Balance + ProvisionalRealizedPnL + UnrealizedPnL + SignedAccruedSwap − AccruedCommission` (concept names; field names OPEN). The earlier `Equity == Balance + FloatingPnL` omitted the provisional, swap and commission terms and is superseded.
  - Provisional cash settlement is a ledger and reporting view, never an additional equity term.
  - If `status == AccountStatus.FAILED_RUIN_FLOOR`: `is_trading_prohibited() == True` permanently.

---

### 3.8 Supplemental Domain Models

#### A. `ExecutionPrice`
Value object bundling the quote, slippage, and resulting fill price:
- `quote_price: Decimal`, `slippage: Decimal`, `fill_price: Decimal`, `side: OrderSide`

#### B. `RiskSnapshot`

> **[I-3, 30 November 2026: ownership of this type is NOT assigned. Session 4 owns it only if it is distinct from `RiskAssessment` (section 4.4), and that reconciliation is unresolved and OPEN (S4-OI-02). No duplicate type is to be introduced, and no field here is approved. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`.]**
Point-in-time evaluation of all circuit breakers:
- `timestamp_ns: int`, `equity: Decimal`, `adverse_equity: Decimal`, `daily_loss_pct: Decimal`, `weekly_loss_pct: Decimal`, `drawdown_pct: Decimal`, `breach_flags: tuple[str, ...]`

#### C. `AccountingEntry`
Double-entry bookkeeping record for financial auditability:
- `entry_id: str`, `timestamp_ns: int`, `account_id: str`, `position_id: str`, `entry_type: str` (`"BALANCE"`, `"EQUITY"`, `"TRADE_NET"`; **[CORRECTED / OPEN]** `"EQUITY"` is a draft value. Only finally posted settlements move Balance, equity is a derived view, and no equity posting is approved), `debit: Decimal`, `credit: Decimal`, `balance_after: Decimal`
- *Note on Approved Ledger Architecture*: Transaction commission and accumulated swap enter realization strictly as components of a single net trade settlement posting (`"TRADE_NET"`) at complete closure. Independent fee debits are not an interchangeable implementation option and require separate owner authorization before implementation. **[CORRECTED]** Provisional partial-close amounts do not independently post cash. Entries are appended to the D7 journal with unique event IDs and idempotency. Related financial updates commit atomically. Event identifiers and storage fields are **OPEN** implementation details (register U-11, OD-9).

- **[R1-D6b, approved for documentation recording, 30 November 2026: AccountingEntry responsibilities.]** Four separate parts: (1) domain semantics, (2) the journal interface, (3) mapping `AccountingEntry` records onto journal events, (4) persistence implementation and session ownership. The approved accounting semantics above are preserved. **No field, event ID, idempotency format or storage detail is defined by this note**; the field list, the `"EQUITY"` value and the storage fields stay OPEN. Part 4 depends on R1-D1 (journal interface and persistence session ownership), which is **OPEN**. See `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`.

> **[I-3, 30 November 2026: Session 2 owns the domain definition and accounting semantics of `AccountingEntry`, and it is a type separate from the Session 2 posting output. The separate persistence session owns mapping it to journal events and persistence and does not define it. R1-D6a applies: no field, default, identifier, schema or storage detail is authorized, and the draft field list stays OPEN. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`.]**

> **[I-2 clarification, 30 November 2026: `AccountingEntry` is the journal-facing accounting entry derived from the approved settlement output (the completed-trade settlement record). It stays a separate type under I-3, and the persistence session maps and persists it without redefining settlement semantics. The derivation operation, the field correspondence and the field list stay OPEN. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A.]**

#### D. `LiquidationEvent`
Audit model representing an attempt or confirmed execution under ADR-001:
- `event_id: str`, `timestamp_ns: int`, `position_id: str`, `event_type: str` (`"ATTEMPT"`, `"EXECUTION"`), `quote_available: bool`, `quote_bid: Optional[Decimal]`, `quote_ask: Optional[Decimal]`, `outcome: str`, `failure_reason: Optional[str]`, `equity_at_event: Decimal`
- **[CORRECTED — OD-9 durability addendum, OD-10]** A durably committed `LIQUIDATION_INTENT` must precede any forced-liquidation dispatch. The pending reasons are approved (register P-08): `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, `EXECUTION_UNCERTAIN` (never redispatched automatically). The `"INTENT"` event type and the storage representation remain implementation details (**OPEN**). Persistence and adapter module placement is approved (register P-09: `goldquant.persistence`, `goldquant.adapters`) subject to the D5 route. [Batch D: the module-table rows were applied to `ARCHITECTURE.md` on 2026-11-30 (B1.1). No module was created.] A simulated liquidation carries a deterministic synthetic ticket reference built from run ID, position ID and liquidation sequence, marked `SIMULATED`. The broker ticket reference stays null until a genuine broker ticket exists.

#### E. `AuditEvent`
Generic tamper-evident audit record:
- `event_id: str`, `timestamp_ns: int`, `subsystem: str`, `event_name: str`, `details: dict[str, str]`

---

## 4. Proposed Component Interfaces

All components in `goldquant.core` interact through deterministic, stateless functional interfaces or encapsulated domain evaluators:

### 4.1 Execution & Accounting Interface (`goldquant.core.accounting`)

> **[I-2, 30 November 2026: a dedicated pure settlement function belongs in `goldquant.core.accounting`, and balance posting is a separate operation. No function name, signature, return type or I/O-free form of posting is decided. The persistence session maps approved Session 2 outputs and does not redefine accounting semantics. No precision value is selected (partial I-1). See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`.]**
```python
def calculate_fill_price(
    quote: Tick,
    side: OrderSide,
    slippage: Decimal
) -> ExecutionPrice:
    """Computes adverse fill price: Ask + Slip for BUY; Bid - Slip for SELL."""
    ...

def calculate_unrealized_pnl(
    position: Position,
    current_quote: Tick,
    profile: BrokerProfile
) -> Decimal:
    """Computes mark-to-market floating P&L against adverse quote side."""
    ...

def calculate_adverse_bar_pnl(
    position: Position,
    bar: Bar,
    profile: BrokerProfile
) -> Decimal:
    """Computes worst-case intra-bar P&L at Low_bid for Long and High_ask for Short."""
    ...

def calculate_realized_trade(
    position: Position,
    exit_price: ExecutionPrice,
    profile: BrokerProfile,
    reason: str
) -> Trade:
    """Computes gross and net realized P&L upon position closure."""
    ...
```

### 4.2 Sizing Interface (`goldquant.core.sizing`)
```python
def calculate_position_size(
    entry_price: Decimal,
    stop_loss_price: Decimal,
    profile: BrokerProfile,
    reference_equity: Decimal = Decimal("10000.00"),
    risk_percentage: Decimal = Decimal("0.01")
) -> SizingResult:
    """
    Computes floored lot volume based on fixed $100 risk budget.
    Rejects trade if min_volume dollar risk exceeds $100.
    """
    ...
```

### 4.3 Trigger & Ambiguity Interface (`goldquant.core.triggers`)
```python
def evaluate_tick_triggers(
    position: Position,
    tick: Tick
) -> Optional[TriggerEvent]:
    """Evaluates whether current tick Bid/Ask triggers SL or TP."""
    ...

def resolve_bar_ambiguity(
    position: Position,
    bar: Bar
) -> Optional[TriggerEvent]:
    """Conservative Stop-First ambiguity resolver when both SL and TP are penetrated.
    [CORRECTED] Source: ARCHITECTURE.md §4.1 Rule 7 (frozen). This is separate from the
    U-08a liquidation rule (detection point within the bar recorded as unknown, no
    fabricated intrabar sequence). No wider OHLC sequencing policy is approved (register §2, U-08).
    """
    ...
```

### 4.4 Risk & Circuit Breaker Interface (`goldquant.core.risk`)
```python
def evaluate_risk_limits(
    account: Account,
    adverse_equity: Decimal,
    profile: BrokerProfile
) -> RiskAssessment:
    """
    Evaluates 2% daily loss, 4% weekly loss, 15% max drawdown, and $8,000 ruin floor.
    Triggers terminal FAILED_RUIN_FLOOR upon ruin floor breach.
    [CORRECTED] Daily/weekly loss = max(0, E_period_open - AdverseEquity_current) (OD-3).
    Drawdown trigger = 15% of the HWM (U-01). Approved (Batch C): HWM updated from Economic
    Equity and drawdown compared using Adverse Equity (U-14); ruin floor triggers on Adverse
    Equity (U-15). Snapshot validity uses the configured maximum valuation age (U-05: 60 seconds
    approved, explicit configuration, no code default; a missing, invalid or unusable value fails closed; a snapshot older than the configured limit is rejected). The signature is a draft shape only. Risk evaluation is owned by core.risk. Alerts never
    decide trading eligibility (OD-11, subject to the D5 route).
    """
    ...
```

---

## 5. Phase 3B Integration & Invariant Preservation

1. **Consumption of Phase 3B Binary Wire Codecs** **[CORRECTED — D15]**:
   - Broker-specific conversion adapters live at the **data integration boundary, outside `goldquant.core`**. Canonical broker-independent data reaches core accounting and risk modules, and adapters are independently testable. MT5 execution adapters stay separate and deferred to Phase 12. The earlier statement that `goldquant.core` defines adapters accepting Phase 3B dataclasses is **superseded**, because it also conflicted with the standard-library-only rule in §1.2. A previous reference to an `ExnessTick` class is unverified and removed from the requirement.
   - **APPROVED, and the Architecture module-table rows were applied on 2026-11-30 (B1.1; no module created) (register P-09: `goldquant.persistence`, `goldquant.adapters`)**; formerly OPEN (register U-11): the module name and placement of the data-boundary conversion and of the persistence layer. Preparing a design does not authorize creating files or modifying frozen packages.
   - Phase 3B source files (`src/goldquant/data/pipeline.py`, `src/goldquant/data/model.py`) remain **100% unaltered**.
2. **Preservation of Two-Sided Ground Truth (DEC-3B-16)**:
   - All accounting and triggers mandate both Bid and Ask prices.
   - Any attempt to feed a Bid-only bar (`ExnessM1BidBar`) into Phase 4 accounting raises `InvalidTwoSidedQuoteError`.
3. **Decimal Domain Alignment**:
   - Prices conform to `src/goldquant/data/decimal_contract.py`: bounds $(0, 100000]$, scale $\le 5$, non-negative.
