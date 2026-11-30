# GoldQuant v2.0 — Phase 4 Accounting and Risk Design Specification

- **Document Path**: `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`
- **Creation Date**: 2026-11-27
- **Approval Date**: 2026-11-27
- **Target Phase**: Phase 4 — Accounting, Position Sizing and Risk Controls (`goldquant.core`)
- **Document Status**: **OWNER APPROVED — GOVERNING DESIGN BASELINE**
- **Authorization Status**: **DESIGN ACCEPTANCE ONLY — ZERO IMPLEMENTATION AUTHORIZED**
- **Author**: Antigravity Engineering Agent
- **Decider**: **Project Owner** (Formally approved on 2026-11-27)
- **Governing Approvals**:
  - Phase 1: **COMPLETE & FROZEN** (`phase-1-frozen`)
  - Phase 2: **COMPLETE & FROZEN** (`phase-2-frozen`)
  - Phase 3A: **COMPLETE & FROZEN** (`phase-3a-frozen`)
  - Phase 3B: **OWNER ACCEPTED** (Sessions 1–4 complete; 135 passed tests)
  - ADR-001: **OWNER APPROVED — DESIGN POLICY ONLY** (Approved 2026-11-27)
  - Phase 4 Design: **OWNER APPROVED — GOVERNING DESIGN BASELINE** (Approved 2026-11-27)
  - Phase 4 Implementation: **NOT AUTHORIZED — REQUIRES SEPARATE OWNER APPROVAL**

---

## 1. Executive Summary & Governance Boundaries

This document defines the formal, complete technical design specification for **Phase 4 (`goldquant.core`)**. It translates the immutable accounting conventions and risk circuit breakers defined in `docs/ARCHITECTURE.md` §2, §4, §6, §7 and `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` into exact mathematical formulas, data model schemas, type specifications, trigger algorithms, and implementation session plans.

### Strict Governance Constraints
1. **Design Documentation Only**: Authoring this specification does **not** authorize source-code implementation, test authoring, configuration editing, database mutations, or phase advancement.
2. **Prohibition of Invention (`ARCHITECTURE.md` §4.1 Rule 13)**: The Engineering Agent is strictly forbidden from hardcoding or assuming unverified broker parameters (such as tick value, point, commission schedule, and swap mechanics). Unresolved parameters are formally classified as required configuration inputs that block implementation until verified owner evidence is provided.
3. **Module Isolation (`ARCHITECTURE.md` §3)**: The `goldquant.core` package must import **only the Python standard library**. It must have zero dependencies on other `goldquant.*` packages (including `data`, `engine`, `strategies`, or `execution`) and zero third-party packages.
4. **Separation from Backtesting**: Event scheduling, priority queueing, historical bar iteration, and simulation replay belong strictly to **Phase 5 (`goldquant.engine`)** and are excluded from `goldquant.core`.
5. **Frozen Baseline Preservation**: All frozen contracts (`phase-1-frozen`, `phase-2-frozen`, `phase-3a-frozen`), accepted Phase 3B deliverables, raw evidence files, and hash manifests remain 100% immutable.

---

## 2. BrokerProfile Specification & Evidence Classification

To guarantee determinism and prevent assumption leakage, all financial calculations in `goldquant.core` consume an explicit, immutable `BrokerProfile` configuration object.

### 2.1 Evidence Classification Matrix

Parameters are categorized into four strict evidential tiers:
1. **VERIFIED**: Independently verified in governing project charters and locked architecture.
2. **OWNER-PROVIDED BROKER SPECIFICATION OBSERVATIONS**: Captured directly by the Project Owner from the official Exness MT5 desktop terminal Specification window for `XAUUSDm` (Standard Demo account, 2026-11-27).
3. **OWNER-CONFIRMED ACCOUNT-SPECIFIC OBSERVATIONS**: Observed on the owner's active Exness Standard Demo account (e.g. zero commission, approximate margin notional rates). These are demo-account observations only and must not be generalized to live accounts or other Exness account tiers.
4. **UNRESOLVED / MISSING EVIDENCE**: Parameters for which no authoritative evidence exists. These remain strictly unresolved inputs and must never be invented or assumed.

