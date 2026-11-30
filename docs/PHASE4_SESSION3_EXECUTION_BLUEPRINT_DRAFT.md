# Phase 4 Session 3 Execution Blueprint

**DRAFT — NOT OWNER-APPROVED — NOT IMPLEMENTATION AUTHORIZATION.** Date: 30 November 2026. Engineering preparation and planning only.

**This document does not authorize implementation, does not approve readiness and is not owner acceptance. DEC-4-06 remains NOT AUTHORIZED.** The Session 1 and Session 2 blueprints are also drafts. They are not approved and not implemented, and nothing here treats either as settled. No source file, test file, package, configuration or environment setting is created or changed by this document. Nothing here closes, downgrades, merges away or resolves any OPEN issue.

**Gate state (copied from the Session 1 draft, not re-derived; the tracker was not re-read):** G1 MET. G2 NOT MET (A16 deferred). G3 MET. G4 NOT MET (E-01 to E-06 outstanding, E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED. All unchanged by this document.

**Labels:** **VERIFIED** = stated in a repository document that was read. **ASSUMPTION** = needed to keep writing, not established. **RECOMMENDATION** = engineering suggestion, not approved. **OPEN** = unresolved, owner or evidence needed. **NOT APPROVED** = proposed addition with no owner approval. **SECOND-HAND** = repeated from a document that cites a source this blueprint did not read.

---

## 1. Baseline and sources

### 1.1 Precedence (same order as the Session 1 and 2 drafts)
1. `docs/PHASE4_DECISION_REGISTER.md` is the policy source.
2. The D14 addendum (rows A1 to A15) governs over the frozen design baseline. A16 is deferred and not applied here.
3. `docs/ARCHITECTURE.md` governs module boundaries and the fourteen accounting and risk rules (§4.1).
4. The Phase 4 drafts are DRAFT and "NOT OWNER APPROVED" (AMB-14). Where a draft conflicts with an approved decision, the approved decision is used and the conflict is listed in section 10.2.

### 1.2 Documents consulted directly (hash = first 16 hex digits at the time of reading)
| File | Hash | What was read |
|---|---|---|
| `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | `9aea6f54d3dd9b9c` | in full, earlier in this workflow (not re-read for the final cross-check) |
| `docs/PHASE4_SESSION1_EXECUTION_BLUEPRINT_DRAFT.md` | `c14f66735977d3b5` | in full |
| `docs/PHASE4_SESSION2_EXECUTION_BLUEPRINT_DRAFT.md` | `0959bde313c85377` | written earlier in this workflow; the S2-OI-01 to S2-OI-16 short texts in section 10.1 were checked against the saved file by search after this blueprint was written. Its other sections were not re-read |
| `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | `f09c9d7893780f7b` | sections 1, 2, 3.1 to 3.8, 4 and 5 |
| `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` | `6f5667a29c941481` | Categories 7, 8, 9 and the DEC/PRC/PNL/FEE/ADV categories; section 4 (proposed additions); section headings. Categories 1, 2, 11 to 15 and sections 1 to 2, 3A were not read in full |
| `docs/PHASE4_TEST_FIXTURE_SHEET.md` | `5cb4bcfd9507aaac` | in full |
| `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` | `5280736e8aab67a7` | in full |
| `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | `11f8988d244e8e18` | in full (section 2.1 is the sizing basis) |
| `docs/ARCHITECTURE.md` | `e75fbd117775dd87` | §4.1 rules 1 to 14 only (lines 96 to 117) |
| `docs/PHASE4_DECISION_REGISTER.md` | `691ab7e346b08903` | targeted reads: U-08 and its sub-items, U-04, U-12, and search results for the rows cited |
| `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md` | `b16482db087c71f7` | search results only: rows REQ-02 to REQ-013, REQ-017, REQ-027 |
| `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (frozen baseline) | `a6c66be77c37eeb6` | lines 474 to 487 only (session proposals) plus search hits |

### 1.3 Documents NOT consulted directly (anything attributed to them is SECOND-HAND)
`PROJECT_CHARTER.md` (source of the $10,000 reference equity and 1% / $100 risk budget, cited only through the Traceability Matrix REQ-02 and REQ-03). `PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md`. `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`. `PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md`. The D14 addendum. `PHASE4_OWNER_DECISION_RECORD.md` and its addenda. `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`. The frozen Phase 3B source files. `ADR-001`.

### 1.4 Facts observed in the repository (read-only, from earlier in this workflow)
`src/goldquant/core/` is empty. `tests/unit/core/` does not exist. No `docs/PHASE4_SESSION3*` file existed before this one. Nothing in Session 3 has been written or run.

---

## 2. Verified Session 3 scope

### 2.1 What the Runbook says (VERIFIED, Runbook §3.3 and §4)
- **Title:** "Proposed Session 3: Unified Position Sizing & Trigger Evaluators". It is a *proposed* session, not approved.
- **Objective:** one unified position sizing function, volume step flooring, minimum-lot budget breach rejection, and stop and target trigger evaluators.
- **Planned source modules:** `src/goldquant/core/sizing.py` and `src/goldquant/core/triggers.py`.
- **Planned test modules:** `tests/unit/core/test_sizing.py` and `tests/unit/core/test_triggers.py`.
- **Named functions:** `calculate_position_size()`, `evaluate_tick_triggers()`, `resolve_bar_ambiguity()`.
- **Invariants listed:** $10,000 reference equity; $100 risk budget; volume floored to the 0.01 step; rejection if minimum-volume risk exceeds $100; long stops trigger on Bid; short stops trigger on Ask; conservative same-bar stop-first resolution.
- **Dependencies (VERIFIED):** Session 1 (graph: Session 1 to Session 3; table: "DEC-4-06 (Auth), Session 1"). Session 3 does **not** list Session 2 as a dependency. Session 4 depends on Sessions 2 and 3.
- **Hard blockers (VERIFIED):** DEC-4-01 broker evidence not closed, so discrete price-grid validation is BLOCKED until the tick size is established. Direct monetary sizing, $V = \$100 / (\Delta P_{stop} \times 100)$, does not need tick size or tick value and is not blocked by them. Tick value must never be hardcoded, and any runtime tick-based calculation must resolve tick value through an authoritative method. DEC-4-06 is the absolute gate.
- **Independent work (VERIFIED):** trigger evaluators, stop-first ambiguity resolvers and direct monetary sizing can proceed once authorized. Price-grid validation waits for the tick size.
- **Owner action listed in the Runbook §4 table:** "Review dynamic tick value architecture requirement".
- **Effort estimate:** 4 to 6 hours active coding (unvalidated estimate).

### 2.2 Acceptance tests: approved, proposed, and other-session
No test is "owner-approved" in the sense of a signed approval; the catalog and Runbook are drafts (AMB-14). The three groups below use the Runbook's own wording.

| Group | Tests | Standing |
|---|---|---|
| **Runbook Session 3 acceptance list (the authoritative list for this session)** | `TC-SIZ-001..010`, `TC-TRG-001..008`, `TC-AMB-001..006` (24 tests) | Named in Runbook §3.3 as "pass 100%". The Runbook note says names of tests the catalog marks OPEN or BLOCKED (`TC-SIZ-004`) pass 100% only once the blocker is resolved. `TC-SIZ-004` is BLOCKED. |
| **Proposed tests** | None of the 19 proposed additions (catalog section 4: `TC-PCL`, `TC-COM`, `TC-EQ`, `TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM`) is aimed at sizing or triggers, as read from their descriptions. `TC-SIM-001` concerns liquidation simulation (Session 4). Section 11.1 lists new coverage proposed by this blueprint, all NOT APPROVED. | no Session 3 proposals found in the catalog |
| **Assigned to other sessions, easy to confuse with Session 3** | `TC-ADV-001..006` (adverse bar valuation): Runbook §3.2 and Traceability REQ-011 put them in Session 2. `TC-PRC`, `TC-PNL`, `TC-FEE`, `TC-DEC-008..010` (Session 2). `TC-RSK`, `TC-RUIN`, `TC-LIQ`, `TC-REC` (Session 4). `TC-MOD`, `TC-PRF`, `TC-DEC-001..007` (Session 1). `TC-REG-001..004`: Runbook says proposed for the Gate 4 regression review. | n/a |

**Cross-document conflict found (S3-OI-01):** the frozen design baseline (lines 479 to 482) lists an "adverse bar extreme evaluator" in the proposed Session 3 scope, and lists `tests/golden_vectors/test_accounting_golden_vectors.py` in Session 2. The Runbook (§3.2) and the Traceability Matrix (REQ-011) assign the adverse bar valuation to Session 2 (`calculate_adverse_bar_pnl`). The frozen baseline is not edited. This blueprint follows the Runbook and records the conflict. **[Dated note, 30 November 2026: A-1 (approved for recording, 30 November 2026): Session 2 owns `calculate_adverse_bar_pnl`; baseline lines 482 and 443 are superseded by `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`. `TC-ADV-003` (R1-D3b) is not decided. The valuation-ownership part of S3-OI-01 is satisfied; the issue stays OPEN for the test-placement part (R1-D3b).]**

### 2.3 Requirements not represented by named functions or interfaces
Scope was not inferred from test names. The governing documents contain these Session 3 related requirements with **no named function, interface or test**:

| Requirement | Source | Gap |
|---|---|---|
| Dynamic tick value resolved through an authoritative method; never hardcoded | Runbook §3.3 and §4 | No function or interface; excluded from direct sizing (S3-OI-17) |
| Price-grid validation of stop and target prices | Runbook §3.3 | BLOCKED by tick size (E-01, AMB-12; existing blocker); no function |
| Stop-loss and **stop-limit** triggers; entry order types LIMIT and STOP | Architecture Rules 5 and 6 (text says "stop-loss and stop-limit"); Contracts 3.4 order types | Named functions only evaluate a position's SL and TP (S3-OI-14) |
| Minimum stop distance and freeze level | Contracts 3.1 (`stops_level_points`, `freeze_level_points`) | No Session 3 requirement or test uses them (S3-OI-16) |
| Maximum volume handling | Contracts 3.1 `max_volume`; catalog `TC-SIZ-004` | Runbook scope text does not mention clamp or reject (S3-OI-07) |
| Execution price when a stop or target triggers | Architecture Rules 1 and 2; Session 2 fill pricing | Triggers only detect; the exit price rule for gaps and bar-only triggers is undefined (S3-OI-15) |
| Audit flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST` | catalog `TC-AMB-006` | No audit record shape (S3-OI-12; AMB-13, OI-08) |
| Result types `SizingResult` and `TriggerEvent` | Contracts 4.2 and 4.3 | Used in signatures but never defined (S3-OI-02) |

### 2.4 Scope boundary used here
**In scope (design only):** the three named functions, the shared result and event types they need, the validation and failure behavior around them, the audit flag.
**Out of scope:** accounting, P&L, fills, swap, commission, equity (Session 2). Models and profile schema (Session 1). Circuit breakers, ruin floor, liquidation, snapshots, resets (Session 4). Journal and persistence (D7). Data conversion adapters (D15). Event queues, replay, matching, order lifecycle management (Phase 5). Broker connections (Phase 12).

**Hard preconditions (none met today):** DEC-4-06; Session 1; an interpreter able to run tests (environment draft OPEN); gates G1 to G5 as the tracker defines them. Planning continues without them.

---

## 3. Components, responsibilities and governing requirements

Classification codes: **IND** independently designable. **S1** depends on Session 1 design. **S2** depends on Session 2 design. **OD** depends on an OPEN owner decision. **BE** depends on broker evidence. **ENV** depends on environment configuration. **X** blocked by DEC-4-06 (all components, for code). Letters describe design status only.

### B0. Package scaffolding and shared result types
- **Responsibility:** `sizing.py` and `triggers.py` as importable core modules; definitions of `SizingResult`, `TriggerEvent` and the trigger reason values.
- **Governing:** Runbook §3.3; Contracts 4.2 and 4.3 (types named, not defined).
- **Classification:** **S1** (package shape, OI-09), **OD** (S3-OI-02, S3-OI-12). **X**.

### B1. Unified sizing — `calculate_position_size(entry_price, stop_loss_price, profile, reference_equity, risk_percentage) -> SizingResult`
- **Responsibility (VERIFIED):** compute lot volume from a fixed monetary risk budget, floor it to the broker volume step, reject if the minimum permitted volume already exceeds the budget. Exactly one such function in core, shared by research, validation, paper and future execution (Rule 14, REQ-017).
- **Governing:** Architecture Rules 9, 10, 12, 13, 14; Math Spec §2.1; REQ-02, REQ-03, REQ-012, REQ-013, REQ-017 (Traceability, SECOND-HAND to the Charter).
- **Formula (VERIFIED, Math Spec 2.1):** $R = \Delta P_{stop} \times V \times C_{size} \times X$, so $V_{raw} = B_{risk} / (\Delta P_{stop} \times C_{size} \times X)$, with $\Delta P_{stop} = |P_{entry} - P_{stop}|$. Floor rule (VERIFIED, Rule 9): `Lot = Floor(RawLot / LotStep) × LotStep`. No other sizing formula is introduced here.
- **Sub-requirements and their status:**
  | Sub-item | Source | Status |
  |---|---|---|
  | B1a stop distance zero rejected | `TC-SIZ-005` | stated; error name from catalog (AMB-10) |
  | B1b stop on the wrong side of entry rejected | `TC-SIZ-006/007` | stated, but the draft signature carries no side (S3-OI-03) |
  | B1c direct monetary raw volume | Math Spec 2.1 | formula stated; conversion rate `X` has no input (S3-OI-08) |
  | B1d floor to `volume_step` | Rule 9, `TC-SIZ-002` | rule stated; the fixture is incomplete |
  | B1e reject when `min_volume` risk > budget | Rule 10, `TC-SIZ-003` | rule stated; rejection mechanism undefined (S3-OI-06) |
  | B1f clamp at `max_volume` | `TC-SIZ-004` only | BLOCKED (E-01); not in Runbook scope text (S3-OI-07) |
  | B1g price-grid validation | Runbook | BLOCKED (E-01) |
  | B1h reference equity and budget invariance | `TC-SIZ-008/009` | inputs and relationship undefined (S3-OI-05) |
  | B1i missing or unvalidated profile fails closed | `TC-SIZ-010` | "unvalidated" has no definition (S3-OI-10) |
- **Inputs that must come from the profile (VERIFIED, Rules 12 and 13):** `contract_size`, `min_volume`, `max_volume`, `volume_step`, and any tick values. None may be hardcoded or defaulted.
- **Classification:** formula and floor rule **IND** in shape. Types, error names, profile shape **S1** and **OD**. Numeric profile values **BE** (E-02: contract size, volume limits; E-01: tick size, only for B1g). **X**.

### B2. Tick trigger evaluation — `evaluate_tick_triggers(position, tick) -> Optional[TriggerEvent]`
- **Responsibility (VERIFIED):** decide whether the current tick triggers the position's stop loss or take profit. Long positions evaluate on **Bid**, short positions on **Ask**.
- **Governing:** Architecture Rules 5 and 6; REQ-08 and REQ-09. Comparison direction (SECOND-HAND, Traceability): long stop triggers if Bid ≤ stop, long target if Bid ≥ target; short stop if Ask ≥ stop, short target if Ask ≤ target. The catalog fixtures `TC-TRG-001..008` agree with a touch counting as a trigger.
- **Failure:** a bid-only or one-sided quote raises the two-sided quote error (Contracts section 5; VERIFIED principle, error name from Contracts).
- **Invariance rules (VERIFIED, `TC-TRG-003/007`):** the other side of the quote never triggers.
- **Classification:** **IND** for the comparison logic. `Position` fields and `Tick` **S1**. Result type **OD** (S3-OI-02, S3-OI-12). Invalid-level handling **OD** (S3-OI-13). **X**.

### B3. Same-bar ambiguity — `resolve_bar_ambiguity(position, bar) -> Optional[TriggerEvent]`
- **Responsibility (VERIFIED):** when both stop loss and take profit are penetrated within one bar, resolve to **stop loss first** and disregard the target (Rule 7, REQ-010). Emit the audit flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST` (`TC-AMB-006`).
- **Which bar side applies (ASSUMPTION, derived from Rules 5 and 6, not stated for bars):** long positions use the bar's Bid range, short positions use the Ask range. The fixtures `TC-AMB-001/002` use Bid for the long case and Ask for the short case, which is consistent with this assumption.
- **Separation from U-08a (VERIFIED, Contracts 4.3, register U-08a):** the liquidation rule (trigger-bar extreme, Bid Low for long, Ask High for short, detection point recorded as unknown) is a different rule. No wider OHLC sequencing policy is approved.
- **Open:** the meaning of "penetrated" (touch or beyond) is not defined for bars (S3-OI-11). The return shape differs between the Contracts and the catalog (S3-OI-12).
- **Classification:** **IND** for the rule. `Bar` **S1** (OI-04). Result and flag shape **OD**. **X**.

### B4. Exceptions used by Session 3
- Names from the catalog: `InvalidStopDistanceError`, `InvalidStopLossDirectionError`, `MissingBrokerSpecificationError`, plus the shared `InvalidTwoSidedQuoteError` and the Session 1 type errors. Core cannot import the Phase 3B exception types (Architecture line 58; Contracts 1.2). Hierarchy OPEN (AMB-10, AMB-16).
- **Classification:** **S1**, **OD**. **X**.

---

## 4. Module structure, imports and dependency direction

- **Modules (Runbook):** `sizing.py` and `triggers.py`. Neither imports the other (RECOMMENDATION). Both import from Session 1 modules only.
- **Imports (VERIFIED rules):** standard library only; no `goldquant.*` import; no third-party package; no network-module text (the repository security test scans for it, per the Session 1 draft).
- **Session 2 relationship (OBSERVATION):** the Runbook graph does not make Session 2 a prerequisite of Session 3. The sizing math (price difference × volume × contract size × conversion rate) repeats the Session 2 floating P&L structure. Whether sizing reuses a Session 2 function or restates the arithmetic is undecided (S3-OI-19). Rule 14 requires one sizing function but says nothing about P&L reuse.
- **Who consumes Session 3 later:** the engine (Phase 5) calls the evaluators and then Session 2 pricing and accounting. Session 4 consumes the results through the engine, not by importing triggers directly (ASSUMPTION; Architecture table not re-read).
- **No persistence, no I/O, no clock, no randomness.** Core is stateless and deterministic (Contracts 1.2).

---

## 5. Interfaces, inputs, outputs, validation and failure behavior

### 5.1 Draft interfaces (VERIFIED, Contracts 4.2 and 4.3; drafts, not approved)
```
calculate_position_size(entry_price: Decimal, stop_loss_price: Decimal, profile: BrokerProfile,
                        reference_equity: Decimal = Decimal("10000.00"),
                        risk_percentage: Decimal = Decimal("0.01")) -> SizingResult
evaluate_tick_triggers(position: Position, tick: Tick) -> Optional[TriggerEvent]
resolve_bar_ambiguity(position: Position, bar: Bar) -> Optional[TriggerEvent]
```

### 5.2 Interface gaps (all OPEN, see section 10.2)
- `SizingResult` and `TriggerEvent` have no field definitions (S3-OI-02).
- `calculate_position_size` has no side input, no conversion rate, no stated entry-price meaning, and its two defaults repeat charter values in code (S3-OI-03, S3-OI-04, S3-OI-05, S3-OI-08).
- The catalog expects `NO_TRIGGER`, `STOP_LOSS`, `TAKE_PROFIT` (bar) and `STOP_LOSS_TRIGGERED`, `TAKE_PROFIT_TRIGGERED` (tick), while both Contracts signatures return an `Optional[TriggerEvent]` (S3-OI-12).

### 5.3 Validation and fail-closed behavior
| Condition | Required behavior | Source |
|---|---|---|
| `float`, `bool`, NaN, infinity, non-`Decimal` in any numeric input | typed error, no coercion | Contracts 1.2 (pattern from Session 1 draft is a recommendation) |
| Entry equals stop | `InvalidStopDistanceError` | `TC-SIZ-005` |
| Long with stop above entry, short with stop below entry | `InvalidStopLossDirectionError` | `TC-SIZ-006/007` (needs side, S3-OI-03) |
| Minimum-volume risk above budget | trade rejected immediately | Rule 10, `TC-SIZ-003` (mechanism OPEN) |
| Missing or unvalidated broker profile | `MissingBrokerSpecificationError` | `TC-SIZ-010` ("unvalidated" OPEN) |
| Missing `contract_size`, `volume_step`, `min_volume`, `max_volume` | fail closed, no default | Rules 12 and 13 |
| Hardcoded tick value, tick size or lot limit | prohibited | Rule 13; Runbook §3.3 |
| Bid-only or one-sided quote or bar | `InvalidTwoSidedQuoteError` | Contracts section 5 |
| Both stop and target penetrated in one bar | stop loss wins, flag emitted | Rule 7, `TC-AMB-001/002/006` |
| Wrong-side quote reaching a level | no trigger | `TC-TRG-003/007` |
| Stop or target missing on the position | not defined | S3-OI-13 |
| Non-USD or UNKNOWN currency without conversion rate | fail closed (Math Spec rule for `X`) | Math Spec Eq. 5; S3-OI-08 |

### 5.4 Error handling and audit
Errors are raised and never swallowed. No default is substituted for a missing input. No broad `except` (RECOMMENDATION, consistent with Sessions 1 and 2). The only audit item named for this session is the stop-first flag (`TC-AMB-006`). Core produces the data. Journal writing, event IDs and idempotency belong to D7 and sit outside this session. The audit-record field list is undecided (AMB-13).

---

## 6. Decimal precision, determinism, auditability and replay

- **VERIFIED:** all prices, volumes and money are `Decimal`; no `float` in core. Volume is floored with `ROUND_FLOOR` to the step (Contracts section 2; Rule 9). Intermediate values keep full available precision (Math Spec 1.1). No cent quantization happens in Session 3 (DEC-4-07 rounding belongs to Session 2 settlement).
- **OPEN (risk to flag, no formula invented):** $V_{raw}$ is a division. A quotient that is not exactly representable depends on the Decimal context precision (OI-06, S2-OI-08), and flooring a rounded quotient can give a different lot at an exact step boundary. How the floor is applied (quantize with floor rounding, integer division by the step, or another method) is not specified (S3-OI-09). This is a determinism question as well as a precision one.
- **Determinism:** each function is a pure function of its arguments. Same inputs and same Decimal context give the same output (RECOMMENDATION, consistent with Contracts 1.2). No clock, randomness, I/O or global state.
- **Replay:** core provides no replay loop (Phase 5). Trigger evaluation must give the same event when re-run over the same recorded tick or bar. Whether a repeated or out-of-order tick may re-fire an event is an engine matter, and the rule is not stated (S3-OI-18).
- **Auditability:** the stop-first flag is the only specified audit item. U-08a requires the detection point within a liquidation bar to be recorded as unknown. That is Session 4 behavior and is not duplicated here.

---

## 7. State transitions and risk and accounting interactions

Session 3 owns **no state machine**. It produces decisions that other sessions or the engine act on.

| Interaction | What the documents say (VERIFIED unless noted) | Open |
|---|---|---|
| Trigger to closure | `OPEN → CLOSED` on strategy exit, SL or TP (Contracts 3.5). Closing, pricing and P&L are Session 2 | exit price for a triggered stop or target (S3-OI-15) |
| Rejected sizing to order status | `OrderStatus` has `REJECTED` (Contracts 3.4) | who sets it and when is not stated (S3-OI-06) |
| Account restrictions | Close-only halted state (OD-2, Contracts 3.7); `FAILED_RUIN_FLOOR` prohibits new orders and entries (Rule 11) | which module enforces the entry ban, and whether sizing refuses to size while halted, is not stated (S3-OI-20) |
| Positions in `PENDING_EXECUTION` | liquidation pending (D8-B, Session 4) | whether triggers still fire for such a position is not stated (S3-OI-20) |
| Intra-bar ruin floor versus same-bar ambiguity | Rule 8: circuit breakers and ruin floor must never wait for bar close. Rule 7: stop first | ordering of the two checks within one bar is Session 4 and Phase 5; not defined here (ASSUMPTION: Session 3 does not decide it) |
| Liquidation bar selection | U-08a: separate rule, Session 4 | none beyond the separation |
| Sizing and accounting inputs | Reference equity is locked at $10,000 and does not compound (REQ-02, SECOND-HAND). `Account.reference_equity` is Session 1 | how the value reaches sizing (S3-OI-05) |
| Risk budget versus commission and swap | Not mentioned in the sizing formula (Math Spec 2.1 is price-only) | not added here; not decided |

---

## 8. Dependency and blocker matrix

| Component | IND | S1 | S2 | OD | BE | ENV | X | Open items it carries |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|---|
| B0 types, scaffolding | partly | yes | no | yes | no | tests | yes | S3-OI-02, OI-09 |
| B1 sizing core (B1a to B1e) | formula | yes | maybe (S3-OI-19) | side, entry price, rejection mechanism, rates | contract size, volume limits (E-02) | tests | yes | S3-OI-03..06, 08..10, 19; S2-OI-12, S2-OI-08; OI-01, OI-02, OI-06 |
| B1f clamp | no | yes | no | clamp vs reject | tick size (E-01) | tests | yes | S3-OI-07; AMB-12 |
| B1g price grid | no | yes | no | no | tick size (E-01) | tests | yes | AMB-12 |
| B1 dynamic tick value | no | yes | no | requirement undefined | tick value evidence | tests | yes | S3-OI-17 |
| B2 tick triggers | logic | yes | no | event type, invalid levels, entry orders | no | tests | yes | S3-OI-02, 11..15, 18, 20; OI-04 |
| B3 bar ambiguity | rule | yes | no | meaning of penetrated, return shape, flag | no | tests | yes | S3-OI-11, 12, 15; OI-04; AMB-13 |
| B4 exceptions | no | yes | no | hierarchy | no | tests | yes | AMB-10, AMB-16 |

**Blocked by DEC-4-06:** all components, for code. **Independently designable now (design text only):** the trigger comparison logic (B2), the stop-first rule (B3), and the direct monetary sizing formula with the floor rule (B1). **Needs owner decisions first:** result types, side input, entry price meaning, rejection mechanism, bar-penetration semantics, invalid-level behavior. **Needs evidence:** contract size and volume limits (E-02) for real profile values; tick size (E-01) for B1f and B1g; tick value evidence for any tick-based work.

---

## 9. Approved decisions and rules used

Architecture §4.1 Rules 5, 6, 7, 9, 10, 12, 13, 14 (and Rules 1 and 2 as the fill pricing Session 3 results will feed). Register U-08a and U-08b (liquidation bar selection; separate from Rule 7). D2, D8-B, OD-2 and Rule 11 as context for state interplay only. U-10.9 (broker values are inputs, never hardcoded). U-12 (modeled versus actual execution; relevant only as context). Math Spec §2.1 (direct monetary risk). Traceability rows REQ-02, REQ-03, REQ-08 to REQ-013, REQ-017 (SECOND-HAND to the Charter and to rules already read).

Provenance caveat carried forward (AMB-05): many approvals are conversation-approved with no signed artifact in the repository.

**Not decisions:** the fixed $100 budget, the 1% figure and the $10,000 reference equity are Charter values (REQ-02, REQ-03, SECOND-HAND). The Charter was not read.

---

## 10. Open issues

### 10.1 Carried forward unchanged (status unchanged, none resolved, merged or downgraded)
**AMB-01 to AMB-18** (`PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`). **OI-01 to OI-11** (Session 1 draft §12.2). **S2-OI-01 to S2-OI-16** (Session 2 draft §12.2). All remain OPEN. Relevance to Session 3 follows; "relevance" is a planning note only and ranks nothing.

| ID | Short text | Session 3 relevance |
|---|---|---|
| AMB-01 | G4 has three evidence lists | gate for any start |
| AMB-02 | "E-01"/"E-02" mean two things | reference hygiene; always name the document |
| AMB-03 | `Trade` split vs P-07 | low |
| AMB-04 | ruin-floor state names | low; affects `Position`/`Account` status |
| AMB-05 | decision provenance | all approved decisions |
| AMB-06 | schedule and rollover times | none (swap) |
| AMB-07 | Friday multiplier | none |
| AMB-08 | total test count 105/109/119/138 | pass criterion for the gate |
| AMB-09 | equity persistence precision | none directly |
| AMB-10 | exception hierarchy | **high** (all Session 3 errors) |
| AMB-11 | "Total Equity" wording, A16 | none directly; A16 not applied |
| AMB-12 | tick size 0.01 vs 0.001 | **high**: B1f, B1g, `TC-SIZ-004` |
| AMB-13 | ADR-001 audit-record fields | audit flag shape |
| AMB-14 | drafts not owner approved | all |
| AMB-15 | Runbook graph incomplete | dependencies here are this blueprint's reading |
| AMB-16 | unsupported-currency error type | currency handling in sizing |
| AMB-17 | account-currency wording | currency handling in sizing |
| AMB-18 | G5 status | G5 NOT SATISFIED |

| ID | Short text | Session 3 relevance |
|---|---|---|
| OI-01 | volume bounds hardcoded in docs vs profile | **high**: sizing floor, min and max |
| OI-02 | `Order` stop-loss invariant refers to a non-field | **high**: entry price meaning for sizing |
| OI-03 | `SessionInterval`, `is_trading_open()` undefined | low |
| OI-04 | `CanonicalTick`/`CanonicalBar` mapping undefined | **high**: triggers consume `Tick` and `Bar` |
| OI-05 | canonical grammar location | low **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-06 | Decimal context precision | **high** (section 6) **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-07 | `RiskSnapshot`, `AccountingEntry` unassigned | low |
| OI-08 | `AuditEvent.details` mutable | audit flag |
| OI-09 | package exports and structure | scaffolding |
| OI-10 | `liquidation_status` literal set | low |
| OI-11 | timestamp type allows 0, `Tick` requires > 0 | tick ordering |

| ID | Short text (Session 2 draft) | Session 3 relevance |
|---|---|---|
| S2-OI-01 | `TC-DEC-008..010` assigned by proposal only | none |
| S2-OI-02 | scope capabilities without functions; no `accrue_daily_swap` signature | pattern repeats in S3 (§2.3) |
| S2-OI-03 | `TC-ADV-003` needs Session 4 risk logic | related to S3-OI-01 and to ADV ownership |
| S2-OI-04 | "adverse execution" vs D2 modeled/actual split | context for S3-OI-15 |
| S2-OI-05 | no settlement/posting function | none |
| S2-OI-06 | P-03/P-04 no function or test | none |
| S2-OI-07 | closing-side expression for fills | related to S3-OI-15 |
| S2-OI-08 | Decimal context behavior | **high** (S3-OI-09) **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| S2-OI-09 | `TC-DEC-010` incomplete | none |
| S2-OI-10 | several Session 2 tests incomplete | none |
| S2-OI-11 | no aggregation function | none |
| S2-OI-12 | no conversion-rate input | **high** (S3-OI-08) |
| S2-OI-13 | no freshness rule for valuation quotes | related to S3-OI-18 |
| S2-OI-14 | `reason: str` unconstrained | related to trigger reason values |
| S2-OI-15 | allocation remainder rule | none |
| S2-OI-16 | DEC-4-02 gating of Session 2 unclear | none |

Other existing OPEN items carried (named in earlier drafts, not re-verified here): A16; E-01 to E-06; `TC-LIQ-007`; interpreter and installation decision; the 19 proposed tests; route for new golden vectors; the stale D14 section 4 statement; `TC-SIZ-004` BLOCKED; `TC-FEE-008` BLOCKED.

### 10.2 New issues found while preparing this blueprint (all OPEN, none resolved)
| ID | Issue | Where found |
|---|---|---|
| S3-OI-01 | The frozen design baseline lists an "adverse bar extreme evaluator" in Session 3 scope and the golden-vector file in Session 2. The Runbook and REQ-011 put adverse bar valuation in Session 2. Frozen text is not edited. | baseline lines 476 to 482; Runbook 3.2; Traceability REQ-011 **[30 November 2026: valuation ownership decided (Session 2) by A-1; test placement remains OPEN under R1-D3b.]** **[Closure sprint, 30 November 2026: `S3-OI-01` RESOLVED (valuation Session 2 per A-1, tests per S-4). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S3-OI-02 | `SizingResult` and `TriggerEvent` appear in signatures and are never defined. Fields, reason values and status values are open. | Contracts 4.2, 4.3 |
| S3-OI-03 | `calculate_position_size` has no side input. A "stop above entry" is wrong for a long and right for a short, so `TC-SIZ-006/007` cannot be satisfied from the draft signature without an inferred or added side. | Contracts 4.2; catalog `TC-SIZ-006/007` |
| S3-OI-04 | The meaning of `entry_price` for sizing is not stated: the raw quote (Ask or Bid), the modeled fill with slippage, or a strategy price. Whether spread and slippage enter the stop distance is undefined. Related to OI-02. | Contracts 4.2; Math Spec 2.1 |
| S3-OI-05 | Signature defaults `reference_equity = 10000.00` and `risk_percentage = 0.01` put charter values in code. `TC-SIZ-008` talks about account equity of 12,500 but the function takes no account equity. The relationship between budget, reference equity and percentage, and who supplies them, is undefined. REQ-03 calls the $100 budget "strictly locked". | Contracts 4.2; catalog `TC-SIZ-008/009`; REQ-03 |
| S3-OI-06 | The rejection mechanism for `RISK_EXCEEDS_BUDGET` (exception, result status or both) is undefined. The code `RISK_EXCEEDS_BUDGET` appears only in the catalog. The link to `OrderStatus.REJECTED` is not stated. | catalog `TC-SIZ-003`; Contracts 3.4 |
| S3-OI-07 | `TC-SIZ-004` expects a clamp to the maximum volume. Neither the Runbook scope text nor Rules 9 and 10 mention clamp or reject. A clamp lowers risk below budget and changes semantics. The test is BLOCKED (E-01). | catalog `TC-SIZ-004`; Architecture rules 9, 10 |
| S3-OI-08 | The direct sizing formula includes the conversion rate `X`. The sizing signature has no rate input. Behavior for non-USD or UNKNOWN currency in sizing is not specified. Same root as S2-OI-12, AMB-16, AMB-17. | Math Spec 2.1; Contracts 4.2 |
| S3-OI-09 | How the floor is applied to an inexact quotient is unspecified, and exact-boundary results depend on the Decimal context. Same root as OI-06 and S2-OI-08. | Architecture Rule 9; Math Spec 1.1 **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| S3-OI-10 | `TC-SIZ-010` expects `MissingBrokerSpecificationError` for an "unvalidated" profile. No "validated" state exists on `BrokerProfile` (only `validate()` raising `BrokerProfileValidationError`). Which missing or unevidenced fields cause the error is undefined. | catalog `TC-SIZ-010`; Contracts 3.1 |
| S3-OI-11 | Trigger inclusivity is stated for ticks (a touch triggers, per `TC-TRG-001/004/005/008` and REQ-08/09) but "penetrated" for bars is not defined. `TC-AMB-003..005` give no prices. | Rule 7; catalog Categories 8 and 9; fixture sheet |
| S3-OI-12 | Return shape conflict: Contracts return `Optional[TriggerEvent]`, the catalog expects `NO_TRIGGER`, `STOP_LOSS`, `TAKE_PROFIT` for bars and `STOP_LOSS_TRIGGERED`, `TAKE_PROFIT_TRIGGERED` for ticks. The audit flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST` has no carrier (return field or audit event). | Contracts 4.3; catalog Categories 8, 9 |
| S3-OI-13 | Behavior for invalid or missing levels is undefined: stop and target missing, stop equal to target, stop on the wrong side of the position's entry price, target on the wrong side, level already breached at evaluation. `Order` has an invariant (OI-02); `Position` does not. | Contracts 3.4, 3.5 |
| S3-OI-14 | Rules 5 and 6 mention "stop-loss and stop-limit triggers", and `Order` has `LIMIT` and `STOP` types. The named functions only evaluate a position's SL and TP. Activation of pending entry orders and stop-limit behavior have no function or test. | Architecture Rules 5, 6; Contracts 3.4 |
| S3-OI-15 | Triggers only detect. The price at which a triggered stop or target executes (gap through the level, bar-only data with no executable quote) is undefined. U-08a and U-08b cover liquidation only. Interacts with Session 2 fill pricing (S2-OI-07). | Rules 1, 2, 5, 6; register U-08a, U-08b |
| S3-OI-16 | `stops_level_points` and `freeze_level_points` exist in the profile. No Session 3 requirement or test uses them (minimum stop distance, modification freeze). Values depend on evidence (E-02, E-06). | Contracts 3.1 |
| S3-OI-17 | The Runbook asks for a "dynamic tick value architecture requirement" and says tick value must resolve through an authoritative method. No function, interface or test represents it. Direct sizing avoids it, so the requirement may be unused in Session 3. | Runbook §3.3, §4 |
| S3-OI-18 | No rule for stale, duplicate or out-of-order ticks reaching trigger evaluation, and no approved freshness limit for valuation or trigger ticks (the 60-second limit is for period-opening snapshots only). Event de-duplication belongs to the engine but is not stated. | Contracts 3.2; register U-05 (SECOND-HAND via Session 2 draft) |
| S3-OI-19 | The Runbook graph makes Session 3 depend on Session 1 only, while the effort table reads as sequential, and Session 4 depends on both Sessions 2 and 3. Order of Sessions 2 and 3, and whether sizing reuses Session 2 arithmetic (Rule 14 requires one sizing function only), are not decided. | Runbook §2, §4 **[Closure sprint, 30 November 2026: `S3-OI-19` RESOLVED (R1-D2 order and independent design, S-5). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S3-OI-20 | Interaction with account restrictions is unspecified: whether sizing may run, or entries be refused, while an account is in close-only or `FAILED_RUIN_FLOOR`, and whether triggers still fire for a `PENDING_EXECUTION` position. | Rule 11; Contracts 3.5, 3.7; D8-B |

---

## 11. Test mapping (Runbook Session 3 acceptance list)

No test was run and no expected value is invented. "Stated" means the catalog gives the expected behavior; it does not mean the test is approved. Fixture status comes from the fixture sheet.

| Test | Component | Required fixture and status | Governing requirement | Blocker |
|---|---|---|---|---|
| `TC-SIZ-001` | B1c, B1d | HYPOTHETICAL: entry 2650.000, stop 2640.000, budget $100.00 (arithmetic checked in the fixture sheet) | Math Spec 2.1; REQ-03 | side and entry-price meaning (S3-OI-03, 04); contract size E-02 |
| `TC-SIZ-002` | B1d | INCOMPLETE: stop distance giving raw 0.147 not stated | Rule 9, REQ-012 | fixture; S3-OI-09 |
| `TC-SIZ-003` | B1e | HYPOTHETICAL: ΔP 150.000 | Rule 10, REQ-013 | rejection mechanism (S3-OI-06) |
| `TC-SIZ-004` | B1f | **BLOCKED** (E-01); the catalog vector depends on tick size | `max_volume` from profile | E-01, AMB-12, S3-OI-07 |
| `TC-SIZ-005` | B1a | COMPLETE | stop distance | error name (AMB-10) |
| `TC-SIZ-006` | B1b | COMPLETE | stop direction (long) | side input (S3-OI-03) |
| `TC-SIZ-007` | B1b | COMPLETE | stop direction (short) | side input (S3-OI-03) |
| `TC-SIZ-008` | B1h | INCOMPLETE: no expected size stated | REQ-02 | inputs (S3-OI-05) |
| `TC-SIZ-009` | B1h | INCOMPLETE: scenario not stated | REQ-03 | S3-OI-05 |
| `TC-SIZ-010` | B1i | COMPLETE | Rules 12, 13 | "unvalidated" undefined (S3-OI-10); AMB-10 |
| `TC-TRG-001` | B2 | COMPLETE: long, stop 2645.000, Bid 2645.100 to 2645.000 | Rule 5, REQ-08 | result type (S3-OI-02, 12) |
| `TC-TRG-002` | B2 | COMPLETE: Bid gaps to 2644.200 | Rule 5 | same; price rule for gap (S3-OI-15 for execution only) |
| `TC-TRG-003` | B2 | COMPLETE: Ask 2644.800, Bid 2645.100, no trigger | Rule 5 | S3-OI-12 |
| `TC-TRG-004` | B2 | COMPLETE: TP 2660.000 touched on Bid | Rule 5, REQ-08 | same |
| `TC-TRG-005` | B2 | COMPLETE: short, stop 2655.000, Ask touches | Rule 6, REQ-09 | same |
| `TC-TRG-006` | B2 | COMPLETE: Ask gaps to 2655.800 | Rule 6 | same |
| `TC-TRG-007` | B2 | COMPLETE: Bid 2655.200, Ask 2654.800, no trigger | Rule 6 | same |
| `TC-TRG-008` | B2 | COMPLETE: TP 2640.000 touched on Ask | Rule 6, REQ-09 | same |
| `TC-AMB-001` | B3 | COMPLETE: long, stop 2645, TP 2655, Low(bid) 2640, High(bid) 2660 | Rule 7, REQ-010 | result type; "penetrated" (S3-OI-11) |
| `TC-AMB-002` | B3 | COMPLETE: short, stop 2655, TP 2645, High(ask) 2660, Low(ask) 2640 | Rule 7 | same |
| `TC-AMB-003` | B3 | INCOMPLETE: prices not stated | Rule 7 | fixture; S3-OI-11 |
| `TC-AMB-004` | B3 | INCOMPLETE: prices not stated | Rule 7 | fixture |
| `TC-AMB-005` | B3 | INCOMPLETE: prices not stated | Rule 7 | fixture; return shape (S3-OI-12) |
| `TC-AMB-006` | B3 | COMPLETE as a rule: flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST` | Rule 7 | flag carrier (S3-OI-12; AMB-13, OI-08) |

**Tally (from fixture sheet labels, not test results):** SIZ: 4 complete, 2 hypothetical, 3 incomplete, 1 blocked. TRG: 8 complete. AMB: 3 complete, 3 incomplete. Totals: 15 complete, 2 hypothetical, 6 incomplete, 1 blocked, which sums to 24. Zero tests have been executed or passed.

### 11.1 Missing coverage (all NOT APPROVED; no expected values invented)
Where the answer follows from an approved rule, the owner or reviewer should state it. This blueprint does not.

**Boundary:** stop distance at the smallest representable step and at the largest valid; raw volume exactly on a step boundary, one step below, one step above; raw volume just below `min_volume` and just above `max_volume`; budget exactly met by `min_volume` (equal, not above); Bid exactly equal to stop; one unit above and below; same for target and for Ask on shorts; quote with Ask equal to Bid; bar where the high or low exactly equals the stop or the target; bar where open is already beyond the stop (gap); stop and target at the same price; prices at the bounds (just above zero, exactly 100000).
**Failure and invalid input:** `float`, `bool`, `str`, `None`, NaN, infinity and negative zero for every numeric argument; negative or zero budget, reference equity or percentage; zero or negative `contract_size`, `volume_step`, `min_volume`; `min_volume` larger than `max_volume`; `min_volume` not a multiple of the step; missing profile fields one at a time; non-USD currency without a rate; position with no stop and no target; position with a stop on the wrong side of its entry; bid-only quote and bid-only bar (`TC-REG-003` behavior); one-sided bars; short position given to a long-only path and the reverse.
**Recovery:** re-running the same sizing call or trigger evaluation after a rejected input gives the same result and leaves no state; evaluation after a restart over the same recorded tick gives the same event; a duplicate or out-of-order tick (S3-OI-18).
**Determinism and replay:** same inputs and context twice give identical `SizingResult` and event; ambient Decimal context changed by the caller does not change results (depends on OI-06); evaluating a recorded tick and bar sequence twice gives identical event sequences; exact-boundary floor results independent of context (S3-OI-09); result does not depend on evaluation order across several positions.
**Regression:** static check that `sizing.py` and `triggers.py` import only the standard library and use no `float`; security scan passes on the new files; exactly one sizing function exists in core (Rule 14, REQ-017); no hardcoded broker value, tick value or lot limit in core (Rules 12 and 13); frozen Phase 1 to 3B suites still pass before and after (separate test authorization); frozen files unchanged by hash; Session 2 outputs unaffected; the interface behavior for modeled slippage versus actual execution is unchanged.
**State interplay:** sizing and triggers behavior under close-only, `FAILED_RUIN_FLOOR` and `PENDING_EXECUTION` (S3-OI-20).

---

## 12. Implementation sequence (every step blocked by DEC-4-06)

Nothing below may start without DEC-4-06, a written scope naming files and interpreter, and the owner decisions noted. A failed checkpoint stops the sequence. Session 1 must be authorized, implemented and verified first. Whether Session 3 may precede Session 2 is an owner decision (S3-OI-19).

**Designable now (design text only):** comparison logic of B2, stop-first rule of B3, direct monetary sizing formula and floor rule of B1, the validation table (5.3), the coverage lists (11.1).
**Blocked:** B1 side, entry price, rejection mechanism, rates (owner decisions); B1f and B1g (E-01); result types, flag carrier and invalid-level behavior (owner decisions); every exception type (AMB-10, AMB-16).

| Step | Work | Needs before it | Checkpoint (evidence) | Containment and rollback |
|---|---|---|---|---|
| 0 | Preconditions: DEC-4-06 with scope, interpreter and files named; Session 1 verified; owner answers on S3-OI-02 to S3-OI-06, S3-OI-08 to S3-OI-13, S3-OI-15, S3-OI-19, S3-OI-20 | owner | written authorization; list of resolved items | nothing created yet |
| 1 | Baseline: record hashes of frozen files; run frozen suites (separate test authorization) | step 0 | stored run log (interpreter path, Python version, tool versions, time) | stop on failure; nothing to roll back |
| 2 | Decimal context rule and exception names confirmed in Session 1 modules | OI-06, AMB-10 | rule recorded; exceptions constructible | only Session 1 files, under Session 1 rules |
| 3 | B0 result types | S3-OI-02, S3-OI-12 | types constructible; frozen and typed | new files only; rollback = delete them |
| 4 | B2 `evaluate_tick_triggers` | steps 2 and 3; S3-OI-11, 13 | `TC-TRG-001..008` | `triggers.py` only; delete on failure |
| 5 | B3 `resolve_bar_ambiguity` and audit flag | step 4; AMB-13, S3-OI-11, 12 | `TC-AMB-001..006` once fixtures are complete | `triggers.py` only |
| 6 | B1 `calculate_position_size` core (B1a to B1e, B1h, B1i) | S3-OI-03..06, 08..10; E-02 for real values | `TC-SIZ-001..003`, `005..010` (fixtures permitting) | `sizing.py` only; delete on failure |
| 7 | B1f and B1g | E-01, S3-OI-07 | `TC-SIZ-004` stays BLOCKED until then | stays schema-only and fail-closed without evidence |
| 8 | Session 3 verification | all above | all owner-approved Session 3 tests pass with a stored run log; import and `float` guard; security scan; one-sizing-function check; frozen hashes unchanged; frozen suites show no regression; completion report stating what was not verified | |

**Integration checkpoints:** after step 4 (triggers consume Session 1 `Position` and `Tick`), after step 5 (bar rule consumes `Bar`), after step 6 (sizing consumes `BrokerProfile`). Integration with Session 2 (exit pricing) and Session 4 (risk, liquidation) happens only through the engine in a later phase and is not implemented here.
**Failure containment (RECOMMENDATION):** all new files live only under `src/goldquant/core/` and `tests/unit/core/`. No frozen, baseline, dependency or environment file is edited. Rollback of Session 3 is deleting `sizing.py`, `triggers.py` and their tests, because nothing else would change. If Session 1 files must change to fit Session 3, that is a separate authorization. Commit or tag points are the owner's decision.

---

## 13. Acceptance criteria and required evidence (future, none satisfied now)
1. A written owner authorization naming Session 3, the interpreter, the permitted files and the resolved items from section 10.2.
2. Session 1 verified first (its own evidence per its blueprint).
3. Only the planned files were created; no frozen file, baseline file or dependency file changed (hash comparison).
4. Both modules import only the standard library, use no `float`, and perform no I/O (static check output).
5. Exactly one sizing function exists in core (Rule 14).
6. All Session 3 tests the owner approved pass, with a stored run log (interpreter path, Python version, tool versions, time). No test is reported passed without one.
7. `TC-SIZ-004` is reported BLOCKED until E-01 evidence and the S3-OI-07 decision exist. Any fixture built on unevidenced broker values is reported as conditional with the evidence ID it waits for.
8. Proposed tests (11.1) are reported approved or not approved. None counts as passed before approval.
9. The security scan and frozen Phase 1 to 3B suites show no regression (separate test authorization).
10. Every open item in section 10 is either closed by a recorded owner decision or listed as still open in the completion report.
11. A completion report that states what was not verified.

---

## 14. Blockers and prerequisites
- **Absolute:** DEC-4-06 NOT AUTHORIZED. G2, G4 and G5 not satisfied (as recorded in the Session 1 draft). A16 remains deferred.
- **Session 1:** Session 3 depends on it. Session 1 is a draft with open decisions.
- **Owner decisions for a complete Session 3 design:** S3-OI-02 to S3-OI-15, S3-OI-17 to S3-OI-20; AMB-10, AMB-16; OI-01, OI-02, OI-06.
- **Evidence:** E-01 (tick size and value, for B1f and B1g and any tick-based work), E-02 (contract size, volume limits, digits), E-06 (freeze level, if S3-OI-16 becomes a requirement).
- **Environment:** an interpreter with pytest; no selection is made here.
- **Tests:** several Session 3 fixtures are incomplete (section 11). Values need owner or reviewer sign-off. None is invented here.

---

## 15. What this document does not do
It does not authorize or begin implementation, create source or test files, run tests, install anything, change the environment, run Git commands, apply A16, authorize DEC-4-06, resolve or close any OPEN item, change any gate, edit any frozen artifact, design baseline or D14 addendum, or reorganize any canonical document. It does not invent a financial formula, requirement, fixture value, broker value, interface contract, decision approval or expected result. Where a design choice is needed and no approved decision makes it, the choice is left open and named.
