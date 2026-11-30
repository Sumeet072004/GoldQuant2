# GoldQuant v2.0 — Phase 4: Test Catalog and Golden Vectors Specification

- **Document Path**: `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: `tests/` (Verification Test Scenarios for `goldquant.core`)
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment)**: This draft was aligned with `docs/PHASE4_DECISION_REGISTER.md` (the policy source). Corrected passages are marked **[CORRECTED]**. Requirements that depend on an unresolved decision are marked **OPEN** or **BLOCKED** with the register entry. **No test in this catalog has been executed, and no test is marked PASS.** The word "Executable" in earlier versions meant only "specifiable"; it is replaced by "Specified, not executed" and a blocker status. The catalog stays a DRAFT and authorizes no implementation or test execution. DEC-4-06 remains NOT AUTHORIZED. Frozen golden-vector source files are not touched.

---

## 1. Scope & Execution Rules

This document establishes a catalog of **119 distinct test scenarios** (the sum of the per-category counts in Section 2, re-counted in this correction) designed to verify Phase 4 implementation when separately authorized. **[CORRECTED]** The earlier claim of 109 scenarios was an arithmetic error: the category counts sum to 119, and the Section 3 entries were counted per category and agree with Section 2. Section 4 lists **proposed additional coverage that is not counted in the 119** until the owner approves the catalog.

### Strict Governance Rules
1. **Markdown Only**: This catalog is a formal test specification document. **No Python test files are created, and zero tests are executed.**
2. **Labelled Fixtures**: All numerical inputs that rely on unverified broker parameters (such as `point`, `trade_tick_size`, and `tick_value`) are explicitly labelled as **HYPOTHETICAL TEST FIXTURES**. They must not be construed as authoritative broker facts.
3. **Traceability**: Every test links to an exact governing architectural requirement.

---

## 2. Test Catalog Overview by Category

| Category # | Functional Category | Test ID Range | Total Scenarios | Blocker Status |
|---|---|:---:|:---:|:---:|
| **CAT-01** | Domain Model Validation & Invariants | `TC-MOD-001` .. `TC-MOD-010` | 10 | Specified, not executed |
| **CAT-02** | BrokerProfile Validation & Session Schedule | `TC-PRF-001` .. `TC-PRF-008` | 8 | Specified, not executed. PRF-001, PRF-006, PRF-007 depend on unevidenced profile and schedule values (OPEN) |
| **CAT-03** | Decimal Contract, Types & Immutability | `TC-DEC-001` .. `TC-DEC-010` | 10 | Specified, not executed (DEC-4-07 approved) |
| **CAT-04** | Execution Pricing & Adverse Fills | `TC-PRC-001` .. `TC-PRC-008` | 8 | Specified, not executed (modeled adverse path only) |
| **CAT-05** | Realized & Unrealized P&L Calculations | `TC-PNL-001` .. `TC-PNL-010` | 10 | Specified, not executed |
| **CAT-06** | Fee Accounting & Overnight Swap Accruals | `TC-FEE-001` .. `TC-FEE-009` | 9 | **Conditional.** Swap vectors assume `Point = 0.001` (not retrieved from MT5). FEE-008 BLOCKED (Friday disagreement, U-10.5) |
| **CAT-07** | Position Sizing & Volume Quantization | `TC-SIZ-001` .. `TC-SIZ-010` | 10 | **Blocked for price-grid use** (tick size OPEN, U-10.9). Direct-monetary vectors only are specifiable |
| **CAT-08** | Stop & Target Triggers (Long/Short) | `TC-TRG-001` .. `TC-TRG-008` | 8 | Specified, not executed |
| **CAT-09** | Same-Bar Stop-First Ambiguity Resolver | `TC-AMB-001` .. `TC-AMB-006` | 6 | Specified, not executed |
| **CAT-10** | Adverse Bar Extremes Equity Valuation | `TC-ADV-001` .. `TC-ADV-006` | 6 | Specified, not executed. ADV-003 no longer blocked by U-15 (Batch C, §3A); it still needs numeric inputs |
| **CAT-11** | Risk Limits & Circuit Breakers (Daily/Weekly/DD) | `TC-RSK-001` .. `TC-RSK-008` | 8 | RSK-006 no longer blocked by U-14 (Batch C, §3A); it still needs numeric inputs. RSK-007 corrected. Numeric vectors need a valid period-opening snapshot (U-05 approved: 60-second maximum valuation age, explicit configuration, no code default) |
| **CAT-12** | Ruin Floor Hard Stop & Terminal Lockout | `TC-RUIN-001` .. `TC-RUIN-006` | 6 | RUIN-001 to 003 no longer blocked by U-15 (Batch C, §3A); they still need numeric inputs on the Adverse Equity basis |
| **CAT-13** | ADR-001 Forced Liquidation & Multi-Position | `TC-LIQ-001` .. `TC-LIQ-010` | 10 | Corrected to D1, D8-B, D12, OD-9. LIQ-007 has an unsupported expected value (see entry) |
| **CAT-14** | Recovery, Interruption & Audit Persistence | `TC-REC-001` .. `TC-REC-006` | 6 | Specified, not executed |
| **CAT-15** | Phase 3B Binary Wire Invariance & Regression | `TC-REG-001` .. `TC-REG-004` | 4 | Specified, not executed. REG-004 corrected (stale 135-test claim). Current status: no longer blocked by the Phase 3B gate (G3 MET, Batch G); specified, not executed |
| **TOTAL** | **Full Phase 4 Verification Suite (re-counted)** | | **119** | **119 listed. 0 executed. 0 PASS. Not all 119 are fully specified. BLOCKED: SIZ-004 (tick size evidence E-01), FEE-008 (Friday schedule evidence E-04). REG-004 was blocked by the Phase 3B gate until G3 was met on 30 November 2026 and is no longer blocked; it is specified and not executed. Withdrawn expected value: LIQ-007. Still needing numeric inputs (no longer blocked by U-14 or U-15): ADV-003, RSK-006, RUIN-001..003. Conditional fixtures: the swap vectors.** |

*Count check*: 10 + 8 + 10 + 8 + 10 + 9 + 10 + 8 + 6 + 6 + 8 + 6 + 10 + 6 + 4 = 119.

---

## 3. Comprehensive Test Scenario Catalog

### Category 1: Domain Model Validation & Invariants
- `TC-MOD-001`: Valid `Tick` instantiation with positive $Bid$ and $Ask \ge Bid$. Output: immutable `Tick` instance created.
- `TC-MOD-002`: `Tick` creation with $Ask < Bid$ (crossed market). Expected: raises `InvalidSpreadError`.
- `TC-MOD-003`: `Tick` creation with negative bid price ($Bid \le 0$). Expected: raises `InvalidPriceBoundsError`.
- `TC-MOD-004`: `Tick` creation with price exceeding max bound ($100000$). Expected: raises `InvalidPriceBoundsError`.
- `TC-MOD-005`: `Bar` creation with valid OHLC relations ($High \ge Open, Close, Low$). Expected: valid `Bar` created.
- `TC-MOD-006`: `Bar` creation with $High_{bid} < Low_{bid}$. Expected: raises `BarStructureError`.
- `TC-MOD-007`: `Bar` creation with Bid-only prices (None for Ask). Expected: raises `InvalidTwoSidedQuoteError`.
- `TC-MOD-008`: `Order` creation with non-standard volume ($0.015$ lots). Expected: raises `VolumeQuantizationError`.
- `TC-MOD-009`: `Order` creation with volume below $0.01$ lots. Expected: raises `VolumeOutOfBoundsError`.
- `TC-MOD-010`: `Position` creation with negative swap. Expected: valid `Position` created with accrued debit.

### Category 2: BrokerProfile Validation & Session Schedule
- `TC-PRF-001`: Ingestion of the Exness Standard Demo profile. Expected: validation passes. **[CORRECTED, conditional]** The profile contains values that are not broker-verified (`point`, `trade_tick_size`, `tick_value`, rollover times; register U-10.9). This test uses the values only as **labelled hypothetical fixtures**.
- `TC-PRF-002`: `BrokerProfile` with negative contract size ($-100$). Expected: raises `BrokerProfileValidationError`.
- `TC-PRF-003`: `BrokerProfile` with invalid digits ($4$). Expected: raises `BrokerProfileValidationError`. **[CORRECTED]** Hypothetical fixture: the accepted digit set depends on `SYMBOL_DIGITS`, which has not been retrieved (OPEN, register U-10.9).
- `TC-PRF-004`: `BrokerProfile` with $MaxVolume < MinVolume$. Expected: raises `BrokerProfileValidationError`.
- `TC-PRF-005`: `BrokerProfile` with unsupported account currency (`"EUR"`). Expected: raises `UnsupportedCurrencyError`.
- `TC-PRF-006`: Verify Tuesday rollover break session boundaries ($21:58 - 23:00$). Output: is_trading_open() returns False. **[CORRECTED]** The session-break times are a trading-session schedule, which is **independent of the swap rollover** and of the calendar reset boundary (D10). The times are not evidenced in this catalog and are a hypothetical fixture (**OPEN**).
- `TC-PRF-007`: Verify Thursday maintenance window session boundaries ($19:30 - 23:01$). Output: is_trading_open() returns False. **[CORRECTED]** Hypothetical fixture. The window times are not evidenced here (**OPEN**).
- `TC-PRF-008`: Verify Saturday session closure. Output: is_trading_open() returns False across entire day.

### Category 3: Decimal Contract, Types & Immutability
- `TC-DEC-001`: Verify that passing Python `float` (e.g. `2650.12`) to `Tick` raises `FieldTypeError`.
- `TC-DEC-002`: Verify that mutating `tick.bid = Decimal("2651.000")` raises `FrozenInstanceError`.
- `TC-DEC-003`: Verify that mutating `bar.open_bid` raises `FrozenInstanceError`.
- `TC-DEC-004`: Verify that mutating `trade.realized_pnl` raises `FrozenInstanceError`.
- `TC-DEC-005`: Price parsing from canonical string with 3 decimal digits. Output: exact `Decimal("2650.123")`.
- `TC-DEC-006`: Price parsing from non-canonical string with trailing zero (`"2650.1230"`). Expected: raises `DecimalNonCanonicalError`.
- `TC-DEC-007`: Price parsing from non-canonical string with positive exponent (`"2.65E+3"`). Expected: raises `DecimalNonCanonicalError`.
- `TC-DEC-008`: Final Settlement Banker's Rounding to Even Cent (Positive Boundary):
  - `Decimal("100.005")` posted to ledger $\implies \text{exact } Decimal("100.00")$ (0 is even).
  - `Decimal("100.015")` posted to ledger $\implies \text{exact } Decimal("100.02")$ (2 is even).
  - `Decimal("100.025")` posted to ledger $\implies \text{exact } Decimal("100.02")$ (2 is even).
  - `Decimal("100.035")` posted to ledger $\implies \text{exact } Decimal("100.04")$ (4 is even).
- `TC-DEC-009`: Final Settlement Banker's Rounding to Even Cent (Negative Boundary & Non-Half-Cent):
  - `Decimal("-100.005")` posted to ledger $\implies \text{exact } Decimal("-100.00")$.
  - `Decimal("-100.015")` posted to ledger $\implies \text{exact } Decimal("-100.02")$.
  - `Decimal("-100.025")` posted to ledger $\implies \text{exact } Decimal("-100.02")$ (added; verified with Python `Decimal`).
  - `Decimal("-100.035")` posted to ledger $\implies \text{exact } Decimal("-100.04")$ (added; verified with Python `Decimal`).
  - `Decimal("100.0049")` posted to ledger $\implies \text{exact } Decimal("100.00")$.
  - `Decimal("100.0051")` posted to ledger $\implies \text{exact } Decimal("100.01")$.
- `TC-DEC-010`: Intermediate Precision Non-Truncation Invariant:
  - Multi-tick floating P&L evaluated across 1,000 fractional ticks retains exact unrounded sum at full available Decimal precision.
  - Verifies zero intermediate quantization to cents occurs prior to explicit ledger posting.

### Category 4: Execution Pricing & Adverse Fills
- `TC-PRC-001`: Buy Entry Market Order at $Ask = 2650.350$, $Slippage = 0.050$. Expected fill: $2650.400$ USD/oz.
- `TC-PRC-002`: Buy Entry Market Order with zero slippage. Expected fill: $2650.350$ USD/oz.
- `TC-PRC-003`: Sell Entry Market Order at $Bid = 2650.100$, $Slippage = 0.050$. Expected fill: $2650.050$ USD/oz.
- `TC-PRC-004`: Sell Entry Market Order with zero slippage. Expected fill: $2650.100$ USD/oz.
- `TC-PRC-005`: Long Exit Market Order at $Bid = 2655.200$, $Slippage = 0.020$. Expected fill: $2655.180$ USD/oz.
- `TC-PRC-006`: Short Exit Market Order at $Ask = 2645.100$, $Slippage = 0.030$. Expected fill: $2645.130$ USD/oz.
- `TC-PRC-007`: Rejection of negative slippage (attempted favorable pricing). Expected: raises `InvalidSlippageError`.
- `TC-PRC-008`: Spread capture verification: Difference between Buy entry fill and Sell entry fill at identical quote equals $Spread + 2 \times Slippage$.

### Category 5: Realized & Unrealized P&L Calculations
- `TC-PNL-001`: Long Position Unrealized P&L: Entry = $2650.000$, Current Bid = $2655.000$, Vol = $1.0$ lot, Contract = $100$. Expected: $+500.00$ USD.
- `TC-PNL-002`: Long Position Unrealized P&L: Entry = $2650.000$, Current Bid = $2642.000$, Vol = $1.0$ lot. Expected: $-800.00$ USD.
- `TC-PNL-003`: Short Position Unrealized P&L: Entry = $2650.000$, Current Ask = $2645.000$, Vol = $0.50$ lot. Expected: $+250.00$ USD.
- `TC-PNL-004`: Short Position Unrealized P&L: Entry = $2650.000$, Current Ask = $2658.000$, Vol = $0.50$ lot. Expected: $-400.00$ USD.
- `TC-PNL-005`: Long Gross Realized P&L: Entry Fill = $2650.400$, Exit Fill = $2660.100$, Vol = $0.10$ lot. Expected: $+97.00$ USD.
- `TC-PNL-006`: Long Gross Realized P&L: Entry Fill = $2650.400$, Exit Fill = $2640.200$, Vol = $0.10$ lot. Expected: $-102.00$ USD.
- `TC-PNL-007`: Short Gross Realized P&L: Entry Fill = $2650.050$, Exit Fill = $2640.150$, Vol = $0.20$ lot. Expected: $+198.00$ USD.
- `TC-PNL-008`: Short Gross Realized P&L: Entry Fill = $2650.050$, Exit Fill = $2662.250$, Vol = $0.20$ lot. Expected: $-244.00$ USD.
- `TC-PNL-009`: Multi-position Unrealized Aggregation: Two longs and one short evaluated simultaneously. Output matches sum of discrete P&Ls.
- `TC-PNL-010`: Zero price change P&L: Entry = Exit $\implies Gross PnL = 0.00$ USD.

### Category 6: Fee Accounting & Overnight Swap Accruals
*([CORRECTED] **Conditional fixtures, not a verified broker profile.** Every swap vector below is conditional on an assumed Point = $0.001$ (`SYMBOL_POINT` has not been retrieved from MT5, register U-10.9), Contract Size = $100$ (matches the MT5 reading), an implied value of $0.10 USD/lot/point$ that follows only if that Point holds, the owner-observed swap of $-437.8$ points for longs and $0.0$ for shorts, and the owner-provided Standard Demo Wednesday multiplier of 3 (not independently confirmed). The rollover times (21:00 / 22:00 GMT+0) and server timezone are reported values awaiting written broker confirmation (**OPEN**, register §7). Seasonal transition dates are unknown. No result below is broker-verified. The tick size is not used by the swap formula and is not called broker-verified anywhere in this catalog.)*
- `TC-FEE-001`: Commission calculation on Standard Demo ($0/lot). Expected: $0.00$ USD debited.
- `TC-FEE-002`: Commission calculation under hypothetical $3.50/lot round-turn. Vol = $2.0$ lots. Expected: $7.00$ USD debited.
- `TC-FEE-003`: **[CONDITIONAL]** Daily Long Swap accrual on Tuesday rollover (multiplier = 1 as a fixture; applied when the position is open past the active rollover). Points = $-437.8$, assumed Point = $0.001$, Contract = $100$, Vol = $0.01$ lot: $-437.8 \times 0.001 \times 100 \times 0.01 \times 1 = -0.4378$. Expected signed swap (a charge): $-0.4378$ USD at full precision, not quantized daily.
- `TC-FEE-004`: **[CONDITIONAL]** Triple Long Swap accrual on Wednesday rollover (multiplier = 3 per the owner-provided Standard Demo profile). Vol = $0.01$ lot: $-0.4378 \times 3 = -1.3134$. Expected signed swap: $-1.3134$ USD at full precision.
- `TC-FEE-005`: **[CONDITIONAL]** Daily Short Swap accrual on Tuesday rollover (owner-observed short swap points = 0.0). Expected signed swap: $0.00$ USD.
- `TC-FEE-006`: Approved Net Settlement Ledger Posting of a **completely closed trade**: Gross P&L $= +100.00$, Commission $= 0.00$, Signed Swap $= -1.3134$. Net $= 100.00 - 0.00 + (-1.3134) = +98.6866$. Expected posted net: $+98.69$ USD via a single `ROUND_HALF_EVEN` quantization. (The $-1.3134$ comes from the conditional TC-FEE-004 fixture.)
- `TC-FEE-007`: Cash balance reconciliation: Net settlement $\Pi_{\text{net, posted}}$ credits/debits cash balance directly; verifies exact parity between trade P&L and account cash movement with zero double-rounding.
- `TC-FEE-008`: **[BLOCKED — OPEN (register U-10.5 part C)]** The earlier expectation ("Rollover on Friday does not charge swap") is **withdrawn as unsupported**. The design baseline states a Friday multiplier of 1, which contradicts it, and weekend and holiday handling are unevidenced. Weekday multipliers are schedule/profile data (D11). The expected Friday result cannot be specified until the owner-approved schedule entry exists.
- `TC-FEE-009`: Wednesday Position Eligibility Invariant: Position closed before the Wednesday rollover does NOT incur the Wednesday multiplier; position held open past the Wednesday rollover boundary incurs the schedule's Wednesday multiplier (3 in the owner-provided Standard Demo profile). **[CONDITIONAL]** on the schedule entry and the rollover time being established.

### Category 7: Position Sizing & Volume Quantization
*([CORRECTED] **Not a verified profile.** Contract Size = $100$ matches the MT5 reading. The tick size is **OPEN (register U-10.9)**: MT5 reported $0.001$ (owner-provided platform output, not independent Exness confirmation), and drafts asserted $0.01$ without an inspectable artifact. Published pip size $0.01$ is not necessarily the tick size. Sizing evaluates directly: $V_{\text{raw}} = \frac{\$100.00}{\Delta P_{\text{stop}} \times 100}$, which does not need tick size or tick value. Any vector that validates a price grid is **BLOCKED** until the tick size is established. Tick value must not be hardcoded. All values here are hypothetical fixtures.)*
- `TC-SIZ-001`: Normal Sizing: Entry = $2650.000$, Stop = $2640.000$ ($\Delta P = 10.000$). Risk/lot = $1,000.00$ USD. Risk budget = $100.00$ USD. Raw vol = $0.10$ lots. Output: $0.10$ lots.
- `TC-SIZ-002`: Volume Flooring: Raw volume calculates to $0.147$ lots under step $0.01$. Output: $0.14$ lots (`ROUND_FLOOR`).
- `TC-SIZ-003`: Minimum Lot Trade Rejection: Wide stop ($\Delta P = 150.000$). Risk at $0.01$ lot = $150.00$ USD ($> \$100.00$ budget). Output: Trade Rejected (`RISK_EXCEEDS_BUDGET`).
- `TC-SIZ-004`: Maximum Lot Clamping **[CORRECTED arithmetic]**: the earlier vector (stop distance $0.040$, "raw volume $250.00$ lots") was wrong: $100.00 / (0.040 \times 100) = 25.00$ lots, which is below the $200.00$ maximum and would not clamp. A distance that does clamp is $\Delta P = 0.004$: $V_{\text{raw}} = 100.00 / (0.004 \times 100) = 250.00$ lots $> 200.00$, so the output is clamped to $200.00$ lots. **BLOCKED / hypothetical**: $0.004$ is a valid multiple of $0.001$ but not of $0.01$. Under a $0.01$ tick size the smallest stop distance of $0.01$ gives $100.00$ lots, so this clamp could not occur through a grid-valid stop. The vector therefore depends on the tick size (**OPEN, register U-10.9**) and must be replaced or retained once it is established.
- `TC-SIZ-005`: Zero Stop Distance: Entry = Stop Loss ($2650.000$). Expected: raises `InvalidStopDistanceError`.
- `TC-SIZ-006`: Inverted Stop Distance for Long: Long entry at $2650.000$, Stop at $2655.000$. Expected: raises `InvalidStopLossDirectionError`.
- `TC-SIZ-007`: Inverted Stop Distance for Short: Short entry at $2650.000$, Stop at $2645.000$. Expected: raises `InvalidStopLossDirectionError`.
- `TC-SIZ-008`: Reference Capital Invariance: Reference equity remains locked at $10,000.00 USD even if account equity is $12,500.00 USD (no compounding).
- `TC-SIZ-009`: Dollar Risk Budget Invariance: Fixed risk budget remains exactly $100.00 USD.
- `TC-SIZ-010`: Sizing under unevidenced broker profile: Attempting sizing with unvalidated broker profile. Expected: raises `MissingBrokerSpecificationError`.

### Category 8: Stop & Target Triggers (Long/Short)
- `TC-TRG-001`: Long Stop Loss Touch: Stop = $2645.000$. Tick Bid drops from $2645.100$ to $2645.000$. Output: `STOP_LOSS_TRIGGERED`.
- `TC-TRG-002`: Long Stop Loss Gap Below: Stop = $2645.000$. Tick Bid gaps to $2644.200$. Output: `STOP_LOSS_TRIGGERED`.
- `TC-TRG-003`: Long Stop Loss Invariance to Ask: Tick Ask reaches $2644.800$ but Bid is $2645.100$. Output: NO TRIGGER.
- `TC-TRG-004`: Long Take Profit Touch: TP = $2660.000$. Tick Bid touches $2660.000$. Output: `TAKE_PROFIT_TRIGGERED`.
- `TC-TRG-005`: Short Stop Loss Touch: Stop = $2655.000$. Tick Ask touches $2655.000$. Output: `STOP_LOSS_TRIGGERED`.
- `TC-TRG-006`: Short Stop Loss Gap Above: Stop = $2655.000$. Tick Ask gaps to $2655.800$. Output: `STOP_LOSS_TRIGGERED`.
- `TC-TRG-007`: Short Stop Loss Invariance to Bid: Tick Bid reaches $2655.200$ but Ask is $2654.800$. Output: NO TRIGGER.
- `TC-TRG-008`: Short Take Profit Touch: TP = $2640.000$. Tick Ask touches $2640.000$. Output: `TAKE_PROFIT_TRIGGERED`.

### Category 9: Same-Bar Stop-First Ambiguity Resolver
- `TC-AMB-001`: Long bar where both Stop Loss ($2645$) and Take Profit ($2655$) are penetrated ($Low_{bid} = 2640$, $High_{bid} = 2660$). Output: Resolves strictly to `STOP_LOSS`.
- `TC-AMB-002`: Short bar where both Stop Loss ($2655$) and Take Profit ($2645$) are penetrated ($High_{ask} = 2660$, $Low_{ask} = 2640$). Output: Resolves strictly to `STOP_LOSS`.
- `TC-AMB-003`: Long bar where only Stop Loss is penetrated. Output: `STOP_LOSS`.
- `TC-AMB-004`: Long bar where only Take Profit is penetrated. Output: `TAKE_PROFIT`.
- `TC-AMB-005`: Long bar where neither Stop nor Target is penetrated. Output: `NO_TRIGGER`.
- `TC-AMB-006`: Same-bar ambiguity logging: When Stop-First is triggered, emit audit flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST`.

