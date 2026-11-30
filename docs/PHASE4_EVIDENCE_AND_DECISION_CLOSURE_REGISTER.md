# GoldQuant v2.0 — Phase 4: Evidence and Decision Closure Register

- **Document Path**: `docs/PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: Governance Tracking, Audit Reconciliations & Blocker Resolution
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment)**: This draft is **not the authoritative decision record**. `docs/PHASE4_DECISION_REGISTER.md` is the policy source, and where the two differ the Decision Register governs. Corrected passages are marked **[CORRECTED]**. The original text of corrected claims is summarized in the correction so the history stays visible. In particular, this document's earlier claims that DEC-4-01, DEC-4-03 and GAP-01 broker evidence were "CLOSED" through Exness Support written confirmation are **not supported**: the Support artifact is not in the repository, and the latest owner-reported Support reply did not confirm tick size for the suffixed symbol (register REG-STALE-01, U-10.9). DEC-4-07 and D1 (liquidation ordering) are approved. DEC-4-06 remains NOT AUTHORIZED. This correction makes no owner decision.

---

## 1. Audit Reconciliation & Findings Disposition

Independent verification and disposition of all 10 findings from `docs/PHASE4_COMPREHENSIVE_READINESS_AUDIT.md`:

| Audit ID | Title | Original Severity | Verified Disposition | Technical Impact & Blocker Analysis | Recommended Disposition | Owner Action Required? |
|---|---|:---:|:---:|---|---|:---:|
| **C-01** | Missing Tick Size & Tick Value | **CRITICAL** | **[CORRECTED] `OPEN — EVIDENCE REQUIRED` (register U-10.9, partially resolved / unresolved for closure)** | The earlier "closed on 2026-11-27 via Exness Support written confirmation ($0.01$ tick size)" claim is unsupported (no artifact in the repository). MT5 reports tick size $0.001$ for `XAUUSDm` on `Exness-MT5Trial6`, which is owner-provided platform evidence and not independent Exness confirmation. Published pip size $0.01$ is not necessarily the tick size. Price-grid validation stays blocked. | Obtain written Exness confirmation or an authoritative specification, `SYMBOL_POINT`, `SYMBOL_DIGITS`, the tick-value volume basis and the stored script output. Do not hardcode. Enforce dynamic tick value handling. | **YES (evidence)** |
| **B-01** | Missing Swap Points Equation | **HIGH** | **[CORRECTED] `OPEN — EVIDENCE REQUIRED`** | The formula is a draft ($\text{Swap USD} = \text{Points} \times \text{Point} \times 100 \times V \times M_{\text{day}}$). `SYMBOL_POINT` has not been retrieved. The seasonal rollover (21:00 / 22:00 GMT+0) and Wednesday multiplier are reported or owner-provided, not independently confirmed, and weekday multipliers are schedule data (D11). | Adopt Eq 9 only as a schedule-driven draft. Evidence per register §7 (D11) is outstanding. | **YES (evidence)** |
| **E-02** | Restart Recovery in PENDING_EXECUTION | **HIGH** | `DESIGN GAP` | Addressed in `PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` §6 (updated for OD-9 journal durability, uncertain execution and no-redispatch). The reasons `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE` and `EXECUTION_UNCERTAIN`, their retry rules and the Phase 4 authoritative-evidence rule were approved on 2026-11-30 (register OD-9 residual, P-08). Field representation and state-name wording remain implementation details. | Adopt §6 recovery protocol in Session 4 implementation once the residual details are settled. | **NO (Engine Design)** |
| **B-02** | MT5 Forex Mode Citation | **MEDIUM** | `DESIGN GAP` | Resolved: explicitly documented in `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` §2. | Adopt Forex mode specification in Session 2 accounting. | **NO** |
| **C-02** | Zero/Negative Stop Distance Guardrail | **MEDIUM** | `DESIGN GAP` | **[CORRECTED]** Proposed (not evidenced): sizing rejects a stop distance of zero or below the broker stops level. The stops level is owner-supplied as 0 (`PROJECT_STATE.md` §5), so the precondition reduces to a distance greater than zero. | Implement validation exception in Session 3. | **NO** |
| **D-02** | Session Boundary Reset Timing | **MEDIUM** | **[CORRECTED] `RESOLVED BY OWNER DECISION (D10, OD-6, D3)`** | The earlier "reset at the 21:58 UTC rollover break, never auto-resume" proposal is superseded. The approved reset is a configurable IANA-timezone boundary (default UTC 00:00, weekly Monday 00:00), with a recorded tzdata version, deferred during liquidation or recovery. A valid reset restores entry eligibility only if all other restrictions are inactive. DST and weekly-expiry rules for non-UTC zones were approved on 2026-11-30 (register U-06, P-10). | Implement per D10 and D3 once authorized. | **NO** |
| **E-01** | Multi-Position Liquidation Ordering | **MEDIUM** | **[CORRECTED] `RESOLVED BY OWNER DECISION (D1, approved)`** | Oldest position first by `entry_timestamp_ns` ASC, then `position_id` ASC. The approval was communicated in conversation and is not yet recorded in the repository. | Adopt the D1 ordering in Session 4. | **NO** |
| **A-05** | BrokerProfile Deserialization | **LOW** | `IMPROVEMENT` | Add `BrokerProfile.from_dict()` and `to_dict()` helpers. | Include in Session 1 models. | **NO** |
| **F-02** | Standard Demo Scope Isolation | **INFO** | `VERIFIED` | Documented: zero commission and swap rates are Standard Demo specific. | Preserve demo-only scope in all profiles. | **NO** |
| **G-01** | DEC-4-07 Unresolved Status | **INFO** | **[CORRECTED] `STALE — DEC-4-07 IS APPROVED`** | The earlier "no rounding mode selected; awaits owner decision" was a point-in-time statement and is stale. DEC-4-07 (`ROUND_HALF_EVEN` to USD 0.01 on one net settlement per trade) was approved on 27 November 2026 (see Section 2). | No owner action needed for DEC-4-07. | **NO** |

---

## 2. Official Owner Decision Register

### DEC-4-01: Exness `XAUUSDm` Contract Specification Completeness
- **Current Status**: **[CORRECTED] PARTIALLY RESOLVED / UNRESOLVED FOR CLOSURE (register U-10.9). NOT CLOSED.** The earlier status "BROKER EVIDENCE PORTION CLOSED" is withdrawn.
- **[CORRECTED] Current evidence (register U-10.9 evidence record)**: MT5 reports `SYMBOL_TRADE_TICK_SIZE = 0.001` and tick values of 0.10 USD for `XAUUSDm` on `Exness-MT5Trial6`. This is owner-provided platform evidence, not independent Exness confirmation. Published pip size $0.01$ is not necessarily the tick size. Exness Support replied that the published specification does not confirm tick size for the suffixed symbol and recommended checking MT5. Neither value is independently confirmed. `SYMBOL_POINT` and `SYMBOL_DIGITS` have not been retrieved. The broker-specific tick-size question is open, and no value may be hardcoded.
- **Earlier claim, retained for history and not established as evidence** (no artifact in the repository; contradicted in status by the Support reply above) — *"Authoritative Broker Evidence (Exness Support Written Confirmation)"*:
  On 2026-11-27, written confirmation was reported from Exness Support for the exact instrument `XAUUSDm` on the Exness MT5 Standard Demo account:
  - `SYMBOL_POINT = 0.001` (price point increment; 3 digits).
  - `SYMBOL_TRADE_TICK_SIZE = 0.01` (minimum price movement / discrete tick grid increment).
  - `Contract Size = 100` troy ounces per lot.
  - `Account Deposit Currency = USD` (previously owner-confirmed; $X_{\text{profit}\to\text{acct}} = 1.0$).
  Exness Support also explicitly stated:
  - `SYMBOL_TRADE_TICK_VALUE` is position-dependent and has no single confirmed fixed value.
  - `SYMBOL_TRADE_TICK_VALUE_PROFIT` is position-dependent and has no single confirmed fixed value.
  - No confirmed value was supplied for `SYMBOL_TRADE_TICK_VALUE_LOSS`.
- **Distinction of Point vs. Tick Size vs. Pip (No Conflation)**:
  - `SYMBOL_POINT` is the smallest unit of quote representation based on Digits. It has not been retrieved from MT5.
  - `SYMBOL_TRADE_TICK_SIZE` is the minimum allowable discrete price movement. **[CORRECTED]** The earlier text fixed it at $0.01$ and derived "1 trade tick equals 10 points". That derivation is withdrawn. MT5 reported $0.001$ (owner-provided platform evidence).
  - A pip is a quoting convention, not the minimum price increment. The published pip size of $0.01$ is not necessarily the tick size, so $0.01$ and $0.001$ are not shown to be contradictory confirmed values. These properties must not be conflated.
- **Dynamic Runtime Tick Value Architecture Requirement**:
  - `tick_value` must **never** be hardcoded or assumed constant.
  - The eventual implementation must obtain or calculate the applicable tick value dynamically for the instrument, direction (Buy/Sell), volume, and relevant market/account conditions using an authoritative MT5 method (e.g. `OrderCalcProfit` or dynamic MQL5 symbol queries).
  - Profit and loss tick values must **not** be assumed to be equal, and no synthetic fixed tick value may be invented.
- **Capability-Level Dependency & Blocker Analysis**:
  - *Broker Evidence Portion of DEC-4-01*: **[CORRECTED] OPEN.** Contract size ($100$) matches the MT5 reading and the published figure supplied by the owner, and the account currency reads `USD`. Tick size, point, and tick value are not independently confirmed (see Current evidence above).
  - *Price-Grid Discrete Increment Validation*: **[CORRECTED] BLOCKED** until the tick size is established. It must not validate against $0.01$ on the strength of the withdrawn claim.
  - *Direct Monetary Stop Risk & Sizing*: **UNBLOCKED** from tick size and tick value (it uses contract size only). $V_{\text{raw}} = \frac{\$100.00}{|P_{\text{entry}} - P_{\text{stop}}| \times 100 \times 1.0}$; floored to $0.01$ lot step.
  - *Dynamic Tick Value Resolution*: **ENGINEERING REQUIREMENT**. Dynamic runtime tick value querying/calculation is defined as an architectural requirement for any tick-based sizing or MT5 validation pathway.
- **Exact Status**: **[CORRECTED] PARTIALLY RESOLVED / UNRESOLVED FOR CLOSURE. The dynamic tick-value requirement stands as an engineering requirement.** Implementation remains strictly unauthorized pending DEC-4-06.

---

### DEC-4-02: Commission Schedule Applicability
- **Current Status**: **[CORRECTED] OWNER-CONFIRMED DEMO OBSERVATION ONLY; commission-leg and commission-bearing-fill evidence OPEN (register §7, U-04)**
- **Evidence Available**: Owner observed and confirmed $0.00 commission on this Exness Standard Demo account (an owner-confirmed demo observation, not a broker schedule). Commission accrual timing is approved under OD-1. Which fills are commission-bearing and the entry-versus-exit leg evidence are outstanding.
- **Scope Boundary**: Verified for the Standard Demo research profile ($0.00/lot round-turn). Live account commission schedules (e.g. Raw Spread, Zero) are not generalized and are formally recorded as **future scope not yet scheduled**.
- **Technical & Financial Impact**: `commission_per_lot_round_turn` evaluates to `Decimal("0.00")` for the Standard Demo profile.
- **Affected Sessions**: Non-blocking for Standard Demo research simulation.
- **Status**: **[CORRECTED] Accepted as a Standard Demo observation only.** The commission schedule and leg evidence are not closed. Live account tiers remain unscheduled future scope.

---

### DEC-4-03: Overnight Swap Schedule & Seasonal Rollover Timing
- **Current Status**: **[CORRECTED] UNRESOLVED / EVIDENCE REQUIRED (register U-10.4, U-10.5, U-10.10, §7 D11). The earlier "BROKER EVIDENCE CLOSED / SEASONAL ROLLOVER CONFIRMED" is withdrawn.** The Wednesday multiplier of 3 and the Monday-to-Friday values are owner-provided Standard Demo profile information (screenshot not stored in the repository). The Friday value disagrees across drafts. Weekend, holiday, weekday attribution, rollover boundary rule, DST dates and written broker confirmation of the complete schedule are outstanding. Weekday multipliers are schedule data and not core constants (D11).
- **Earlier claims, retained for history and not established as evidence (the Exness written confirmations are not in the repository)** — *"Authoritative Broker Evidence (Exness Written Confirmations)"*:
  - **Instrument**: `XAUUSDm`
  - **Platform**: MetaTrader 5
  - **Account Scope**: Exness Standard Demo
  - **Server Timezone**: `GMT+0` / `UTC+0` (Server timezone itself remains constant throughout the year).
  - **Seasonal Rollover Schedule**:
    - **Summer Rollover**: `21:00 GMT+0`
    - **Winter Rollover**: `22:00 GMT+0`
    - The rollover schedule changes seasonally according to daylight saving transitions, while the server timezone itself remains fixed at `GMT+0`.
    - **Exact Transition Dates**: Exness Support has not supplied exact transition calendar dates; per governance, transition dates must **not** be invented or assumed.
  - **Swap Calculation & Application Mechanics**:
    - Daily swaps are calculated and applied at the applicable seasonal rollover (`21:00 GMT+0` summer / `22:00 GMT+0` winter).
    - **Wednesday Triple Swap**: Follows the **exact same rollover time** as daily swaps; there is no separate fixed triple-swap timestamp.
    - **Position Eligibility**: Triple swap applies to positions held open past the designated Wednesday rollover.
    - **Multiplier & Rates**: Wednesday multiplier is confirmed as `3` ($M_{\text{day}} = 3$); Swap Long is `-437.8` points, Swap Short is `0.0` points.
  - **Independence from Session Pause**: Rollover is definitively confirmed as `21:00` or `22:00 GMT+0` and is completely independent of the daily trading-session pause (`21:58–23:01 UTC`).
- **[CORRECTED] Scope Boundary and impact (the two lists below are historical and rest on the withdrawn confirmation)**: values are owner-provided Standard Demo profile information, not broker-verified. Broker-specific schedule values live in schedule data outside the core engine (D11). The `BrokerProfile` field names below are draft placeholders (register U-07, U-11). Live account swap rate drift remains unscheduled future scope.
- **Scope Boundary**: Verified specifically for Exness Standard Demo on `XAUUSDm`. Live account swap rate drift remains unscheduled future scope.
- **Technical & Financial Impact**:
  - The rollover schedule cannot be represented by a single hardcoded static UTC time.
  - `BrokerProfile` must model seasonal rollover via an explicit schedule configuration (`swap_rollover_summer_utc = "21:00"`, `swap_rollover_winter_utc = "22:00"`).
  - *Safe Seasonal Selection Mechanism*: Because Exness Support did not provide specific DST transition dates, the engine must **never guess or assume a transition calendar**. The currently active seasonal rollover (`21:00` or `22:00 GMT+0`) must be explicitly supplied via profile configuration (`active_swap_rollover_utc`). If unsupplied or invalid, profile validation **fails closed**.
  - Daily swap accrual occurs when an open position spans across the active seasonal rollover time.
- **Affected Sessions**: Session 1 (Profile schema), Session 2 (Accounting Engine).
- **Status**: **[CORRECTED] NOT CLOSED.** The earlier "CLOSED FOR STANDARD DEMO BASELINE" and "Non-blocking" statements are withdrawn pending the evidence listed above.

---

### DEC-4-04: Numerical Spread Caps (DEC-3B-08)
- **Current Status**: **DEFERRED**
- **Technical Impact**: Phase 4 embeds natural market spread in fills ($Ask - Bid$). Numerical spread filtering is deferred to post-Phase 4 longitudinal spread distribution analysis.
- **Blocker Status**: **NON-BLOCKING**.

---

### DEC-4-05: ADR-001 Liquidation Retry Cadence
- **Current Status**: **RESOLVED IN DESIGN**
- **Technical Impact**: Forced liquidation re-evaluates immediately upon arrival of the first subsequent executable quote; never delays to bar close.
- **Blocker Status**: **NON-BLOCKING**.

---

### DEC-4-06: Phase 4 Implementation Authorization
- **Current Status**: **NOT AUTHORIZED (HARD GOVERNANCE BLOCKER)**
- **Technical Impact**: Prohibits creation of any Python implementation code or test files.
- **Exact Owner Question**: *"Do you authorize the start of Phase 4 Session 1 implementation?"*

---

### DEC-4-07: Monetary Final Settlement Rounding Convention
- **Current Status**: **OWNER APPROVED (2026-11-27)**
- **Approved Monetary Rounding Policy**:
  - **Rounding Mode**: `ROUND_HALF_EVEN` (Banker's Rounding, IEEE 754 default, statistically unbiased).
  - **Currency**: `USD` for the currently confirmed Exness Standard Demo profile.
  - **Final Monetary Ledger Posting Precision**: `USD 0.01` ($10^{-2}$).
  - **Intermediate Calculation Invariant**: Intermediate calculations retain full available Python `Decimal` precision. Decimal precision must not be confused with decimal places; calculations retain all significant digits without premature quantization. Zero intermediate rounding.
  - **Presentation Invariant**: Intermediate P&L, equity, commission, swap, sizing, or risk calculations must **not** be quantized merely for presentation or display.
  - **Explicit Rounding Boundary & Fee Ledger Architecture**:
    - *Approved Phase 4 Accounting Model (Single Net Settlement Posting)*: Quantization is applied **only at the explicitly defined final USD ledger-posting boundary** (posting to `Account.cash_balance`, `Account.realized_equity`, and final closed `Trade.realized_net_pnl`). **[CORRECTED: `Account.realized_equity` is not a defined posting target elsewhere and is withdrawn here; see "Remaining Ambiguity" below. Only the cash balance and the trade's final net settlement are posted, and equity is never quantized.]**
    - *Treatment of Fees*: Transaction commission and accumulated overnight swap enter trade realization strictly as unquantized algebraic components of $\Pi_{\text{net, raw}} = \Pi_{\text{gross, raw}} - F_{\text{comm, raw}} + \sum F_{\text{swap, raw}}$. Quantization via `ROUND_HALF_EVEN` occurs **once** on the final net settlement amount $\Pi_{\text{net, posted}}$. This guarantees that cash movements, realized P&L, and equity reconcile exactly with zero double-rounding and zero fee omission.
    - *Prohibition of Independent Fee Postings Without Decision*: Independent fee debits are **not** an interchangeable implementation option. Any alternative model introducing independent fee postings requires a separate explicit owner decision before implementation.
    - *Scope Isolation*: Confirmed $0.00 commission is strictly isolated to the Exness Standard Demo profile and is not generalized to other account tiers.
  - **Policy Uniformity**: The approved `ROUND_HALF_EVEN` to $0.01\text{ USD}$ policy applies consistently across all applicable monetary ledger postings.
- **Dimensional & Mathematical Formulation**:
  $$\text{LedgerPost}(M) = \text{quantize}\left(M, \text{Decimal}('0.01'), \text{rounding}=\text{ROUND\_HALF\_EVEN}\right)$$
- **Golden Vector Verification at Boundary**:
  - Half-Cent Round to Even:
    - $+100.005\text{ USD} \to +100.00\text{ USD}$ (0 is even)
    - $+100.015\text{ USD} \to +100.02\text{ USD}$ (2 is even)
    - $+100.025\text{ USD} \to +100.02\text{ USD}$ (2 is even)
    - $+100.035\text{ USD} \to +100.04\text{ USD}$ (4 is even)
  - Negative Half-Cent Symmetry:
    - $-100.005\text{ USD} \to -100.00\text{ USD}$
    - $-100.015\text{ USD} \to -100.02\text{ USD}$
    - $-100.025\text{ USD} \to -100.02\text{ USD}$
  - Non-Half-Cent Direct:
    - $+100.0049\text{ USD} \to +100.00\text{ USD}$
    - $+100.0051\text{ USD} \to +100.01\text{ USD}$
  - Multi-Component Exact Summation Before Posting:
    $$\Pi_{\text{gross}} = +97.000000\text{ USD},\quad F_{\text{comm}} = 0.000000\text{ USD},\quad \sum F_{\text{swap}} = -0.437800\text{ USD}$$
    $$\Pi_{\text{net, raw}} = +96.562200\text{ USD}\quad (\text{full precision retained})$$
    $$\Pi_{\text{net, posted}} = \text{quantize}(+96.562200, \text{'0.01'}, \text{ROUND\_HALF\_EVEN}) = +96.56\text{ USD}$$
- **Capability-Level Dependency & Blocker Analysis**:
  - *Final Ledger Settlement Quantization*: **UNBLOCKED**.
  - *Intermediate Financial Calculations*: **UNBLOCKED**.
  - *Remaining Ambiguity*: **[CORRECTED]** none in the rounding mode, currency and precision. DEC-4-07 applies exactly once to the single final net settlement per trade. It does not authorize quantizing equity, and independent fee postings need a separate owner decision. The "Account.realized_equity" posting target is not defined elsewhere and is an implementation detail. Provisional partial-close amounts stay at full precision (U-04 Option A, P4 invariant).
- **Exact Status**: **APPROVED BY OWNER**. Phase 4 implementation remains strictly unauthorized under DEC-4-06.

---

## 3. Candidate Owner Decisions Register (Technical Gaps)

| Candidate ID | Title | Technical Impact | Proposed Policy | Hard Blocker? |
|---|---|---|---|:---:|
| **GAP-01** | Swap Point Multiplier Evidence | **[CORRECTED]** The earlier "Exness Support confirmed `SYMBOL_POINT = 0.001` on 2026-11-27 … formally verified" claim is unsupported (no artifact in the repository). `SYMBOL_POINT` has not been retrieved from MT5. If Point were $0.001$ with contract size $100$ and a USD account, 1 swap point per 1.0 lot would be $0.10$ USD, but that is conditional arithmetic, not verified evidence. | The swap formula is a conditional draft pending `SYMBOL_POINT` evidence (register U-10.9, REG-STALE-01). | **OPEN — EVIDENCE REQUIRED (not closed)** |
| **GAP-02** | Intra-Bar Drawdown Peak Update Rule | **[CORRECTED]** The earlier proposal is **not the approved rule**. | U-13 is approved: the HWM updates tick by tick with accepted tick data. With OHLC-only data valuation uses Bid Low for longs and Ask High for shorts, labelled OHLC-derived, and the HWM is preserved across bars and restarts. The earlier "update peak equity only on closed ticks/bars or balance" is not adopted. The HWM and drawdown equity basis is approved (register U-14, Batch C: HWM from Economic Equity, drawdown from Adverse Equity). | **RESOLVED for U-13 policy and the U-14 basis (Batch C)** |
| **GAP-03** | Account Deposit Currency Unverified | Symbol spec confirms Profit=USD, Margin=XAU. On 2026-11-27, Project Owner formally confirmed that the Exness MT5 Standard Demo account deposit currency is `USD`. Conversion factor $X_{\text{profit}\to\text{acct}} = 1.0$ is established for this confirmed USD demo profile. This confirmation does NOT generalize to future live accounts or other broker profiles. All USD-denominated accounting, sizing ($100), daily/weekly risk ($200/$400), drawdown (15% of the HWM; $1,500 only illustrates a $10,000 HWM, register U-01), and ruin floor ($8,000) capabilities are not blocked by currency evidence. **[CORRECTED]** The statement that the symbol spec confirms Profit=USD and Margin=XAU rests on the owner-supplied specification and has no stored artifact. GAP-03 is an owner-confirmed Standard Demo observation, and the MT5 output reading `USD` supports it. | Formally confirmed by Project Owner on 2026-11-27 from Exness MT5 Standard Demo terminal. | **CLOSED (Confirmed USD Demo Profile; $X_{\text{profit}\to\text{acct}} = 1.0$)** |
| **GAP-04** | Order Freeze Level Handling | Confirms handling when freeze level is not displayed. | **[CORRECTED]** The proposed "default `freeze_level_points = 0`" is **not approved**. Do not assume zero. The broker's freeze level and whether it is enforced are outstanding evidence (register §5, §7). | **OPEN — EVIDENCE REQUIRED** |
| **GAP-05** | Multi-Position Liquidation Chronological Ordering | Determines intra-batch liquidation order for multiple open positions under ADR-001. | **[CORRECTED] RESOLVED — D1 APPROVED (conversation-approved, register §2).** Oldest first by `entry_timestamp_ns` ASC, then `position_id` ASC. The earlier "OPEN OWNER DECISION (UNAPPROVED PROPOSAL)" status is stale. The repository record of the approval wording is still to be drafted. | **NO** |

---

## 4. Additional Open Items Recorded by the Decision Register (not in the original draft)

**Batch C update (30 November 2026):** U-14, U-15, forced-closure swap and correction posting (U-07), `LIQUIDATED_SIMULATED` counting (U-08c) are now **approved** (Decision Register §2). The table's "OPEN" cells for those rows are historical. U-05 is approved with a 60-second maximum snapshot valuation age. Still open: the evidence items.

| Item | Status | Register entry |
|---|---|---|
| HWM update basis and drawdown comparison basis | **APPROVED, Batch C P-01** | U-14 |
| Ruin-floor trigger equity basis | **APPROVED, Batch C P-02** | U-15 |
| Accepted-data and freshness criteria | **APPROVED, Batch C P-05 (60 s, configurable, no default)** | U-05 |
| Forced-closure swap treatment; correction posting after a quantized settlement | **APPROVED, Batch C P-03, P-04** | U-07 (D11 A6, A7) |
| `LIQUIDATED_SIMULATED` closed-state counting | **APPROVED, Batch C P-06** | U-08c |
| Stale DEC-4-01 / GAP-01 closure claims in supporting documents | Documentation corrected in place (Batch 2 to 4 alignment and the final bulk-fix, 2026-11-30). **The evidence itself is not closed**: DEC-4-01 and GAP-01 stay open (E-01, E-02) | REG-STALE-01 |