| Parameter | Type / Unit | Evidential Status | Value / Source | Impact & Governing Decision |
|---|---|:---:|---|---|
| `symbol` | `str` | **VERIFIED** | `"XAUUSDm"` (`PROJECT_CHARTER.md` §3) | Exact symbol verified |
| `currency` | `str` | **VERIFIED** | `"USD"` (`PROJECT_CHARTER.md` §3) | Account & profit currency |
| `description` | `str` | **OWNER-PROVIDED SPEC** | `"Gold vs US Dollar"` (MT5 Spec) | Informational |
| `category` | `str` | **OWNER-PROVIDED SPEC** | `"Metals"` (MT5 Spec) | Informational |
| `chart_mode` | `str` | **OWNER-PROVIDED SPEC** | `"By Bid price"` (MT5 Spec) | Confirms Bid-based charting |
| `trade_access` | `str` | **OWNER-PROVIDED SPEC** | `"Full access"` (MT5 Spec) | Operational |
| `contract_size` | `Decimal` (oz) | **OWNER-PROVIDED SPEC** | `Decimal("100")` (MT5 Spec: 100 XAU) | Multiplier for tick value & gross profit |
| `digits` | `int` | **OWNER-PROVIDED SPEC** | `3` (MT5 Spec) | Price decimal precision |
| `point` | `Decimal` | **UNRESOLVED** | Missing in MT5 Spec (Do not infer from Digits) | Requires owner verification |
| `trade_tick_size` | `Decimal` | **UNRESOLVED** | Not displayed in MT5 Spec (Do not infer from Digits/CSV) | Blocks sizing & limit checks (DEC-4-01) |
| `tick_value` | `Decimal` (USD) | **UNRESOLVED** | Not displayed in MT5 Spec (Do not infer from Contract Size) | Blocks sizing lot conversion (DEC-4-01) |
| `min_volume` | `Decimal` (lots) | **OWNER-PROVIDED SPEC** | `Decimal("0.01")` (MT5 Spec) | Position sizing minimum lot threshold |
| `max_volume` | `Decimal` (lots) | **OWNER-PROVIDED SPEC** | `Decimal("200.00")` (MT5 Spec) | Maximum permitted exposure ceiling |
| `volume_step` | `Decimal` (lots) | **OWNER-PROVIDED SPEC** | `Decimal("0.01")` (MT5 Spec) | Lot size quantization / flooring step |
| `spread_mode` | `str` | **OWNER-PROVIDED SPEC** | Floating spread (MT5 Spec) | Natural spread embedded in fills |
| `profit_calc_mode` | `str` | **OWNER-PROVIDED SPEC** | `"Forex"` (MT5 Spec) | Standard Forex profit calculation |
| `margin_currency` | `str` | **OWNER-PROVIDED SPEC** | `"XAU"` (MT5 Spec) | Margin currency specification |
| `gtc_mode` | `str` | **OWNER-PROVIDED SPEC** | `"Good Till Cancelled"` (MT5 Spec) | Order validity lifetime |
| `filling_modes` | `tuple[str, ...]` | **OWNER-PROVIDED SPEC** | `("FOK", "IOC")` (MT5 Spec: Fill or Kill, Immediate or Cancel) | Execution filling policies |
| `order_types` | `str` | **OWNER-PROVIDED SPEC** | `"All"` (MT5 Spec) | Permitted order types |
| `stop_level_points` | `Decimal` | **OWNER-PROVIDED SPEC** | `Decimal("0")` (MT5 Spec: Stops level = 0) | Minimum stop distance constraint |
| `freeze_level_points`| `Decimal` | **UNRESOLVED** | Not displayed in MT5 Spec (Do not invent) | Unresolved; zero default not assumed |
| `commission_schedule` | `dict` / `Decimal` | **OWNER-CONFIRMED DEMO** | Zero commission observed on Standard Demo only (DEC-4-02) | Unverified for live accounts; blocks DEC-4-02 |
| `swap_calc_mode` | `str` | **OWNER-PROVIDED SPEC** | `"In points"` (MT5 Spec) | Swap points convention confirmed |
| `swap_long_rate` | `Decimal` | **OWNER-CONFIRMED DEMO** | `Decimal("-437.8")` points (Standard Demo MT5 Spec) | Standard Demo holding cost (DEC-4-03) |
| `swap_short_rate` | `Decimal` | **OWNER-CONFIRMED DEMO** | `Decimal("0.0")` points (Standard Demo MT5 Spec) | Standard Demo holding cost (DEC-4-03) |
| `triple_swap_day` | `int` (Weekday) | **OWNER-PROVIDED SPEC** | Wednesday (`2`) (MT5 Spec: Wed multiplier = 3) | Multipliers: M=1, T=1, W=3, Th=1, F=1 |
| `margin_rates_approx` | `dict` | **OWNER-CONFIRMED DEMO** | Buy: ~USD 891.70/lot; Sell: ~USD 891.65/lot (approx initial/maintenance) | Informational notional rate |

### 2.2 Exness MT5 Trading & Quote Session Schedule

Captured directly from the Exness MT5 Specification window for `XAUUSDm` (preserves the displayed schedule exactly):

| Day | Quote & Trade Sessions (Preserved Exactly) | Notes |
|---|---|---|
| **Sunday** | 23:01 – 24:00 | Sunday night market opening |
| **Monday** | 00:00 – 21:58, 23:00 – 24:00 | Daily rollover break: 21:58 – 23:00 |
| **Tuesday** | 00:00 – 21:58, 23:00 – 24:00 | Daily rollover break: 21:58 – 23:00 |
| **Wednesday** | 00:00 – 21:58, 23:00 – 24:00 | Daily rollover break: 21:58 – 23:00; Triple Swap applied |
| **Thursday** | 00:00 – 19:30, 23:01 – 24:00 | Extended maintenance / holiday session closure: 19:30 – 23:01 |
| **Friday** | 00:00 – 19:45 | Weekend close at 19:45 |
| **Saturday** | Closed | Weekend market closure |

*Note: The captured specification lists identical session intervals for quotes and trading across all active days.*

### 2.3 BrokerProfile Schema (`goldquant.core.models.BrokerProfile`)

