# Architecture Decision Record (ADR)
## ADR-001: Phase 4 §7.1 Open-Position Handling & Ruin-Floor Liquidation Policy

- **Status**: **OWNER APPROVED — DESIGN POLICY ONLY**
- **Date**: 2026-11-27
- **Approval Date**: 2026-11-27
- **Target Phase**: Phase 4 (Accounting, Position Sizing and Risk Controls)
- **Author**: Antigravity Engineering Agent
- **Decider**: **Project Owner** (Formally approved on 2026-11-27)
- **Governing Clause**: `docs/ARCHITECTURE.md` §7.1 (Unresolved Open-Position Handling Policy)
- **Implementation Status**: **ZERO IMPLEMENTATION AUTHORIZED** (Design Policy Only — No Code or Tests Authorized)

---

## 1. Context & Problem Statement

Per `docs/ARCHITECTURE.md` §7 (Circuit Breakers) and §7.1:
> "While the fail-closed response to risk limit breaches and execution anomalies immediately halts **new order generation**, the exact operational handling of **currently open positions** during execution failures and risk breaches remains an unresolved business policy that requires formal Project Owner decision via an Architecture Decision Record (ADR) prior to Phase 4 (Accounting & Risk Controls) or Phase 12 (Execution Bridge)."

Specifically, the locked parameter defines a Ruin Floor of **$8,000.00 USD** (20% drawdown on $10,000 reference equity), requiring the account to be marked `FAILED_RUIN_FLOOR`. However, the operational mechanism for active positions in flight when equity touches or breaches $8,000 USD was previously unresolved:
- Option A: Stop new activity only; maintain existing positions / stops unmanaged.
- Option B: Stop new activity; existing open positions are handled under a separate liquidation policy.
- Option C: Manual owner intervention required; no automated actions.

---

## 2. Decision Formulation: Approved Decision B

The Project Owner has formally approved **Decision B** on 2026-11-27:

> **Decision B — Stop new activity; existing open positions are handled under a separate liquidation policy.**

### Approved Liquidation Policy Specification:

When account equity reaches or breaches the $8,000.00 USD ruin floor:

1. **Account State Transition:**
   - Immediately transition account status to `FAILED_RUIN_FLOOR`.
   - The `FAILED_RUIN_FLOOR` status is permanent; zero automatic reactivation or resumption is permitted.

2. **Immediate Entry Prohibition:**
   - Unconditionally prohibit all new order entries and new trading activity.

3. **Active Position Forced Closure:**
   - Initiate immediate closure of every open position at the first executable quote.

4. **Realistic Pricing & Execution Costs:**
   - Apply normal adverse-side pricing (Long positions close on Bid; Short positions close on Ask).
   - Apply applicable market spread, slippage, and broker commission.

5. **Formal Reason Code & Audit Trail:**
   - Record every forced closure with reason code `RUIN_FLOOR_BREACH`.

### 2.1 Delayed or Unsuccessful Liquidation (Unavailable Executable Quotes)

When forced liquidation cannot be executed immediately due to market closure, illiquid gaps, or absence of valid quotes:

1. **Ruin Floor Breach State Invariant:**
   - A ruin-floor breach immediately transitions the account to `FAILED_RUIN_FLOOR`.
2. **Unconditional Trading Prohibition:**
   - All new entries and trading activity remain strictly prohibited, regardless of whether liquidation succeeds, is delayed, or fails.
3. **Prohibition of Fabricated Fills:**
   - If no executable quote is available, the engine must **not** fabricate a quote, assume a synthetic fill, or record a position as closed.
4. **Pending Execution State:**
   - The affected position remains recorded as **open** with liquidation status `PENDING_EXECUTION`.
5. **Subsequent Execution Attempt:**
   - Closure is attempted when the first subsequent executable quote becomes available, using approved adverse-side pricing and applicable spread, slippage, and commission.
6. **Execution Attempt Audit Trail:**
   - Every closure attempt, its exact timestamp, quote availability, outcome, and failure reason must be recorded in the audit log.
7. **No Reactivation:**
   - The account must not be reactivated, and new entries must never be permitted while liquidation is pending.
8. **Final State Recording:**
   - The final position state and realized financial impact are recorded only after confirmed execution.

**Reason & Impact of Quote Unavailability Policy:**
- Prevents false reporting of successful liquidation when market conditions prevent execution.
- Preserves accurate tracking of active open exposure and realistic floating account equity.
- Makes delayed execution, rollover gaps, and market closures completely auditable.
- Explicitly acknowledges that because a position remains exposed until an executable quote appears, final realized equity may deteriorate further below $8,000.00 USD.

*Note: Specific retry intervals, guaranteed execution mechanisms, broker-side stop behaviors, and price assumptions are not invented here and remain explicitly unresolved pending dedicated owner decision.*

---

## 3. Mandatory Audit Record Schema for Forced Closures

For every forced closure executed under this policy, the accounting ledger must record a complete, immutable audit record containing:

1. **Position & Instrument Identifiers:** `position_id`, `symbol` (`XAUUSDm`), and trade ticket references.
2. **Direction & Sizing:** Original position direction (`LONG` / `SHORT`) and volume.
3. **Trigger Context:** Exact ruin-floor trigger timestamp (UTC epoch nanoseconds) and the floating equity at trigger time.
4. **Execution Quote Context:** Closure timestamp (UTC epoch nanoseconds) and the first executable quote observed (`bid`, `ask`).
5. **Execution Price Metrics:** Expected price and actual fill execution price (including slippage).
6. **Cost & P&L Breakdown:** Market spread, execution slippage, broker commission, overnight swap deductions, and final realized P&L.
7. **Account Post-Liquidation State:** Final account cash balance and resulting equity.
8. **Explicit Reason Code:** `RUIN_FLOOR_BREACH`.

---

## 4. Reason, Impact & Risk Disclosure

1. **Exposure Limitation:**
   - Prevents additional adverse market exposure after the account has breached its maximum catastrophic loss threshold.
2. **Managed Position Termination:**
   - Ensures that existing open positions are not left unmanaged, orphaned, or exposed to unbounded overnight/weekend gap risk after account failure.
3. **Sub-Floor Equity Acknowledgment:**
   - Acknowledges that execution costs, adverse bid/ask spread widening, execution slippage, and price gaps between the breach trigger and the first executable quote can cause the final realized equity to settle **below $8,000.00 USD**.
4. **Permanent Termination Invariant:**
   - The account status `FAILED_RUIN_FLOOR` is terminal. Re-setting daily/weekly counters or spread normalization will never restore trading activity.

---

## 5. Governance & Boundary Declaration

- **Status:** **OWNER APPROVED — DESIGN POLICY ONLY** (Approved 2026-11-27).
- **Design Policy Only:** This document records an approved design policy only. Approval of ADR-001 does not authorize trading, broker connectivity, live execution, or modification of frozen Phase 1–3B contracts.
- **No Implementation Authorized:** Zero liquidation logic, state transitions, risk controllers, accounting source code, or tests have been authorized or implemented.
- **Phase 4 Status:** Phase 4 implementation remains **NOT AUTHORIZED — REQUIRES SEPARATE OWNER APPROVAL**.
