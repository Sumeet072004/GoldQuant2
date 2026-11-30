# GoldQuant v2.0 — Phase 4: Requirements Traceability Matrix (RTM)

- **Document Path**: `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: End-to-End Governance Traceability for `goldquant.core`
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment, 2026-11-30)**: This is a living draft, so status cells are corrected in place and marked **[CORRECTED]**. It was aligned with `docs/PHASE4_DECISION_REGISTER.md`. The original "Verified" and "Closed" statuses for broker evidence, ordering and risk bases are replaced where the register shows otherwise. The matrix still lists 27 requirements. It has **not** been extended with new requirement rows for the approved partial-close, commission, P4 equity, snapshot, reset, D1, D15 and journal-durability policies. **Those rows are OPEN documentation work (proposed additions are listed in Section 4).** No decision was selected. DEC-4-06 remains NOT AUTHORIZED.

---

## 1. Scope & Traceability Axioms

This matrix establishes complete, bi-directional traceability from governing charters and approved designs down to domain models, mathematical equations, proposed test scenarios, and implementation sessions.

### Invariant Checks:
- **Zero Orphaned Requirements** and **Zero Orphaned Tests** — **[CORRECTED, second pass]** These were aspirations in the original draft. They are **not claimed**. Section 5 rebuilds the reverse mapping and lists the tests that have no governing requirement.
- **Explicit Blocker Tracking**: Every requirement dependent on an unresolved owner decision (DEC-4-01 through DEC-4-07) is flagged.

---

## 2. Requirements Traceability Matrix

| Req ID | Governing Source | Requirement Description | Domain Contract / Module | Mathematical Equation | Proposed Acceptance Criterion | Proposed Test IDs | Owner Decision / Blocker | Implementation Session |
|---|---|---|---|:---:|---|---|:---:|:---:|
| **REQ-01** | `PROJECT_CHARTER.md` §3 | Single instrument scope: `XAUUSDm` | `BrokerProfile.symbol` | N/A | Symbol must match `"XAUUSDm"`; any other symbol rejected fail-closed. **[CORRECTED]** The MT5 output also displayed `XAUUSDM`; the case difference is unexplained and OPEN (register U-10.9). | `TC-MOD-001`, `TC-PRF-001`, `TC-PRF-005` **(no catalog test checks rejection of a non-`XAUUSDm` symbol: gap, see §5)** | OPEN: symbol-name case confirmation | Session 1 |
| **REQ-02** | `PROJECT_CHARTER.md` §3 | Fixed Reference Capital: $10,000 USD | `Account.reference_equity` | Eq 11, 12 | Reference equity invariant at $10,000.00 USD; sizing strictly uncoupled from profits (no compounding). | `TC-SIZ-008` | None (Verified) | Session 1 |
| **REQ-03** | `PROJECT_CHARTER.md` §3 | Fixed Risk Per Trade: 1.0% ($100.00 USD) | `goldquant.core.sizing` | Sizing Eq | Maximum dollar risk per trade strictly locked at $100.00 USD. | `TC-SIZ-001`, `TC-SIZ-009` | None (Verified) | Session 3 |
| **REQ-04** | `ARCHITECTURE.md` §4.1 Rule 1 | Buy Fills at Ask + Slippage | `calculate_fill_price` | Eq 1 | Buy orders execute strictly at $P_{\text{ask}} + S_{\text{slip}}$ with $S_{\text{slip}} \ge 0$. **[CORRECTED]** This is the **modeled** path (D2). Verified favorable actual executions are accepted and flagged for audit (U-12 Option A). | `TC-PRC-001`, `TC-PRC-002` | None (Verified) | Session 2 |
| **REQ-05** | `ARCHITECTURE.md` §4.1 Rule 2 | Sell Fills at Bid - Slippage | `calculate_fill_price` | Eq 2 | Sell orders execute strictly at $P_{\text{bid}} - S_{\text{slip}}$ with $S_{\text{slip}} \ge 0$. **[CORRECTED]** Modeled path only (D2). U-12 Option A applies to verified actual executions. | `TC-PRC-003`, `TC-PRC-004` | None (Verified) | Session 2 |
| **REQ-06** | `ARCHITECTURE.md` §4.1 Rule 3 | Spread Naturally Included in Fills | `calculate_fill_price` | Eq 1, 2 | Spread accounted for in Bid/Ask differential; synthetic zero-spread fills prohibited. | `TC-PRC-008` | None (Verified) | Session 2 |
| **REQ-07** | `ARCHITECTURE.md` §4.1 Rule 4 | Separate Commission & Swap Accounting | `calculate_realized_trade` | Eq 8, 9, 10 | Fees and swaps charged separately and never bundled into gross fill prices. **[CORRECTED]** Commission accrues at fills (OD-1) and swap is signed. Both enter economic equity once and post only inside the single net settlement, quantized once via ROUND_HALF_EVEN (DEC-4-07). | `TC-FEE-001` .. `TC-FEE-007` (conditional), `TC-FEE-009` (conditional), proposed `TC-COM-001`, `TC-COM-002` | **[CORRECTED]** OPEN: `SYMBOL_POINT` evidence, schedule data (U-10.5), commission-bearing fills (U-04). `TC-FEE-008` BLOCKED. | Session 2 **[A-2 (Option B, kind 3, approved for recording, 30 November 2026): DEC-4-02 blocks only unevidenced fee behavior for Session 2; baseline line 498 blocker cell superseded by `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A2.md`. DEC-4-02 stays partially evidenced and unresolved for closure; E-05 OPEN; G4 NOT MET; not acceptance of the G4 fail-closed scoping (R1-D7a); non-zero commission still needs an owner-approved schedule (P-07 item 4); `S2-OI-16` stays OPEN.]** **[I-2, 30 November 2026: the fill record and the completed-trade settlement record are separate concepts; Session 2 owns their semantics; a pure settlement function belongs in `goldquant.core.accounting`; names, fields and return types remain OPEN (see `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`).]** |
| **REQ-08** | `ARCHITECTURE.md` §4.1 Rule 5 | Long Stops Trigger on Bid | `evaluate_tick_triggers` | N/A | Stop Loss triggers strictly if $P_{\text{bid}} \le Stop$; Take Profit triggers if $P_{\text{bid}} \ge Target$. | `TC-TRG-001`, `TC-TRG-002`, `TC-TRG-004` | None (Verified) | Session 3 |
| **REQ-09** | `ARCHITECTURE.md` §4.1 Rule 6 | Short Stops Trigger on Ask | `evaluate_tick_triggers` | N/A | Stop Loss triggers strictly if $P_{\text{ask}} \ge Stop$; Take Profit triggers if $P_{\text{ask}} \le Target$. | `TC-TRG-005`, `TC-TRG-006`, `TC-TRG-008` | None (Verified) | Session 3 |
| **REQ-010** | `ARCHITECTURE.md` §4.1 Rule 7 | Conservative Same-Bar Ambiguity (Stop First) | `resolve_bar_ambiguity` | N/A | If bar penetrates both SL and TP, resolve strictly to Stop Loss first. Disregard target. | `TC-AMB-001` .. `TC-AMB-006` | None (Verified) | Session 3 |
| **REQ-011** | `ARCHITECTURE.md` §4.1 Rule 8 | Adverse Bar Extremes Equity Valuation | `calculate_adverse_bar_pnl` | Eq 6, 13 | Floating equity evaluates at $Low_{\text{bid}}$ for Longs and $High_{\text{ask}}$ for Shorts. **[CORRECTED]** Eq 13 is now the P4 adverse-equity formula. | `TC-ADV-001` .. `TC-ADV-006` | **[CORRECTED]** Valuation rule approved. `TC-ADV-003` is no longer blocked by U-15 (approved, P-02); it needs numeric inputs. | Session 2 **[A-1 (approved for recording, 30 November 2026): Session 2 owns `calculate_adverse_bar_pnl`; baseline lines 482 and 443 are superseded by `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`. `TC-ADV-003` (R1-D3b) is not decided.]** **[S-4, 30 November 2026: `TC-ADV-003` is assigned to Session 4 (REQ-014); `TC-ADV-001/002/004/005/006` stay Session 2. `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`]** |
| **REQ-012** | `ARCHITECTURE.md` §4.1 Rule 9 | Volume Floored to Broker Volume Step | `calculate_position_size` | Sizing Eq | Position volume floored to `volume_step` using `ROUND_FLOOR`. **[CORRECTED]** The $0.01$ step is the owner-supplied profile value (no stored artifact). It is a profile input and not a core constant. | `TC-SIZ-002` | OPEN: profile evidence not stored (register §7) | Session 3 |
| **REQ-013** | `ARCHITECTURE.md` §4.1 Rule 10 | Trade Rejection on MinLot Budget Breach | `calculate_position_size` | Sizing Eq | If dollar risk at `min_volume` ($0.01$) exceeds $100.00, reject trade immediately. | `TC-SIZ-003` | None (Verified) | Session 3 |
| **REQ-014** | `ARCHITECTURE.md` §4.1 Rule 11 | Ruin Floor ($8,000) & Terminal Lockout | `Account.status` | Eq 12, 13 | Equity $\le \$8,000.00$ permanently transitions account to `FAILED_RUIN_FLOOR`. **[CORRECTED, Batch C]** The trigger basis is Adverse Equity (U-15 approved, P-02). | `TC-RUIN-001` .. `TC-RUIN-006` | **[CORRECTED, Batch C]** U-15 APPROVED (P-02). `TC-RUIN-001` to `003` are not blocked by a decision; they need numeric inputs. | Session 4 **[S-4, 30 November 2026: `TC-ADV-003` (intra-bar ruin-floor trigger) is assigned to Session 4. `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`]** |
| **REQ-015** | `ARCHITECTURE.md` §4.1 Rule 12 | Owner-Exported Broker Profile | `BrokerProfile` | All | All specifications injected via profile; zero hardcoded assumptions. | `TC-PRF-001` .. `TC-PRF-005` | **[CORRECTED]** OPEN: tick size, tick value and point are not independently confirmed (U-10.9). Profile values are inputs, not constants. | Session 1 |
| **REQ-016** | `ARCHITECTURE.md` §4.1 Rule 13 | Prohibition of Parameter Invention | `BrokerProfile.validate` | All | Sizing and profit logic fail closed if required specifications are missing. | `TC-SIZ-010` | None (Verified) | Session 1 |
| **REQ-017** | `ARCHITECTURE.md` §4.1 Rule 14 | One Shared Sizing Function | `goldquant.core.sizing` | Sizing Eq | Exactly one sizing function defined in core, shared across research and paper trading. | `TC-SIZ-001` | None (Verified) | Session 3 |
| **REQ-018** | `ARCHITECTURE.md` §7 | Daily Loss Circuit Breaker (2% / $200) | `evaluate_risk_limits` | Risk Eq | **[CORRECTED]** Loss measured as `max(0, E_period_open − AdverseEquity_current)` $\ge \$200.00$ (OD-3, P1) halts new orders (close-only, OD-2). A valid reset restores eligibility only under D3 and U-03, never from `FAILED_RUIN_FLOOR`. | `TC-RSK-001` .. `TC-RSK-004`, `TC-RSK-007`, proposed `TC-SNP`, `TC-RST` | **[CORRECTED, Batch C]** U-05 APPROVED (P-05, 60-second maximum period-opening snapshot valuation age, explicit configuration, no code default, fail closed). P-10 DST and weekly-expiry rules APPROVED. Dependency: dataset fidelity and evidence grades at run time. | Session 4 |
| **REQ-019** | `ARCHITECTURE.md` §7 | Weekly Loss Circuit Breaker (4% / $400) | `evaluate_risk_limits` | Risk Eq | **[CORRECTED]** Loss $\ge \$400.00$ on the OD-3 measure halts new orders. It clears only after its period expires and other restrictions permit (OD-5). | `TC-RSK-005` | **[CORRECTED, Batch C]** U-05 APPROVED (P-05). U-03 implementation details only. | Session 4 |
| **REQ-020** | `ARCHITECTURE.md` §7 | Maximum Drawdown Breaker (15% of HWM) | `evaluate_risk_limits` | Eq 14 | **[CORRECTED]** Drawdown $\ge 15.0\%$ of the HWM halts strategy execution. $1,500 only illustrates a $10,000 HWM (U-01). The HWM follows U-13. | `TC-RSK-006` | **[CORRECTED, Batch C]** U-14 APPROVED (P-01: HWM from Economic Equity, drawdown from Adverse Equity). `TC-RSK-006` needs numeric inputs. | Session 4 |
| **REQ-021** | `ADR-001` §2 | First Executable Quote Forced Liquidation | `goldquant.core.risk` | ADR-001 | **[CORRECTED]** Open positions are forced closed against the first executable quote (Bid for long, Ask for short), oldest first (D1), all-or-nothing (D8-B), with a durable `LIQUIDATION_INTENT` before dispatch (OD-9). | `TC-LIQ-001`, `TC-LIQ-002`, `TC-LIQ-006` | Approved (ADR-001; D1 conversation-approved and not yet recorded in the repository; D8-B) | Session 4 |
| **REQ-022** | `ADR-001` §2.1 | `PENDING_EXECUTION` & No Synthetic Fills | `goldquant.core.risk` | ADR-001 | Quote unavailable $\implies$ `PENDING_EXECUTION`; zero fabricated fills; retry on quote. **[CORRECTED]** Closure only on confirmed full execution. OHLC-simulated closure is backtest-only, labelled `LIQUIDATED_SIMULATED`. | `TC-LIQ-003`, `TC-LIQ-004`, `TC-LIQ-005`, proposed `TC-SIM-001`, `TC-DUR-002`, `TC-DUR-003` | Approved. **[CORRECTED, Batch C]** U-08c APPROVED (P-06). OD-9 residual package APPROVED (P-08); implementation details only. | Session 4 |
| **REQ-023** | `ADR-001` §3 | Mandatory Forced Closure Audit | `goldquant.core.risk` | ADR-001 | Confirmed closure writes an immutable record with the fields ADR-001 §3 requires. **[CORRECTED]** The "8-field" count is not verified here. | `TC-LIQ-009` | Approved. **[CORRECTED]** Field list to be checked against ADR-001 §3. | Session 4 |
| **REQ-024** | `ADR-001` §4 | Sub-$8,000 Realized Equity Settlement | `goldquant.core.accounting`| Eq 10, 11 | Acknowledges terminal equity can settle below $8,000 due to spreads/gaps. | `TC-LIQ-007` | Approved. **[CORRECTED]** `TC-LIQ-007` has no supported numeric expected value (needs stated inputs). U-15 is approved (P-02, Adverse Equity). | Session 4 |
| **REQ-025** | `PHASE3B_DESIGN` DEC-3B-16 | Two-Sided Quote Execution Ground Truth | `goldquant.core.accounting`| Eq 1 .. 6 | Execution mandates two-sided data; bid-only bars rejected fail-closed. | `TC-REG-003` | None (Verified) | Session 1 |
| **REQ-026** | `ARCHITECTURE.md` §3 | Standard-Library-Only Import Boundary | `goldquant.core.*` | All | `goldquant.core` imports Standard Library only; zero 3rd party or sibling packages. | Code Invariant | None (Verified) | Sessions 1–4 |
| **REQ-027** | `PHASE4_DESIGN` §4.4 | Final Monetary Settlement Rounding | `goldquant.core.accounting`| Eq 10, 11 | **[CORRECTED]** The single final net settlement per trade quantizes to cents ($0.01$) per owner-approved `ROUND_HALF_EVEN`. Intermediate and provisional amounts retain full Decimal precision. Equity itself is not quantized under DEC-4-07. | `TC-DEC-008`, `TC-DEC-009`, proposed `TC-PCL-001` | None (Owner Approved 27 November 2026) | Session 2 **[I-2, 30 November 2026: the fill record and the completed-trade settlement record are separate concepts; Session 2 owns their semantics; a pure settlement function belongs in `goldquant.core.accounting`; names, fields and return types remain OPEN (see `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`).]** |

---

## 3. Analysis of Traceability Gaps & Blockers

1. **Hard Decision Blockers** **[CORRECTED]**:
   - The earlier statement "Zero open broker evidence or mathematical policy blockers remain" is **withdrawn**. Open items are listed in `docs/PHASE4_DECISION_REGISTER.md` §8 and in the consolidated checklist.
   - **DEC-4-01** is **partially resolved and unresolved for closure** (register U-10.9). MT5 reports tick size 0.001 for `XAUUSDm` on `Exness-MT5Trial6` (owner-provided platform evidence, not independent Exness confirmation). The earlier claim of Exness Support confirmation of 0.01 has no artifact in the repository (register REG-STALE-01). Published pip size 0.01 is not necessarily the tick size. `SYMBOL_POINT` is not retrieved. Dynamic runtime tick value evaluation remains an architectural requirement.
   - **DEC-4-02**: an owner-confirmed Standard Demo observation ($0 commission) only. Commission-bearing fills and leg evidence are open (U-04).
   - **DEC-4-03** / **GAP-01**: **NOT resolved.** The 0.001 Point, the rollover times and the Wednesday multiplier are unconfirmed or owner-provided. The $0.10/point/lot figure is conditional arithmetic.
   - **GAP-03**: owner-confirmed USD deposit currency ($X=1.0$) for the Standard Demo account only.
   - **Owner decisions**: U-14 and U-15 are **APPROVED** (Batch C, P-01 and P-02). Remaining owner approvals are the exact D14 addendum and D5 amendment wording (P-11, P-13) and DEC-4-06; see register §8 and §9.
   - **DEC-4-07** is **OWNER APPROVED** (`ROUND_HALF_EVEN` to USD 0.01 at final ledger posting boundary; full Decimal precision for intermediate calculations).
   - Absolute implementation gate: **DEC-4-06** (Owner implementation authorization). Phase 4 implementation remains strictly unauthorized.
   - `REQ-27` depends on **DEC-4-07** (Monetary Settlement Rounding Convention).
2. **Orphaned Items Verification**:
   - Total Governing Requirements Identified: **27**.
   - Total Proposed Test Scenarios in the catalog: **119** **[CORRECTED from 105 here (the catalog's own earlier figure was 109); see `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` §2]**. This matrix's rows cite a subset of them, and a full test-to-requirement reverse mapping has **not been re-verified** in this correction.
   - The earlier claims of 0 orphaned requirements and 0 orphaned tests are **unverified** after the catalog correction and are withdrawn until the mapping is rebuilt. This is OPEN documentation work.

## 4. Proposed Requirement Additions (OPEN documentation work, PROPOSED, NOT APPROVED)

No requirement row below has been added to Section 2. Each would trace to the register and to the proposed tests in the Test Catalog §4.

| Proposed topic | Policy source | Proposed tests |
|---|---|---|
| P4 economic and adverse equity, provisional realized P&L, Balance semantics | Register §2, P4 invariant | `TC-EQ-001`, `TC-EQ-002` |
| Partial close, proportional allocation, single net settlement | D8, U-04 Option A, PC-EQUITY, DEC-4-07 | `TC-PCL-001` .. `TC-PCL-004` |
| Commission accrual | OD-1 | `TC-COM-001`, `TC-COM-002` |
| Period-opening snapshots and OD-3 loss measure | P1, OD-3 | `TC-SNP-001` .. `TC-SNP-003` |
| Reset, timezone and deferral | D10, OD-6, U-03 | `TC-RST-001` .. `TC-RST-003` |
| D1 ordering | D1 | `TC-LIQ-006` |
| D15 adapter boundary | D15 | Not yet specified (OPEN, U-11) |
| Journal durability, uncertain execution, recovery | D7, OD-9 | `TC-DUR-001` .. `TC-DUR-004` |
| Simulated liquidation | D12, U-08, OD-8 | `TC-SIM-001` |
| HWM basis (U-14), ruin-floor basis (U-15) | U-13, U-14, U-15 | Decided: both APPROVED in Batch C (P-01, P-02). Tests need numeric inputs |

## 4A. Batch C status update (30 November 2026)

**Every remaining "OPEN", "PROPOSED" or "BLOCKED (U-14/U-15)" cell in this matrix, including §4 and §5, is historical for U-14 and U-15; those decisions are approved.** `TC-RSK-006` and `TC-RUIN-001` to `003` are blocked by nothing except the evidence and snapshot value noted below. **ID note:** requirement IDs in §2 are written `REQ-01` to `REQ-09` and `REQ-010` to `REQ-027`. In §4 and §5, `REQ-001` to `REQ-009` mean `REQ-01` to `REQ-09`, and `REQ-0NN` mean the same numbered row.

REQ-014 and REQ-020 (U-15 and U-14) are now **approved policy** (ruin floor on Adverse Equity; HWM from Economic Equity, drawdown from Adverse Equity). Their "OPEN" status cells above are historical. `TC-RSK-006` and `TC-RUIN-001` to `003` are no longer blocked by a decision. **REQ-018 and REQ-019 'OPEN: U-05 / U-06' cells are historical: U-05 (60-second snapshot age) and the P-10 DST and weekly-expiry rules are approved.** Snapshot-dependent requirements (REQ-018, REQ-019, REQ-032) use the approved 60-second maximum period-opening snapshot valuation age (U-05, explicit configuration, no code default). They fail closed if the configuration value is missing, invalid or unusable, and a snapshot older than the configured limit is rejected. REQ-033, REQ-036 and REQ-037 inherit the approved A6/A7, OD-9 and U-08c decisions. Evidence-dependent items (tick size, Point, schedule, commission) are unchanged.

## 5. Rebuilt Reverse Mapping (2026-11-30, second pass)

**Status: PROPOSED mapping, NOT APPROVED. No test has been executed.** It replaces the withdrawn "zero orphan" claims. Requirement IDs REQ-028 to REQ-040 are **proposed additions** (policy source: the Decision Register) and are not part of the 27 original rows.

### 5.1 Proposed requirement additions

| Req | Description | Policy source |
|---|---|---|
| REQ-028 | P4 economic and adverse equity, Balance = finally posted settlements, unrealized P&L on remaining volume | Register §2 P4 invariant |
| REQ-029 | Signed swap convention (negative charge, positive credit) | U-10.1 |
| REQ-030 | Partial close, proportional allocation, provisional realized P&L, one net settlement | D8, U-04, PC-EQUITY, DEC-4-07 |
| REQ-031 | Commission accrual at commission-bearing fills | OD-1 |
| REQ-032 | Period-opening snapshots and the OD-3 loss measure | P1, OD-3 |
| REQ-033 | Swap schedule lifecycle (dated, versioned, fail-closed) | D11 A1 to A7, OD-7 |
| REQ-034 | Reset, timezone, deferral and clearing rules | D3, D10, OD-5, OD-6, U-03 |
| REQ-035 | Adapter boundary outside core | D15 |
| REQ-036 | Journal durability, idempotency, recovery, uncertain execution | D7, OD-9 |
| REQ-037 | Simulated liquidation labelling (backtest only) | D12, U-08, OD-8 |
| REQ-038 | Decimal-only values, canonical grammar, immutability | Architecture axioms, Contracts §1.2 |
| REQ-039 | HWM policy and basis | U-13 (approved), U-14 (approved, Batch C, P-01) |
| REQ-040 | Phase 3B regression gate statement | Register §7, §8 item 6 |

### 5.2 Test-to-requirement map (all 119 catalog tests)

| Tests | Requirement(s) | Note |
|---|---|---|
| `TC-MOD-001` .. `007` | REQ-025, REQ-038 | |
| `TC-MOD-008`, `009` | REQ-012 | |
| `TC-MOD-010` | REQ-029 | |
| `TC-PRF-001` .. `005` | REQ-001, REQ-015, REQ-016 | Conditional fixtures |
| `TC-PRF-006` .. `008` | **none found** | Session schedule requirement is not in the 27 rows. OPEN, proposed owner confirmation of the governing source |
| `TC-DEC-001` .. `007` | REQ-038 | |
| `TC-DEC-008` .. `010` | REQ-027 | |
| `TC-PRC-001` .. `008` | REQ-004, REQ-005, REQ-006 | Modeled path only |
| `TC-PNL-001` .. `004`, `009`, `010` | REQ-028 | |
| `TC-PNL-005` .. `008` | REQ-007 | |
| `TC-FEE-001`, `002` | REQ-007, REQ-031 | |
| `TC-FEE-003` .. `005`, `009` | REQ-007, REQ-029, REQ-033 | Conditional |
| `TC-FEE-006`, `007` | REQ-007, REQ-027 | |
| `TC-FEE-008` | REQ-033 | BLOCKED |
| `TC-SIZ-001` | REQ-003, REQ-017 | |
| `TC-SIZ-002` | REQ-012 | |
| `TC-SIZ-003` | REQ-013 | |
| `TC-SIZ-004` | **none found** | Max-volume clamp has no requirement row. BLOCKED on tick size |
| `TC-SIZ-005` .. `007` | REQ-017 | Closure register C-02 (proposed guardrail) |
| `TC-SIZ-008` | REQ-002 | |
| `TC-SIZ-009` | REQ-003 | |
| `TC-SIZ-010` | REQ-016 | |
| `TC-TRG-001`, `002`, `003`, `004` | REQ-008 | |
| `TC-TRG-005`, `006`, `007`, `008` | REQ-009 | |
| `TC-AMB-001` .. `006` | REQ-010 | |
| `TC-ADV-001` .. `006` | REQ-011 | `TC-ADV-003` also REQ-014 (no longer blocked by U-15; needs numeric inputs) |
| `TC-RSK-001` .. `004`, `007`, `008` | REQ-018, REQ-032, REQ-034 | |
| `TC-RSK-005` | REQ-019, REQ-032 | |
| `TC-RSK-006` | REQ-020, REQ-039 | Not blocked by U-14 (approved); needs numeric inputs |
| `TC-RUIN-001` .. `006` | REQ-014 | `001` to `003` not blocked by U-15 (approved); need numeric inputs |
| `TC-LIQ-001`, `002`, `006`, `010` | REQ-021 | D1 for `006` |
| `TC-LIQ-003` .. `005`, `008` | REQ-022 | |
| `TC-LIQ-007` | REQ-024 | No supported expected value |
| `TC-LIQ-009` | REQ-023 | |
| `TC-REC-001` .. `006` | REQ-014, REQ-036 | |
| `TC-REG-001` .. `003` | REQ-025, REQ-035 | |
| `TC-REG-004` | REQ-040 | BLOCKED (Phase 3B gate did not pass) |

**Tests with no governing requirement found:** `TC-PRF-006`, `007`, `008`, `TC-SIZ-004` (4 tests).
**Original requirements with no matching test:** the acceptance criterion of REQ-001 (non-`XAUUSDm` rejection) and REQ-015 ("zero hardcoded assumptions") have no direct catalog test. REQ-026 is a code invariant with no test.
**Proposed tests** (Test Catalog §4) map to REQ-028 to REQ-037 as listed in Section 4.
**Not verified:** that every acceptance criterion above is fully exercised by its tests. This mapping is by subject, not by assertion-level review.
