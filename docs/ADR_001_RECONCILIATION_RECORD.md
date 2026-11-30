# GoldQuant v2.0 — ADR-001 Supplemental Reconciliation Record (G-01, Route B)

**Document Identifier:** `docs/ADR_001_RECONCILIATION_RECORD.md`
**Reconciles:** `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` (owner approved 27 November 2026), with approved decisions D12, D8-B and OD-9.
**Route:** G-01 route B (approved by the Project Owner in conversation: a supplemental record, ADR-001 unchanged). Creation was authorized in conversation on the day this record was written. No other date, transcript or signature is established by this record.

**ADR-001 is unchanged by this record.**

1. **Actual executions.** ADR-001 §2.1 item 3 (the prohibition of fabricated fills) and design line 397 forbid fabricated fills. That rule continues to govern every actual execution. A position is closed only by a confirmed full-volume execution at an executable quote.
2. **Simulated liquidation (D12, U-08, OD-8).** An OHLC-derived simulated liquidation is a modeled result, not a market event. It is permitted in backtests only. It uses the trigger bar's extreme (Bid Low for longs, Ask High for shorts) with separate adverse slippage. The detection point within the bar is recorded as unknown. It carries the distinct status `LIQUIDATED_SIMULATED`, a deterministic synthetic ticket reference marked `SIMULATED`, and is never represented as actual broker execution or genuine settlement. It is not a fabricated fill in the sense of ADR-001. (The source of its slippage value is the versioned D2 configuration, owner-approved as P-16 in the Decision Register, Batch C.)
3. **Preserved rules.** `PENDING_EXECUTION` and the all-or-nothing rule (D8-B) are preserved. Paper execution on bar data alone fails closed.
4. **Journal durability (OD-9).** A forced liquidation needs a durably committed `LIQUIDATION_INTENT` before dispatch. Execution that is confirmed but cannot be durably recorded is not marked closed and is not redispatched automatically.
5. **Audit record.** The ADR-001 §3 audit record (8 numbered categories) applies to actual forced closures. A simulated closure carries the same content plus the simulation label.

This record does not reopen D12, D8-B, OD-9 or any approved decision. DEC-4-06 remains NOT AUTHORIZED.
