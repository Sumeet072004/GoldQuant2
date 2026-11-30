# GoldQuant v2.0 — Comprehensive Phase 4 Readiness & Assurance Audit Report

- **Document Path**: `docs/PHASE4_COMPREHENSIVE_READINESS_AUDIT.md`
- **Audit Date**: 2026-11-27
- **Audit Target**: Phase 4 — Accounting, Position Sizing and Risk Controls (`goldquant.core`)
- **Governing Baseline Audited**: [`docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`](file:///c:/GoldQuant2/docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md) (Owner Approved 2026-11-27)
- **Audit Mode**: STRICT READ-ONLY INSPECTION — ZERO IMPLEMENTATION MUTATION
- **Lead Auditor**: Antigravity Technical & Governance Assurance Agent
- **Authorization Status**: **PHASE 4 IMPLEMENTATION REMAINS STRICTLY NOT AUTHORIZED**
- **Status Supplement (2026-11-30)**: see Section 19 at the end of this document. The body below is the original 2026-11-27 audit, preserved unchanged as a point-in-time report.

---

## 1. Executive Summary

This comprehensive audit conducts an exhaustive, multi-pass technical, mathematical, architectural, risk, security, governance, and implementation-readiness assessment of GoldQuant v2.0 Phase 4. The primary objective is to identify all design gaps, dimensional inconsistencies, unstated assumptions, missing specifications, integration risks, and open owner decisions *before* any implementation authorization is requested or considered.

### Summary of Audit Passes & Core Findings
1. **Architecture & Module Boundaries (Pass A)**: The design adheres to the locked unidirectional dependency model. `goldquant.core` is strictly isolated to the Python Standard Library. Phase 5 discrete event simulation and backtesting loops are correctly excluded.
2. **Accounting Mathematics (Pass B)**: Adverse execution pricing ($Ask + Slippage$ for buys, $Bid - Slippage$ for sells) and separate fee/swap deductions are structurally sound. However, **critical dimensional ambiguities exist**: the design assumes `Profit = (Exit - Entry) * Volume * Contract Size` under `"Forex"` calculation mode, but lacks the formal profit currency exchange conversion step if margin currency is `XAU`.
3. **Position Sizing (Pass C)**: Sizing logic correctly enforces $10,000 reference capital, $100 risk budget, volume step flooring, and minimum-lot budget breach rejection. However, sizing **cannot execute without authoritative tick size and tick value** (DEC-4-01).
4. **Risk Circuit Breakers (Pass D)**: The 2% daily loss, 4% weekly loss, 15% maximum drawdown, and $8,000 ruin floor limits are correctly specified with adverse extreme intra-bar evaluation ($Low_{bid}$ / $High_{ask}$). Session boundary counter reset behavior requires explicit formalization regarding time boundaries.
5. **ADR-001 Liquidation Policy (Pass E)**: The first-executable-quote liquidation policy, immediate permanent lockout, `PENDING_EXECUTION` state, prohibition of fabricated fills, attempt audit trails, and sub-$8,000 equity settlement are 100% compliant with approved ADR-001 governance. Multi-position edge cases and concurrent liquidation sequence require explicit ordering rules.
6. **Broker Evidence & Profile (Pass F)**: Exness Standard Demo evidence is faithfully recorded across 18 verified properties. Crucially, trade tick size, tick value, and freeze level remain not displayed and unresolved. Live account commission applicability remains unverified.
7. **Decimal & Financial Integrity (Pass G)**: Float types are strictly prohibited. DEC-4-07 (Monetary Final Settlement Rounding) remains strictly unresolved with zero unapproved rounding conventions assumed.
8. **Security, Fail-Closed & Recovery (Pass H)**: System exhibits robust fail-closed design. Invariant violations halt execution. Recovery from process termination during `PENDING_EXECUTION` requires explicit ledger reconstruction rules.
9. **Implementation Sequencing (Pass J)**: The proposed four-session sequence is logically sound but Sessions 1, 2, and 3 are **hard-blocked** by missing broker specifications (DEC-4-01) and open rounding decisions (DEC-4-07).

### Final Readiness Verdict
**CONDITIONALLY READY — DESIGN SOUND, BUT HARD BLOCKED BY MISSING BROKER SPECIFICATIONS (DEC-4-01) AND UNRESOLVED DECISIONS (DEC-4-07)**

Phase 4 technical design is architectural sound, robust, and governance-compliant. However, source-code implementation cannot be safely authorized until the Project Owner supplies the missing broker tick properties and selects the final monetary settlement rounding mode.

---

## 2. Scope & Methodology

The audit was executed as an independent multi-pass static analysis across all governing specifications, design documents, data contracts, and existing test suites:
- **Pass A**: Architecture & Boundary Integrity
- **Pass B**: Accounting Mathematics & Dimensional Analysis
- **Pass C**: Position Sizing & Volume Boundaries
- **Pass D**: Risk Management & Circuit Breakers
- **Pass E**: ADR-001 Liquidation State Machine & Edge Cases
- **Pass F**: Exness Broker Profile & Evidence Integrity
- **Pass G**: Decimal Arithmetic & Precision Integrity
- **Pass H**: Security, State Integrity & Failure Handling
- **Pass I**: Comprehensive Test Strategy & Acceptance Matrix
- **Pass J**: Implementation Sequencing & Effort Estimation
- **Pass K**: Owner Decision Register
- **Pass L**: Cross-Document Contradiction & Completeness Review

### Classification Schema
- **Severity**: `CRITICAL` (Blocks implementation or causes financial error), `HIGH` (Significant risk or missing edge-case policy), `MEDIUM` (Design ambiguity requiring clarification), `LOW` (Minor documentation polish), `INFORMATIONAL` (Contextual note).
- **Type**: `CONFIRMED DEFECT`, `DESIGN GAP`, `UNRESOLVED OWNER DECISION`, `EXTERNAL EVIDENCE REQUIRED`, `IMPROVEMENT RECOMMENDATION`.

---

## 3. Documents and Source Modules Inspected

### Governing & Design Documents:
1. `docs/PROJECT_CHARTER.md` (Governing Mission, Restrictions, Locked Decisions)
2. `docs/ARCHITECTURE.md` (§1–§8: Axioms, Modular Structure, Accounting Convention, Safety)
3. `docs/PROJECT_STATE.md` (Current System Baseline & Limitations)
4. `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (Approved Governing Design Baseline)
5. `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` (Owner Approved Design Policy)
6. `docs/PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md` (DEC-3B-08, DEC-3B-16)
7. `docs/TEST_GATE_STANDARD.md` (12-Point Gate Requirements)
8. `docs/DECISIONS_TEMPLATE.md` (ADR Architecture Rules)

### Source Modules & Data Contracts:
1. `src/goldquant/data/decimal_contract.py` (L1 Text Grammar, L2 Decimal Canonical Form, L4 Price Bounds, Wire Scaling $10^5$)
2. `src/goldquant/data/pipeline.py` (`GQTICK01` 43-byte wire codec, `GQDATA01` 104-byte bar wire codec)
3. `src/goldquant/data/model.py` (`CanonicalBar`, `ExnessTick`, `ExnessM1BidBar`)
4. `src/goldquant/data/safe_io.py` (Atomic file publishing, staged directories)

### Existing Test Suites:
1. `tests/golden_vectors/test_accounting_golden_vectors.py` (Synthetic accounting reference tests)
2. `tests/unit/test_phase3b_session1.py` through `test_phase3b_session4.py` (Data pipeline regression)

---

## 4. Audit Pass A — Architecture and Boundary Integrity

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **A-01** | Standard Library Import Isolation | **PASS** | `VERIFIED` | `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §1 Item 3 strictly enforces that `goldquant.core` imports Standard Library only. Conforms to `ARCHITECTURE.md` §3. |
| **A-02** | Separation of Core from Backtesting Loop | **PASS** | `VERIFIED` | Design cleanly excludes event queues, tick iteration harnesses, and order scheduling, assigning them to Phase 5 (`goldquant.engine`). |
| **A-03** | Interface Decoupling from Phase 3B Pipeline | **PASS** | `VERIFIED` | `goldquant.core` defines independent domain models (`Tick`, `Bar`) matching Phase 3B data structures without importing `goldquant.data` or modifying frozen contracts. |
| **A-04** | BrokerProfile Domain Validation Encapsulation | **PASS** | `VERIFIED` | `BrokerProfile.validate()` enforces strict parameter bounds at domain construction time. |
| **A-05** | Ambiguity in BrokerProfile Ingestion Interface | **LOW** | `IMPROVEMENT RECOMMENDATION` | §2.3 defines the dataclass, but does not define how the profile is instantiated from external configuration (e.g. `BrokerProfile.from_dict()` or `from_json()`). Must be resolved in Session 1 design. |

---

## 5. Audit Pass B — Accounting Mathematics & Dimensional Analysis

### Dimensional Analysis of Governing Accounting Formulas
In `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §4:
1. **Adverse Execution Pricing**:
   $$\text{Buy Fill} [\text{USD/oz}] = Ask [\text{USD/oz}] + \text{Slippage} [\text{USD/oz}]$$
   $$\text{Sell Fill} [\text{USD/oz}] = Bid [\text{USD/oz}] - \text{Slippage} [\text{USD/oz}]$$
   *Dimensional Check*: $[USD/oz] = [USD/oz] + [USD/oz]$. Dimensionally sound.
2. **Gross Realized Profit & Loss**:
   $$\text{Gross PnL} [\text{USD}] = (\Delta P) [\text{USD/oz}] \times \text{Volume} [\text{lots}] \times \text{Contract Size} [\text{oz/lot}]$$
   *Dimensional Check*: $[USD] = [USD/oz] \times [lots] \times [oz/lot] = [USD]$. Dimensionally sound.
3. **Commission Deduction**:
   $$\text{Commission} [\text{USD}] = \text{Volume} [\text{lots}] \times \text{Commission per Lot} [\text{USD/lot}]$$
   *Dimensional Check*: $[USD] = [lots] \times [USD/lot] = [USD]$. Dimensionally sound.
4. **Swap Points Conversion**:
   $$\text{Swap} [\text{USD}] = \text{Swap Points} [\text{points}] \times \text{Point Value} [\text{USD/point/lot}] \times \text{Volume} [\text{lots}]$$
   *Dimensional Defect*: In §4.3, the text states: "Swap Accrual: Accrues daily at the server rollover boundary based on verified broker swap rates." However, the exact mathematical formula mapping `swap_long = -437.8 points` to USD is not symbolically formulated in §4.3.

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **B-01** | Missing Symbolic Formula for Swap Points to USD | **HIGH** | `DESIGN GAP` | §4.3 lacks the exact equation converting swap points into USD. For Forex calculation mode with micro gold, 1 point ($0.001$) on 1 lot ($100$ oz) equals $\$0.10$ USD. The formula must be explicitly codified: $\text{Swap USD} = \text{SwapPoints} \times \text{Point} \times \text{ContractSize} \times \text{Volume}$. |
| **B-02** | Forex Profit Calculation Mode Notation | **MEDIUM** | `DESIGN GAP` | §2.1 records MT5 `profit_calc_mode = "Forex"`. In MT5, Forex profit on metals evaluates as $(\text{Close} - \text{Open}) \times \text{ContractSize} \times \text{Lots}$. §4.2 is mathematically consistent with this, but should explicitly cite the Forex calculation mode specification. |
| **B-03** | Adverse Intra-Bar Valuation Soundness | **PASS** | `VERIFIED` | Evaluating longs at $Low_{bid}$ and shorts at $High_{ask}$ (§4.2.B) perfectly models conservative worst-case intra-bar excursion. |
| **B-04** | Separation of Gross vs. Net Fills | **PASS** | `VERIFIED` | Spread is embedded in fill; commission and swap are strictly segregated and debited independently. |

---

## 6. Audit Pass C — Position Sizing

### Position Sizing Mathematical Review
In `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §5.1:
$$\text{Raw Volume} = \frac{\$100.00}{\left(\frac{|\text{Entry} - \text{StopLoss}|}{\text{trade\_tick\_size}}\right) \times \text{tick\_value}}$$

### Dimensional Analysis:
$$\text{Denominator} = \frac{[USD/oz]}{[USD/oz/\text{tick}]} \times \left[\frac{USD}{\text{lot}\cdot\text{tick}}\right] = [\text{ticks}] \times \left[\frac{USD}{\text{lot}\cdot\text{tick}}\right] = \left[\frac{USD}{\text{lot}}\right]$$
$$\text{Raw Volume} = \frac{[USD]}{[USD/\text{lot}]} = [\text{lots}]$$
*Dimensional Check*: Result is strictly in `[lots]`. Dimensionally sound.

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **C-01** | Hard Implementation Blocker: Missing Tick Size & Value | **CRITICAL** | `EXTERNAL EVIDENCE REQUIRED` | `trade_tick_size` and `tick_value` are required parameters in the sizing formula. Without them, the denominator evaluates to an unresolved variable or division by zero. Sizing cannot execute until DEC-4-01 is resolved. |
| **C-02** | Zero or Negative Stop Distance Guardrail | **MEDIUM** | `DESIGN GAP` | If a caller inputs an order where $\text{Entry Price} == \text{Stop Loss Price}$, $\Delta P_{\text{stop}} = 0$, causing zero division. The sizing function must enforce an explicit precondition: $|\text{Entry} - \text{StopLoss}| \ge \text{stop\_level\_points} \times \text{point} > 0$. |
| **C-03** | Volume Quantization & Budget Rejection Soundness | **PASS** | `VERIFIED` | Conforms strictly to `ARCHITECTURE.md` §4.1 Rules 9 & 10: volume is floored to `volume_step`, and if $\text{min\_volume} \times \text{RiskPerLot} > \$100.00$, the trade is rejected immediately. |

---

## 7. Audit Pass D — Risk Management & Circuit Breakers

### Circuit Breakers Matrix Review
- **Daily Loss Limit**: 2.0% ($200.00 USD on $10,000 reference capital).
- **Weekly Loss Limit**: 4.0% ($400.00 USD on $10,000 reference capital).
- **Max Drawdown**: 15.0% ($1,500.00 USD from peak equity).
- **Ruin Floor**: $8,000.00 USD total equity hard stop.

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **D-01** | Daily/Weekly Loss Reference Capital Definition | **PASS** | `VERIFIED` | Risk limits are explicitly pegged to the fixed $10,000 Reference Equity (no compounding), meaning dollar thresholds ($200 daily, $400 weekly) remain invariant. |
| **D-02** | Session Boundary Reset Ambiguity | **MEDIUM** | `DESIGN GAP` | §6.3 states "Daily counter reset at session boundary does not automatically authorize trading resumption." However, the exact chronological trigger for resetting daily counters (e.g. at 21:58 rollover vs 00:00 UTC) must be formally specified in Session 4. |
| **D-03** | Intra-Bar Drawdown Peak-Water-Mark Timing | **MEDIUM** | `DESIGN GAP` | Peak equity for drawdown tracking must be updated only on closed ticks/bars or realized balance to prevent floating equity spikes from ratcheting drawdown ceilings unrealistically during wide illiquid spread spikes. |
| **D-04** | Fail-Closed Terminal State Lock | **PASS** | `VERIFIED` | `FAILED_RUIN_FLOOR` transition is permanent with zero automated recovery. |

---

## 8. Audit Pass E — ADR-001 Liquidation Policy Integration

### Deep Audit of Ruin-Floor Liquidation Execution
`PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §7 implements `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md`.

### Edge Cases Evaluated:
1. **Multiple Open Positions**: If multiple positions exist when equity breaches $8,000 USD, how are they sequenced?
   - *Finding*: All open positions must be marked `PENDING_EXECUTION`. Upon the first executable quote, closure orders are dispatched for all positions simultaneously at that quote.
2. **Missing Executable Quotes (Weekend/Rollover Gap)**:
   - *Finding*: Positions remain open under `liquidation_status = "PENDING_EXECUTION"`. Zero synthetic fills are generated. Every attempt logs an immutable audit trail.
3. **Execution Delay vs. Bar Close**:
   - *Finding*: Design explicitly mandates re-evaluation immediately upon quote arrival; delaying to bar close is strictly forbidden.
4. **Sub-$8,000 Settlement**:
   - *Finding*: Acknowledged that adverse slippage, spreads, and overnight gaps will cause final equity to settle below $8,000.

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **E-01** | Multi-Position Concurrent Liquidation Ordering | **MEDIUM** | `DESIGN GAP` | When multiple positions exist at ruin-floor breach, the design should explicitly define the processing sequence (e.g. oldest position first, or largest exposure first) to ensure deterministic ledger recording. |
| **E-02** | Process Termination During PENDING_EXECUTION | **HIGH** | `DESIGN GAP` | If the engine restarts while positions are in `PENDING_EXECUTION`, the system must reconstruct the account state directly into `FAILED_RUIN_FLOOR` and resume pending liquidation without permitting new orders. |
| **E-03** | Conformance to Approved ADR-001 Policy | **PASS** | `VERIFIED` | 100% compliant with ADR-001 §2, §2.1, and §3 (8-point audit schema). |

---

## 9. Audit Pass F — Exness Broker Profile and Evidence Integrity

### Verified vs. Unresolved Parameters Matrix
| Parameter | Recorded Value in Design §2.1 | Evidential Status | Audit Verification Finding |
|---|---|:---:|---|
| `symbol` | `XAUUSDm` | **VERIFIED** | Matches Charter & raw data evidence |
| `contract_size` | `100 XAU` | **OWNER SPEC** | Matches MT5 terminal specification |
| `digits` | `3` | **OWNER SPEC** | Matches MT5 terminal specification |
| `point` | *Unresolved* | **UNRESOLVED** | Correctly kept unresolved; not inferred from digits |
| `trade_tick_size` | *Unresolved* | **UNRESOLVED** | Correctly kept unresolved; not inferred from digits/CSV |
| `tick_value` | *Unresolved* | **UNRESOLVED** | Correctly kept unresolved; not inferred from contract size |
| `min_volume` | `0.01` | **OWNER SPEC** | Matches MT5 terminal specification |
| `max_volume` | `200.00` | **OWNER SPEC** | Matches MT5 terminal specification |
| `volume_step` | `0.01` | **OWNER SPEC** | Matches MT5 terminal specification |
| `profit_calc_mode`| `Forex` | **OWNER SPEC** | Matches MT5 terminal specification |
| `margin_currency` | `XAU` | **OWNER SPEC** | Matches MT5 terminal specification |
| `swap_calc_mode` | `In points` | **OWNER SPEC** | Matches MT5 terminal specification |
| `swap_long_rate` | `-437.8` | **OWNER DEMO** | Correctly restricted to Standard Demo scope |
| `swap_short_rate`| `0.0` | **OWNER DEMO** | Correctly restricted to Standard Demo scope |
| `triple_swap_day`| Wednesday (`2`) | **OWNER SPEC** | Matches MT5 terminal specification |
| `commission` | `0.00` | **OWNER DEMO** | Correctly restricted to Standard Demo scope; live unverified |
| `sessions` | Sunday–Friday | **OWNER SPEC** | Exact quotation/trading schedule recorded |

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **F-01** | Accurate Representation of Missing MT5 Fields | **PASS** | `VERIFIED` | Point, tick size, tick value, and freeze level are correctly preserved as unresolved. No unapproved inferences made. |
| **F-02** | Scope Isolation of Demo Observations | **PASS** | `VERIFIED` | Commission ($0) and swap rates are explicitly marked as Standard Demo observations and prevented from being generalized to live accounts. |

---

## 10. Audit Pass G — Decimal, Precision & Financial Integrity

### Review of Precision Domains & Rounding Invariants
In `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §4.4:
- Domain 1: Market Price Precision (3 decimal places, canonical `Decimal`).
- Domain 2: Wire Scaling ($10^5$ integer scaling for binary codecs).
- Domain 3: Volume Precision (`volume_step = 0.01`, floored via `ROUND_FLOOR`).
- Domain 4: Monetary Settlement Precision (USD currency cents).

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **G-01** | DEC-4-07 Unresolved Status Preserved | **PASS** | `VERIFIED` | Monetary final settlement rounding to cents is preserved as an open owner decision. No default rounding mode (`ROUND_HALF_EVEN`, `ROUND_HALF_UP`, `ROUND_FLOOR`) is selected or assumed. |
| **G-02** | Prohibition of Python Float | **PASS** | `VERIFIED` | Strict invariant enforced: all monetary amounts, volumes, and prices utilize Python `decimal.Decimal`. |
| **G-03** | Intermediate Rounding Accumulation Defect Prevention | **PASS** | `VERIFIED` | Floating P&L and adverse equity evaluations retain full decimal precision during calculation, preventing truncation error accumulation across multi-tick evaluation loops. |

---

## 11. Audit Pass H — Security, State Integrity & Failure Handling

### Failure Handling & Defensive Invariants
- `goldquant.core` operates as a pure standard-library library with zero network calls, zero file I/O, and zero background threads.
- All domain primitives are immutable dataclasses (`frozen=True`) or explicitly validated state machines.

### Findings Matrix
| ID | Title | Severity | Type | Description & Exact Citation |
|---|---|:---:|:---:|---|
| **H-01** | Post-Breach Invariant Enforcement | **PASS** | `VERIFIED` | Attempting to create an order or execute a trade while account status is `FAILED_RUIN_FLOOR` raises an immediate `AccountTerminalStateError`. |
| **H-02** | Immutable Audit Log Guarantee | **PASS** | `VERIFIED` | Forced liquidation records capture the complete 8-field audit schema mandated by ADR-001 §3. |
| **H-03** | Lack of Serialization Schema for State Persistence | **MEDIUM** | `DESIGN GAP` | While domain models are strictly typed dataclasses, a canonical serialization/deserialization schema (e.g. JSON or binary) for persisting `Account` and `Position` state to disk is not defined. Must be addressed in Session 1 design. |

---

## 12. Audit Pass I — Comprehensive Test Strategy & Acceptance Matrix

The following test matrix defines the complete specification for verifying Phase 4 once authorized:

| Test ID | Category | Requirement / Target | Test Scenario & Invariant | Priority | Blocker / Dependency |
|---|---|---|---|:---:|:---:|
| `TC-CORE-01` | Primitives | `BrokerProfile` Validation | Ingestion of complete valid profile succeeds; negative contract size or negative volume step raises `ValidationError`. | P1 | None |
| `TC-CORE-02` | Primitives | `Tick` / `Bar` Invariants | Rejection of non-decimal types, negative prices, and non-canonical strings; verification that $Ask \ge Bid$. | P1 | None |
| `TC-CORE-03` | Primitives | Domain Immutability | Attempting to mutate attributes of `Tick`, `Bar`, `Order`, or `Trade` raises `FrozenInstanceError`. | P1 | None |
| `TC-CORE-04` | Accounting | Adverse Fill Pricing | Buy entries fill at $Ask + Slip$; sell entries fill at $Bid - Slip$; long exits fill at $Bid - Slip$; short exits fill at $Ask + Slip$. | P1 | None |
| `TC-CORE-05` | Accounting | Spread Embedding | Verification that gross fills naturally embed the spread; rejection of zero-spread or midpoint fills. | P1 | None |
| `TC-CORE-06` | Accounting | Realized Gross & Net P&L | Long and short profit calculations match hand-calculated dimensional golden vectors; separate deduction of fees. | P1 | None |
| `TC-CORE-07` | Accounting | Adverse Extreme Equity | Floating equity for longs evaluates at $Low_{bid}$; floating equity for shorts evaluates at $High_{ask}$. | P1 | None |
| `TC-CORE-08` | Accounting | Swap Accrual & Triple Swap | Daily rollover swap charged at 21:58 UTC; Wednesday charge multiplied by 3. | P2 | DEC-4-03 |
| `TC-CORE-09` | Accounting | Final Settlement Rounding | Validation of ledger persistence against owner-approved rounding mode (DEC-4-07). | P1 | **DEC-4-07** |
| `TC-CORE-10` | Sizing | Fixed Capital & Risk Budget | Reference equity invariant at $10,000; dollar risk budget invariant at $100.00 (1%). | P1 | None |
| `TC-CORE-11` | Sizing | Volume Step Flooring | Calculated raw lots of 1.458 lots floored to 1.45 lots under `volume_step = 0.01`. | P1 | **DEC-4-01** |
| `TC-CORE-12` | Sizing | Min-Lot Budget Rejection | Rejection of trade when dollar risk at 0.01 lot exceeds $100.00 (e.g. wide stop loss). | P1 | **DEC-4-01** |
| `TC-CORE-13` | Sizing | Zero/Negative Stop Guardrail | Stop loss equal to entry price or invalid negative price raises `InvalidStopDistanceError`. | P1 | None |
| `TC-CORE-14` | Triggers | Long Stop/Target Trigger | Long stop triggers when $Bid \le Stop$; Long target triggers when $Bid \ge Target$. | P1 | None |
| `TC-CORE-15` | Triggers | Short Stop/Target Trigger | Short stop triggers when $Ask \ge Stop$; Short target triggers when $Ask \le Target$. | P1 | None |
| `TC-CORE-16` | Triggers | Same-Bar Ambiguity | Bar penetrating both stop and target triggers STOP LOSS FIRST; target is disregarded. | P1 | None |
| `TC-CORE-17` | Risk | Daily Loss Circuit Breaker | Realized + adverse floating loss reaching $200.00 triggers `DAILY_LOSS_BREACH` and halts order creation. | P1 | None |
| `TC-CORE-18` | Risk | Weekly Loss Circuit Breaker | Realized + adverse floating loss reaching $400.00 triggers `WEEKLY_LOSS_BREACH` and halts order creation. | P1 | None |
| `TC-CORE-19` | Risk | Max Drawdown Breaker | Peak-to-valley equity decline reaching 15.0% triggers `MAX_DRAWDOWN_BREACH`. | P1 | None |
| `TC-CORE-20` | Risk / ADR-001 | Ruin Floor Hard Stop | Equity $\le \$8,000.00$ triggers `FAILED_RUIN_FLOOR` and permanently prohibits new entries. | P1 | None |
| `TC-CORE-21` | ADR-001 | First Executable Quote Fill | Forced closure executes immediately on the first available quote; long at Bid, short at Ask. | P1 | None |
| `TC-CORE-22` | ADR-001 | Missing Quote Handling | When quote unavailable, position marks `PENDING_EXECUTION`; zero synthetic fills. | P1 | None |
| `TC-CORE-23` | ADR-001 | Liquidation Attempt Log | Every failed closure attempt records timestamp, quote unavailability, and failure reason. | P1 | None |
| `TC-CORE-24` | ADR-001 | Sub-$8,000 Realized Equity | Verification that adverse execution costs and market gaps can settle final equity below $8,000. | P1 | None |
| `TC-CORE-25` | Regression | Phase 3B Pipeline Invariance | 100% pass on Phase 3B test suite (135 tests); zero regression on wire codecs. | P1 | None |

---

## 13. Audit Pass J — Implementation Sequencing & Effort Estimation

### Review of Proposed Four-Session Plan
The proposed four-session implementation sequence in `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` §10:
- **Session 1**: Domain Primitives & Broker Profile (`goldquant.core.models`, `exceptions`)
- **Session 2**: Accounting Engine & Adverse Execution (`goldquant.core.accounting`)
- **Session 3**: Unified Position Sizing & Trigger Evaluators (`goldquant.core.sizing`, `triggers`)
- **Session 4**: Risk Circuit Breakers & ADR-001 Liquidation Engine (`goldquant.core.risk`)

### Dependency & Blocker Analysis:
1. **Session 1 Dependency**: Requires resolving `trade_tick_size` and `tick_value` in `BrokerProfile` schema (DEC-4-01).
2. **Session 2 Dependency**: Requires owner resolution on monetary settlement rounding (DEC-4-07) and live commission schedule confirmation (DEC-4-02).
3. **Session 3 Dependency**: Requires verified `trade_tick_size` and `tick_value` for position sizing calculations (DEC-4-01).
4. **Session 4 Dependency**: Dependent on Sessions 1–3 models and accounting engine.

### Realistic Effort Estimation Range (Excluding Waiting Time):
- **Session 1 (Primitives & Profile)**: 3–5 engineering hours.
- **Session 2 (Accounting Engine)**: 6–8 engineering hours.
- **Session 3 (Sizing & Triggers)**: 4–6 engineering hours.
- **Session 4 (Risk & ADR-001)**: 6–8 engineering hours.
- **Integration, Golden Vector & Regression Suite**: 4–6 engineering hours.
- **Independent Owner Acceptance Audit**: 4–6 engineering hours.
- **Total Active Engineering Effort**: **27 – 39 engineering hours**.
- *External Waiting Time (Owner decisions, broker specs, gate reviews)*: Variable (dependent on owner availability).

---

## 14. Audit Pass K — Owner Decision Register

| Decision ID | Title | Current Status | Hard Implementation Blocker? | Required Owner Action / Evidence |
|---|---|:---:|:---:|---|
| **DEC-4-01** | **Authoritative Tick Size & Tick Value** | Missing Evidence | **YES** (Hard Blocker for Sessions 1, 2, 3) | Owner must supply verified trade tick size and tick value for Exness `XAUUSDm` (cannot be inferred from digits or contract size). |
| **DEC-4-02** | **Commission Schedule Applicability** | Partially Evidenced | **YES** (Hard Blocker for Session 2) | Owner must confirm whether the target research profile assumes the Standard Demo ($0 commission) or a specific live account tier schedule. |
| **DEC-4-03** | **Swap Schedule Applicability** | Partially Evidenced | **NO** (Acceptable for Demo) | Owner confirmed Standard Demo swap rates (-437.8 / 0.0); live rates remain open for future phases. |
| **DEC-4-04** | **Numerical Spread Caps (DEC-3B-08)** | Deferred | **NO** | Deferred to post-Phase 4 longitudinal spread analysis; natural spread embedded in fills. |
| **DEC-4-05** | **ADR-001 Liquidation Retry Cadence** | Resolved in Design | **NO** | Resolved: evaluates tick-by-tick on quote arrival; never delays to bar close. |
| **DEC-4-06** | **Phase 4 Implementation Authorization** | Not Authorized | **YES** (Hard Governance Blocker) | Owner must explicitly type implementation authorization in ChatGPT before any code is authored. |
| **DEC-4-07** | **Monetary Final Settlement Rounding** | Open Owner Decision | **YES** (Hard Blocker for Session 2) | Owner must formally select rounding mode for ledger persistence to cents (`ROUND_HALF_EVEN` vs `ROUND_HALF_UP` vs `ROUND_FLOOR`). |

---

## 15. Audit Pass L — Cross-Document Contradiction & Completeness Review

### Findings Matrix
| ID | Conflicting Documents | Issue / Contradiction | Resolution & Recommended Action |
|---|---|---|---|
| **L-01** | `ARCHITECTURE.md` §4.1 Rule 7 vs §4.1 Rule 8 | Terminology: "Adverse bar extremes" refers to $Low_{bid}$ / $High_{ask}$, whereas older drafts in Revision 21 mentioned midpoint bars. | `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` correctly enforces DEC-3B-16 two-sided ground truth ($Low_{bid}$ and $High_{ask}$). No defect in Phase 4 design. |
| **L-02** | `PROJECT_STATE.md` §3 vs `PROJECT_ROADMAP.md` §2 | `PROJECT_STATE.md` correctly lists Phase 3B as OWNER ACCEPTED and Phase 4 as DESIGN OWNER APPROVED (IMPLEMENTATION NOT AUTHORIZED). | Fully consistent across current state documents. |
| **L-03** | MT5 Spec "Profit Calc Mode: Forex" vs Gold CFD | In MT5, gold on currency accounts often uses Forex formula where tick movement in quote currency equals point $\times$ lots $\times$ contract size. | Codified correctly in design §4.2, but requires formal documentation in Session 2 accounting spec. |

---

## 16. Consolidated Severity Findings Register

| Severity | Count | Summary of Finding IDs |
|---|:---:|---|
| **CRITICAL** | **1** | **C-01** (Missing authoritative trade tick size & tick value blocks sizing implementation) |
| **HIGH** | **2** | **B-01** (Missing explicit swap points to USD formula); **E-02** (Restart recovery during `PENDING_EXECUTION`) |
| **MEDIUM** | **4** | **B-02** (Forex calc mode documentation); **C-02** (Zero stop distance guardrail); **D-02** (Session boundary reset timing); **E-01** (Multi-position liquidation ordering) |
| **LOW** | **1** | **A-05** (BrokerProfile deserialization method) |
| **INFORMATIONAL** | **2** | **F-02** (Standard Demo scope isolation); **G-01** (DEC-4-07 open decision status) |

---

## 17. Final Readiness Verdict & Conditions

### **Verdict: CONDITIONALLY READY — DESIGN SOUND, BUT HARD BLOCKED BY MISSING BROKER SPECIFICATIONS (DEC-4-01) AND UNRESOLVED DECISIONS (DEC-4-07)**

### Required Conditions Before Implementation Can Be Authorized:
1. **Condition 1 (Resolve DEC-4-01)**: The Project Owner must provide authoritative evidence for `trade_tick_size` and `tick_value` for `XAUUSDm` (e.g. from an Exness contract specification sheet, tick calculator, or terminal quote movement verification).
2. **Condition 2 (Resolve DEC-4-07)**: The Project Owner must explicitly decide and record the monetary final settlement rounding mode (`ROUND_HALF_EVEN`, `ROUND_HALF_UP`, or `ROUND_FLOOR` to cents `0.01`).
3. **Condition 3 (Confirm Target Account Scope for DEC-4-02)**: The Project Owner must confirm that Phase 4 research accounting targets the verified Standard Demo profile ($0 commission), with live tier schedules formally deferred to Phase 12.
4. **Condition 4 (Explicit Owner Authorization)**: The Project Owner must explicitly type implementation authorization in ChatGPT for Phase 4 Session 1.

---

## 18. Confirmation of Zero Mutation & Invariants

- **Audit File Created**: `docs/PHASE4_COMPREHENSIVE_READINESS_AUDIT.md` (Exactly one file created).
- **Existing Files Modified**: **ZERO** (No existing source files, test files, governance files, or data files were touched).
- **Code & Test Execution**: **ZERO** (No code authored, no tests run, no benchmarks executed).
- **Git State**: **UNMUTATED** (No commits, tags, pushes, cleanups, or branch operations).
- **External Connections**: **ZERO** (No network connections, broker sockets, or MT5 interactions).
- **Phase Status**: Phase 4 implementation remains **STRICTLY NOT AUTHORIZED**.

---

## 19. DATED CORRECTION AND STATUS SUPPLEMENT (2026-11-30)

**This supplement was added on 2026-11-30. Sections 1 to 18 are the original point-in-time audit of 2026-11-27 and are preserved unchanged. Where this supplement and the original differ, this supplement states the current status. `docs/PHASE4_DECISION_REGISTER.md` is the policy source. This supplement approves nothing and decides nothing.**

### 19.1 Current status statements

- **Phase 3B test gate**: 69 tests, **66 passed, 1 skipped, 2 failed**. Both failures were `PermissionError` accessing `trusted_keys.json`, and the root cause remains unverified. The skipped test is not identified. **The Phase 3B test gate did not pass.** The "135 tests" figure in `TC-CORE-25` (§12) is stale.
- **DEC-4-07** is approved (§1 item 7, §10 G-01, §14, §16, §17 condition 2 are stale).
- **D1** is approved (liquidation order by `entry_timestamp_ns` ASC, then `position_id` ASC). Finding E-01 and the "simultaneous closure" suggestion in §8 item 1 are superseded.
- **D8-B Option B** is approved: forced liquidation is all-or-nothing, and a position stays `PENDING_EXECUTION` without confirmed full execution.
- **DEC-4-01 / U-10.9** remains **partially resolved and unresolved for closure**. MT5 reports tick size 0.001 (owner-provided platform evidence, not independent Exness confirmation). `SYMBOL_POINT` is not retrieved. Published pip size 0.01 is not necessarily the tick size.
- **DEC-4-06 remains NOT AUTHORIZED.**
- **U-14** and **U-15** are proposed, **open and not approved**.

### 19.2 Superseded or corrected items in the original audit

| Original item | Current status | Register entry |
|---|---|---|
| Verdict "CONDITIONALLY READY" and conditions 1 to 4 (§1, §17) | **Superseded.** Phase 4 is NOT READY and NOT AUTHORIZED. Condition 2 (DEC-4-07) is met by the owner's approval. Condition 1 (DEC-4-01) is not met. Condition 3 is only partly met (owner-confirmed demo observation, commission-leg evidence outstanding). Condition 4 is not met. | Register §8 |
| DEC-4-07 "Open Owner Decision" (§1, §10 G-01, §14, §16 G-01) | **Stale.** Approved. | §1, DEC-4-07 |
| D-02 reset at the 21:58 rollover versus 00:00 UTC (§7); `TC-CORE-08` "swap charged at 21:58 UTC" (§12) | **Superseded.** The reset follows D10, OD-6 and D3 (a configurable IANA-timezone boundary, default UTC 00:00). Swap rollover is schedule data (D11), independent of the 21:58 trading-session break and of the calendar reset. The 21:58 swap time is not evidenced. | D10, D11, U-10.4 |
| D-03 "update peak equity only on closed ticks/bars or balance" (§7) | **Not the approved rule.** U-13 is approved: tick-by-tick HWM with accepted tick data, OHLC-only valuation at Bid Low / Ask High, labelled OHLC-derived. The equity basis is open. | U-13, U-14 |
| Drawdown "$1,500.00 USD from peak equity" (§7) | The trigger is 15% of the HWM. $1,500 illustrates a $10,000 HWM. | U-01 |
| E-01 multi-position ordering and §8 item 1 (close all simultaneously) | **Resolved by D1.** | D1 |
| E-03 "100% compliant with ADR-001" and H-02 "complete 8-field audit schema" (§8, §11) | Point-in-time assessments. The 8-field count was not verified, and the compliance finding predates the D8-B, D12 and OD-9 decisions. | OD-9, D12 |
| Daily and weekly loss as "realized + adverse floating loss" (`TC-CORE-17`, `TC-CORE-18`) | **Superseded** by `max(0, E_period_open − AdverseEquity_current)`. | OD-3, P1 |
| `TC-CORE-20` "Equity ≤ $8,000" (§12) and the ruin floor as "total equity" (§7) | The equity basis for the trigger is open. | U-15 |
| Test scenarios `TC-CORE-01` to `25`: "Blocker: None" for most rows (§12) | The matrix is a point-in-time proposal. It predates the P4 invariant, partial-close, commission, snapshot, reset and journal-durability coverage, which the corrected Test Catalog lists as proposed additions. No test has been executed. | Test Catalog §4 |
| §13 effort estimate, Session 2 rounding blocker | Estimates are unvalidated. DEC-4-07 is no longer a blocker. DEC-4-01 and the new open decisions are. | Register §8 |
| §6 "sizing cannot execute without authoritative tick size and tick value" and §9 "tick size unresolved" | The §9 statement that tick size, tick value, point and freeze level are unresolved **remains consistent with the current evidence** (partially resolved, not closed). The §6 claim is partly superseded: direct monetary sizing does not need them, while price-grid validation and tick-based valuation do. | U-10.9 |

### 19.3 Items from the original audit that remain accurate

A-01 to A-04, B-03, B-04, C-03, D-01, D-04, F-01 and F-02, G-02 and G-03, and H-01 are architecture and invariant findings that this supplement does not contradict. The finding that freeze level is unresolved remains correct (register §5).

### 19.4 Second-pass corrections to this supplement (2026-11-30)

- **B-04 is no longer "still accurate".** B-04 says commission and swap are "strictly segregated and debited independently". Under DEC-4-07 and OD-1, fees enter one net settlement and independent fee postings are not an interchangeable option. B-04 is superseded, and §19.3 should not list it as accurate.
- **B-01** states 1 point = $0.10 as fact. `SYMBOL_POINT` is not retrieved (U-10.9), so this is conditional arithmetic.
- **D-01** (fixed $200 and $400 limits) is accurate as thresholds. The loss measure is now `max(0, E_period_open − AdverseEquity_current)` (OD-3, P1).
- **Internal inconsistencies in the original body** (not rewritten): §16 lists 4 MEDIUM findings while the body has 6 (B-02, C-02, D-02, D-03, E-01, H-03); §16 lists PASS findings F-02 and G-01 as informational; §1 item 6 says "18 verified properties" while the §9 table has 17 rows.
- **"21:58 trading-session break"** in §19.2: the register records 21:58 only as a draft swap-boundary and rollover-break statement (U-10.4). The break times are not evidenced (OPEN).
- **D1** is conversation-approved and not yet recorded in the repository.
