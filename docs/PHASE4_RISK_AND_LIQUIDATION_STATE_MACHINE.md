# GoldQuant v2.0 — Phase 4: Risk and Liquidation State Machine Specification

- **Document Path**: `docs/PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: `goldquant.core.risk` (Circuit Breakers, Account State Transitions, ADR-001 Forced Liquidation)
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment)**: This draft was aligned with `docs/PHASE4_DECISION_REGISTER.md` (the policy source). Corrected passages are marked **[CORRECTED]**. Requirements that depend on an unresolved decision are marked **OPEN** with the register entry. No owner decision was selected, and no field name, threshold or broker value was invented. Frozen-design conflicts need the separately governed D14 addendum and are not edited here. The document remains a DRAFT and authorizes no implementation. DEC-4-06 remains NOT AUTHORIZED.

---

## 1. Account State Machine Architecture

The account state machine controls the operational eligibility of the trading system. It enforces fail-closed risk management and the permanent termination invariant defined in `ARCHITECTURE.md` §7 and `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md`.

### 1.1 State Definitions
| State Name | Operational Meaning | New Orders Permitted? | Existing Open Positions Allowed? | Recovery Possible? |
|---|---|:---:|:---:|:---:|
| `ACTIVE` | Normal operating state. All limits within thresholds. | **YES** | **YES** | N/A |
| `CIRCUIT_BREAKER_HALTED` | **[CORRECTED]** Close-only restriction triggered by Daily Loss (2%), Weekly Loss (4%), or Max Drawdown (15% of the HWM). Register OD-2: no new entries; existing positions keep their SL/TP and strategy exits; adverse-equity monitoring continues. | **NO** | **YES** (close-only; SL/TP and strategy exits retained) | **Conditional (D3, OD-5, U-03 iii/iv):** a valid configured reset clears the daily restriction only if drawdown and all other restrictions are inactive. The weekly restriction clears only after its period expires. The drawdown restriction clears when drawdown falls below 15% against the preserved HWM. Uncertain position, fill or data-integrity state still needs verification **and owner authorization** (U-03 iv). Equity recovery alone does not clear a restriction. |
| `LIQUIDATING_RUIN_FLOOR` | Transient active liquidation state upon ruin floor breach. The trigger uses **Adverse Equity** (register U-15, approved Batch C). | **NO** | **CLOSING ONLY** | **NO (TERMINAL LOCKOUT)** |
| `FAILED_RUIN_FLOOR` | Terminal account state. **[CORRECTED]** A position is marked closed only after confirmed full execution (D8-B). A position without confirmed full execution stays open as `PENDING_EXECUTION`. The restriction never auto-resumes (D3). | **NO** | **CLOSING ONLY while any position remains open** | **NEVER (PERMANENT)** |

*[CORRECTED] Naming note (OPEN, register OD-9 residual)*: the approved protocol says a ruin-floor breach immediately blocks new entries and activates the `FAILED_RUIN_FLOOR` restriction. The exact state names and transition wording that carry this protocol (including the distinction between the transient liquidating state and the terminal one) are not yet approved wording and are an implementation detail of the addendum or state-machine text.

---

## 2. State Transition Diagram

```mermaid
stateDiagram-v2
    [*] --> ACTIVE: Account Initialized ($10,000 USD)

    ACTIVE --> CIRCUIT_BREAKER_HALTED: Daily Loss >= $200 OR Weekly Loss >= $400 OR DD >= 15% of HWM
    CIRCUIT_BREAKER_HALTED --> ACTIVE: Valid configured reset or clearing rule (D3/D10/OD-5) AND all other restrictions inactive AND state verified and owner-authorized where U-03 iv applies

    ACTIVE --> LIQUIDATING_RUIN_FLOOR: Adverse Equity <= $8,000.00 USD (U-15 approved)
    CIRCUIT_BREAKER_HALTED --> LIQUIDATING_RUIN_FLOOR: Adverse Equity <= $8,000.00 USD (U-15 approved)

    state LIQUIDATING_RUIN_FLOOR {
        [*] --> CheckQuotes: Evaluate Market Availability
        CheckQuotes --> ExecuteClose: Executable Quote Available
        ExecuteClose --> LogAudit: Fill Confirmed (Bid for Long / Ask for Short)
        LogAudit --> CheckMore: More Positions?

        CheckQuotes --> MarkPending: Quote Unavailable (Off-hours / Gap)
        MarkPending --> LogAttempt: Record Attempt Failure Audit Log
        LogAttempt --> AwaitNextQuote: Await Next Tick
        AwaitNextQuote --> CheckQuotes: First Subsequent Quote Arrives

        CheckMore --> CheckQuotes: Yes
        CheckMore --> AllClosed: All Positions Handled
    }

    LIQUIDATING_RUIN_FLOOR --> FAILED_RUIN_FLOOR: Restriction active; closing continues until confirmed full execution is recorded for every position (positions without it stay PENDING_EXECUTION; exact state wording OPEN, OD-9 residual)
    FAILED_RUIN_FLOOR --> [*]: Permanent Lockout (Zero Resumption Permitted)