```python
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional, Literal

@dataclass(frozen=True)
class BrokerProfile:
    symbol: str
    currency: str
    contract_size: Decimal
    digits: int
    point: Decimal
    trade_tick_size: Decimal
    tick_value: Decimal
    min_volume: Decimal
    max_volume: Decimal
    volume_step: Decimal
    profit_calc_mode: Literal["CFD", "FOREX"]
    commission_per_lot_round_turn: Decimal
    swap_long: Decimal
    swap_short: Decimal
    swap_calc_mode: Literal["POINTS", "PERCENTAGE", "CURRENCY_SYMBOL"]
    triple_swap_day: int  # 0=Monday, 2=Wednesday, etc.
    stop_level_points: Decimal
    freeze_level_points: Decimal

    def validate(self) -> None:
        """Enforce strict domain invariants on broker profile parameters."""
        assert self.symbol == "XAUUSDm", f"Unsupported symbol: {self.symbol}"
        assert self.currency == "USD", f"Unsupported account currency: {self.currency}"
        assert self.contract_size > Decimal("0"), "contract_size must be positive"
        assert self.digits in (2, 3), f"Unexpected digits precision: {self.digits}"
        assert self.point > Decimal("0"), "point must be positive"
        assert self.trade_tick_size > Decimal("0"), "trade_tick_size must be positive"
        assert self.tick_value > Decimal("0"), "tick_value must be positive"
        assert self.min_volume > Decimal("0"), "min_volume must be positive"
        assert self.max_volume >= self.min_volume, "max_volume < min_volume"
        assert self.volume_step > Decimal("0"), "volume_step must be positive"
        assert self.commission_per_lot_round_turn >= Decimal("0"), "commission cannot be negative"
        assert 0 <= self.triple_swap_day <= 6, "triple_swap_day must be 0-6"
```

---

## 3. Core Domain Primitives

All domain primitives are defined in `goldquant.core.models`. They represent the universal data structures shared across research, paper simulation, and execution.

### 3.1 Immutable Design Rules
- All value models are immutable (`frozen=True`) or state-controlled with explicit mutator transitions.
- All timestamps are UTC nanoseconds since Unix epoch (`int`).
- All monetary amounts, volumes, and prices are strict `decimal.Decimal` objects.
- Float types (`float`) are strictly forbidden in domain primitives.

### 3.2 Domain Model Definitions

#### A. `Tick`
Represents a discrete two-sided price update derived from Phase 3B audited binary ticks (`GQTICK01`).
- `timestamp_ns: int`: UTC epoch nanoseconds.
- `bid: Decimal`: Best bid price.
- `ask: Decimal`: Best ask price ($Ask \ge Bid$).
- `volume: Decimal`: Tick volume (count or fractional lots).
- `flags: int`: Vendor state flags.

#### B. `Bar`
Represents a canonical two-sided aggregated OHLC bar.
- `timestamp_ns: int`: Bar close timestamp (UTC epoch nanoseconds).
- `timeframe_s: int`: Bar duration in seconds (e.g., 60 for M1).
- `open_bid: Decimal`, `high_bid: Decimal`, `low_bid: Decimal`, `close_bid: Decimal`
- `open_ask: Decimal`, `high_ask: Decimal`, `low_ask: Decimal`, `close_ask: Decimal`
- `volume: Decimal`: Total aggregate volume.
- *Invariant*: For every price point ($Open, High, Low, Close$), $Ask \ge Bid$; $High_{bid} \ge Low_{bid}$; $High_{ask} \ge Low_{ask}$.

#### C. `Order`
Represents an instruction to open, close, or modify a market exposure.
- `order_id: str`: Unique cryptographic or sequential identifier.
- `timestamp_ns: int`: Order creation timestamp.
- `symbol: str`: Target instrument (`"XAUUSDm"`).
- `side: Literal["BUY", "SELL"]`: Order direction.
- `order_type: Literal["MARKET", "LIMIT", "STOP"]`: Execution type.
- `volume: Decimal`: Requested volume in lots (floored to `volume_step`).
- `price: Optional[Decimal]`: Limit/stop price level.
- `stop_loss: Optional[Decimal]`: Associated stop-loss price.
- `take_profit: Optional[Decimal]`: Associated take-profit price.
- `reason: str`: Reason code (e.g., `"STRATEGY_SIGNAL"`, `"RUIN_FLOOR_BREACH"`).
- `status: Literal["PENDING", "FILLED", "CANCELLED", "REJECTED", "PENDING_EXECUTION"]`

#### D. `Position`
Represents an active or closed market exposure.
- `position_id: str`: Unique position identifier.
- `symbol: str`: Target instrument (`"XAUUSDm"`).
- `side: Literal["LONG", "SHORT"]`: Position direction.
- `volume: Decimal`: Current lot volume.
- `entry_timestamp_ns: int`: Execution timestamp of position opening.
- `entry_price: Decimal`: Actual entry fill price ($Ask + Slippage$ for Long; $Bid - Slippage$ for Short).
- `current_stop_loss: Optional[Decimal]`: Active stop-loss level.
- `current_take_profit: Optional[Decimal]`: Active take-profit level.
- `accumulated_swap: Decimal`: Accrued overnight financing fees (USD).
- `accumulated_commission: Decimal`: Total commission charged (USD).
- `liquidation_status: Literal["NONE", "PENDING_EXECUTION", "LIQUIDATED"]`: ADR-001 liquidation tracking.