### Category 10: Adverse Bar Extremes Equity Valuation
- `TC-ADV-001`: Long position held during bar, **Vol = 1.0 lot, Contract = 100 (volume assumption added)**: Entry = $2650.000$, $Low_{bid} = 2642.000$, $Close_{bid} = 2649.000$. Adverse unrealized P&L evaluates at $Low_{bid}$ ($2642$): $(2642-2650) \times 1.0 \times 100 = -800$, instead of $-100$ at close.
- `TC-ADV-002`: Short position held during bar, **Vol = 1.0 lot, Contract = 100 (volume assumption added)**: Entry = $2650.000$, $High_{ask} = 2658.000$, $Close_{ask} = 2651.000$. Adverse unrealized P&L evaluates at $High_{ask}$ ($2658$): $(2650-2658) \times 1.0 \times 100 = -800$, instead of $-100$ at close.
- `TC-ADV-003`: Circuit breaker evaluation timing: Ruin floor triggers intra-bar if $Low_{bid}$ causes adverse equity $\le \$8,000$, even if bar closes above $8,000. **[CORRECTED, Batch C: no longer blocked by U-15]**: the owner approved Adverse Equity as the ruin-floor trigger basis (register P-02, U-15 Option A), so this vector's adverse basis is the approved one. It still needs numeric inputs that satisfy the P4 formulas. (Earlier wording "BLOCKED — OPEN (register U-15)" is historical.) **[S-4, 30 November 2026: assigned to Session 4 (`evaluate_risk_limits`, REQ-014); numeric inputs still required (`S2-OI-10`). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`.]**
- `TC-ADV-004`: Intra-bar multi-position adverse extreme evaluation: Long evaluated at $Low_{bid}$, short evaluated at $High_{ask}$ simultaneously.
- `TC-ADV-005`: Adverse equity strictly $\le$ Close equity across all positive spreads.
- `TC-ADV-006`: Flat position adverse equity: When 0 open positions, Adverse Equity $\equiv$ Balance.