```

---

## 3. Risk Circuit Breakers Specification

### 3.1 Daily Loss Circuit Breaker
- **Reference Capital**: Fixed $10,000.00 USD Reference Equity (No compounding).
- **Threshold**: $2.0\% \implies \$200.00\text{ USD}$.
- **Formula** **[CORRECTED — register OD-3, P1]**:
  $$\text{Loss}_{\text{daily}} = \max\left(0,\; E_{\text{period open}} - E_{\text{adverse, current}}\right) \ge \$200.00$$
  $E_{\text{period open}}$ is ordinary economic equity at the scheduled daily boundary and $E_{\text{adverse, current}}$ is adverse equity, both per the P4 formulas (Math Specification Equations 12, 13 and 15). The earlier "realized daily loss + adverse floating loss" form is superseded.
- **Trigger Behavior**: Transitions state to the close-only restriction `CIRCUIT_BREAKER_HALTED`.
- **Invariants**:
  - Halts new order creation immediately. Existing positions keep SL/TP and strategy exits (OD-2).
  - **[CORRECTED — D3, D10, OD-6, U-03 iii/iv]** The daily reset occurs only at the configured period boundary in the configured IANA timezone (default UTC, 00:00), not at the 21:58 UTC trading-session break. The timezone configuration and tzdata version must be valid, and the reset is deferred during liquidation or recovery. A valid reset clears the daily restriction and restores entry eligibility only if drawdown and all other restrictions are inactive and account and journal state are consistent. The reset, the clearance and the resulting eligibility are journaled. `FAILED_RUIN_FLOOR` never auto-resumes. A reset does not override the U-03 (iv) uncertain-state rule, which needs verification and owner authorization. The HWM is never reset.
  - Period-opening snapshot (P1): captured at the scheduled boundary, persisted, and recovered. If it is invalid or unavailable, the period is marked `INDETERMINATE`, new entries are blocked and no snapshot is invented later. **APPROVED (register P-05)**: accepted-data structure with a 60-second maximum period-opening snapshot valuation age (explicit configuration, no code default; a missing, invalid or unusable value fails closed; a snapshot older than the configured limit is rejected). **APPROVED (register P-10)**: DST and weekly-expiry rules for non-UTC zones.

### 3.2 Weekly Loss Circuit Breaker
- **Threshold**: $4.0\% \implies \$400.00\text{ USD}$.
- **Formula** **[CORRECTED — register OD-3, P1]**: $\text{Loss}_{\text{weekly}} = \max(0, E_{\text{period open}} - E_{\text{adverse, current}}) \ge \$400.00$, using the weekly-boundary snapshot (Monday 00:00 in the configured timezone, OD-6). When daily and weekly boundaries coincide, one consistent valuation is used.
- **Trigger Behavior**: Transitions state to the close-only `CIRCUIT_BREAKER_HALTED` restriction. **[CORRECTED — OD-5]** It clears only after its period expires and all other restrictions permit restoration. The "remainder of the calendar trading week" wording is superseded by the OD-5/OD-6 boundary definition. **APPROVED (register P-10)**: the period expires at the next Monday 00:00 in the configured timezone (first valid instant after a skipped boundary, first occurrence of a repeated one).

### 3.3 Maximum Drawdown Circuit Breaker
- **Threshold** **[CORRECTED — register U-01]**: 15% of the HWM. $1,500.00 is only the illustration for a $10,000 HWM, not a separate fixed-dollar limit.
- **Formula**: $$DD = \frac{HWM - E^{*}}{HWM} \ge 0.150$$
  The HWM follows the approved U-13 rule (tick by tick with accepted tick data. With OHLC-only data, Bid Low for longs and Ask High for shorts, labelled OHLC-derived. Preserved across bars and restarts and never reset at daily or weekly boundaries). **APPROVED (register U-14, Batch C, P-01 Option A)**: the HWM is updated from Economic Equity, and $E^{*} = E_{\text{adverse}}$ (Adverse Equity) is compared with the HWM for current drawdown. With OHLC-only data the HWM valuation uses the U-13 rule.
- **Trigger Behavior**: Transitions state to `CIRCUIT_BREAKER_HALTED`. Immediate strategy pause.

### 3.4 Ruin Floor Hard Stop
- **Threshold**: Equity $\le \$8,000.00\text{ USD}$. **APPROVED (register U-15, Batch C, P-02 Option A)**: the trigger uses Adverse Equity as defined in the P4 accounting invariant. The earlier alternatives are superseded.
- **Trigger Behavior** **[CORRECTED — OD-9 durability addendum]**: a breach immediately blocks new entries and activates the `FAILED_RUIN_FLOOR` restriction, then forced liquidation proceeds under Section 4.
- **Permanent Invariant**: `FAILED_RUIN_FLOOR` is an absolute sink state. Zero automated recovery, zero manual override scripts, zero counter resets.

---

## 4. ADR-001 Forced-Liquidation Engine Specification

### 4.1 Liquidation Dispatch Algorithm
Upon trigger of ruin-floor breach:

1. **Lockout Entry Gate**:
   - Set internal flag `is_trading_prohibited = True`.
   - Any subsequent call to `submit_order()` immediately raises `AccountTerminalStateError("Account is FAILED_RUIN_FLOOR. All trading permanently prohibited.")`.
2. **Position Ordering (D1 — APPROVED, conversation-approved; register §2)** **[CORRECTED: this was labelled "proposed, pending owner decision (GAP-05)". GAP-05 is no longer an open ordering question]**:
   - Open positions are liquidated oldest first by `entry_timestamp_ns` ASC, then `position_id` ASC. This gives identical execution logs across repeated replays.
   - The approval is recorded in conversation, not yet in the repository. Wording for the governing record is to be confirmed when it is drafted.
3. **Execution Condition** **[CORRECTED — D8-B, D12, U-08, OD-9 durability addendum, D2]**:
   - **Durability gate**: a forced-liquidation command must have a durably committed `LIQUIDATION_INTENT` before dispatch. If the journal cannot durably commit it, the command is not dispatched and the position stays `PENDING_EXECUTION` with reason `JOURNAL_UNAVAILABLE`.
   - For each open position, check whether an executable two-sided quote is present.
     - **If YES (actual execution)**: liquidation is **all-or-nothing** (D8-B, Option B). Only a confirmed full-volume execution at an executable quote closes the position. Long positions execute against the Bid and short positions against the Ask. A partly executed liquidation is never claimed complete. A fill is never inferred or fabricated. Phase 4 records actual execution. Applying configurable slippage belongs to Phase 5 (D2), so this document does not compute a slippage-adjusted fill for the actual path.
     - **Backtest only (D12, U-08, OD-8)**: an OHLC-derived simulated liquidation uses the trigger bar's extreme (Bid Low for longs, Ask High for shorts), with separate adverse slippage, records the detection point as unknown and carries the distinct status `LIQUIDATED_SIMULATED`. It is never represented as actual broker execution or genuine settlement. Paper execution on bar data alone fails closed and stays `PENDING_EXECUTION`. A missing Ask fails a short liquidation closed. Bid-only data cannot establish two-sided execution. No later-bar simulation is performed in Phase 4 (U-08b). **APPROVED (register U-08c, P-06)**: a `LIQUIDATED_SIMULATED` closure counts as closed in backtest run state, is always labelled simulated and is excluded from actual-execution metrics. The separate adverse slippage comes from the versioned D2 configuration, and a missing value fails closed (P-16).
     - **Account effects**: accrued commission and signed accrued swap reconcile into the single net settlement of the trade, which is quantized once (DEC-4-07). They are not deducted a second time. **APPROVED (register U-07, P-03)**: liquidation is not delayed. If swap cannot be established from a verified schedule, an explicit unresolved marker is recorded and the trade's final settlement stays unposted until resolved under A7. No zero or invented swap is used.
     - Emit an immutable `AuditEvent` with reason code `RUIN_FLOOR_BREACH`. The execution result and the corresponding account effects are recorded durably and atomically.
   - **If NO (market closed, weekend gap, quote missing)**: set `position.liquidation_status = "PENDING_EXECUTION"`, emit a `LiquidationEvent` recording the attempt failure, timestamp and unavailability reason, and do not fabricate fills. Do not delay to bar close. Re-evaluate on the first subsequent executable quote (reason `NO_EXECUTABLE_QUOTE`, P-08).
   - **Uncertain execution**: if execution is confirmed but the result cannot be durably recorded, the position is **not** marked closed and the command is **not** automatically redispatched. An uncertain-execution condition with no-redispatch protection is preserved. Ordinary pending execution and uncertain execution are distinguished through a reason or sub-state with different retry behavior. **APPROVED (register P-08)**: the reasons are `NO_EXECUTABLE_QUOTE` (retry on the first subsequent executable quote), `JOURNAL_UNAVAILABLE` (retry only after the journal is verified healthy and the intent is durably committed) and `EXECUTION_UNCERTAIN` (never redispatched automatically).

---

## 5. Audit Logging Schema (Comprehensive ADR-001 Record)

Per ADR-001 §3, every confirmed forced closure writes an immutable record capturing all required audit information without omission:

```json
{
  "audit_event_id": "LIQ_CONFIRMED_20261127_001",
  "timestamp_ns": 1795692600000000000,
  "reason_code": "RUIN_FLOOR_BREACH",
  "position_id": "POS_XAUUSDm_20261124_0042",
  "instrument": "XAUUSDm",
  "direction": "LONG",
  "volume": "0.10",
  "ruin_floor_trigger_timestamp_ns": 1795692599000000000,
  "equity_at_ruin_trigger": "7985.40",
  "closure_timestamp_ns": 1795692600000000000,
  "first_executable_quote": {
    "quote_timestamp_ns": 1795692600000000000,
    "bid": "2648.120",
    "ask": "2648.370"
  },
  "expected_price": "2648.120",
  "actual_fill_price": "2648.070",
  "slippage": "0.050",
  "market_spread": "0.250",
  "commission": "0.00",
  "accumulated_swap": "-1.31",
  "realized_gross_pnl": "-19.30",
  "realized_net_pnl": "-20.61",
  "final_account_cash_balance": "7964.79",
  "final_account_equity": "7964.79"
}
```

**[CORRECTED, second pass] ADR-001 §3 check**: ADR-001 §3 lists **8 numbered categories** (identifiers including trade ticket references; direction and volume; trigger context including floating equity; execution quote context; expected and actual price; cost and P&L breakdown; post-liquidation account state; reason code). The example above omits the trade ticket reference (see OD-10 for the simulated reference) and its numbers are **not internally reconciled** (the swap shown is the 0.01-lot example applied to a 0.10-lot position, and the trigger and final equity figures are not derived from stated inputs). Treat it as format illustration only.

**[CORRECTED] Status of this schema**: the JSON above is an **illustrative, non-normative example**. Its field names and values are not approved, and it has not been checked against execution evidence. The statement that it maps completely to ADR-001 §3 is not verified and is withdrawn pending review. The example's `actual_fill_price` and `slippage` illustrate the modeled path only. For actual executions, expected and actual prices are kept separately and verified favorable executions are accepted and flagged (U-12). The `accumulated_swap` of `-1.31` is a rounded display of an unquantized accrued swap. DEC-4-07 quantizes only the single net settlement (`-19.30 + 0.00 - 1.3134 = -20.6134`, posted as `-20.61`). A simulated result would carry the `LIQUIDATED_SIMULATED` label. Event identifiers and storage fields are implementation details, not policy.

---

## 6. Process Recovery & Interruption Handling (E-02 Resolution)

### 6.1 State Reconstruction Protocol
If the host process crashes, terminates, or restarts while an account is in `LIQUIDATING_RUIN_FLOOR` or has positions in `PENDING_EXECUTION`:

1. **Cold-Start Ledger Replay** **[CORRECTED — D7, OD-9]**:
   - Upon initialization, the recovery engine replays the append-only SQLite financial-event journal (D7) deterministically and safely detects corrupt or incomplete records.
   - An identical duplicate event ID and payload is an idempotent no-op. The same ID with a different payload, sequence gaps and journal corruption are integrity failures that **fail closed**. No financial action that needs a durable commit proceeds when durability cannot be guaranteed.
   - If the last recorded account status is `LIQUIDATING_RUIN_FLOOR` or `FAILED_RUIN_FLOOR`, the in-memory `Account` object must be instantiated directly into `FAILED_RUIN_FLOOR`.
   - Reset deferral (D10) applies during recovery. Period-opening snapshots, the HWM and swap schedule watermarks are reconstructed from persisted records, and if they cannot be verified the system fails closed. Uncertain position, fill or data-integrity state keeps new order generation disabled until verified and owner-authorized (U-03 iv).
2. **Immediate Lockout Assertion**:
   - `is_trading_prohibited` is set to `True` before any market data feed or order interface is initialized.
   - Any strategy order dispatch is blocked at the core boundary.
3. **Pending Execution Re-Evaluation**:
   - **[CORRECTED]** Positions carrying `liquidation_status == "PENDING_EXECUTION"` for ordinary reasons are queued for closure evaluation on the first incoming quote. Positions in the **uncertain-execution** condition are **not** automatically redispatched. They are reconciled using authoritative execution evidence, and a fill is never inferred or fabricated. **APPROVED (register P-08)**: in Phase 4 (backtest and paper) authoritative evidence is the journal-committed execution record matched to its intent ID. Broker-side evidence is deferred to Phase 11 and 12.
4. **Idempotent Duplicate Execution Guard**:
   - Before executing a closure fill, the engine checks whether a confirmed trade record for that `position_id` already exists in the ledger journal. If present, duplicate closure is discarded. This guard follows the OD-9 duplicate-event rules above. A durable `LIQUIDATION_INTENT` must exist before any redispatch is considered.

---

## 7. Open Items (added in the Batch 2 alignment; status column updated for Batch C, 30 November 2026)

**Batch C status.** Rows for U-15, U-14, U-07 (A6, A7), U-08c, the OD-9 residual identifiers and U-06 are **now approved** (register section 2, Batch C). The "Status" cells below show the status at Batch 2 and are historical for those rows. U-05 is approved with a 60-second maximum period-opening snapshot valuation age (configurable, no default; missing value fails closed). **Still open:** the state names carrying the OD-9 protocol (wording), and the D14 route for frozen-design conflicts.

| Item | Status | Register entry |
|---|---|---|
| Equity basis for the ruin-floor trigger | **APPROVED (Adverse Equity), Batch C P-02** | U-15 |
| HWM update basis and drawdown comparison basis | **APPROVED (HWM from Economic Equity, drawdown from Adverse Equity), Batch C P-01** | U-14 |
| Accepted-data and freshness criteria for snapshots and HWM ticks | **APPROVED structure, Batch C P-05.** The 60-second maximum applies to the period-opening snapshot valuation age only (explicit configuration, no code default, missing, invalid or unusable value fails closed, older snapshot rejected). No freshness limit for HWM ticks is approved by this value | U-05 |
| DST and non-UTC calendar details | **APPROVED, Batch C P-10** | U-06 |
| Forced-closure swap treatment and correction posting after a quantized settlement | **APPROVED, Batch C P-03 and P-04** | U-07 (D11 A6, A7) |
| `LIQUIDATED_SIMULATED` closed-state counting | **APPROVED, Batch C P-06** | U-08c |
| Uncertain-execution identifiers, retry rules, authoritative evidence | **APPROVED, Batch C P-08** (field representation remains an implementation detail) | OD-9 residual |
| State names and transition wording carrying the OD-9 protocol | OPEN (wording) | OD-9 residual |
| Weekly "period expires" evaluation details | **APPROVED, Batch C P-10** | U-03 |
| Frozen-design wording conflicts (D14 addendum) | OPEN, separate governance route | U-10 |