#### E. `Trade`
Represents a confirmed execution or fill event resulting from an order.
- `trade_id: str`: Unique fill identifier.
- `order_id: str`: Associated order identifier.
- `position_id: str`: Associated position identifier.
- `timestamp_ns: int`: Fill timestamp (UTC epoch nanoseconds).
- `symbol: str`: `"XAUUSDm"`.
- `side: Literal["BUY", "SELL"]`: Execution side.
- `volume: Decimal`: Executed volume in lots.
- `price: Decimal`: Execution fill price.
- `slippage: Decimal`: Applied slippage ($Price_{fill} - Price_{quote}$).
- `commission: Decimal`: Commission debited for this fill.
- `swap: Decimal`: Swap realized upon closure.
- `realized_pnl: Decimal`: Realized gross profit/loss (USD).
- `reason_code: str`: Execution reason code.

#### F. `Account`
Maintains the complete financial and operational state of the portfolio.
- `currency: str`: `"USD"`.
- `reference_equity: Decimal`: Locked baseline capital ($10,000.00 USD).
- `balance: Decimal`: Realized cash balance.
- `floating_pnl: Decimal`: Unrealized profit/loss across open positions.
- `equity: Decimal`: Total current equity ($Balance + FloatingPnL$).
- `adverse_equity: Decimal`: Floating equity evaluated at intra-bar adverse extremes.
- `margin_used: Decimal`: Margin required by active positions.
- `margin_free: Decimal`: Available margin ($Equity - MarginUsed$).
- `realized_daily_loss: Decimal`: Cumulative daily loss counter.
- `realized_weekly_loss: Decimal`: Cumulative weekly loss counter.
- `peak_equity: Decimal`: High-water mark for drawdown calculation.
- `status: Literal["ACTIVE", "CIRCUIT_BREAKER_HALTED", "FAILED_RUIN_FLOOR"]`

---

## 4. Accounting Mathematics & Execution Conventions

All financial calculations follow the unified conventions established in `ARCHITECTURE.md` §4.1.

### 4.1 Adverse Execution Fill Pricing

Execution fills apply realistic adverse market pricing and spread capture:

$$\text{Buy Entry Fill Price} = Ask_{\text{quote}} + \text{Slippage}$$
$$\text{Sell Entry Fill Price} = Bid_{\text{quote}} - \text{Slippage}$$
$$\text{Long Position Exit Fill Price} = Bid_{\text{quote}} - \text{Slippage}$$
$$\text{Short Position Exit Fill Price} = Ask_{\text{quote}} + \text{Slippage}$$

*Rules*:
1. $\text{Slippage} \ge 0$ (modeled adversely to the trade).
2. The spread is naturally embedded in the fill: synthetic zero-spread or midpoint fills are strictly prohibited.
3. Gross prices are never altered to bundle commission or swap fees.

### 4.2 Profit and Loss (P&L) Calculations

#### A. Unrealized Floating P&L (Mark-to-Market)
Evaluated dynamically against the adverse side of current market quotes:
- **For a Long Position**:
  $$\text{Unrealized PnL}_{\text{Long}} = (\text{Current Bid} - \text{Entry Price}) \times \text{Volume} \times \text{Contract Size}$$
- **For a Short Position**:
  $$\text{Unrealized PnL}_{\text{Short}} = (\text{Entry Price} - \text{Current Ask}) \times \text{Volume} \times \text{Contract Size}$$

#### B. Intra-Bar Adverse Floating-Equity Valuation (`ARCHITECTURE.md` §4.1 Rule 8)
Intra-bar circuit breakers and ruin floor evaluations must evaluate worst-case equity across the bar:
- **For Long Positions**: Evaluated at the **adverse Bid low** ($Low_{bid}$):
  $$\text{Adverse PnL}_{\text{Long}} = (Low_{bid} - \text{Entry Price}) \times \text{Volume} \times \text{Contract Size}$$
- **For Short Positions**: Evaluated at the **adverse Ask high** ($High_{ask}$):
  $$\text{Adverse PnL}_{\text{Short}} = (\text{Entry Price} - High_{ask}) \times \text{Volume} \times \text{Contract Size}$$

$$\text{Adverse Equity} = \text{Balance} + \sum \text{Adverse PnL} - \text{Accumulated Fees}$$

#### C. Realized P&L
Upon confirmed closure:
- **Long Closure**:
  $$\text{Gross Realized PnL} = (\text{Exit Fill Price} - \text{Entry Fill Price}) \times \text{Volume} \times \text{Contract Size}$$
- **Short Closure**:
  $$\text{Gross Realized PnL} = (\text{Entry Fill Price} - \text{Exit Fill Price}) \times \text{Volume} \times \text{Contract Size}$$
- **Net Realized P&L**:
  $$\text{Net Realized PnL} = \text{Gross Realized PnL} - \text{Commission}_{\text{total}} - \text{Accumulated Swap}$$