### Category 11: Risk Limits & Circuit Breakers (Daily/Weekly/DD)
*([CORRECTED] Daily and weekly "loss" means `max(0, E_period_open − AdverseEquity_current)` (register OD-3, P1). The loss values below are measured on that basis. Numeric vectors need valid period-opening snapshots, whose acceptance and freshness criteria are approved (register U-05, P-05: 60-second maximum valuation age, configurable, no default, fail closed). [The earlier 'OPEN' wording here is historical.])*
- `TC-RSK-001`: Daily Loss at $199.50$ USD: Account remains `ACTIVE`.
- `TC-RSK-002`: Daily Loss at $200.00$ USD: Transitions to `CIRCUIT_BREAKER_HALTED` (close-only, OD-2). New orders blocked. Existing positions keep SL/TP and strategy exits.
- `TC-RSK-003`: Daily Loss at $205.00$ USD: Transitions to `CIRCUIT_BREAKER_HALTED`.
- `TC-RSK-004`: Order submission while in `CIRCUIT_BREAKER_HALTED`: Raises `CircuitBreakerHaltError`.
- `TC-RSK-005`: Weekly Loss at $400.00$ USD: Transitions to `CIRCUIT_BREAKER_HALTED` for rest of week.
- `TC-RSK-006`: Maximum Drawdown at $15.0\%$ decline from the HWM: Transitions to `CIRCUIT_BREAKER_HALTED`. **[CORRECTED, Batch C: no longer blocked by U-14]**: the owner approved that the HWM updates from Economic Equity and current drawdown compares the HWM with Adverse Equity (register P-01, U-14 Option A). The trigger is 15% of the HWM ($1,500 only illustrates a $10,000 HWM). It still needs numeric inputs. (Earlier wording "BLOCKED — OPEN (register U-14)" is historical.)
- `TC-RSK-007`: **[CORRECTED — D3, D10, U-03]** Daily reset at the configured period boundary (configured IANA timezone, default UTC 00:00): a valid reset clears the daily restriction and restores entry eligibility **only if** drawdown and all other restrictions are inactive and account and journal state are consistent. The earlier expectation that trading never resumes automatically without verification contradicted the approved D3 behavior and is superseded. A reset in `FAILED_RUIN_FLOOR` never resumes (see TC-RUIN-005). A reset does not override the U-03 (iv) uncertain-state rule (verification and owner authorization). The reset, clearance and eligibility change are journaled.
- `TC-RSK-008`: Simultaneous Daily and Weekly breach: Account halted; emits multi-breach audit event.

