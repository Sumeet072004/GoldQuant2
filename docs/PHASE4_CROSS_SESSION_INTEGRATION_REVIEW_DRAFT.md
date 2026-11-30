# Phase 4 Cross-Session Integration Review (Sessions 1 to 4)

**DRAFT. NOT OWNER-APPROVED. NOT IMPLEMENTATION AUTHORIZATION. NOT A COMPLETE REVIEW (see section 0.2).** Date: 30 November 2026. Documentation and planning only.

This document does not authorize implementation, does not approve readiness, and is not owner acceptance. **DEC-4-06 remains NOT AUTHORIZED.** It does not apply D14 row A16, does not change G1 to G5, does not change any frozen file, the frozen design baseline or the D14 addendum, and does not close, downgrade, merge away or silently resolve any OPEN issue. Where two documents disagree, both positions are written down and neither is chosen.

**[SUPERSEDED IN PART by approved R1-D4, recorded 30 November 2026 (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`).]** The approved Phase 4 liquidation module location is `goldquant.core.risk` / `risk.py`, and **no separate `liquidation.py` is added.** The statements below that list `core/liquidation.py` as planned source or present the module location as a conflict (the Session 4 "Planned source" cell, row 24 of the ownership table, and S4-OI-01 in section 5) are dated pre-decision analysis and are **superseded** on that point. The original text is kept as history. R1-D4 does not decide the liquidation test file layout (tracked by S4-OI-19), and S4-OI-01 is **not closed** by it. R1-D1, R1-D3a, R1-D3b and A16 remain open; nothing else in this review is changed.

**Labels.** **VERIFIED** = read directly in a repository document in this batch. **DERIVED** = my own arithmetic or comparison over verified text, checkable by the reader. **SECOND-HAND** = repeated from another document (usually a Session blueprint) without reading its source. **RECOMMENDATION** = engineering suggestion, not an owner decision. **OPEN** = unresolved. In this document "E-01" to "E-06" always mean the evidence IDs in `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` (see AMB-02).

---

## 0. Baseline and limits of this review

### 0.1 Gate state (as recorded in `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` gate table and Batch E/G notes, read by search and targeted lines; unchanged by this document)
G1 MET (decision approval and recording). G2 NOT MET (only because A16 is deferred). G3 MET (owner acceptance of the 30 November 2026 Phase 3B run). G4 NOT MET (E-01 to E-06 outstanding; E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED.

### 0.2 What was and was not read directly
**Read directly and in substantially full:** `PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md`; `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`; Session 3 blueprint sections 1 to 10 (scope, components, dependencies, issue tables); Session 4 blueprint sections 1 to 3 and 10, and only the first two components (R0, R1) of section 4 (the rest of its sections 4 to 9 was not read); Contracts sections 3.3, 3.5, 3.6, 3.7 and 4 to 5; the Requirements Traceability Matrix section 2 table (all 27 rows) and the start of section 3; the State Machine sections 4 to 6; `ARCHITECTURE.md` module table (section 3); the first 20 lines and AMB-01, AMB-02, AMB-12 entries of the Ambiguity Notes plus all 18 titles; the Test Catalog header and count check (lines 14 to 44, 256).

**Read in part:** Session 1 blueprint (sections 2, C1, C2, C11 to C13, 5.3 to 5.6 and the OI-01 to OI-11 table); Session 2 blueprint (sections 2, 3 A12 and A13, 4, 5 and the S2-OI-01 to S2-OI-16 table); Readiness Tracker (gate rows and batch notes only, by search); Acceptance Gate (two search hits only); D14 addendum (header and A16 lines only).

**NOT consulted directly (any statement attributed to them is SECOND-HAND, via the blueprints or the Runbook):** `PHASE4_DECISION_REGISTER.md` (so every cited approval such as U-14, U-15, P-03, P-05, P-08, D1, D3, D7, D8-B, D10, OD-2 to OD-11 is second-hand); `PROJECT_CHARTER.md`; `ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` and `ADR_001_RECONCILIATION_RECORD.md`; the frozen design baseline `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (its lines 474 to 487 are cited second-hand from the Session 3 and 4 blueprints); the D14 addendum rows A1 to A15; `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` (formulas are second-hand); the Test Catalog category bodies and the Test Fixture Sheet; `PHASE4_OWNER_DECISION_RECORD.md` and addenda; the Evidence and Decision Closure Register; the Environment Document draft; frozen source files and any code.

**Consequence.** This is a documentation-level integration review with real coverage of the interfaces, ownership and issue registers. It is **not complete**. It must not be cited as a full read of the authoritative set. Findings that rest on a second-hand decision are marked in the issue text. A repeat pass that reads the Decision Register, the Math Specification, the frozen baseline, the D14 addendum, ADR-001 and the Test Catalog bodies is needed before it can be called complete.

**Repository fact (VERIFIED earlier in this workflow by the Session 3 and 4 blueprints, SECOND-HAND here):** `src/goldquant/core/` is empty, no `persistence` or `adapters` directory exists, and no Phase 4 implementation exists.

---

## 1. Session scope and dependency overview

All four sessions are "Proposed" in the Runbook. None is approved, none is implemented, no test has run.

| | Session 1 | Session 2 | Session 3 | Session 4 |
|---|---|---|---|---|
| **Title (Runbook 3.x)** | Domain Primitives and Broker Profile | Accounting Engine and Adverse Execution | Unified Position Sizing and Trigger Evaluators | Risk Circuit Breakers and ADR-001 Liquidation Engine |
| **Planned source** | `core/__init__.py`, `exceptions.py`, `models.py` | `core/accounting.py` | `core/sizing.py`, `core/triggers.py` | `core/risk.py`, `core/liquidation.py` (module split disputed, S4-OI-01) |
| **Planned tests** | `test_models.py`, `test_broker_profile.py` | `test_accounting.py` (golden-vector file withdrawn: frozen) | `test_sizing.py`, `test_triggers.py` | `test_risk.py`, `fault_injection/test_ruin_floor.py` |
| **Runbook acceptance list** | `TC-MOD-001..010`, `TC-PRF-001..008`, `TC-DEC-001..007` (25) | `TC-PRC-001..008`, `TC-PNL-001..010`, `TC-FEE-001..007` and `009`, `TC-ADV-001..006` (32, DERIVED) | `TC-SIZ-001..010`, `TC-TRG-001..008`, `TC-AMB-001..006` (24) | `TC-RSK-001..008`, `TC-RUIN-001..006`, `TC-LIQ-001..010`, `TC-REC-001..006` (30) |
| **Proposed, not approved ("once approved")** | none named | `TC-PCL` (4), `TC-COM` (2), `TC-EQ` (2); `TC-DEC-008..010` by a correction note | none found | `TC-SNP` (3), `TC-RST` (3), `TC-DUR` (4), `TC-SIM` (1) |
| **Runbook-stated dependency** | DEC-4-06 | DEC-4-06; Session 1 | DEC-4-06; Session 1 (graph). Session 2 not listed | DEC-4-06; Sessions 1 to 3 (table); Sessions 2 and 3 both feed 4 (graph) |
| **Effort (unvalidated)** | 3 to 5 h | 6 to 8 h | 4 to 6 h | 6 to 8 h (appears to exclude persistence, S4-OI-05) |
| **Named functions** | none (data shapes) | `calculate_fill_price`, `calculate_unrealized_pnl`, `calculate_adverse_bar_pnl`, `calculate_realized_trade`, `accrue_daily_swap` (last has no signature, S2-OI-02) | `calculate_position_size`, `evaluate_tick_triggers`, `resolve_bar_ambiguity` | `evaluate_risk_limits`, `process_ruin_liquidation`, `reconstruct_account_state` (last two have no signature, S4-OI-02) |

**Test arithmetic (DERIVED, checked against the Test Catalog count line `10 + 8 + 10 + 8 + 10 + 9 + 10 + 8 + 6 + 6 + 8 + 6 + 10 + 6 + 4 = 119`, VERIFIED).** The four Runbook acceptance lists cover 25 + 32 + 24 + 30 = **111** tests. The other **8** of the 119 sit in no session's acceptance list: `TC-DEC-008..010` (3, proposed for Session 2), `TC-FEE-008` (1, BLOCKED), `TC-REG-001..004` (4, proposed for the Gate 4 regression review). See IX-OI-15.

**Dependency picture as documented (VERIFIED from the Runbook, then annotated).**
```
Runbook graph:        S1 -> S2 -> S4        S1 -> S3 -> S4        (S2 and S3 unordered; S3-OI-19)
Runbook effort table: reads as sequential S1, S2, S3, S4 ("Hard Dependencies: Sequential")
Runbook correction:   the graph is "original draft and is incomplete" (AMB-15); the extended graph is
                      in PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md section 2 (not read here)
Needed but unassigned: journal/persistence (goldquant.persistence), adapters (goldquant.adapters),
                      engine/event loop (Phase 5)
```

---

## 2. Interface ownership matrix

"Runbook" = the Runbook's session assignment. "Other documents" = what the RTM, Contracts, frozen baseline or state machine say where it differs. **"None"** means no document read assigns it.

| # | Component or interface | Runbook owner | Other documents | Status of the shape |
|---|---|---|---|---|
| 1 | `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, `ExecutionPrice` data shapes | S1 | Contracts 3.2 to 3.7 | Proposed; several field names OPEN (U-04, AMB-03, AMB-04, OI-04, OI-10, OI-11) |
| 2 | `BrokerProfile` schema | S1 | Contracts 3.1 | Proposed; numeric values depend on E-01, E-02, E-06 (unverified) |
| 3 | `LiquidationEvent`, `AuditEvent` shapes | S1 | Contracts 3.8 | Proposed; audit field list unresolved (AMB-13) |
| 4 | `RiskSnapshot`, `AccountingEntry` shapes | **None** | Contracts 3.8 | OI-07 |
| 5 | Exception module and hierarchy | S1 (`exceptions.py`) | Later-session names (`InvalidSlippageError`, `InvalidStopDistanceError`, `CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError`) | AMB-10, AMB-16; see IX-OI-01 |
| 6 | `SizingResult`, `TriggerEvent`, `RiskAssessment` types | **None** (named in Contracts 4.2 to 4.4, never defined) | S3 and S4 blueprints each record the gap | S3-OI-02, S4-OI-02; see IX-OI-02 |
| 7 | Fill pricing | S2 | RTM REQ-04 to REQ-06: S2 | Draft signature; closing side undefined (S2-OI-07) |
| 8 | Floating P&L | S2 | RTM | Draft signature |
| 9 | **Adverse bar valuation** | S2 (Runbook 3.2, RTM REQ-011) | Frozen baseline lines 479 to 482 (SECOND-HAND): Session 3 | **CONFLICT S3-OI-01** (section 5) |
| 10 | Realized P&L, net settlement, single `ROUND_HALF_EVEN` | S2 (Runbook scope text) | RTM REQ-027: S2; RTM REQ-024 names `core.accounting` but session 4 | No settlement function (S2-OI-05); see IX-OI-18 |
| 11 | Swap accrual | S2 | none | No signature (S2-OI-02); needs E-02 and E-04 |
| 12 | Commission accrual, partial-close provisional accounting | S2 (scope text) | none | No function (S2-OI-02, S2-OI-15) |
| 13 | Economic Equity and Adverse Equity aggregation | S2 (scope text: "follow the approved P4 formulas") | `Account.equity`, `adverse_equity` in S1 | No function (S2-OI-11); see IX-OI-04 |
| 14 | Balance update from posted settlements | S2 (scope text) | `Account.balance` in S1 | Shape undefined (S2-OI-05, OI-07) |
| 15 | Unresolved-swap marker, A7 difference posting | **None** (approved policy P-03, P-04, SECOND-HAND) | none | S2-OI-06 |
| 16 | Position sizing | S3 | RTM REQ-03, 12, 13, 17: S3. RTM REQ-02 (reference equity): S1 | S3-OI-03..10; see IX-OI-18 |
| 17 | Tick trigger evaluation | S3 | none | S3-OI-02, 12, 13 |
| 18 | Same-bar ambiguity | S3 | none | S3-OI-11, 12 |
| 19 | **Execution price when a trigger fires** | **None** | Session 2 fill pricing takes a `Tick` | **S3-OI-15 (section 5)** |
| 20 | Trigger -> closure -> settlement -> account update sequencing | **None** | Architecture: `engine` owns "accounting application" (Phase 5) | IX-OI-03 |
| 21 | Account state machine, breakers, ruin floor | S4 | RTM REQ-14, 18 to 20: S4; Contracts 4.4 | Names OPEN (AMB-04, S4-OI-07) |
| 22 | Period snapshots, resets, HWM | S4 (scope text) | none | S4-OI-03, S4-OI-11, S4-OI-20 |
| 23 | Entry gate (`submit_order`, `is_trading_prohibited`) | S4 (state machine) | Contracts 1.2 excludes order loops from core | S4-OI-04; see IX-OI-08 |
| 24 | **Liquidation module location** | S4: `liquidation.py` (Runbook) | Frozen baseline: `risk.py` only; RTM REQ-21 to 23, state machine, Architecture line 58: `core.risk` | **CONFLICT S4-OI-01 (section 5)** |
| 25 | **Liquidation dispatch and confirmed-execution receipt** | S4 (scope text) | none | **S4-OI-06 (section 5)** |
| 26 | Recovery (`reconstruct_account_state`) | S4 | State machine section 6 | No signature (S4-OI-02) |
| 27 | **Journal interface and persistence** | **None** | Architecture line 64: `goldquant.persistence` "implements the journal interface defined in `core`" | **S4-OI-05 (section 5)**; see IX-OI-05 |
| 28 | **Live account state ownership and concurrency** | **None** | Contracts 1.2 says both "stateless" and "state-controlled" | **S4-OI-12 (section 5)** |
| 29 | **Market-event evaluation order** | **None** | Architecture Rules 7 and 8 | **S4-OI-08 (section 5)** |
| 30 | Event IDs, sequence numbers, run ID | **None** | P-07, OD-10 (SECOND-HAND) | S4-OI-16; see IX-OI-06 |
| 31 | Phase 3B -> core data adapters | **None** (`goldquant.adapters`, P-09) | Contracts section 5 | OI-04, S4-OI-09 |
| 32 | Time source, timezone and calendar | **None** (core has no clock) | D10 (SECOND-HAND) | S4-OI-20; see IX-OI-12 |
| 33 | Actual-execution fields and flags (U-12), run mode | **None** | register says "Phase 4 core defines" (SECOND-HAND) | S2-OI-04, S4-OI-14; see IX-OI-09 |
| 34 | `Account.margin_used`, `margin_free` | **None** | Contracts 3.7 | IX-OI-17 |
| 35 | Cross-session scenario tests | **None** | Runbook: `TC-REG-001..004` to the Gate 4 review | IX-OI-14 |

---

## 3. Cross-session data-flow description

What a single price tick would have to do, drawn from the documents. Steps marked **[GAP]** have no owner or interface. This is a description of the documents, not a design.

```
Phase 3B canonical data --(adapter, no session; D15)--> core Tick / Bar          [GAP: OI-04, S4-OI-09]
        |
        v
(1) HWM, period-snapshot, reset checks .............. S4 (no function named)       [order undefined: S4-OI-08]
(2) Equity: floating P&L, adverse bar P&L, swap, commission, provisional realized
        --> Economic Equity, Adverse Equity ......... S2 formulas, no aggregation function  [IX-OI-04, S2-OI-11]
(3) evaluate_risk_limits(account, adverse_equity, profile) -> RiskAssessment ... S4  [RiskAssessment undefined]
(4) SL/TP evaluation: evaluate_tick_triggers / resolve_bar_ambiguity ... S3        [TriggerEvent undefined]
(5) Exit price for a fired trigger .......................................... none  [S3-OI-15]
(6) calculate_fill_price -> calculate_realized_trade -> single net settlement .... S2 [no settlement fn]
(7) Balance update from final settlement; or "unposted" if swap unresolved ...... none [S4-OI-17, S2-OI-06]
(8) Journal durable commit (intent before dispatch, result after) ............ none  [S4-OI-05, IX-OI-05]
(9) Ruin floor: process_ruin_liquidation -> intent -> dispatch -> confirmed execution -> audit  [S4-OI-06]
(10) Restart: reconstruct_account_state from the journal ...................... S4   [needs journal, IX-OI-05]
(11) New order: sizing (S3) + entry eligibility (restrictions, INDETERMINATE, uncertain execution) [IX-OI-08]
```

**What crosses session boundaries, and the contract that is missing**

| From -> To | Carried data | Missing contract |
|---|---|---|
| S1 -> all | models, profile, exceptions | Exceptions added after Session 1 (IX-OI-01); fields downstream sessions need but Session 1 cannot yet name (IX-OI-16); the "verified vs unverified profile field" meaning (IX-OI-10) |
| S2 -> S4 | Economic Equity, Adverse Equity, settlement, unposted marker | Aggregation function, settlement return type, unposted-settlement equity basis (S2-OI-05, S2-OI-11, S4-OI-17) |
| S3 -> S2 | triggered exit -> fill pricing | Exit-price rule (S3-OI-15); closing-side expression (S2-OI-07); event type (S3-OI-02, S3-OI-12) |
| S3 -> S4 | triggers under close-only or `PENDING_EXECUTION`; bar semantics | S3-OI-20; IX-OI-07 |
| S4 -> S2 | liquidation closure into settlement and audit | Dispatch and receipt (S4-OI-06); simulated vs actual marker (IX-OI-09) |
| S2, S3, S4 -> journal | settlements, audit flag, intents, results | Interface, ID rules, atomicity (S4-OI-05, IX-OI-05, IX-OI-06) |
| engine (Phase 5) -> S1..S4 | event order, clock, orchestration | Not in Phase 4, but Phase 4 cannot be tested end to end without a substitute (IX-OI-03, IX-OI-14) |

**Determinism and replay (documents state the goals; no session owns the whole).** All numerics are `Decimal`, no `float`; core has no clock, I/O or randomness; replay lives in the journal and engine. Per-session Decimal context questions (OI-06, S2-OI-08, S3-OI-09, S4-OI-10) are one root cause in four places and stay four OPEN items. Quantization is stated once: a single `ROUND_HALF_EVEN` to USD 0.01 on the net settlement of a completely closed trade (DEC-4-07, SECOND-HAND via Contracts 3.6); sizing floors with `ROUND_FLOOR` to the volume step (Rule 9). Persisted-equity precision is AMB-09.

**Actual versus simulated execution.** Phase 4 records actual execution and Phase 5 applies configurable slippage (D2). Session 2 computes a modeled fill from a supplied slippage. `LIQUIDATED_SIMULATED` is backtest-only. Paper execution on bar data alone stays `PENDING_EXECUTION`. No session owns the actual-execution flags or a run-mode input (S2-OI-04, S4-OI-14; IX-OI-09). E-09 (trusted actual-execution evidence format) is deferred to Phase 11 and 12.

---

## 4. Requirement and acceptance-test traceability gaps

| # | Gap | Source | Existing issue or new |
|---|---|---|---|
| T1 | The RTM lists 27 requirements and "has not been extended" with rows for partial close, commission, P4 equity, snapshots, resets, D1, D15 and journal durability (RTM header, VERIFIED). Those policies have no REQ row and no session test mapping | RTM header | New: IX-OI-18 (recorded with the RTM mismatches) |
| T2 | RTM REQ-024 names module `core.accounting` but implementation session 4 | RTM row | IX-OI-18 (overlaps S4-OI-01 in spirit; kept separate) |
| T3 | RTM REQ-025 (two-sided execution) names `core.accounting` but session 1 | RTM row | IX-OI-18 |
| T4 | RTM REQ-02 (reference equity) is session 1 while its only test `TC-SIZ-008` is a session 3 test | RTM row | IX-OI-18, S3-OI-05 |
| T5 | RTM REQ-01 has no test that rejects a non-`XAUUSDm` symbol (RTM notes this itself) | RTM row | Existing in RTM; no ID in the registers. Not re-opened as new |
| T6 | `TC-ADV-003` tests intra-bar ruin-floor timing but sits in Session 2's range | Runbook 3.2 | S2-OI-03 |
| T7 | `TC-LIQ-007` (REQ-024, sub-$8,000 settlement) has no supported numeric expected value | RTM, Runbook | Existing OPEN item `TC-LIQ-007` |
| T8 | 8 of 119 catalog tests are in no session's acceptance list | derived in section 1 | IX-OI-15 (overlaps S2-OI-01 for 3 of them) |
| T9 | Several Session 2 tests lack complete inputs and expected values (fixture sheet INCOMPLETE) | Session 2 blueprint, SECOND-HAND | S2-OI-10 |
| T10 | No catalog test spans more than one session (every acceptance list is a per-session list) | all four lists | IX-OI-14 |
| T11 | Requirements with no function, field or test in Session 4 (snapshots, `INDETERMINATE`, reset, HWM persistence, entry gate, dispatch, idempotency, serialization, multi-breach audit, run mode, IDs) | Session 4 blueprint 2.4 (VERIFIED as a table in that blueprint) | S4-OI-03, S4-OI-04, S4-OI-06, S4-OI-14, S4-OI-16 |
| T12 | Requirements with no function in Session 3 (dynamic tick value, price grid, stop-limit, freeze, exit price, audit flag, result types) | Session 3 blueprint 2.3 | S3-OI-02, 14, 15, 16, 17, 12 |
| T13 | Runbook Session 4 acceptance names `TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM` "once approved"; they are PROPOSED and not counted in the 119 | Runbook, catalog line 230 and 256 | Existing (the 19 proposed tests, OPEN) |

---

## 5. Conflicts and unresolved decisions (preserved, not resolved)

Each entry gives the positions as the documents state them. **No position is selected.** The "Decision needed" line is an owner decision, kept separate from any recommendation in section 8.

**S3-OI-01. Adverse bar evaluator assigned to different sessions.** Frozen design baseline (lines 479 to 482, SECOND-HAND): lists an "adverse bar extreme evaluator" in proposed Session 3 scope and the golden-vector file in Session 2. Runbook 3.2 and RTM REQ-011 (VERIFIED): `calculate_adverse_bar_pnl` in Session 2 with `TC-ADV-001..006`. Interacts with S2-OI-03 (`TC-ADV-003` needs Session 4 detection). Decision needed: which session owns adverse bar valuation and its tests. Status OPEN.

**S3-OI-15. Execution price for a fired trigger is undefined.** Session 3 only detects. Session 2 `calculate_fill_price` takes a `Tick`, so a bar-only or gapped trigger has no executable quote. U-08a and U-08b cover liquidation only (SECOND-HAND). Interacts with S2-OI-07, S4-OI-13. Decision needed: the price rule for a fired SL or TP on tick data, on gaps, and on bar-only data. Status OPEN.

**S3-OI-19. Session 2 and Session 3 ordering unresolved.** Runbook graph: S3 depends on S1 only. Runbook effort table: sequential. Session 4 needs both. Also undecided whether sizing reuses Session 2 arithmetic (Rule 14 requires one sizing function and is silent on P&L reuse). Decision needed: order, and whether S3 may import S2. Status OPEN.

**S4-OI-01. Liquidation module location.** Runbook 3.4: `risk.py` and `liquidation.py`, with no liquidation test file. Frozen baseline lines 484 to 487 (SECOND-HAND): `risk.py` only. RTM REQ-21 to 23, State Machine header, Architecture line 58 (VERIFIED): `core.risk`. Decision needed: module layout and test file layout. Status OPEN.

**S4-OI-05. Journal interface and persistence have no session.** Architecture line 64 (VERIFIED): `goldquant.persistence` implements the journal interface "defined in `core`". Neither the Runbook's Session 1 list (which excludes it) nor Sessions 2 to 4 define it. `TC-REC-001..004`, `TC-REC-006`, proposed `TC-DUR` need journal behavior. Extended, not replaced, by IX-OI-05. Decision needed: which session (or new session) defines the interface and builds persistence. Status OPEN.

**S4-OI-06. Liquidation dispatch and confirmed-execution interface undefined.** The state machine 4.1 (VERIFIED) says dispatch needs a durable `LIQUIDATION_INTENT` and closure needs confirmed full execution. In Phase 4 the evidence is "the journal-committed execution record matched to its intent ID" (P-08, SECOND-HAND). That record has no shape. Decision needed: dispatch and receipt interface and the evidence record shape. Status OPEN.

**S4-OI-08. Market-event evaluation order undefined.** HWM update, snapshot capture, breaker checks, ruin floor, SL/TP triggers, pending retries and resets have no stated precedence on one tick or bar. Rule 7 (stop first) and Rule 8 (never wait for bar close) both apply. Replay determinism depends on it. Decision needed: the order and tie-break rules. Status OPEN.

**S4-OI-12. Concurrency and ownership of live account state undefined.** Contracts 1.2 says components are stateless and also permits "state-controlled" models through "deterministic mutator functions". Single writer, re-entrant breach signals (`TC-LIQ-010`) and concurrent journal commits are unspecified. Decision needed: the owner of `Account`, snapshots and HWM, and the concurrency rule. Status OPEN.

**S4-OI-17. Equity basis for a closed trade whose settlement is unposted.** P-03 (SECOND-HAND): a forced closure with unresolvable swap stays unposted. Whether its realized loss sits in Balance, provisional realized P&L, or neither, and how breakers and the ruin floor see it, is not approved. Status OPEN.

---

## 6. Broker evidence status, including the Exness email

### 6.1 The email (recorded in `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`, section "Owner-provided Exness correspondence on XAUUSDm digits and tick size")
Owner-provided Exness Standard Demo correspondence. The text in the checklist is the owner's paste, including conditional wording ("may be"). Sender, date, account or server reference and attachments were not supplied and are not recorded. The original is not stored in the repository and has no SHA-256. It was **not** treated as independent verification.

**What it contributes.** (a) A plausible explanation for the 0.01 versus 0.001 discrepancy in AMB-12: Point and Tick Size depend on the symbol's Digits configuration. (b) Qualitative guidance that order, SL and TP prices must align with the actual Tick Size and respect stop and freeze distance rules. (c) Exness's own advice that Digits, Point and Tick Size are server-side values to be read from live MT5 Market Watch, which matches the E-02 route already in the checklist.

**What it does not contribute.** No value for the target account; no Digits; no tick value; no tick-value volume basis; no statement about whether tick value varies; no freeze-level value or enforcement statement; nothing on the symbol-case question; nothing on swap or commission.

### 6.2 Status by item

| ID | Needed | Status after the email | Blocks (unchanged) |
|---|---|---|---|
| E-01 | Authoritative tick size, tick value, volume basis, variability | **NOT SATISFIED.** Partial explanatory evidence only | Price-grid validation, tick-based valuation, `TC-SIZ-004`, DEC-4-01 closure |
| E-02 | Target-account MT5 property dump | **NOT SATISFIED.** Not addressed | Swap accrual (Point), digits-dependent validation (`TC-PRF-003`), GAP-04 |
| E-03 | Exact symbol string (`XAUUSDm` vs `XAUUSDM`) | **NOT SATISFIED.** Not addressed; live symbol string and properties still needed | REQ-001, adapter symbol match |
| E-04 | Swap schedule | **NOT SATISFIED.** Not addressed | `TC-FEE-008`, schedule entries |
| E-05 | Commission schedule and legs | **NOT SATISFIED.** Not addressed | Non-zero commission vectors |
| E-06 | Freeze level | **NOT SATISFIED.** Partial qualitative guidance only | GAP-04, order validation |

G4 stays NOT MET. AMB-01 (three differing G4 evidence lists) is unchanged.

### 6.3 Cross-session consequences of the email (observations; none resolved)
- **Digits may legitimately differ by configuration.** Every session that handles price scale could see a 2-decimal or a 3-decimal profile. Session 1 (price scale), Session 2 (fill prices, swap in points), Session 3 (price grid, stop distances) and Session 4 (equity values) must not embed a scale. See IX-OI-13.
- **Swap uses Point.** Swap accrual (Session 2) needs a verified Point (E-02). The email says Point depends on Digits, which raises the stakes of E-02 but gives no value.
- **Freeze and stop distances.** The email's stop and freeze guidance touches S3-OI-16 (profile fields not used by any Session 3 test) and E-06. It does not close either.
- **No hardcoding.** Neither 0.001 nor 0.01 is hardcoded anywhere; this review only repeats the existing rule (Architecture Rules 12 and 13, U-10.9 SECOND-HAND).
- **Consistency note.** The checklist already records an owner-reported earlier Exness reply that the published specification does not confirm tick size and that MT5 should be checked. This email gives the same direction. It is not known whether the two come from the same thread.
- **Process note.** No evidence-acceptance process was invented. The email sits in the existing evidence checklist, labelled owner-provided and unverified.

### 6.4 Other broker or environment evidence (unchanged)
E-07 VERIFIED for versions (`docs/evidence/E07_ENVIRONMENT_20261130.txt`): the system Python has tzdata and pytest; the project `.venv` has neither. Which interpreter Phase 4 will use is undecided. E-08 partly done. E-09 deferred to Phase 11 and 12. E-10 resolved (60 seconds, configurable, no default). E-11 open. These come from the checklist table (VERIFIED) and are not changed here.

---

## 7. Newly discovered OPEN issues

Prefix **IX-OI** (integration issue, this review). All OPEN. None resolves, replaces or downgrades an existing issue. Where an item overlaps an existing ID, the existing ID is cited and stays OPEN on its own terms. "Basis" says how well the finding is supported.

| ID | Issue | Existing IDs it touches (unchanged) | Basis |
|---|---|---|---|
| IX-OI-01 | **Exception ownership after Session 1.** Session 1 owns `exceptions.py`. Sessions 2 to 4 need names that Session 1 draft lists as "belong to later sessions" (`InvalidSlippageError`, `InvalidStopDistanceError`, `InvalidStopLossDirectionError`, `MissingBrokerSpecificationError`, `CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError`), but no later session's planned file list contains an exceptions file. Either Session 1 defines all of them up front (before their semantics are settled) or later sessions modify a Session 1 file after it is accepted. Not stated. | AMB-10, AMB-16, S3 B4, S4 R11 | Runbook file lists (VERIFIED); Session 1 C1 (VERIFIED) |
| IX-OI-02 | **Shared result, event and snapshot types have no owner.** `SizingResult`, `TriggerEvent`, `RiskAssessment`, `RiskSnapshot`, `AccountingEntry` and any closure or settlement record appear in signatures or Contracts but are in no session's Session 1 type list and are defined nowhere. Each of Sessions 3 and 4 records its own gap. Consumers (S2 output to S4 input, S3 event to S2) cannot agree a shape without an owner. | S3-OI-02, S3-OI-12, S4-OI-02, OI-07 | Contracts 4.2 to 4.4 (VERIFIED) |
| IX-OI-03 | **Closure orchestration has no owner.** After a trigger or strategy exit, something must call fill pricing, realized-trade computation, settlement, balance update and the journal commit, in order and atomically. The Runbook assigns the pieces to Sessions 2 to 4 and the sequence to none. Architecture assigns "accounting application" to `goldquant.engine` (Phase 5). Phase 4 cannot show this flow works without a stand-in. | S3-OI-15, S2-OI-05, S4-OI-08, S4-OI-12 | Architecture module table (VERIFIED); Runbook (VERIFIED) |
| IX-OI-04 | **Equity composition seam.** `evaluate_risk_limits` takes `adverse_equity` as an argument. The formula inputs (provisional realized P&L, signed accrued swap, accrued commission, adverse unrealized P&L over all positions) have no aggregation function and some have no `Account` field. Which component builds the number, and whether Session 4 may trust or must recompute it, is not stated. A wrong or stale value feeds the ruin floor directly. | S2-OI-11, S2-OI-02, U-04, S4-OI-08, S2-OI-13 | Contracts 3.7 and 4.4 (VERIFIED) |
| IX-OI-05 | **The journal requirement is wider than Session 4.** S4-OI-05 frames the missing journal as a Session 4 problem. The same requirement appears in Session 2 ("balance changes only through finally posted settlements" needs a durable posting), Session 3 (the stop-first audit flag needs a carrier) and Session 1 (`AuditEvent`, `LiquidationEvent` shapes). Also, Architecture says the journal interface is "defined in `core`" while core may import no `goldquant.*` module and no session's scope includes defining it. | S4-OI-05 (extended, still OPEN), S3-OI-12, OI-08, AMB-13 | Architecture lines 58 and 64 (VERIFIED) |
| IX-OI-06 | **Event ID, sequence and run ID ownership.** Deterministic identifiers for intents, simulated tickets, journal events and liquidation sequences derive from run ID, position ID and sequence (P-07, OD-10, SECOND-HAND). Session 4 records that no core model has a run ID. The same IDs are needed by Session 2 trades and Session 3 flags, and Session 1 models cannot add the field later without changing frozen-by-acceptance shapes. Idempotency (same ID, same payload is a no-op, same ID, different payload is an integrity failure) cannot be tested until IDs exist. | S4-OI-16 (extended), S4-OI-05, S4-OI-12 | Session 4 blueprint (VERIFIED as written there) |
| IX-OI-07 | **No single bar-event semantic.** The same bar is read three ways: same-bar ambiguity (Rule 7; side per position is an ASSUMPTION in S3), adverse valuation (Low_bid for long, High_ask for short, Rule 8), and the liquidation trigger bar (U-08a, detection point unknown). `Bar` carries all eight bid/ask OHLC fields, so the data allows all three. No document states which rule governs when more than one applies to the same bar (for example a bar that breaches both the ruin floor and a stop). Touch versus penetration for bars is also open. | S3-OI-01, S3-OI-11, S4-OI-08, S4-OI-13, S3-OI-15 | Contracts 3.3 (VERIFIED); S3 B3 (VERIFIED) |
| IX-OI-08 | **Entry eligibility has no composition rule.** New entries can be blocked by: close-only halt, `FAILED_RUIN_FLOOR`, `INDETERMINATE` period state, `EXECUTION_UNCERTAIN` or `JOURNAL_UNAVAILABLE` pending reasons, recovery lockout, uncertain position or data state (U-03 iv), sizing rejection (`RISK_EXCEEDS_BUDGET`), and the `REJECTED` order status. Four documents mention parts. No document says which component evaluates all of them, in what order, or which error type wins. | S3-OI-20, S4-OI-04, S4-OI-07, S4-OI-15, S3-OI-06 | State machine 1 and 4 (VERIFIED); S3 and S4 blueprints |
| IX-OI-09 | **Execution-mode provenance has no field path.** Whether a fill or closure is actual, modeled, simulated (`LIQUIDATED_SIMULATED`) or paper must be visible in `Trade`, `LiquidationEvent` and audit records, because the same settlement formula is used and only the evidence differs. `Trade` (Contracts 3.6) has no such field, `Position.liquidation_status` has no simulated value yet, no run-mode input exists, and the U-12 fields are in no session. Without it a simulated closure can be journaled in a form identical to an actual one. | S2-OI-04, S4-OI-14, OI-10, AMB-04, S4-OI-07 | Contracts 3.5 and 3.6 (VERIFIED) |
| IX-OI-10 | **"Verified" versus "unverified" profile fields has no shared meaning.** The checklist says unverified fields are "flagged" and "fail closed". Session 3 `TC-SIZ-010` says "unvalidated" and the blueprint finds no such state. Sessions 2 (swap needs verified Point), 3 (contract size, volume limits, tick size for the grid) and 1 (`TC-PRF-003` digits checks) each need a different field set. No document defines one flag model that all three consume identically, so one session could proceed on a value another treats as unevidenced. | S3-OI-10, OI-01, S3-OI-16, S2-OI-12 | Checklist reconciliation table (VERIFIED); S3 blueprint |
| IX-OI-11 | **Literal reading of the core import rule conflicts with intra-core imports.** The Architecture module table lists `goldquant.core` prohibited imports as "Any `goldquant.*` module". The Session 2 and 3 blueprints state "no `goldquant.*` import" and in the same breath have `accounting`, `sizing` and `triggers` import Session 1 modules. RTM REQ-026 says "zero 3rd party or sibling packages". Whether imports between modules inside `goldquant.core` are permitted (and whether absolute or relative) is not stated. A literal static guard would fail the intended design. | OI-09 (package structure), AMB-14 | Architecture line 58 (VERIFIED); RTM REQ-026 (VERIFIED); S2 section 4, S3 section 4 |
| IX-OI-12 | **Shared time and calendar helper is unassigned.** Session 2 swap rollover (D11 schedule, DST) and Session 4 resets, snapshot age and recovery (D10, P-10) both need timezone and DST logic, and core has no clock. If each session writes its own, DST handling can diverge. tzdata is absent from the project `.venv` (E-07) and `ZoneInfo('UTC')` itself fails there; which interpreter Phase 4 uses is undecided. | S4-OI-20, AMB-06, AMB-07, OI-11 | E-07 evidence (VERIFIED in checklist) |
| IX-OI-13 | **Price-scale-dependent fixtures and coverage (linked to the Exness email).** The email says a 2-decimal and a 3-decimal configuration are both possible. Fixtures quoted in the blueprints use three-decimal prices (for example `Decimal("2650.123")` in `TC-DEC-005..007`). I did not scan every fixture. No test was found that exercises a 2-decimal profile, and AMB-12 shows earlier drafts assumed 0.01. If Digits turns out to be 2, fixtures and expected values that assume three decimals would need review. If it is 3, 0.01-based expectations would. Neither is known (E-02). | AMB-12, S3 B1g, TC-SIZ-004, E-01, E-02 | Email (owner-provided, partial); S1 C2 note (VERIFIED) |
| IX-OI-14 | **No cross-session scenario tests are owned.** Every acceptance list is per session. Nothing owns a scenario that walks trigger -> exit price -> settlement -> equity -> breaker -> liquidation -> journal -> restart. `TC-REG-001..004` go to the Gate 4 review and concern regression, not integration. The Gate 4 "100% pass, zero regression" criterion could be met without any integrated flow being tested. | S2-OI-03, S4-OI-19, IX-OI-03, IX-OI-15 | Runbook (VERIFIED) |
| IX-OI-15 | **Eight catalog tests sit outside every session's acceptance list** (DERIVED, section 1): `TC-DEC-008..010`, `TC-FEE-008`, `TC-REG-001..004`. The Runbook says "pass 100%" per session, so a session could be accepted while these are never required. `TC-FEE-008` (BLOCKED, E-04) has no proposed owner at all. | S2-OI-01 (3 of the 8), AMB-08 | Catalog count line (VERIFIED); Runbook (VERIFIED) **[Closure sprint, 30 November 2026: `IX-OI-15` RESOLVED (owners assigned, S-7). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| IX-OI-16 | **Session 1 shapes versus later-session field needs.** Sessions 2 and 4 need `Position`, `Trade` and `Account` concepts that have no approved field names: remaining volume, provisional realized P&L, accrued swap and commission terms, unresolved-swap marker, unposted-settlement flag, `INDETERMINATE`, liquidation sub-states and reasons, run ID, execution mode (U-04, AMB-03, AMB-04). Session 1 is first and its acceptance (`TC-MOD`) would fix those shapes. Later sessions would then either force changes to accepted Session 1 code or be built around missing fields. Whether Session 1 may be accepted with these fields deferred is not stated. | U-04, AMB-03, AMB-04, OI-07, OI-10, S4-OI-07 | Contracts 3.5 to 3.7 (VERIFIED) **[Closure sprint, 30 November 2026: `IX-OI-16` RESOLVED (S-3). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| IX-OI-17 | **Margin fields have no producer.** `Account.margin_used` and `Account.margin_free` (Contracts 3.7) and `BrokerProfile.margin_currency` exist, but no equation, function or test in the Runbook, RTM, the four blueprints or the Ambiguity Notes computes or consumes margin (searched, none found; the Decision Register, Math Specification and Architecture were not searched). `margin_free = Equity - MarginUsed` is stated but nothing sets `MarginUsed`. Whether they are Phase 4 fields, deferred, or removed is not stated. | OI-07, AMB-17 | Contracts 3.7 (VERIFIED); search of the named documents **[Closure sprint, 30 November 2026: `IX-OI-17` RESOLVED (R1-D5 deferral). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| IX-OI-18 | **RTM module and session mismatches, and missing rows.** REQ-024 names `core.accounting` but session 4; REQ-025 names `core.accounting` but session 1; REQ-02 is session 1 while its test is session 3; the matrix has no rows for partial close, commission, P4 equity, snapshots, resets, D1, D15 and journal durability (its own header). The RTM is therefore not a reliable ownership source for those items. | S4-OI-01, S3-OI-01, S3-OI-05 | RTM section 2 (VERIFIED) |

**Count of new issues in this review: 18 (IX-OI-01 to IX-OI-18).**

---

## 8. Implementation sequencing recommendations (RECOMMENDATIONS, not owner decisions)

None of this is approved. None starts any work. It is written so the owner can accept, change or reject each item.

1. **Decide ownership before ordering.** The ownership rows marked "None" in section 2 (journal, event IDs, orchestration, entry gate composition, time helper, execution-mode fields, shared types) matter more to sequence than the order of Sessions 2 and 3. Candidate owners are Session 1 (shared types, exceptions, field set) or a new session ahead of Session 4 (journal interface, IDs).
2. **Settle S3-OI-01 and S3-OI-19 together.** Both turn on whether Session 3 may use Session 2 arithmetic. A safe reading for planning is to keep Session 2 before Session 3 until the owner says otherwise, because Session 4 needs both anyway and the order costs little. This is a planning preference only. It does not resolve either issue.
3. **Do not accept Session 1 until the shared-shape questions are answered** (IX-OI-01, IX-OI-02, IX-OI-06, IX-OI-09, IX-OI-16), or explicitly allow additive changes after acceptance.
4. **Keep Session 4 last, and treat the journal as a prerequisite of Session 4 tests** (`TC-REC`, `TC-DUR`, `TC-LIQ-009`, `TC-LIQ-010`), not as an assumption inside it.
5. **Add one integration scenario set before Gate 4** (IX-OI-14), sized and approved like the proposed tests. No expected values should be invented. They need stated inputs.
6. **Run the evidence work in parallel with design work.** E-02 (the target-account MT5 dump, run by the owner) is the single piece of evidence that unblocks the most items (Point, Digits, freeze level, volume limits, symbol string via E-03). The email makes that dump more important, not less.
7. **Use fail-closed profile inputs for everything the email leaves open**, unchanged from the checklist's existing handling. That path needs the owner's written acceptance, which has not been given.
8. **Repeat this review with the unread authoritative documents** (section 0.2) before relying on it for readiness.

### Decisions only the owner can make (listed separately from recommendations)
- Which session owns adverse bar valuation (S3-OI-01); order of Sessions 2 and 3 (S3-OI-19); module layout for liquidation (S4-OI-01).
- Exit price rule for a fired trigger (S3-OI-15); market-event evaluation order (S4-OI-08).
- Owner of the journal interface and persistence (S4-OI-05); liquidation dispatch and receipt interface (S4-OI-06); owner and concurrency rule for live account state (S4-OI-12); equity basis for unposted settlements (S4-OI-17).
- Owner for each "None" row in section 2 and for IX-OI-01 to IX-OI-18.
- Whether `Account.margin_*` are in Phase 4 scope (IX-OI-17).
- Which exact list defines G4 (AMB-01) and whether to accept a fail-closed scoping statement.
- Whether to authorize implementation (DEC-4-06), which is not authorized.

---

## 9. Readiness-gate implications

- **G1** (decisions): unchanged, MET. The new issues are ownership gaps, not decision approvals, but several need decisions (section 8) that G1's P-01 to P-10 list does not cover.
- **G2** (governance applied): unchanged, NOT MET because A16 is deferred. This review does not apply A16. IX-OI-18 shows the RTM also lacks rows for approved policies, which is not part of the G2 definition as recorded.
- **G3**: unchanged, MET.
- **G4** (evidence or approved fail-closed scoping): unchanged, NOT MET. The Exness email does not satisfy any of E-01 to E-06. AMB-01 (three different G4 lists) still applies, so even a delivery of partial evidence cannot be scored against G4 until the owner names the list.
- **G5** (consistency recheck): unchanged, NOT SATISFIED. This review adds a document and an evidence entry, so any future G5 recheck must include both. This review is not that recheck.
- **DEC-4-06**: NOT AUTHORIZED. Nothing here authorizes any session.
- **Possible gate effect (observation, not a change):** if the owner agrees that the "None" ownership rows are real Phase 4 requirements, a Session 1 authorization package that assumes the Runbook's four-session split may need revising before authorization, which touches the staged authorization package (`PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md`, not read here).

---

## 10. Carried-forward issue register (all OPEN, unchanged)

Statuses below are copied as the Session 3 and Session 4 blueprints and the Ambiguity Notes carry them. Texts are shortened; the source documents hold the full wording. **Nothing is closed, downgraded, merged or resolved.** AMB-17 (titled "reconciled by annotation") and AMB-18 (titled "reconciled") carry reconciliation wording in the Ambiguity Notes; per the owner's instruction for this batch they are carried as OPEN here, and that annotation is not treated as closure.

**AMB-01 to AMB-18** (`PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`): AMB-01 G4 has three evidence lists; AMB-02 "E-01"/"E-02" mean two things; AMB-03 `Trade` split vs P-07; AMB-04 ruin-floor state names; AMB-05 decision provenance; AMB-06 schedule and rollover times; AMB-07 Friday swap multiplier; AMB-08 test count 105/109/119/138; AMB-09 equity persistence precision; AMB-10 exception hierarchy; AMB-11 "Total Equity" wording and A16; AMB-12 tick size 0.01 vs 0.001; AMB-13 ADR-001 audit-record fields; AMB-14 drafts not owner approved; AMB-15 Runbook graph incomplete; AMB-16 unsupported-currency error type; AMB-17 account-currency wording; AMB-18 G5 status recorded two ways. **Status: OPEN (18).**

**OI-01 to OI-11** (Session 1 blueprint section 12.2): OI-01 volume bounds hardcoded vs profile; OI-02 `Order` invariant refers to non-field `entry_price`; OI-03 `SessionInterval`, `is_trading_open()` undefined; OI-04 `CanonicalTick`/`CanonicalBar` mapping; OI-05 canonical decimal grammar location; OI-06 Decimal context precision; OI-07 `RiskSnapshot`, `AccountingEntry` unassigned; OI-08 `AuditEvent.details` mutable; OI-09 package exports and structure; OI-10 `liquidation_status` literal set predates A3; OI-11 timestamp type allows 0, `Tick` requires > 0. **Status: OPEN (11).**

**S2-OI-01 to S2-OI-16** (Session 2 blueprint section 12.2): S2-OI-01 `TC-DEC-008..010` assigned by proposal only; 02 scope without functions, no swap signature; 03 `TC-ADV-003` needs Session 4 logic; 04 "adverse execution" vs D2 split; 05 no settlement or posting function; 06 P-03/P-04 no function or test; 07 closing-side expression for fills; 08 Decimal context behavior; 09 `TC-DEC-010` incomplete; 10 several Session 2 tests incomplete; 11 no aggregation function; 12 no conversion-rate input; 13 no freshness rule for valuation quotes; 14 `reason: str` unconstrained; 15 allocation remainder rule; 16 DEC-4-02 gating unclear. **Status: OPEN (16).**

**S3-OI-01 to S3-OI-20** (Session 3 blueprint section 10.2): 01 adverse bar evaluator session conflict; 02 `SizingResult`/`TriggerEvent` undefined; 03 no side input to sizing; 04 meaning of `entry_price`; 05 charter values as signature defaults, equity relationship; 06 rejection mechanism for `RISK_EXCEEDS_BUDGET`; 07 `TC-SIZ-004` clamp vs reject; 08 no conversion rate in sizing; 09 floor on inexact quotient; 10 "unvalidated" profile undefined; 11 bar "penetrated" semantics; 12 return shape and audit flag carrier; 13 invalid or missing levels; 14 stop-limit and pending entry orders; 15 execution price for a fired trigger; 16 stops and freeze fields unused; 17 dynamic tick value requirement unrepresented; 18 stale, duplicate or out-of-order ticks; 19 Session 2/3 ordering; 20 restrictions and `PENDING_EXECUTION` interaction. **Status: OPEN (20).**

**S4-OI-01 to S4-OI-20** (Session 4 blueprint section 10.2): 01 module split; 02 only `evaluate_risk_limits` has a signature; 03 requirements without function, field or test; 04 `submit_order()` and entry gate undefined; 05 journal and persistence no session; 06 dispatch and confirmed-execution interface; 07 `INDETERMINATE`, liquidating and pending reasons have no enum; 08 evaluation order within a market event; 09 snapshot acceptance needs metadata core lacks; 10 boundary comparison semantics; 11 source of thresholds and configuration; 12 concurrency and ownership of account state; 13 simulated liquidation pricing from a bar extreme; 14 no run-mode input; 15 U-03 (iv) authorization path; 16 no run ID in models; 17 equity basis for unposted settlement; 18 stale or inconsistent test wording; 19 test file placement; 20 no clock, timezone and tzdata inputs. **Status: OPEN (20).**

**Other items preserved (not re-verified here, carried as the blueprints name them):** **A16** deferred and not applied; **E-01 to E-06** outstanding (E-07 verified); **TC-LIQ-007** no supported expected value; **DEC-4-06** NOT AUTHORIZED and every readiness blocker the tracker lists (G2, G4, G5); interpreter and installation decision; the 19 proposed tests; route for new golden vectors; the stale D14 section 4 statement; `TC-SIZ-004` and `TC-FEE-008` BLOCKED.

**Where new IX-OI items duplicate existing ones.** IX-OI-05 extends S4-OI-05; IX-OI-06 extends S4-OI-16; IX-OI-15 overlaps S2-OI-01 for three tests. In each case the existing ID remains OPEN on its own text. The Decimal-context root cause (OI-06, S2-OI-08, S3-OI-09, S4-OI-10) and the account-state ownership root cause (S4-OI-12) were checked for cross-session angles and added no new issue beyond the existing four and one.

---

## 11. What this document does not do

It does not create any source file, test, configuration, dependency or environment change. It does not run any test or command that changes state. It does not use Git. It does not edit any frozen file, the frozen design baseline or the D14 addendum. It does not apply A16, authorize DEC-4-06, change G1 to G5, or resolve any OPEN issue. It does not contact Exness or MT5. It does not invent an email date, sender, account ID, server configuration or attachment. It does not state that the integration review is complete.