### 4.3 Commission and Swap Deductions
- **Commission**: Charged separately per round-turn lot per broker schedule:
  $$\text{Commission} = \text{Volume} \times \text{Commission per Lot}$$
- **Swap Accrual**: Accrues daily at the server rollover boundary (21:58–22:01 UTC) based on verified broker swap rates. On the triple-swap day (Wednesday), the daily charge is multiplied by 3.

### 4.4 Rounding & Precision Conventions

To eliminate numerical drift and avoid unapproved assumptions, the design strictly separates three distinct precision domains:

1. **Price Precision (Market Domain)**:
   - Evaluated at exact broker digits (previously observed as 3 decimal places: `0.001` USD/oz for `XAUUSDm`) via canonical `decimal.Decimal`.
   - Adheres to canonical decimal rules: no non-finite values, no positive exponents, scale $\le 5$.
2. **Wire-Format Scaling (Phase 3B Storage Domain)**:
   - Fixed scaling factor of $10^5$ (wire integer representation: $price \times 100,000$) implemented in `goldquant.data.decimal_contract`.
   - Used strictly for storage and binary wire decoders (`GQTICK01`, `GQDATA01`); decoded into canonical `Decimal` upon ingestion into `goldquant.core`.
3. **Volume Precision (Execution Domain)**:
   - Quantized to broker `volume_step` (previously observed as 2 decimal places: `0.01` lots) using explicit mathematical flooring (`ROUND_FLOOR`).