### Category 12: Ruin Floor Hard Stop & Terminal Lockout
*([CORRECTED, Batch C] RUIN-001 to RUIN-003 are **no longer blocked by U-15**: the owner approved Adverse Equity as the ruin-floor trigger basis (register P-02). "Total Equity" below is the older draft phrase and is read as Adverse Equity as defined in the P4 accounting invariant. The vectors still need numeric inputs on that basis. (The earlier "BLOCKED — OPEN (register U-15, PROPOSED, NOT APPROVED)" label is historical.) The breach blocks new entries and activates the `FAILED_RUIN_FLOOR` restriction immediately (OD-9 durability addendum).)*
- `TC-RUIN-001`: Total Equity at $8,000.01$ USD: Account remains `ACTIVE`.
- `TC-RUIN-002`: Total Equity at $8,000.00$ USD: Transitions immediately to `LIQUIDATING_RUIN_FLOOR` $\rightarrow$ `FAILED_RUIN_FLOOR`.
- `TC-RUIN-003`: Total Equity at $7,950.00$ USD: Transitions immediately to terminal state. **[CORRECTED wording]** For RUIN-002 and RUIN-003, "terminal state" means the `FAILED_RUIN_FLOOR` restriction is active and new entries are blocked immediately. It does **not** mean positions are closed: each position stays open as `PENDING_EXECUTION` until confirmed full execution is recorded (D8-B, OD-9). The state naming is OPEN (register OD-9 residual).
- `TC-RUIN-004`: Terminal Lockout Invariance: Calling `submit_order()` on `FAILED_RUIN_FLOOR` account raises `AccountTerminalStateError`.
- `TC-RUIN-005`: Re-setting daily counters does NOT restore `FAILED_RUIN_FLOOR` account.
- `TC-RUIN-006`: Permanent status serialization: `FAILED_RUIN_FLOOR` persists across disk save/load cycles.

