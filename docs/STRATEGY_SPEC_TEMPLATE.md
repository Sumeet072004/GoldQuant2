# Strategy Specification Template

> **Notice**: All quantitative trading strategies developed for GoldQuant v2.0 must be formally specified using this template prior to any code implementation or backtesting. Unregistered, ad-hoc, or post-hoc tuned strategies are strictly prohibited.

---

## 1. Strategy Identity & Metadata

- **Strategy ID**: `STRAT-XAU-[SEQ]` (e.g., `STRAT-XAU-001`)
- **Strategy Name**: [Short Descriptive Title]
- **Version**: `v1.0.0`
- **Author**: [Strategy Author / Owner]
- **Creation Date**: [YYYY-MM-DD]
- **Target Asset**: `XAUUSDm` (Micro Gold)
- **Base Timeframe**: [e.g., M5 / M15 / H1]
- **Secondary Timeframe(s)**: [e.g., H4 / D1 for higher timeframe trend filtering, or NONE]
- **Status**: [PROPOSED / APPROVED_FOR_RESEARCH / IN_TESTING / REJECTED / RETIRED]

---

## 2. Quantitative Hypothesis & Economic Rationale

### 2.1 Market Inefficiency or Behavioral Premise
*Describe the structural market phenomenon, institutional order-flow behavior, session liquidity profile, or macroeconomic driver being systematically exploited.*

### 2.2 Expected Edge
*Explain why this edge is expected to persist and why it is not mere statistical noise.*

### 2.3 Falsification Criteria
*Under what specific statistical or performance conditions is this hypothesis considered definitively falsified (e.g., Maximum Drawdown > 15%, Ruin Floor reached, Sharpe ratio < 0.8 over OOS period)?*

---

## 3. Mathematical Definitions & Input Indicators

*All indicators must be defined with exact mathematical equations. Ambiguous natural language is prohibited.*

### 3.1 Indicators
1. **Indicator 1 ($I_1$)**:
   - Formula: [Mathematical equation, e.g., $EMA_t(P, N) = \alpha \cdot P_t + (1 - \alpha) \cdot EMA_{t-1}(P, N)$ where $\alpha = \frac{2}{N+1}$]
   - Parameters: [e.g., Lookback Period $N = 20$, Applied Price $P = \text{Close}$]
   - Minimum Warm-up Bars: [e.g., 50 bars]
2. **Indicator 2 ($I_2$)**:
   - Formula: [Mathematical equation]
   - Parameters: [Parameter values]
   - Minimum Warm-up Bars: [Bars]

### 3.2 Feature Preprocessing & Normalization
*Detail any volatility normalization (e.g., ATR scaling) or standardized scaling applied to raw indicators.*

---

## 4. Signal & Execution Rules

### 4.1 Long Entry Rules
- **Condition ($C_{long}$)**: Exact boolean logic combining inputs, e.g.:
  $$\text{Signal}_{\text{long}} = (I_{1, t} > I_{2, t}) \land (P_{\text{close}, t} > \text{Threshold}) \land (\text{Spread}_t \le \text{MaxSpread})$$
- **Execution Price**: Executes strictly at **$\text{Ask} + \text{Slippage}$**.
- **Order Type**: [Market / Limit / Stop]

### 4.2 Short Entry Rules
- **Condition ($C_{short}$)**: Exact boolean logic combining inputs.
- **Execution Price**: Executes strictly at **$\text{Bid} - \text{Slippage}$**.
- **Order Type**: [Market / Limit / Stop]

### 4.3 Long Exit Rules
- **Stop Loss**: Fixed distance / ATR-based, triggers strictly on **Bid** price.
- **Take Profit**: [Optional fixed distance / ATR target, or trailing stop].
- **Signal Invalidation Exit**: Specific rule that triggers an exit if the hypothesis is violated before stop loss is reached.
- **Time-Based Exit**: Maximum holding period (if applicable).
- **Same-Bar Ambiguity Rule**: If both stop-loss and take-profit levels are penetrated within the same bar, resolution is strictly conservative: **STOP FIRST**.
- **Adverse Intra-Bar Monitoring**: Floating equity and intra-bar drawdown are evaluated at **adverse Bid low** (`Low_bid`).

### 4.4 Short Exit Rules
- **Stop Loss**: Fixed distance / ATR-based, triggers strictly on **Ask** price.
- **Take Profit**: [Optional fixed distance / ATR target, or trailing stop].
- **Signal Invalidation Exit**: Specific rule that triggers an exit before stop loss.
- **Time-Based Exit**: Maximum holding period (if applicable).
- **Same-Bar Ambiguity Rule**: If both stop-loss and take-profit levels are penetrated within the same bar, resolution is strictly conservative: **STOP FIRST**.
- **Adverse Intra-Bar Monitoring**: Floating equity and intra-bar drawdown are evaluated at **adverse Ask high** (`High_ask`).

---

## 5. Position Sizing & Risk Controls

All strategies must strictly conform to the locked project risk parameters:

- **Reference Equity**: $\$10,000.00 \text{ USD}$
- **Fixed Risk Per Trade**: $\$100.00 \text{ USD}$ (1.0% of Reference Equity)
- **Compounding Policy**: **NO COMPOUNDING.** Position sizing is strictly decoupled from realized profits or current balance.
- **Position Sizing Formula**:
  $$\text{Raw Lots} = \frac{\text{Fixed Risk (\$100.00)}}{\text{Stop Loss Distance in Points} \times \text{Tick Value per Point}}$$
  $$\text{Lot Size} = \text{Floor}\left(\frac{\text{Raw Lots}}{\text{LotStep}}\right) \times \text{LotStep}$$
- **Broker Constraint Checks & Minimum Volume Rejection**:
  - Enforce `MinLot`, `MaxLot`, and `LotStep` from owner-exported broker profile (Exness).
  - **Mandatory Trade Rejection**: If the minimum permitted volume (`MinLot`) would cause dollar risk to exceed the $100.00 risk budget, **the trade must be rejected immediately**.
  - One sizing function defined in `goldquant.core` must eventually be shared identically by research and execution.
- **Ruin Floor Enforcement**:
  - Absolute floor at $\$8,000.00 \text{ USD}$. Reaching or dropping below this floor immediately halts trading and marks the run `FAILED_RUIN_FLOOR`.
- **Untrusted Input Classification**:
  - Strategy specifications and parameter dictionaries are treated as untrusted inputs subject to strict schema parsing and bounds checking.
  - Fail closed if calculated lot size is below `MinLot`.
- **Maximum Open Positions**: [e.g., 1 concurrent position]

---

## 6. Operational & Environmental Constraints

- **Allowed Trading Sessions**: [e.g., London / New York overlap: 13:00 - 17:00 UTC]
- **Rollover Blackout**: No new orders between [e.g., 21:55 - 22:15 UTC] to avoid wide spreads.
- **Maximum Permissible Spread**: [e.g., 35 points / \$0.35 on XAUUSDm]. Orders are blocked if spread exceeds this threshold.
- **Weekend Carry**: [Positions closed before Friday close / Allowed to hold over weekend].

---

## 7. Change Control & Anti-Tuning Invariant

- **Rule Modification Policy**: Any change to entry logic, exit logic, indicator parameters, or timeframes constitutes a **NEW STRATEGY VERSION** (e.g., `v1.1.0`) and requires an independent experiment run.
- **Post-Hoc Tuning Prohibition**: It is strictly forbidden to alter parameters after observing backtest performance. Parameter exploration must be designed a priori in the experiment specification.