4. **Monetary Precision (Accounting Settlement Domain)**:
   - Denominated in USD.
   - During intermediate accounting evaluations (floating P&L, fee accrual, intra-bar adverse equity), calculations retain full decimal precision without premature intermediate rounding.
   - **Explicit Owner Decision Required on Final Settlement Rounding**: The exact monetary rounding mode upon final ledger persistence (e.g., `ROUND_HALF_EVEN` / banker's rounding vs. `ROUND_HALF_UP` vs. `ROUND_FLOOR` to cents `0.01`) is **not locked in governance documents**. It is explicitly designated as an **OPEN OWNER DECISION** (DEC-4-07). No unapproved rounding convention is hardcoded or assumed.

---

## 5. Unified Position Sizing Specification

Per `ARCHITECTURE.md` §4.1 Rules 9, 10, 14, exactly one unified sizing function is implemented in `goldquant.core.sizing`.

### 5.1 Symbolic Sizing Formulation

Given the absence of verified broker contract specifications, position sizing is formulated strictly symbolically:

- Reference Equity: $E_{\text{ref}} = \$10,000.00\text{ USD}$ (Fixed baseline, no compounding, locked in `PROJECT_CHARTER.md` §3)
- Fixed Risk Fraction: $R_{\text{pct}} = 1.0\% = 0.01$ (Locked in `PROJECT_CHARTER.md` §3)
- Fixed Dollar Risk Budget:
  $$\text{Risk Budget} = E_{\text{ref}} \times R_{\text{pct}} = \$100.00\text{ USD}$$
- Stop Loss Distance in Price:
  $$\Delta P_{\text{stop}} = |\text{Entry Price} - \text{Stop Loss Price}|$$
- Stop Loss Distance in Ticks (Symbolic):
  $$N_{\text{ticks}} = \frac{\Delta P_{\text{stop}}}{\text{trade\_tick\_size}}$$
- Dollar Risk per 1.0 Lot (Symbolic):
  $$\text{Risk per Lot} = N_{\text{ticks}} \times \text{tick\_value}$$
- Raw Required Lots (Symbolic):
  $$\text{Raw Volume} = \frac{\text{Risk Budget}}{\text{Risk per Lot}} = \frac{\$100.00}{\left(\frac{|\text{Entry Price} - \text{Stop Loss Price}|}{\text{trade\_tick\_size}}\right) \times \text{tick\_value}}$$

*Strict Invariant*: Sizing calculations remain 100% symbolic until `trade_tick_size` and `tick_value` are supplied via a verified `BrokerProfile`. Zero assumed multipliers, default tick values, or synthetic contract constants are permitted.

### 5.2 Quantization & Trade Rejection Rules

1. **Volume-Step Flooring (`ROUND_FLOOR`)**:
   $$\text{Floored Volume} = \left\lfloor \frac{\text{Raw Volume}}{\text{Volume Step}} \right\rfloor \times \text{Volume Step}$$
2. **Minimum Lot Risk Rejection (`ARCHITECTURE.md` §4.1 Rule 10)**:
   $$\text{Dollar Risk at Min Volume} = \text{Min Volume} \times \text{Risk per Lot}$$
   $$\text{If } \text{Dollar Risk at Min Volume} > \text{Risk Budget (\$100.00)} \implies \mathbf{REJECT\ TRADE}$$
3. **Ceiling Clamping**:
   $$\text{If } \text{Floored Volume} > \text{Max Volume} \implies \text{Volume} = \text{Max Volume}$$
4. **Zero Assumed Multipliers**: Sizing logic must never hardcode a tick value ($10 or $1); it must strictly derive from the injected `BrokerProfile`.

---

## 6. Triggers and Risk Controls Specification

### 6.1 Order & Stop Execution Triggers

| Event | Long Position Rule | Short Position Rule |
|---|---|---|
| **Stop Loss Trigger** | Triggers strictly if $\mathbf{Bid \le Stop Loss}$ | Triggers strictly if $\mathbf{Ask \ge Stop Loss}$ |
| **Take Profit Trigger** | Triggers strictly if $\mathbf{Bid \ge Take Profit}$ | Triggers strictly if $\mathbf{Ask \le Take Profit}$ |
| **Fill Execution Side** | Closes on **Bid** ($\text{Fill} = Bid - \text{Slippage}$) | Closes on **Ask** ($\text{Fill} = Ask + \text{Slippage}$) |

### 6.2 Conservative Same-Bar Ambiguity Resolution (`ARCHITECTURE.md` §4.1 Rule 7)
When evaluating an aggregated bar where intra-bar tick sequence is unknown:
- If both the Stop-Loss price and Take-Profit price fall within the bar's price range:
  $$\text{Long Condition: } Low_{bid} \le StopLoss \quad \text{AND} \quad High_{bid} \ge TakeProfit$$
  $$\text{Short Condition: } High_{ask} \ge StopLoss \quad \text{AND} \quad Low_{ask} \le TakeProfit$$
- **Resolution**: The engine resolves the ambiguity conservatively: **STOP LOSS TRIGGERS FIRST**. The trade is recorded as a loss at the stop price; the take profit is disregarded.

### 6.3 Risk Limits & Circuit Breaker Invariants

1. **Provisional Daily Loss Limit (2.0% / $200.00 USD)**:
   - If cumulative daily realized + adverse floating loss $\ge \$200.00$, trigger `DAILY_LOSS_BREACH`.
   - New order generation is halted immediately. Daily counter reset at session boundary does not automatically authorize trading resumption.
2. **Provisional Weekly Loss Limit (4.0% / $400.00 USD)**:
   - If cumulative weekly realized + adverse floating loss $\ge \$400.00$, trigger `WEEKLY_LOSS_BREACH`.
   - New order generation halted for remainder of week.
3. **Maximum Drawdown Threshold (15.0% / $1,500.00 USD)**:
   - Evaluated as peak-to-valley equity decline: $\frac{PeakEquity - Equity}{PeakEquity} \ge 0.15$.
   - Triggers `MAX_DRAWDOWN_BREACH`. New order generation paused.
4. **Ruin Floor Hard Stop ($8,000.00 USD)**:
   - If total equity drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.
   - Permanent transition to terminal state `FAILED_RUIN_FLOOR`.
   - Zero automated recovery, resumption, or counter-reset overrides.
   - Activates ADR-001 Forced Liquidation Policy.

---

## 7. ADR-001 Forced-Liquidation Integration Contract

`goldquant.core` integrates the exact requirements approved in `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md`.

### 7.1 State Machine & Liquidation Flow

Per approved ADR-001, forced liquidation is triggered immediately upon ruin-floor breach and re-evaluates **at the first executable quote** (tick-by-tick upon quote arrival). **Liquidation is never delayed until bar close.**

```mermaid
flowchart TD
    Breach["Account Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"] --> StateLock["Set Account Status to FAILED_RUIN_FLOOR\nPermanent Lockout; No Resumption"]
    StateLock --> Prohibit["Unconditionally Prohibit All New Orders / Entries"]
    Prohibit --> QuoteCheck{"Executable Quote Available?\n(Evaluated on First Quote Arrival; Never Wait for Bar Close)"}

    QuoteCheck -->|YES| ExecuteClose["Execute Immediate Forced Close\nLong at Bid - Slip; Short at Ask + Slip\nDeduct Fees, Commission, Swaps"]
    ExecuteClose --> AuditSuccess["Generate Immutable Audit Record\nReason: RUIN_FLOOR_BREACH\nRecord Realized Equity (< $8,000)"]

    QuoteCheck -->|NO| MarkPending["Set Position liquidation_status =\nPENDING_EXECUTION\nKeep Position Open"]
    MarkPending --> AuditAttempt["Log Liquidation Attempt Audit Trail\nTimestamp, Quote Unavailable, Failure Reason"]
    AuditAttempt --> AwaitQuote["Re-evaluate on First Subsequent Quote Arrival\nZero Delay to Bar Close; Zero Fabricated Fills"]
    AwaitQuote --> QuoteCheck
```

### 7.2 Core Invariants of the Liquidation Engine
1. **Immediate Execution on First Executable Quote**: Liquidation occurs at the earliest chronological moment an executable quote arrives. Delaying execution to a bar boundary or artificial time bucket is strictly prohibited.
2. **Re-Evaluation Upon Quote Arrival**: When a position is in `PENDING_EXECUTION` due to quote unavailability (e.g., weekend gap, market closure), re-evaluation triggers immediately upon the arrival of the first subsequent executable quote.
3. **Zero Fabricated Fills**: If the market is closed, in rollover break (21:58–23:01 UTC), or disconnected, the engine must never fabricate a synthetic quote or assume a fill.
4. **`PENDING_EXECUTION` State**: Unclosed positions remain explicitly recorded as open under `liquidation_status = "PENDING_EXECUTION"`.
5. **Execution Attempt Logging**: Every failed or deferred closure attempt must generate an immutable audit log entry capturing timestamp, quote unavailability reason, and pending position ID.
6. **Sub-$8,000 Realized Equity**: The ledger explicitly reflects that execution slippage, spreads, and rollover gaps will cause terminal equity to settle below $8,000.00 USD.
7. **Mandatory Audit Record**: The final liquidation trade record must capture all 8 schema fields required by ADR-001 §3.
8. **Permanent State Lock**: Account state remains `FAILED_RUIN_FLOOR` permanently. Zero automatic recovery or resumption is permitted.

---

## 8. Phase 3B Compatibility & System Integration

`goldquant.core` guarantees strict backward and lateral compatibility with Phase 3 deliverables:

1. **Two-Sided Execution Ground Truth (DEC-3B-16)**:
   - Fills, triggers, spreads, and adverse extreme equity calculations require two-sided data ($Bid$ and $Ask$).
   - Phase 4 strictly consumes two-sided data generated from audited tick streams (`GQTICK01`) or tick-derived canonical bars (`GQDATA01`).
   - Bid-only M1 reference bars (`ExnessM1BidBar`) are strictly prohibited from driving execution fills or generating synthetic Ask prices.
2. **Decimal Domain Alignment**:
   - Numerical calculations strictly inherit the boundary rules from `goldquant.data.decimal_contract`: canonical text grammar, scale $\le 5$ decimal places, prices in range $(0, 100000]$.
3. **Temporal Invariants**:
   - Zero assumptions regarding daylight saving time (DST) outside the verified November 24–26, 2026 UTC+0 baseline. Timestamps are strictly nanoseconds UTC.
4. **Network & Broker Isolation**:
   - `goldquant.core` has no network connectivity, no IPC sockets, and no MT5 dependencies.

---

## 9. Comprehensive Testing Strategy & Acceptance Criteria

Phase 4 verification requires a rigorous, multi-tiered test suite in `tests/`:

### 9.1 Test Categories

1. **Mathematical Golden Vector Tests (`tests/golden_vectors/`)**:
   - Verify bit-for-bit exactness of P&L formulas, spread deductions, adverse pricing, volume step flooring, and minimum-lot rejection against hand-computed reference vectors.
2. **Domain Model Validation Tests (`tests/unit/core/test_models.py`)**:
   - Enforce immutability of `Tick`, `Bar`, `Order`, `Trade`.
   - Enforce type checks: rejection of `float`, verification of `Decimal`.
   - Enforce domain bounds: rejection of negative prices, negative volumes, and invalid timestamps.
3. **Execution & Pricing Unit Tests (`tests/unit/core/test_accounting.py`)**:
   - Long buys execute at $Ask + Slippage$; long exits execute at $Bid - Slippage$.
   - Short sells execute at $Bid - Slippage$; short covers execute at $Ask + Slippage$.
   - Verified separation of commission and swap accounting.
4. **Trigger & Ambiguity Tests (`tests/unit/core/test_triggers.py`)**:
   - Long stops trigger strictly on Bid $\le$ Stop; Short stops trigger strictly on Ask $\ge$ Stop.
   - Long targets trigger on Bid $\ge$ Target; Short targets trigger on Ask $\le$ Target.
   - Same-bar ambiguity: Stop loss triggers first when both levels are penetrated.
   - Adverse extreme equity evaluates at $Low_{bid}$ for longs and $High_{ask}$ for shorts.
5. **Position Sizing Boundary Tests (`tests/unit/core/test_sizing.py`)**:
   - $10,000 reference capital / $100 risk budget invariance.
   - Proper flooring to 0.01 lot step.
   - Immediate trade rejection when minimum lot dollar risk exceeds $100.00.
6. **Risk Limits & ADR-001 Fault-Injection Tests (`tests/fault_injection/test_ruin_floor.py`)**:
   - Equity drop to $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.
   - Attempted order creation after breach raises immediate exception.
   - Missing executable quotes transition position to `PENDING_EXECUTION`.
   - Zero synthetic fills verified during off-hours / gap injection.
   - Liquidation attempt logs and final 8-point audit schema validation.

### 9.2 Acceptance Gate Criteria (Gate 4)
- 100% of Phase 4 tests pass (0 failures, 0 errors, 0 unapproved skips).
- 100% backward regression pass across Phase 1, Phase 2, Phase 3A, and Phase 3B test suites.
- Zero floating-point operations in `goldquant.core`.
- Zero imports outside the Python Standard Library in `goldquant.core`.

---

## 10. Proposed Implementation Plan (Sequential Sessions — Design Proposal Only)

> [!IMPORTANT]
> **GOVERNANCE NOTICE: IMPLEMENTATION NOT AUTHORIZED**  
> The four sessions outlined below represent a **proposed logical implementation sequence only**. Phase 4 source-code and test implementation remains **STRICTLY NOT AUTHORIZED**. Authoring, executing, or advancing to any of these sessions requires separate, explicit Project Owner authorization typed in ChatGPT. No Phase 5 event scheduling, backtesting engine, or queueing functionality is included in this scope.

### Proposed Session 1: Domain Primitives & Broker Profile (PROPOSED ONLY)
- Proposed Deliverables: `src/goldquant/core/models.py`, `src/goldquant/core/exceptions.py`.
- Proposed Tests: `tests/unit/core/test_models.py`.
- Proposed Scope: Implements `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, `BrokerProfile` with standard-library-only typing, validation invariants, and immutability.

### Proposed Session 2: Accounting Engine & Adverse Execution (PROPOSED ONLY)
- Proposed Deliverables: `src/goldquant/core/accounting.py`.
- Proposed Tests: `tests/unit/core/test_accounting.py`, `tests/golden_vectors/test_accounting_golden_vectors.py`.
- Proposed Scope: Implements adverse fill pricing, spread accounting, fee/swap deduction, realized/unrealized P&L, balance, and equity tracking.

### Proposed Session 3: Unified Position Sizing & Trigger Evaluators (PROPOSED ONLY)
- Proposed Deliverables: `src/goldquant/core/sizing.py`, `src/goldquant/core/triggers.py`.
- Proposed Tests: `tests/unit/core/test_sizing.py`, `tests/unit/core/test_triggers.py`.
- Proposed Scope: Implements fixed $100 risk sizing function, volume step flooring, min-lot budget rejection, stop/target trigger evaluators, same-bar stop-first resolver, and adverse bar extreme evaluator.

### Proposed Session 4: Risk Circuit Breakers & ADR-001 Liquidation Engine (PROPOSED ONLY)
- Proposed Deliverables: `src/goldquant/core/risk.py`.
- Proposed Tests: `tests/unit/core/test_risk.py`, `tests/fault_injection/test_ruin_floor.py`.
- Proposed Scope: Implements daily/weekly loss breakers, max drawdown monitor, ruin floor halt (`FAILED_RUIN_FLOOR`), and ADR-001 forced liquidation engine with `PENDING_EXECUTION` and audit trail logging.

---

## 11. Open Decisions and Implementation Blockers

The following items must be resolved or provided by the Project Owner prior to authorizing Phase 4 implementation:

| Item # | Open Parameter / Decision | Current Status | Required Owner Action / Evidence | Implementation Blocker? |
|---|---|:---:|---|:---:|
| **DEC-4-01** | **Official Exness `XAUUSDm` Broker Profile** | Partially Evidenced; Tick Size/Value Unresolved | Owner provided MT5 Standard Demo specs (Contract size 100, Digits 3, Min/Max/Step 0.01/200/0.01, Stops level 0, Forex mode, Sunday-Friday sessions). **Tick size and Tick value remain not displayed and unresolved** (must not be inferred from digits or contract size). | **YES** (Blocks Sessions 1, 2, 3 implementation until tick size/value are authoritatively established) |
| **DEC-4-02** | **Exness Commission Schedule** | Partially Evidenced; Live/Tier Scope Unresolved | Owner confirmed zero commission on Standard Demo account. This is a demo observation only; commission schedule for live account tiers (or confirmation that target demo account is Standard tier) remains required. | **YES** (Blocks fee accounting in Session 2) |
| **DEC-4-03** | **Exness Swap Schedule & Conventions** | Evidenced on Standard Demo; Live Scope Open | Owner confirmed Swap Long `-437.8` points, Swap Short `0.0` points, Triple Swap Wednesday (multipliers: M=1, T=1, W=3, Th=1, F=1) for Standard Demo. | **PARTIALLY RESOLVED** (Acceptable for Standard Demo profile; live account rates remain separate) |
| **DEC-4-04** | **Numerical Spread Caps (DEC-3B-08)** | Deferred | Determine whether a hard numerical spread filter should be enforced in Phase 4 or deferred to strategy logic | **NO** (Can proceed with natural spread in fills) |
| **DEC-4-05** | **ADR-001 Liquidation Re-Evaluation Cadence** | Resolved in Design | Liquidation re-evaluates immediately upon arrival of the first subsequent executable quote; never delayed to bar close | **NO** (Preserves ADR-001 quote-authoritative execution) |
| **DEC-4-06** | **Phase 4 Implementation Authorization** | Not Authorized | Explicit owner sign-off typed in ChatGPT authorizing Phase 4 implementation | **YES** (Absolute governance requirement) |
| **DEC-4-07** | **Monetary Final Settlement Rounding Convention** | Open Owner Decision | Owner to formally select the rounding mode for final ledger persistence to cents (`ROUND_HALF_EVEN` vs. `ROUND_HALF_UP` vs. `ROUND_FLOOR`) | **YES** (Blocks final ledger quantization in Session 2) |

---

## 12. Verification & Review Summary

This design document establishes the governing technical design baseline for `goldquant.core` without violating any governance constraints or making unverified parameter assumptions.

- **Phase Status**: Phase 3B is **OWNER ACCEPTED**. ADR-001 is **OWNER APPROVED — DESIGN POLICY ONLY**.
- **Phase 4 Status**: **OWNER APPROVED — GOVERNING DESIGN BASELINE** (Approved 2026-11-27).
- **Implementation Status**: Phase 4 implementation remains **STRICTLY NOT AUTHORIZED**. Any implementation requires separate explicit owner authorization typed in ChatGPT. All open items (DEC-4-01, DEC-4-02, DEC-4-03, DEC-4-07) remain strictly unresolved pending owner evidence.