### Category 13: ADR-001 Forced Liquidation & Multi-Position
*([CORRECTED] Forced liquidation is all-or-nothing (D8-B). A position is closed only on confirmed full execution. A durable `LIQUIDATION_INTENT` precedes dispatch (OD-9). Modeled adverse slippage applies on the modeled path only. Phase 4 records actual execution and Phase 5 applies configurable slippage (D2). An OHLC-derived simulated liquidation is backtest-only and uses the distinct status `LIQUIDATED_SIMULATED` (D12, U-08).)*
- `TC-LIQ-001`: Single Long Position forced close upon breach: executes against the first available Bid quote. **[CORRECTED]** On the **modeled/simulated path** the fill is $Bid - Slippage$ and is labelled simulated. On the actual path the confirmed execution price is recorded and not recomputed.
- `TC-LIQ-002`: Single Short Position forced close upon breach: executes against the first available Ask quote. **[CORRECTED]** On the modeled/simulated path the fill is $Ask + Slippage$ and is labelled simulated.
- `TC-LIQ-003`: Missing Executable Quote (Market Closed): Position marked `PENDING_EXECUTION`. Zero synthetic fill generated.
- `TC-LIQ-004`: Quote Arrival After Gap: First quote arrives; the position in `PENDING_EXECUTION` is closed **only if the full remaining volume is confirmed executed** (D8-B). A partly executed liquidation is never reported complete and the position otherwise stays `PENDING_EXECUTION`.
- `TC-LIQ-005`: Prohibition of Delay to Bar Close: Verification that closure occurs on the first tick received without waiting for bar boundary.
- `TC-LIQ-006`: Multi-position Ordering **(D1, approved)**: Three positions open; liquidated by `entry_timestamp_ns` ASC, then `position_id` ASC. **[CORRECTED]** The earlier "conditional on GAP-05" status is removed: the ordering is approved. Include a tie on `entry_timestamp_ns` to test the `position_id` tie-break.
- `TC-LIQ-007`: Sub-$8,000 Equity Settlement: Forced close settles a final balance below $8,000. **[CORRECTED]** The earlier expected balance of $7,965.20 USD has **no supporting inputs** (no balance, position, price, volume, commission or swap was stated) and is withdrawn. A numeric vector must be built from stated inputs under the P4 formulas. The U-15 basis decision is approved (Batch C, P-02, Adverse Equity); the vector still needs stated inputs.
- `TC-LIQ-008`: Attempt Audit Trail: Failed attempt during missing quote emits `LiquidationEvent` with failure reason.
- `TC-LIQ-009`: Confirmed Closure Audit Record: Confirmed closure emits the audit record required by ADR-001 §3 with reason `RUIN_FLOOR_BREACH`. **[CORRECTED]** The earlier "8-field" count is not verified against ADR-001 §3 and is not asserted. The field list is checked against ADR-001 §3 when the test is written.
- `TC-LIQ-010`: Idempotent Liquidation: Duplicate ruin-floor breach signals do not dispatch duplicate close orders.

### Category 14: Recovery, Interruption & Audit Persistence
- `TC-REC-001`: Cold-start recovery from `FAILED_RUIN_FLOOR`: Account loads directly into terminal state; trading prohibited.
- `TC-REC-002`: Process restart with position in `PENDING_EXECUTION`: Engine loads position with pending status and awaits quote.
- `TC-REC-003`: Audit log immutability: Liquidation records written atomically; file tampering raises `AuditIntegrityError`.
- `TC-REC-004`: Duplicate fill replay prevention: Replaying trade log does not double-credit balance.
- `TC-REC-005`: Serialization round-trip: `Account` serialized to JSON and deserialized produces identical `Decimal` fields.
- `TC-REC-006`: State reconciliation: Ledger entries sum exactly to final account balance.

### Category 15: Phase 3B Binary Wire Invariance & Regression
- `TC-REG-001`: Phase 3B `GQTICK01` decoder integration: Audited binary tick stream feeds `goldquant.core.Tick` with zero loss of precision.
- `TC-REG-002`: Phase 3B `GQDATA01` decoder integration: Audited binary M1 bars feed `goldquant.core.Bar` with zero loss of precision.
- `TC-REG-003`: Bid-only M1 rejection: Attempting to feed Phase 3B `ExnessM1BidBar` into Phase 4 execution raises `InvalidTwoSidedQuoteError`.
- `TC-REG-004`: Backward regression verification of the Phase 3B suite. **[CORRECTED]** The earlier "All 135 existing Phase 3B unit tests pass with zero failures" is stale and unsupported. The recorded Phase 3B gate result is **69 tests: 66 passed, 1 skipped, 2 failed**. The two failures were `PermissionError` accessing `trusted_keys.json` (root cause unverified), and the skipped test is not identified. The Phase 3B gate did **not** pass. This test cannot be specified as "zero failures" until the gate is remediated and re-run under separate authorization. **BLOCKED (historical status at 27 November 2026).** **[Current status, Batch G (2026-11-30): the entry above is the dated 27 November record and is kept as history. The authorized full run of 30 November 2026 gave 68 passed, 1 skipped, 0 failed (`docs/evidence/PHASE3B_FULL_GATE_20261130.txt`), and the owner accepted it as satisfying G3. G3 is MET. The cause of the 27 November failures remains unproven. The skipped test is the symlink test, skipped for a host privilege limitation, not a failure. This test is specified and not marked passed.]**

---

## 3A. Batch C status update (30 November 2026)

**This section overrides the BLOCKED/OPEN labels for U-14, U-15 and U-08c anywhere earlier or later in this document** (Section 2 table, TC-ADV-003, TC-RSK-006, TC-RUIN notes, TC-LIQ-007's U-15 reference, `TC-SIM-001`'s "Closed-state counting OPEN (U-08c)"). Those decisions are approved. `TC-REG-004` still says the skipped test is unidentified: a 3-test diagnostic on 30 November 2026 suggests it (inference only) and did not re-run the full gate. **[Batch G: dated Batch C text. Current status: the full run of 30 November 2026 was accepted and G3 is MET; see the `TC-REG-004` entry and the Batch E update below.]**

The owner approved U-14 (HWM from Economic Equity, drawdown from Adverse Equity), U-15 (ruin floor on Adverse Equity), U-08c, P-03, P-04, P-08, P-10 and P-16 (register §2, Batch C). Effect on blocked tests:
- `TC-RSK-006`, `TC-RUIN-001` to `003`, `TC-ADV-003`: **no longer blocked by U-14 or U-15.** The ruin-floor vectors use Adverse Equity. They still need numeric inputs that satisfy the P4 formulas, and any vector that needs a period-opening snapshot uses the approved configuration of a 60-second maximum valuation age (U-05, P-05): explicit configuration, no code default, a missing, invalid or unusable value fails closed, and a snapshot older than the configured limit is rejected.
- `TC-LIQ-007` still has no supported expected value (needs stated inputs).
- `TC-SIM-001`: counting rule approved (closed in backtest run state, labelled, excluded from actual-execution metrics).
- Still blocked: price-grid and `TC-SIZ-004` (tick size evidence), `TC-FEE-008` (Friday schedule evidence). **[Batch E update: `TC-REG-004` is no longer blocked by the Phase 3B gate. G3 is MET: the full run of 30 November 2026 gave 68 passed, 1 skipped, 0 failed and the owner accepted it. The test remains specified and is not marked passed here. The earlier sentence about the 3-test diagnostic is dated history.]**
- Proposed additions remain proposed, with these approved inputs now available to them: forced-closure swap marker and unposted settlement (`TC-DUR` family and a new proposed vector for P-03), A7 difference posting, `TC-RST-001` DST rules.
- No test has been executed for Phase 4. No test is marked PASS.

## 4. Proposed Additional Coverage (not counted in the 119; PROPOSED, NOT APPROVED)

These scenarios fill coverage gaps against the approved policies. They are specified here only as descriptions. No test is executed and none is marked PASS. Hypothetical fixtures are labelled. Event identifiers and storage fields are implementation details and are not defined.

| ID | Coverage | Description and vector (hypothetical fixtures) | Register |
|---|---|---|---|
| `TC-PCL-001` | Partial close | Two partial closes each with provisional realized P&L of a raw $+0.005$ keep full precision. Complete trade closure nets to $+0.010$, posted as $+0.01$ (not $0.00 + 0.00$). | DEC-4-07, U-04 |
| `TC-PCL-002` | Partial close | A partial close increases economic equity immediately and posts **no** cash. Balance is unchanged until complete closure. | PC-EQUITY, P4 invariant |
| `TC-PCL-003` | Partial close | Partial-close allocations (P&L, commission, swap, proportional to volume) sum exactly to the final trade totals, with no duplication or loss. | D8, P4 item 13 |
| `TC-PCL-004` | Partial close | Remaining unrealized P&L decreases with remaining open volume. | P4 item 3 |
| `TC-COM-001` | Commission | Entry commission accrues at the entry fill. Allocating it to closed volume creates no second accrual. Hypothetical fixture: $3.50 per lot round-turn is not an evidenced broker value. | OD-1, P4 item 5 |
| `TC-COM-002` | Commission | Accrued commission reduces economic equity once and is not deducted again when it moves into the posted settlement. | P4 item 7 |
| `TC-EQ-001` | Equity | Hypothetical: Balance $10000.00$, provisional realized $+250.00$, remaining unrealized $-40.00$, signed accrued swap $-0.4378$, accrued commission $3.50$. Economic Equity $= 10000 + 250 - 40 - 0.4378 - 3.50 = 10206.0622$. | P4 invariant |
| `TC-EQ-002` | Equity | Same fixture with adverse unrealized $-90.00$: Adverse Equity $= 10000 + 250 - 90 - 0.4378 - 3.50 = 10156.0622$. Provisional cash settlement is not added a second time. | P4 invariant |
| `TC-SNP-001` | Snapshot | Period-opening snapshot is captured at the scheduled boundary using economic equity and is persisted. | P1, OD-3 |
| `TC-SNP-002` | Snapshot | A missing or invalid snapshot marks the period `INDETERMINATE`, blocks new entries and substitutes neither zero, balance nor an older snapshot. Freshness criteria approved (U-05: 60-second maximum valuation age, supplied through explicit configuration, no code default). A snapshot whose valuation age exceeds the configured limit is rejected. A missing, invalid or unusable configuration value fails closed. | P1, P-05 |
| `TC-SNP-003` | Snapshot | Multiple elapsed boundaries are processed chronologically. A coinciding daily and weekly boundary uses one consistent valuation. | P1 |
| `TC-RST-001` | Reset | Reset in a non-UTC IANA zone resolves the boundary correctly. DST rules approved (P-10). | D10, OD-6 |
| `TC-RST-002` | Reset | Reset is deferred during liquidation or recovery. The scheduled-boundary snapshot is preserved and the later reset time is recorded separately. | D10, P1 |
| `TC-RST-003` | Reset | Reset never resets the HWM, and a reset alone does not override U-03 (iv). | U-13, U-03 |
| `TC-DUR-001` | Journal | A duplicate event ID with identical payload is an idempotent no-op. The same ID with a different payload fails closed. | OD-9 |
| `TC-DUR-002` | Journal | If `LIQUIDATION_INTENT` cannot be durably committed, the command is not dispatched and the position is `PENDING_EXECUTION` with `JOURNAL_UNAVAILABLE`. | OD-9 addendum |
| `TC-DUR-003` | Journal | Execution confirmed but the result cannot be durably recorded: the position is not marked closed and the command is not automatically redispatched. | OD-9 addendum |
| `TC-DUR-004` | Recovery | Sequence gaps and corruption fail closed. Uncertain-execution recovery uses authoritative evidence and never infers a fill. | OD-9 |
| `TC-SIM-001` | Simulation | `LIQUIDATED_SIMULATED` appears only in backtests and is never represented as actual execution. Paper bar-only execution stays `PENDING_EXECUTION`. A missing Ask fails a short liquidation closed. Closed-state counting approved (U-08c, P-06). | D12, U-08 |

Proposed additions: 4 + 2 + 2 + 3 + 3 + 4 + 1 = **19**. If approved they would bring the listed total to 119 + 19 = 138. That total is not adopted until the owner approves the additions.
