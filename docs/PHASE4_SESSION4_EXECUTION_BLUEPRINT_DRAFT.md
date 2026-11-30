# Phase 4 Session 4 Execution Blueprint

**DRAFT — NOT OWNER-APPROVED — NOT IMPLEMENTATION AUTHORIZATION.** Date: 30 November 2026. Engineering preparation and planning only.

**This document does not authorize implementation, does not approve readiness and is not owner acceptance. DEC-4-06 remains NOT AUTHORIZED.** The Session 1, 2 and 3 blueprints are also drafts. They are not approved and not implemented, and nothing here treats any of them as settled or adopts a recommendation from them. No source file, test file, package, configuration or environment setting is created or changed by this document. Nothing here closes, downgrades, merges away or resolves any OPEN issue, and no OPEN issue is resolved by choosing one conflicting document over another.

**[SUPERSEDED IN PART by approved R1-D4, recorded 30 November 2026 (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`).]** The approved Phase 4 liquidation module location is `goldquant.core.risk` / `risk.py`, and **no separate `liquidation.py` is added.** Every statement below that plans `liquidation.py`, or describes the module split as open (the planned-source-modules bullet, the baseline and Traceability Matrix comparison rows, the responsibility bullet and the S4-OI-01 row), is a dated pre-decision description and is **superseded** on that point. The original text is kept as history. R1-D4 does not decide the liquidation test file layout (tracked by S4-OI-19), and issue S4-OI-01 is **not closed** by it (as written, it also asks for the test file layout).

**Gate state (copied from the Session 1 draft, not re-derived; the tracker was not read):** G1 MET. G2 NOT MET (A16 deferred). G3 MET. G4 NOT MET (E-01 to E-06 outstanding, E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED. All unchanged by this document.

**Labels:** **VERIFIED** = stated in a repository document that was read. **ASSUMPTION** = needed to keep writing, not established. **RECOMMENDATION** = engineering suggestion, not approved. **OPEN** = unresolved, owner or evidence needed. **NOT APPROVED** = proposed addition with no owner approval. **SECOND-HAND** = repeated from a document that cites a source this blueprint did not read.

---

## 1. Baseline and sources

### 1.1 Precedence (same order as the earlier drafts)
1. `docs/PHASE4_DECISION_REGISTER.md` is the policy source.
2. The D14 addendum (rows A1 to A15) governs over the frozen design baseline. A16 is deferred and not applied.
3. `docs/ARCHITECTURE.md` governs module boundaries and the fourteen rules (§4.1).
4. ADR-001 (owner-approved design policy) governs forced liquidation policy.
5. The Phase 4 drafts are DRAFT and "NOT OWNER APPROVED" (AMB-14). Where a draft conflicts with an approved decision, the approved decision is used and the conflict is listed in section 10.2. Conflicts between two drafts are recorded, not resolved.

### 1.2 Documents consulted directly (hash = first 16 hex digits at the time of reading)
| File | Hash | What was read |
|---|---|---|
| `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | `9aea6f54d3dd9b9c` | in full, earlier in this workflow (§3.4 and §4 re-checked against that reading, not re-read for the final cross-check) |
| `docs/PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` | `643eb26a206d9b3b` | in full |
| `docs/ADR_001_PHASE4_OPEN_POSITION_LIQUIDATION_POLICY.md` | `b1c02469a9589d36` | in full |
| `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` | `6f5667a29c941481` | Categories 10 (from `TC-ADV-003`) to 15, sections 3A and 4 in full; Categories 4 to 9 and `TC-DEC-008..010` earlier in this workflow. Sections 1, 2, Categories 1, 2 and the rest of Category 3 not read in full |
| `docs/PHASE4_TEST_FIXTURE_SHEET.md` | `5cb4bcfd9507aaac` | in full (REC and REG groups are covered; RSK, RUIN and LIQ are excluded by that sheet, section 12) |
| `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | `f09c9d7893780f7b` | sections 1, 2, 3.1 to 3.8, 4 and 5 |
| `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | `11f8988d244e8e18` | in full |
| `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md` | `b16482db087c71f7` | lines 40 to 52 (REQ-15 to REQ-27) and search hits for rows REQ-02 to REQ-13 |
| `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` | `5280736e8aab67a7` | in full |
| `docs/ARCHITECTURE.md` | `e75fbd117775dd87` | §4.1 rules (lines 96 to 117), module table (lines 56 to 68) and search hits for §7 |
| `docs/PHASE4_DECISION_REGISTER.md` | `691ab7e346b08903` | rows D1, D2, D3, D7 to D10, OD-2, OD-3, OD-5, OD-6, OD-9, OD-10, P-02, P-03, P-06, P-10, P-16 (read in full or as search hits), U-04, U-08, U-12 and section 4A. Other rows are cited only as the state machine, Runbook or earlier drafts quote them |
| `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (frozen baseline) | `a6c66be77c37eeb6` | lines 474 to 487 only |
| `docs/PHASE4_SESSION1_EXECUTION_BLUEPRINT_DRAFT.md` | `c14f66735977d3b5` | in full, earlier in this workflow |
| `docs/PHASE4_SESSION2_EXECUTION_BLUEPRINT_DRAFT.md` | `0959bde313c85377` | written earlier in this workflow; S2-OI texts were checked against the file by search in the Session 3 step. Not re-read now |
| `docs/PHASE4_SESSION3_EXECUTION_BLUEPRINT_DRAFT.md` | `9f26f4d4e98ce85f` | written and read back in full earlier in this workflow. Not re-read now |

### 1.3 Documents NOT consulted directly (anything attributed to them is SECOND-HAND)
`PROJECT_CHARTER.md`. `PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`. `PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md`. The D14 addendum. `PHASE4_OWNER_DECISION_RECORD.md` and its addenda, `ADR_001_RECONCILIATION_RECORD.md`. `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`. `PHASE4_ENVIRONMENT_DOCUMENT_DRAFT.md`. `ARCHITECTURE.md` §7 and §7.1 text (only search hits seen). `docs/PHASE4_DESIGN` sections other than the cited lines. The frozen Phase 3B source files. The register rows P-01, P-04, P-05, P-07, P-08, P-09, P-13, OD-8, OD-11, D12 and U-03, U-05, U-13, U-14, U-15 were read only as quoted in the state machine, Math Spec, Runbook and traceability matrix.

### 1.4 Repository facts observed (read-only)
`src/goldquant/core/` is empty. `src/goldquant/` already contains the directories `alerts`, `api`, `core`, `data`, `engine`, `execution`, `paper`, `registry`, `strategies` and `validation` (listing observed this step). **No `persistence` or `adapters` directory was observed.** `tests/fault_injection/` exists and holds `__init__.py` and `test_governance_fault_injection.py`. `tests/unit/core/` does not exist. No `docs/PHASE4_SESSION4*` file existed before this one. Nothing in Session 4 has been written or run.

---

## 2. Verified Session 4 scope

### 2.1 What the Runbook says (VERIFIED, Runbook §3.4 and §4)
- **Title:** "Proposed Session 4: Risk Circuit Breakers & ADR-001 Liquidation Engine". It is a *proposed* session, not approved.
- **Objective:** daily and weekly loss breakers, maximum drawdown monitor, ruin floor hard stop ($8,000), and the ADR-001 forced liquidation engine with `PENDING_EXECUTION` and audit trail logging.
- **Planned source modules (two):** `src/goldquant/core/risk.py` and `src/goldquant/core/liquidation.py`.
- **Planned test modules (two):** `tests/unit/core/test_risk.py` and `tests/fault_injection/test_ruin_floor.py`.
- **Named functions:** `evaluate_risk_limits()`, `process_ruin_liquidation()`, `reconstruct_account_state()`.
- **Invariants listed (all VERIFIED as Runbook text, each tied to a decision by the Runbook):** 2% daily ($200) and 4% weekly ($400) loss measured as `max(0, E_period_open − AdverseEquity_current)` with persisted period-opening snapshots (OD-3, P1); drawdown trigger 15% of the HWM; close-only restrictions (OD-2); D3, D10 and OD-5 reset and clearing rules; permanent `FAILED_RUIN_FLOOR` at $8,000 on Adverse Equity (U-15) with immediate entry prohibition; all-or-nothing forced liquidation (D8-B); D1 ordering; a durable `LIQUIDATION_INTENT` before dispatch (OD-9); no fabricated fills; `LIQUIDATED_SIMULATED` for backtest only; audit content checked against ADR-001 §3; no slippage computed on the actual-execution path (D2).
- **Acceptance criteria (VERIFIED):** `TC-RSK-001..008`, `TC-RUIN-001..006`, `TC-LIQ-001..010`, `TC-REC-001..006` (30 tests), "plus the proposed `TC-SNP`, `TC-RST`, `TC-DUR` and `TC-SIM` coverage once approved". The Runbook notes that `TC-RSK-006`, `TC-RUIN-001` to `003` (and `TC-ADV-003`) are no longer blocked by U-14 or U-15 but need numeric inputs, and that `TC-LIQ-007` has no supported expected value. No test has been run.
- **Dependencies (VERIFIED):** Sessions 1 to 3 per the §4 table ("DEC-4-06 (Auth), Sessions 1–3"), and the §2 graph (Session 2 and Session 3 both feed Session 4). DEC-4-06 is the absolute gate. The Runbook §3.4 hard-blocker text lists U-14, U-15, U-05, U-06, U-07, U-08c, OD-9 residual and U-11 as approved and names the D5 and D14 routes. Per the Runbook's current-status notes (Batch G), P-13 was applied and only D14 row A16 remains open on the governance side; E-07 is verified; E-01 to E-06 are outstanding.
- **Regression note in the Runbook:** the Phase 3B gate (G3) is MET; the 27 November failure record is history.
- **Effort estimate:** 6 to 8 hours active coding (unvalidated estimate; it appears to exclude persistence, see S4-OI-05).

### 2.2 Cross-verification against other documents
| Source | What it says about Session 4 | Match with Runbook |
|---|---|---|
| Frozen design baseline (lines 484 to 487) | Deliverable `risk.py` only; tests `test_risk.py`, `test_ruin_floor.py`; scope includes breakers, drawdown monitor, ruin floor halt and ADR-001 liquidation | **Differs**: no `liquidation.py` (S4-OI-01) |
| Contracts §4.4 | Only `evaluate_risk_limits(account, adverse_equity, profile) -> RiskAssessment` | **Partial**: no `process_ruin_liquidation` or `reconstruct_account_state` interface (S4-OI-02) |
| Traceability matrix | REQ-14, REQ-18 to REQ-23 assign breakers, ruin floor, liquidation, pending execution and audit to `goldquant.core.risk` and Session 4. REQ-24 (sub-$8,000 settlement) names `goldquant.core.accounting` and Session 4 | **Differs** on module: `core.risk`, not `liquidation.py` (S4-OI-01) |
| State machine | Target subsystem `goldquant.core.risk`; account states, breaker formulas, liquidation algorithm, audit example, recovery protocol | Consistent on behavior; module naming differs (S4-OI-01) |
| Architecture module table (line 58) | `core` includes "risk evaluation and enforcement (`core.risk`)" | Consistent with `core.risk`; no `liquidation` module named |
| Architecture module table (line 64) | `goldquant.persistence` "implements the journal interface defined in `core`" | Session 4 needs a journal interface with no named session (S4-OI-05) |
| Catalog Categories 11 to 14 | `TC-RSK`, `TC-RUIN`, `TC-LIQ`, `TC-REC` as above | Consistent with the Runbook list |
| ADR-001 §2 to §4 | Policy only; no implementation authorized | Consistent |

### 2.3 Acceptance tests: approved, proposed, and other-session
No test is "owner-approved" with a signed artifact; the catalog and Runbook are drafts (AMB-14). Standing is stated in the Runbook's own words.

| Group | Tests | Standing |
|---|---|---|
| **Runbook Session 4 acceptance list** | `TC-RSK-001..008` (8), `TC-RUIN-001..006` (6), `TC-LIQ-001..010` (10), `TC-REC-001..006` (6): 30 tests | Named in Runbook §3.4. Several need numeric inputs; `TC-LIQ-007` has no supported expected value. |
| **Proposed, named by the Runbook for Session 4 "once approved"** | `TC-SNP-001..003`, `TC-RST-001..003`, `TC-DUR-001..004`, `TC-SIM-001` (11 tests) | Catalog section 4: PROPOSED, NOT APPROVED. Not counted in the 119. |
| **Other-session tests that bear on Session 4** | `TC-ADV-001..006`: Runbook §3.2 assigns them to Session 2, yet `TC-ADV-003` tests ruin-floor breach timing (S2-OI-03, S3-OI-01, both preserved). `TC-REG-001..004`: Runbook says Gate 4 regression review. `TC-DEC-008..010`, `TC-PCL`, `TC-COM`, `TC-EQ`: Session 2. | not Session 4 acceptance |
| **Proposed tests for other sessions** | `TC-PCL` (4), `TC-COM` (2), `TC-EQ` (2): proposed for Session 2 | NOT APPROVED |

### 2.4 Requirements with no named function, field, interface or acceptance test
Scope was not inferred from test names. The governing documents contain these Session 4 requirements without one or more of those:

| Requirement | Source | Gap |
|---|---|---|
| Period-opening snapshot capture, validation and persistence | OD-3, P1, P-05, state machine §3.1; proposed `TC-SNP` | No function, no field names (Contracts 3.7 says representation is an implementation detail); tests only proposed |
| `INDETERMINATE` period state with entry block | Math Spec Eq. 15, state machine §3.1 | No enum or field; only proposed `TC-SNP-002` |
| Daily and weekly reset, clearing and entry restoration | D3, D10, OD-5, OD-6, P-10; `TC-RSK-007`, `TC-RUIN-005`; proposed `TC-RST` | No function named; reset schedule and time source undefined (S4-OI-20) |
| HWM maintenance, persistence and recovery | U-13, U-14; Math Spec Eq. 14 | No function or field named beyond `Account.peak_equity`; persistence "still open" per Math Spec |
| Entry gate: `submit_order()`, `CircuitBreakerHaltError`, `AccountTerminalStateError`, `is_trading_prohibited()` | State machine §4.1; `TC-RSK-004`, `TC-RUIN-004` | `submit_order` is defined in no core interface (S4-OI-04) |
| Forced liquidation dispatch and confirmed-execution receipt | OD-9, ADR-001, P-08 | No interface (S4-OI-06) |
| Journal interface | D7, Architecture line 64, register 4A | No session, no definition (S4-OI-05) |
| Idempotency guard against duplicate breach signals and duplicate fills | `TC-LIQ-010`, `TC-REC-004`, state machine §6.1 item 4 | No function named |
| Account and ledger serialization | `TC-REC-005`, `TC-RUIN-006` | Precision and format undefined (AMB-09) |
| Multi-breach audit event | `TC-RSK-008` | No schema |
| Simulated-versus-actual-versus-paper behavior selection | D12, U-08, P-06; proposed `TC-SIM-001` | No run-mode input (S4-OI-14) |
| Deterministic identifiers (liquidation sequence, intent ID, simulated ticket) | P-07, OD-10 | No run ID in any model (S4-OI-16) |

### 2.5 Scope boundary used here
**In scope (design only):** the three named functions; the account state machine; the circuit breakers; the ruin floor; the forced-liquidation algorithm; the audit and recovery behavior; the shared types these need.
**Out of scope:** models and profile (Session 1); accounting formulas, settlement and equity computation (Session 2); sizing, trigger and bar-ambiguity logic (Session 3); the SQLite journal implementation (D7, `goldquant.persistence`); data adapters (D15, `goldquant.adapters`); event queues, replay and matching (Phase 5); broker execution and evidence (Phase 11 and 12). Note: two of these out-of-scope items, the journal and persistence layer and the data adapters, have no assigned session in any document read (S4-OI-05).

**Hard preconditions (none met today):** DEC-4-06; Sessions 1 to 3 (drafts); an interpreter able to run tests, plus tzdata for non-UTC behavior (environment draft OPEN; second-hand through the Session 1 draft); gates G1 to G5 as the tracker defines them. Planning continues without them.

---

## 3. Dependencies on Sessions 2 and 3

All Session 2 and Session 3 blueprints are drafts. Nothing below adopts their recommendations. "Specified" means an approved decision, rule or Math Spec formula states it. "Proposed" means a draft signature exists in the Contracts. "Undefined" means no interface or shape exists in any document read. Each row cites the earlier issue and leaves it unchanged.

### 3.1 From Session 2 (accounting)
| Item Session 4 needs | Status | Earlier issue (unchanged) |
|---|---|---|
| Economic Equity (Eq. 12) and Adverse Equity (Eq. 13) as inputs to every breaker | Formula **specified** (Math Spec, P4 invariant). Function **undefined**. `Account.equity` and `adverse_equity` fields exist (Contracts 3.7); provisional-realized, swap and commission terms have no field names | S2-OI-02, S2-OI-11, U-04 |
| Adverse unrealized P&L at bar extremes | Signature **proposed** (`calculate_adverse_bar_pnl`, Contracts 4.1) | S3-OI-01 (session-assignment conflict, preserved), S2-OI-03 |
| Floating P&L | Signature **proposed** (`calculate_unrealized_pnl`) | none new |
| Fill price for a simulated liquidation (modeled path) | Signature **proposed** (`calculate_fill_price(quote: Tick, side, slippage)`). It takes a `Tick`, not a bar extreme. How a closing side is expressed is undefined | S2-OI-07, S3-OI-15 |
| Net settlement, one `ROUND_HALF_EVEN` quantization of a completely closed trade | Formula **specified** (Eq. 10, DEC-4-07). Function and return type **undefined** | S2-OI-05, AMB-03 |
| Balance update from posted settlements (Eq. 11) and how "posting" is expressed without I/O | Formula **specified**. Shape **undefined** | S2-OI-05, OI-07 |
| Unresolved-swap marker and unposted settlement (P-03); A7 difference posting (P-04) | Policy **approved**. No function, field or test | S2-OI-06 |
| Swap accrual `accrue_daily_swap` | No signature | S2-OI-02, AMB-06, AMB-07 |
| Commission accrual; partial-close provisional accounting | Policy specified; representation undefined | S2-OI-15, U-04 |
| Decimal context | Undefined | OI-06, S2-OI-08 |
| Currency conversion rate input | Undefined | S2-OI-12 |

### 3.2 From Session 3 (sizing, triggers)
| Item Session 4 needs | Status | Earlier issue (unchanged) |
|---|---|---|
| Stop-loss and take-profit evaluators continue to operate under close-only (OD-2) | Signatures **proposed** (`evaluate_tick_triggers`, `resolve_bar_ambiguity`). Result type undefined. Behavior for halted accounts and `PENDING_EXECUTION` positions undefined | S3-OI-02, S3-OI-12, S3-OI-20 |
| Price at which a triggered stop or target executes (gaps, bar-only data) | Undefined. Relevant to simulated liquidation pricing on bars | S3-OI-15 (preserved) |
| Separation between Rule 7 (stop first) and U-08a (liquidation bar extreme) | **Specified** as two rules (Contracts 4.3, register U-08a) | none new |
| Sizing refusing or allowing entries under restriction | Undefined | S3-OI-20 |
| Order of Sessions 2 and 3 | Undecided. Session 4 requires both, so both must precede it; their relative order is not decided here | S3-OI-19 (preserved) |

### 3.3 Data ownership (what the documents say)
`Account`, `Position`, `Trade`, `LiquidationEvent` and `AuditEvent` are Session 1 data shapes (Contracts 3.5 to 3.8). The Contracts say all components act through "deterministic, stateless functional interfaces or encapsulated domain evaluators" and permit "state-controlled" models through "deterministic mutator functions" (section 1.2 and 4). **Which component owns and mutates the live `Account` state, snapshots and HWM is not stated** (S4-OI-12). The journal owns durable history (D7). Equity values are computed upstream by Session 2 and passed in (the `evaluate_risk_limits` draft takes `adverse_equity` as an argument).

### 3.4 Can Session 4 be designed independently of unresolved upstream interfaces?
**Partly (assessment, not a decision).**
- **Yes, as design text:** the state machine and its transitions; breaker thresholds and trigger comparisons expressed over supplied Decimal equity values; the D1 liquidation ordering; the P-08 pending reasons and their retry rules; the recovery order; the audit content; the validation tables. These depend only on approved decisions and on equity being supplied as a value.
- **No, until upstream or owner input exists:** settlement and balance posting of a liquidated trade (S2-OI-05, S2-OI-06); simulated-liquidation pricing on bar data (S2-OI-07, S3-OI-15); behavior of triggers under restriction (S3-OI-20); Account field names (U-04); journal interface and persistence (S4-OI-05); any exception hierarchy (AMB-10).
This blueprint therefore describes the independent parts as design and flags the rest rather than inventing interfaces.

---

## 4. Components, responsibilities and governing requirements

Classification codes: **IND** independently designable. **S1/S2/S3** depends on that session's design. **OD** depends on an OPEN owner decision. **BE** depends on broker evidence. **ENV** depends on environment configuration. **X** blocked by DEC-4-06 (all components, for code). Letters describe design status only.

### R0. Package scaffolding and shared types
- **Responsibility:** `risk.py` and `liquidation.py` as core modules (module split OPEN, S4-OI-01); `RiskAssessment`; account and period status values; liquidation reasons; breach identifiers.
- **Governing:** Runbook §3.4; Contracts 3.5, 3.7, 3.8, 4.4 (types named, `RiskAssessment` never defined).
- **Classification:** **S1**, **OD** (S4-OI-01, 02, 07). **X**.

### R1. Account state machine
- **Responsibility (VERIFIED, state machine §1 and §2):** four states: `ACTIVE`, `CIRCUIT_BREAKER_HALTED` (close-only), `LIQUIDATING_RUIN_FLOOR` (transient), `FAILED_RUIN_FLOOR` (terminal). Transitions: `ACTIVE` to halted on a breaker; halted to `ACTIVE` only on a valid reset or clearing with all other restrictions inactive; `ACTIVE` or halted to liquidating on ruin floor; liquidating to `FAILED_RUIN_FLOOR` with closing continuing until confirmed full execution is recorded for every position. `FAILED_RUIN_FLOOR` never resumes (D3, ADR-001 §4). ADR-001 §2 itself says the breach transitions "immediately" to `FAILED_RUIN_FLOOR`.
- **Governing:** OD-2, OD-5, D3, ADR-001 §2, §2.1, §4; U-03 (iv) for uncertain-state clearance (SECOND-HAND, quoted in the state machine).
- **Open:** state names and transition wording are not approved (AMB-04). Contracts `AccountStatus` lists only `ACTIVE`, `CIRCUIT_BREAKER_HALTED`, `FAILED_RUIN_FLOOR` (Contracts 3.7). `INDETERMINATE` is a period condition, not a listed status (S4-OI-07).
- **Classification:** logic **IND** over supplied values. Status literals **S1**, **OD** (AMB-04, OI-10, S4-OI-07). **X**.

### R2. Breaker evaluation — `evaluate_risk_limits(account, adverse_equity, profile) -> RiskAssessment`
- **Responsibility (VERIFIED):** evaluate daily loss ≥ $200, weekly loss ≥ $400, drawdown ≥ 15% of the HWM and ruin floor ≤ $8,000, on the approved bases:
  - daily and weekly loss: `max(0, E_period_open − AdverseEquity_current)` (OD-3);
  - drawdown: HWM updated from Economic Equity, compared using Adverse Equity (U-14, SECOND-HAND to P-01);
  - ruin floor: Adverse Equity (U-15, SECOND-HAND to P-02; register row P-02 read directly).
- **Comparison direction per the catalog and state machine (VERIFIED):** loss at exactly 200.00 halts (`TC-RSK-002`); equity exactly 8,000.00 breaches (`TC-RUIN-002`); drawdown ≥ 0.150.
- **Simultaneous breaches:** emits a multi-breach audit event (`TC-RSK-008`; no schema, S4-OI-03).
- **Thresholds (ASSUMPTION):** 2%, 4%, 15% and $8,000 are fixed program rules (Architecture Rule 11 and §7, SECOND-HAND for §7). Whether they are constants or configuration is undefined (S4-OI-11).
- **Classification:** formula logic **IND**. Inputs **S2** (equity values), **S1** (`Account`). Result type **OD** (S4-OI-02). Boundary comparison and Decimal division **OD** (S4-OI-10). **X**.

### R3. Period-opening snapshots
- **Responsibility (VERIFIED):** capture economic equity at the scheduled boundary; persist and recover; accept only data that passes admission and has fidelity grade GOLD or SILVER and evidence grade A; reject gaps and incomplete bars (no interpolation); 60-second maximum valuation age as mandatory explicit configuration, no code default, missing or invalid value fails closed; invalid or missing snapshot marks the period `INDETERMINATE`, blocks new entries and substitutes neither zero, balance nor an older snapshot; multiple elapsed boundaries processed chronologically; coinciding daily and weekly boundaries use one valuation.
- **Governing:** OD-3, P1, U-05, P-05 (SECOND-HAND to register rows; state machine §3.1 and Math Spec Eq. 15 quote them).
- **Gap:** core `Tick` and `Bar` carry no admission or grade fields (Contracts 3.2, 3.3), so the acceptance test cannot be evaluated in core as drawn (S4-OI-09). No function is named (S4-OI-03).
- **Classification:** **S1**, **S2**, **OD** (S4-OI-09, S4-OI-20). Tests proposed only. **X**.

### R4. Reset and clearing
- **Responsibility (VERIFIED):** daily reset at the configured IANA boundary (default UTC 00:00, not the broker rollover); weekly boundary Monday 00:00 configured zone, expiry at next Monday 00:00, first valid instant after a skipped boundary and first occurrence of a repeated one (P-10, row read directly); a reset clears the daily restriction only if drawdown and all other restrictions are inactive and account and journal state are consistent; reset deferred during liquidation or recovery; the HWM is never reset; `FAILED_RUIN_FLOOR` never resumes; reset, clearance and resulting eligibility are journaled; a reset does not override the U-03 (iv) uncertain-state rule, which needs verification and owner authorization.
- **Governing:** D3, D10, OD-5, OD-6, P-10, U-03.
- **Gap:** no function; no time source in core; owner-authorization input undefined (S4-OI-15, S4-OI-20). Timezone data on Windows is an environment prerequisite (D10): **ENV**.
- **Classification:** **IND** for the rule set, **S1**, **OD**, **ENV**. **X**.

### R5. High-water mark
- **Responsibility (VERIFIED):** HWM tracks the highest valid Economic Equity (tick by tick with accepted tick data; with OHLC-only data, Bid Low for longs and Ask High for shorts, labelled OHLC-derived, no fabricated intrabar sequence); preserved across bars and restarts; never reset at period boundaries. No freshness limit for HWM ticks is approved (Math Spec Eq. 14 note).
- **Gap:** how the HWM is persisted for restarts is "still open (D7 journal)"; no function (S4-OI-03). Label carriage ("OHLC-derived") has no field.
- **Classification:** **S2**, **S1**, **OD**. **X**.

### R6. Entry gate and close-only enforcement
- **Responsibility (VERIFIED, state machine §4.1, `TC-RSK-004`, `TC-RUIN-004`):** while halted, new orders raise `CircuitBreakerHaltError` and closing orders remain allowed; once `FAILED_RUIN_FLOOR`, `submit_order()` raises `AccountTerminalStateError`; `is_trading_prohibited()` is permanently true (Contracts 3.7).
- **Gap:** `submit_order()` appears only in the state machine and catalog. Core excludes order-matching loops (Contracts 1.2 item 2). Which module owns the gate is undefined (S4-OI-04).
- **Classification:** **OD**, **S1**. **X**.

### R7. Forced liquidation — `process_ruin_liquidation(...)`
- **Responsibility (VERIFIED, ADR-001 §2, state machine §4):**
  1. lock out entries first;
  2. order positions by `entry_timestamp_ns` ASC then `position_id` ASC (D1);
  3. durably commit `LIQUIDATION_INTENT` before dispatch; if not possible, do not dispatch and mark `PENDING_EXECUTION` with `JOURNAL_UNAVAILABLE` (OD-9);
  4. with an executable two-sided quote, close all-or-nothing (D8-B): long against Bid, short against Ask; a partial execution is never reported complete; no fill is inferred or fabricated; Phase 4 records actual execution and does not compute slippage on that path (D2);
  5. with no executable quote, keep the position open as `PENDING_EXECUTION` with reason `NO_EXECUTABLE_QUOTE`, emit a `LiquidationEvent`, do not delay to bar close, retry on the first subsequent executable quote;
  6. uncertain execution (confirmed but not durably recorded): not marked closed, never redispatched automatically (`EXECUTION_UNCERTAIN`, P-08);
  7. backtest only: OHLC-derived simulation at the trigger bar's extreme (Bid Low long, Ask High short), separate adverse slippage from the versioned D2 configuration (missing value fails closed, P-16), detection point recorded as unknown, status `LIQUIDATED_SIMULATED`, never actual execution (D12, U-08, OD-8, P-06); paper execution on bar data alone stays `PENDING_EXECUTION`; a missing Ask fails a short liquidation closed; no later-bar simulation (U-08b);
  8. account effects: accrued commission and signed swap reconcile into the single net settlement, quantized once (DEC-4-07); unresolved swap is recorded with a marker and the settlement stays unposted (P-03);
  9. audit record with reason `RUIN_FLOOR_BREACH`, written durably and atomically.
- **Governing:** ADR-001, D1, D2, D8-B, D12, OD-8, OD-9, OD-10, P-03, P-06, P-08, P-16, U-08. Directly read: ADR-001, D1, D2, D8-B, OD-9, OD-10, P-03, P-06, P-16 and U-08. SECOND-HAND (through the state machine and Runbook): D12, OD-8, P-08.
- **Gaps:** dispatch and confirmation interface (S4-OI-06); run mode (S4-OI-14); bar-only pricing (S4-OI-13); equity basis of a closed but unposted trade (S4-OI-17); audit fields (AMB-13); no signature (S4-OI-02).
- **Classification:** ordering and state logic **IND**; everything touching fills, settlement or journal **S2**, **S3**, **OD**. **X**.

### R8. Audit records
- **Responsibility:** `LiquidationEvent` and `AuditEvent` data for attempts, confirmed closure, state transitions, resets and multi-breach events. ADR-001 §3 lists eight categories (VERIFIED, read directly): identifiers including trade ticket references; direction and volume; trigger context including floating equity; quote context; expected and actual price; cost and P&L breakdown; post-liquidation account state; reason code. The state machine example JSON is illustrative and non-normative and is not internally reconciled (state machine §5).
- **Governing:** ADR-001 §2.1 item 6 and §3; OD-10; D7.
- **Open:** audit field list (AMB-13), mutability of `AuditEvent.details` (OI-08).
- **Classification:** **S1**, **OD**. **X**.

### R9. Recovery — `reconstruct_account_state(...)`
- **Responsibility (VERIFIED, state machine §6):** replay the append-only journal deterministically; identical duplicate event ID and payload is a no-op; same ID with a different payload, sequence gaps and corruption fail closed; if the last status was liquidating or `FAILED_RUIN_FLOOR`, instantiate directly into `FAILED_RUIN_FLOOR`; lock out trading before any feed or order interface starts; reconstruct snapshots, HWM and swap watermarks, failing closed if unverifiable; re-evaluate ordinary `PENDING_EXECUTION` positions on the first quote; reconcile `EXECUTION_UNCERTAIN` positions only from authoritative evidence (in Phase 4, the journal-committed execution record matched to its intent ID, P-08, SECOND-HAND); guard against duplicate closure by checking for an existing confirmed trade record.
- **Governing:** D7, OD-9, D10, P-08, U-03 (iv).
- **Gaps:** the journal interface and its owner (S4-OI-05); format of the "execution record" (S4-OI-06); serialization precision (AMB-09).
- **Classification:** **OD**, **S1**, **S2**, **ENV**. **X**.

### R10. Journal interface (not a Session 4 deliverable by any document; recorded because Session 4 cannot work without it)
- **What the documents say:** D7 requires a "defined journal interface". Architecture line 64 says `goldquant.persistence` "implements the journal interface defined in `core`". Register section 4A lists the interface's elements as engineering detail: append with idempotency key, ordered read, atomic multi-event commit, recovery read, integrity verify; and the atomic groups (net settlement, forced-closure fill with audit record, `FAILED_RUIN_FLOOR` transition, swap accrual, D3 reset and clearance, tzdata version).
- **Gap:** no session defines it, and no session creates `goldquant.persistence` (S4-OI-05).

### R11. Exceptions
`CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError` (catalog names) plus the shared two-sided quote error. Core cannot import the Phase 3B exceptions (Architecture line 58; Contracts 1.2). Hierarchy OPEN (AMB-10, AMB-16). **S1**, **OD**. **X**.

---

## 5. Interfaces, inputs and outputs

### 5.1 Draft interfaces that exist (VERIFIED, Contracts 4.4; Runbook §3.4 names)
```
evaluate_risk_limits(account: Account, adverse_equity: Decimal, profile: BrokerProfile) -> RiskAssessment
process_ruin_liquidation(...)      # named in the Runbook; no signature in any document read
reconstruct_account_state(...)     # named in the Runbook; no signature in any document read
```
The Contracts describe the `evaluate_risk_limits` signature as "a draft shape only". It carries no snapshot, HWM, time or configuration input (S4-OI-11, S4-OI-20). `RiskAssessment` is never defined, and `RiskSnapshot` (Contracts 3.8B) has no stated relationship to it (S4-OI-02, OI-07).

### 5.2 Inputs the blueprint can identify without inventing a contract (ASSUMPTION: listed as needs, not as signatures)
Equity values (Session 2); account state; period snapshots; HWM; configured maximum snapshot age; calendar timezone configuration and tzdata version; current time; quotes (two-sided, with grade and admission metadata); open positions; versioned D2 slippage configuration; run mode; journal access; owner authorization for U-03 (iv) clearance. Each is a requirement, not an approved parameter.

### 5.3 Outputs the documents require
Account status and restriction changes; breach flags; liquidation decisions and `PENDING_EXECUTION` reasons; audit events; journal-ready atomic groups. Shapes are undefined except as listed in the Contracts data models.

---

## 6. State transitions and lifecycle behavior

### 6.1 Account states (VERIFIED, state machine §1, §2)
| From | Trigger | To | Notes |
|---|---|---|---|
| `ACTIVE` | daily ≥ $200, weekly ≥ $400 or drawdown ≥ 15% | `CIRCUIT_BREAKER_HALTED` | close-only; SL/TP and strategy exits kept (OD-2) |
| halted | valid reset or clearing, all other restrictions inactive, state verified and owner-authorized where U-03 (iv) applies | `ACTIVE` | equity recovery alone does not clear |
| `ACTIVE` or halted | Adverse Equity ≤ $8,000 | `LIQUIDATING_RUIN_FLOOR` | entries blocked immediately |
| `LIQUIDATING_RUIN_FLOOR` | restriction active, closing continues | `FAILED_RUIN_FLOOR` | positions without confirmed full execution stay `PENDING_EXECUTION` |
| `FAILED_RUIN_FLOOR` | none | none | permanent |

### 6.2 Position liquidation lifecycle (VERIFIED)
`OPEN` to `PENDING_EXECUTION` on breach (reasons `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, `EXECUTION_UNCERTAIN`) to closed only on confirmed full execution with the result durably recorded; `LIQUIDATED_SIMULATED` in backtests only.

### 6.3 Open lifecycle questions
Names of the states and transitions are not approved (AMB-04). The relation between ADR-001's "immediate" `FAILED_RUIN_FLOOR` and the transient liquidating state is part of that. Evaluation order within one market event is undefined (S4-OI-08). Behavior of S3 triggers for `PENDING_EXECUTION` positions is undefined (S3-OI-20, preserved).

---

## 7. Accounting, risk, execution and audit interactions

| Interaction | Specified | Open |
|---|---|---|
| Equity into breakers | Eq. 12, 13, 15; bases approved | function (S2-OI-02, 11) |
| Intra-bar breakers must not wait for bar close (Architecture Rule 8, VERIFIED) | adverse bar extremes (Eq. 6) | ordering against same-bar stop-first (Rule 7) and across checks (S4-OI-08) |
| Liquidated trade settlement | DEC-4-07 one quantization; P-03 unposted settlement; P-04 correction | functions (S2-OI-05, S2-OI-06); equity basis meanwhile (S4-OI-17) |
| Slippage | modeled path adverse and from D2 configuration (P-16); actual path records only | where the configuration object lives (D2 schema in section 4A, undefined) |
| Alerts | alerts never decide eligibility (OD-11; Architecture applied B1.2, SECOND-HAND) | none for Session 4 |
| Journal | OD-9 durability rules, D7 atomic groups | interface and owner (S4-OI-05) |
| Execution port | "dispatch" and "confirmed execution" terms used by OD-9 and P-08 | interface and evidence shape (S4-OI-06, U-12 evidence format OPEN) |
| Triggers under restriction | SL/TP retained in close-only (OD-2) | S3-OI-20 |

---

## 8. Validation, fail-closed behavior, determinism, precision, replay

### 8.1 Fail-closed table
| Condition | Required behavior | Source |
|---|---|---|
| Period snapshot missing, invalid, too old (> configured maximum), or built from unaccepted data | period `INDETERMINATE`, new entries blocked, nothing substituted | OD-3, P1, P-05 |
| Snapshot age configuration missing, invalid or unusable | fail closed, no code default | P-05 |
| Journal cannot durably commit `LIQUIDATION_INTENT` | no dispatch, `PENDING_EXECUTION` with `JOURNAL_UNAVAILABLE` | OD-9 addendum, P-08 |
| Confirmed execution but result not durably recorded | not marked closed, not redispatched (`EXECUTION_UNCERTAIN`) | P-08 |
| No executable two-sided quote | `PENDING_EXECUTION`, no fabricated fill | ADR-001 §2.1, D8-B |
| Missing Ask for a short liquidation; bid-only data | fail closed | U-08 |
| Missing D2 slippage value (simulated path) | fail closed | P-16 |
| Duplicate event ID with different payload; sequence gap; corruption | integrity failure, fail closed | OD-9 |
| Journal durability cannot be guaranteed | no durable-commit-dependent action proceeds | OD-9 |
| Uncertain position, fill or data-integrity state | entries stay disabled until verified and owner-authorized | U-03 (iv), SECOND-HAND |
| Timezone configuration or tzdata invalid | fail closed | D10, P-05 context |
| Reset requested in `FAILED_RUIN_FLOOR` | no effect | D3, `TC-RUIN-005` |
| Unresolvable swap at forced closure | marker recorded, settlement unposted, no zero | P-03 |
| Wrong type or non-`Decimal` numeric | typed error (RECOMMENDATION, as in earlier drafts) | Contracts 1.2 |

### 8.2 Decimal precision
VERIFIED: all money and prices are `Decimal`; no `float`; equity is not quantized; only the single net settlement is quantized (DEC-4-07). OPEN: the drawdown ratio is a division, and exact-boundary comparisons (`≥ 0.150`, loss ≥ 200.00, equity ≤ 8000.00) depend on the Decimal context (OI-06, S2-OI-08). Whether a ratio or a cross-multiplied comparison is used is not specified (S4-OI-10).

### 8.3 Determinism and replay
VERIFIED: D1 ordering is stated to give "identical execution logs across repeated replays"; recovery replays the journal deterministically (D7, OD-9). Simulated tickets and identifiers derive from run ID, position ID and sequence (P-07, OD-10). RECOMMENDATION: no clock, randomness or ambient state inside core logic; time and configuration arrive as inputs. OPEN: run ID source (S4-OI-16), time source (S4-OI-20), evaluation order (S4-OI-08), concurrency (S4-OI-12).

### 8.4 Auditability
Every liquidation attempt, exact timestamp, quote availability, outcome and failure reason is recorded (ADR-001 §2.1 item 6). Confirmed closures carry the ADR-001 §3 categories. The audit-record field list is undecided (AMB-13). The reset, clearance and resulting eligibility are journaled (D3).

---

## 9. Failure, recovery, containment and rollback

- **Failure containment (VERIFIED principle):** the default failure outcome is prohibition of new entries and `PENDING_EXECUTION`, never a fabricated close.
- **Recovery (VERIFIED, state machine §6):** replay journal; assert lockout before any feed starts; re-evaluate pending positions; never redispatch uncertain executions; duplicate-closure guard. Reset deferral applies during recovery.
- **Rollback of the code (RECOMMENDATION):** all new Session 4 files sit under `src/goldquant/core/` and `tests/`. Rolling back is deleting them. No frozen or existing file is edited, so nothing else reverts. If Session 1 to 3 files must change to fit Session 4, that is a separate authorization.
- **Rollback of runtime state (OBSERVATION, not decided):** the journal is append-only (D7). Financial state is never "rolled back"; corrections are posted as separate visible adjustments (P-04). A defect in a released liquidation component cannot be undone by deleting code once events are journaled. Containment for that case is not specified in any document read.
- **Isolation (RECOMMENDATION):** risk and liquidation logic perform no I/O. All durable effects pass through the journal interface that core does not implement.

---

## 10. Open issues

### 10.1 Carried forward unchanged (status unchanged; none resolved, merged, downgraded or closed)
- **AMB-01 to AMB-18** (`PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`): all OPEN.
- **OI-01 to OI-11** (Session 1 draft §12.2): all OPEN.
- **S2-OI-01 to S2-OI-16** (Session 2 draft §12.2): all OPEN.
- **S3-OI-01 to S3-OI-20** (Session 3 draft §10.2): all OPEN. In particular unchanged: **S3-OI-01** (adverse bar evaluator session-assignment conflict between the frozen design baseline and the Runbook/Traceability Matrix); **S3-OI-15** (execution price when a trigger fires); **S3-OI-19** (Session 2 and Session 3 ordering).
- **A16** deferred. **E-01 to E-06** outstanding (E-07 verified). **DEC-4-06** NOT AUTHORIZED. **G2, G4, G5** not met or satisfied.
- Other existing OPEN items named in earlier drafts, not re-verified: `TC-LIQ-007` (no supported expected value); interpreter and installation decision; the 19 proposed tests; route for new golden vectors; the stale D14 section 4 statement; `TC-SIZ-004` and `TC-FEE-008` BLOCKED.

Relevance to Session 4 (planning note only; ranks nothing and changes no status):
| ID | Relevance to Session 4 |
|---|---|
| AMB-01, 14, 15, 18 | gates, drafts not approved, dependency graph, G5 |
| AMB-02 | reference hygiene (E-01 and E-02 mean different things in two documents) |
| AMB-03 | `Trade` split affects the settlement record of a liquidated trade |
| AMB-04 | **state names**: central to R1, `TC-RUIN-002/003`, `TC-REC-001` |
| AMB-05 | provenance of every approved decision used here |
| AMB-06, 07 | swap schedule: affects swap on liquidated trades |
| AMB-08 | test count and the gate pass criterion |
| AMB-09 | **equity serialization precision**: `TC-REC-005` |
| AMB-10, 16 | exception hierarchy: `CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError` |
| AMB-11 | "Total Equity" wording in `TC-RUIN-001..003` against the approved Adverse Equity basis (A16 not applied) |
| AMB-12, 17 | tick size, currency wording: indirect |
| AMB-13 | **audit fields**: `TC-LIQ-009`, `TC-REC-003` |
| OI-01, 02, 03, 05, 09 | low |
| OI-04 | mapping of `CanonicalTick` and `CanonicalBar` to core objects: grades and admission metadata (S4-OI-09) |
| OI-06 | **Decimal context** (section 8.2) **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-07 | `RiskSnapshot` and `AccountingEntry` have no session assignment: bears on R2, R3, R8 **[I-3 (approved for recording, 30 November 2026): Session 2's posting output and `AccountingEntry` are separate types; Session 2 owns the domain definition and accounting semantics of `AccountingEntry`; the separate persistence session owns mapping it to journal events and persistence and does not define the type; `RiskSnapshot` is assigned to Session 4 only if distinct from `RiskAssessment`, and that reconciliation is unresolved and OPEN (S4-OI-02). R1-D6a applies; no field, default, identifier, schema or storage detail is authorized. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. `OI-07` stays OPEN.]** |
| OI-08 | `AuditEvent.details` mutability: tamper-evidence |
| OI-10 | `liquidation_status` literal set predates A3 |
| OI-11 | timestamp type range versus `Tick` invariant: reset and ordering |
| S2-OI-02, 05, 06, 11, 12 | missing accounting functions Session 4 consumes |
| S2-OI-03 | `TC-ADV-003` tests ruin-floor timing but is assigned to Session 2 |
| S2-OI-07, 08, 13 | closing side, Decimal context, valuation quote freshness |
| S3-OI-01 | adverse bar evaluator session assignment |
| S3-OI-02, 12, 20 | trigger result types and behavior under restriction |
| S3-OI-15 | price at which a trigger executes: relevant to bar-based simulated liquidation |
| S3-OI-18, 19 | stale or duplicate ticks; Session 2 and 3 ordering |

### 10.2 New Session 4 issues (all OPEN, none resolved)
| ID | Issue | Where found |
|---|---|---|
| S4-OI-01 | Module split conflict. The Runbook plans `risk.py` and `liquidation.py`. The frozen baseline plans `risk.py` only. The Traceability Matrix (REQ-21 to REQ-23), the state machine and Architecture line 58 place liquidation in `core.risk`. The Runbook names two test modules and none for liquidation. No document is selected here. | Runbook 3.4; baseline 484 to 487; Traceability; state machine header; Architecture 58 |
| S4-OI-02 | Only `evaluate_risk_limits` has a draft signature. `process_ruin_liquidation` and `reconstruct_account_state` have none. `RiskAssessment` is undefined and its relation to `RiskSnapshot` is not stated. | Runbook 3.4; Contracts 3.8B, 4.4 **[I-3, 30 November 2026: reconciliation of `RiskSnapshot` and `RiskAssessment` attempted and unresolved from existing evidence; see `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. The other signatures are untouched.]** |
| S4-OI-03 | Requirements without a named function, field or test: snapshot capture and validation; `INDETERMINATE` handling; reset and clearing; HWM maintenance and persistence; idempotency guard; serialization; multi-breach audit event (section 2.4). | state machine; Math Spec; catalog section 4 |
| S4-OI-04 | `submit_order()` appears only in the state machine and the catalog (`TC-RUIN-004`). No core interface defines it, and Contracts 1.2 excludes order-matching loops from core. Which component enforces the entry gate and how `CircuitBreakerHaltError` and `AccountTerminalStateError` are raised is undefined. `is_trading_prohibited()` appears only as an invariant. | state machine 4.1; catalog `TC-RSK-004`, `TC-RUIN-004`; Contracts 1.2, 3.7 |
| S4-OI-05 | Journal interface and persistence have no session. D7 requires an interface; Architecture line 64 says it is "defined in `core`"; register 4A lists its elements as engineering detail. No source directory for `goldquant.persistence` or `goldquant.adapters` was observed. `TC-REC-001..004`, `TC-REC-006` and proposed `TC-DUR` need journal behavior, and `TC-REC-003` mentions "file tampering". The Runbook's two test modules and 6 to 8 hour estimate do not obviously cover this. | Architecture 64; register D7, 4A; catalog Category 14; repository listing |
| S4-OI-06 | No interface for dispatching a liquidation command or for receiving "confirmed full execution". The format of trusted execution evidence is OPEN (register §7, U-12). In Phase 4 the evidence is "the journal-committed execution record matched to its intent ID" (P-08, SECOND-HAND), but that record's shape is undefined. | OD-9; P-08; U-12; state machine 4.1, 6.1 |
| S4-OI-07 | `INDETERMINATE` (period), the liquidating state and the `PENDING_EXECUTION` reasons have no enum or field. Contracts `AccountStatus` has three values. Representation is separate from naming (AMB-04, OI-10). | Contracts 3.5, 3.7; state machine 1.1; Math Spec Eq. 15 |
| S4-OI-08 | Evaluation order within one market event is undefined: HWM update, snapshot capture, breaker checks, ruin floor, SL/TP triggers, pending retries, resets. Precedence when several conditions hold on one tick or bar is not stated. Architecture Rule 8 (never wait for bar close) and Rule 7 (stop first) both apply. Replay determinism depends on it. | Architecture Rules 7, 8; state machine 4.1; Math Spec |
| S4-OI-09 | The snapshot acceptance rule needs dataset admission, fidelity grade (GOLD or SILVER) and evidence grade A. Core `Tick` and `Bar` carry none of these. Whether acceptance is decided in core or by an adapter that does not exist is undefined. | Math Spec Eq. 15; Contracts 3.2, 3.3; OI-04 |
| S4-OI-10 | Boundary comparison semantics are undefined: loss ≥ 200.00, drawdown ≥ 0.150 and equity ≤ 8000.00 involve Decimal division and exact-boundary equality, and depend on the context (OI-06, S2-OI-08). Whether the drawdown test divides or cross-multiplies is not stated. | catalog `TC-RSK-002`, `TC-RSK-006`, `TC-RUIN-002`; Math Spec Eq. 14 **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| S4-OI-11 | The source of thresholds and configuration is undefined: 2%, 4%, 15%, $8,000, $10,000 reference, maximum snapshot age (explicit configuration, no code default), calendar timezone, reset time, D2 slippage configuration. `evaluate_risk_limits` receives `account`, `adverse_equity` and `profile` only, and `BrokerProfile` has no such fields. Whether the fixed program values are code constants or configuration is not stated. The D2 and D10 configuration schemas are only listed as "can be prepared" (register 4A). | Contracts 3.1, 4.4; P-05; register 4A |
| S4-OI-12 | No concurrency or ownership model. Contracts 1.2 allows "state-controlled" models through "deterministic mutator functions" and also says components are "stateless". Which component owns live `Account` state, snapshots and HWM, whether there is a single writer, and how duplicate or re-entrant breach signals (`TC-LIQ-010`) or concurrent journal commits are handled is not stated in any document read. | Contracts 1.2, 4; catalog `TC-LIQ-010` |
| S4-OI-13 | Pricing of a simulated liquidation from a bar extreme. U-08a gives the rule (trigger bar extreme plus separate slippage), but the only proposed fill function takes a `Tick`. Building a synthetic quote from a bar value would be an invented quote unless approved. Who selects the "trigger bar" is undefined. Related to S3-OI-15 and S2-OI-07 (both preserved). | register U-08a; Contracts 4.1; state machine 4.1 |
| S4-OI-14 | No run-mode input (backtest, paper, actual) to choose between `LIQUIDATED_SIMULATED`, `PENDING_EXECUTION` on bar-only paper data and recorded actual execution. | register U-08; state machine 4.1; proposed `TC-SIM-001` |
| S4-OI-15 | The U-03 (iv) rule needs verification and owner authorization before an uncertain state clears. How an authorization reaches core and how it is recorded is undefined. (U-03 read second-hand through the state machine.) | state machine 1.1, 3.1, 6.1 |
| S4-OI-16 | No run ID exists in any core model, yet identifiers for liquidation sequence, intents, simulated tickets and journal events derive from run ID, position ID and sequence (P-07, OD-10). | Contracts 3.5, 3.8; OD-10 |
| S4-OI-17 | Equity basis for a forced-closed trade whose final settlement is unposted (P-03). Whether the realized loss counts in Balance, provisional realized P&L or neither while unposted, and how the ruin floor and breakers see it, is not approved. The Math Spec marks the "equity must not treat unresolved swap as zero" line as a drafting clarification only. | Math Spec Eq. 9; P-03 |
| S4-OI-18 | Stale or inconsistent test wording: `TC-RSK-005` says "for rest of week" (the state machine says the "remainder of the calendar trading week" wording is superseded by OD-5/OD-6/P-10); `TC-RSK-008` requires a "multi-breach audit event" with no schema; `TC-LIQ-005` requires closure "on the first tick" while backtest data may be bars only; `TC-RUIN-001..003` use "Total Equity" (AMB-11 existing). | catalog Categories 11 to 13; state machine 3.2 |
| S4-OI-19 | Test placement: the Runbook lists `test_risk.py` and `fault_injection/test_ruin_floor.py`. Liquidation tests (`TC-LIQ`), recovery tests (`TC-REC`) and proposed `TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM` have no stated file. `tests/fault_injection/` already holds an existing governance fault-injection test file (`test_governance_fault_injection.py`). | Runbook 3.4; repository listing |
| S4-OI-20 | Core has no clock, and reset boundaries, snapshot age and recovery need "now". The source of time, the IANA timezone configuration and the tzdata version recording (D10) are undefined as inputs. Windows tzdata is an environment prerequisite (D10; interpreter state second-hand through the Session 1 draft). | D10, OD-6, P-05, P-10 |

---

## 11. Test mapping (Runbook Session 4 acceptance list)

No test was run and no expected financial value is invented. Fixture status: the fixture sheet classifies **REC** and **REG** groups; it excludes **RSK, RUIN and LIQ** (its section 12). For those rows the status below is **this blueprint's reading of the catalog text**, not a fixture-sheet classification, and uses the plain words "inputs stated" or "inputs not stated". "Stated" means the catalog gives the expected behavior; it does not mean the test is approved.

| Test | Component and requirement | Fixture and status | Upstream dependency | Governing decision or spec | Blockers |
|---|---|---|---|---|---|
| `TC-RSK-001` | R2 daily breaker; REQ-18 | loss 199.50 stated; equity inputs and snapshot not stated | S2 equity, R3 snapshot | OD-3, P1, P-05 | numeric inputs; S4-OI-09, 10, 11 |
| `TC-RSK-002` | R2, R1 | loss 200.00 stated; equity inputs not stated | S2 equity | OD-3, OD-2 | same; AMB-04 |
| `TC-RSK-003` | R2, R1 | loss 205.00 stated; inputs not stated | S2 equity | OD-3 | same |
| `TC-RSK-004` | R6 entry gate | no numbers needed | S1 `Account` | state machine 4.1 | S4-OI-04; AMB-10 |
| `TC-RSK-005` | R2 weekly breaker; REQ-19 | loss 400.00 stated; wording stale | S2 equity, R3 | OD-3, OD-5, P-10 | S4-OI-18; inputs not stated |
| `TC-RSK-006` | R2, R5; REQ-20 | 15.0% decline stated; HWM value and equity not stated | S2 equity | U-14, U-13, U-01 | numeric inputs; S4-OI-10 |
| `TC-RSK-007` | R4 reset | scenario, no values | R3, config | D3, D10, U-03 | S4-OI-15, 20; AMB-04 |
| `TC-RSK-008` | R2, R8 | no values | S2 equity | OD-3 | S4-OI-18 (audit event schema) |
| `TC-RUIN-001` | R2; REQ-14 | equity 8,000.01 stated; inputs to reach it not stated | S2 Adverse Equity | U-15, P-02 | AMB-11 (wording); numeric inputs |
| `TC-RUIN-002` | R2, R1 | equity 8,000.00 stated; inputs not stated | S2 | U-15, ADR-001 | AMB-04; S4-OI-10 |
| `TC-RUIN-003` | R2, R1, R7 | equity 7,950.00 stated; inputs not stated | S2 | U-15, D8-B | AMB-04 |
| `TC-RUIN-004` | R6 | no numbers | S1 | state machine 4.1 | S4-OI-04 |
| `TC-RUIN-005` | R4 | no numbers | R3 config | D3, ADR-001 §4 | S4-OI-20 |
| `TC-RUIN-006` | R1, serialization | no numbers | S1 | D7 | AMB-09; S4-OI-05 |
| `TC-LIQ-001` | R7 long | prices not stated | S2 fill pricing (modeled path only) | ADR-001, D2, D8-B | S2-OI-07; S4-OI-13, 14 |
| `TC-LIQ-002` | R7 short | prices not stated | S2 | same | same |
| `TC-LIQ-003` | R7 pending | no numbers | S1 | ADR-001 §2.1, P-08 | AMB-04 |
| `TC-LIQ-004` | R7 retry, D8-B | no numbers | S2 settlement | ADR-001 §2.1 | S4-OI-06 |
| `TC-LIQ-005` | R7 timing | no numbers | S3 or engine | ADR-001 | S4-OI-18 |
| `TC-LIQ-006` | R7 D1 ordering (tie on timestamp) | three positions, values not stated | S1 | D1 | none beyond S1 and fixtures |
| `TC-LIQ-007` | R7 settlement below $8,000 | **no supported expected value** (the earlier 7,965.20 is withdrawn) | S2 settlement | ADR-001 §4, REQ-24 | stated inputs; S2-OI-05; existing OPEN item |
| `TC-LIQ-008` | R8 attempt audit | no numbers | S1 | ADR-001 §2.1 item 6 | AMB-13 |
| `TC-LIQ-009` | R8 closure audit | no numbers | S2 | ADR-001 §3 | AMB-13 (field list) |
| `TC-LIQ-010` | R7 idempotency | no numbers | journal | OD-9 | S4-OI-05, 12 |
| `TC-REC-001` | R9 | INCOMPLETE (state wording, fixture sheet) | journal | OD-9, D7 | AMB-04; S4-OI-05 |
| `TC-REC-002` | R9 | COMPLETE (fixture sheet) | journal | P-08 | S4-OI-05 |
| `TC-REC-003` | R8, R9 | INCOMPLETE (tamper method not stated) | journal | OD-9 | AMB-10; S4-OI-05 |
| `TC-REC-004` | R9 | INCOMPLETE (no numbers) | S2 balance, journal | OD-9 | S4-OI-05 |
| `TC-REC-005` | R9, serialization | INCOMPLETE (precision OPEN) | S1 | D7 | AMB-09 |
| `TC-REC-006` | R9 | INCOMPLETE (no numbers) | S2 balance, journal | D7 | S4-OI-05 |

**Proposed tests the Runbook ties to Session 4 (all NOT APPROVED):** `TC-SNP-001..003` (R3), `TC-RST-001..003` (R4, P-10 DST rules), `TC-DUR-001..004` (R7, R9, journal), `TC-SIM-001` (R7, U-08c and P-06). Their text is in catalog section 4. They depend on the journal (S4-OI-05), configuration (S4-OI-11, 20) and run mode (S4-OI-14).

**Fixture-sheet tally for REC (from its own labels, not results):** 1 complete (REC-002), 5 incomplete. RSK, RUIN and LIQ: not classified by the sheet. Zero tests have been executed or passed.

### 11.1 Missing coverage (all NOT APPROVED; no expected financial values invented)
Where the answer follows from an approved rule the owner or reviewer should state it.

**Boundary:** loss one unit below, at and above 200.00 and 400.00; drawdown just below, at and above 15%; equity one unit above, at and below 8,000.00; snapshot age at, just below and just above the configured maximum; boundary exactly at a skipped and a repeated local time; simultaneous daily and weekly boundaries; two positions with identical `entry_timestamp_ns` and identical `position_id` prefix; drawdown with HWM exactly equal to current equity; zero open positions; a single position of minimum volume.
**Failure and invalid input:** missing, malformed, wrong-type or zero snapshot age; invalid timezone; missing tzdata; missing or negative D2 slippage; `float`, NaN or infinity for every numeric input; missing Ask on a short; bid-only data; journal unavailable at intent commit; journal failure after confirmed execution; duplicate event ID with a different payload; sequence gap; truncated journal record; unknown event type; reset requested in each state; clearing with drawdown active; clearing with an uncertain position.
**Recovery:** restart in each of the four states; restart with mixed `PENDING_EXECUTION` reasons; restart with `EXECUTION_UNCERTAIN` positions (never redispatched); restart during reset deferral; restart with an unposted settlement (P-03) and its later A7 correction; restart after a partial journal group; repeated restart yields the same state.
**Concurrency (no document addresses it; scenarios only):** duplicate breach signals arriving back to back; a breach signal during a pending retry; a quote arriving during intent commit; two writers on the same journal; re-entrant evaluation during liquidation. Expected results depend on S4-OI-12.
**Determinism and replay:** same inputs and context give identical status, liquidation order and audit events; replaying a recorded event stream rebuilds the same account state; result independent of evaluation order only where S4-OI-08 says so; ambient Decimal context changes do not change outcomes (OI-06); identifiers reproducible from run ID, position ID and sequence.
**Regression:** static check that Session 4 modules import only the standard library, use no `float`, and perform no I/O; security scan passes on the new files; frozen Phase 1 to 3B suites pass before and after (separate test authorization); frozen files unchanged by hash; Session 2 and 3 outputs unaffected; `LIQUIDATED_SIMULATED` never counted in actual-execution metrics; `FAILED_RUIN_FLOOR` never leaves terminal under any reset, restart or recovery path; `TC-REG-001..004` at the Gate 4 review.

---

## 12. Implementation sequence (every step blocked by DEC-4-06)

Nothing below may start without DEC-4-06, a written scope naming files and interpreter, Sessions 1 to 3 authorized, implemented and verified (their own evidence), and the owner decisions noted. A failed checkpoint stops the sequence. The relative order of Sessions 2 and 3 is undecided (S3-OI-19) and is not decided here.

**Designable now (design text only):** state machine and transitions; D1 ordering; P-08 reason handling; threshold logic over supplied values; recovery order; validation tables; coverage lists.
**Blocked:** liquidation settlement and posting (S2-OI-05, S2-OI-06, S4-OI-17); simulated pricing (S4-OI-13, S3-OI-15); journal and recovery (S4-OI-05); entry gate (S4-OI-04); dispatch and confirmation (S4-OI-06); snapshots and reset inputs (S4-OI-09, 11, 20); every exception (AMB-10).

| Step | Work | Needs before it | Checkpoint (evidence) | Containment and rollback |
|---|---|---|---|---|
| 0 | Preconditions: DEC-4-06 with scope, interpreter, tzdata decision and files named; Sessions 1 to 3 verified; owner answers on S4-OI-01, 02, 04 to 09, 11 to 16, 20 and on S4-OI-05 scope (persistence) | owner | written authorization; list of resolved items | nothing created yet |
| 1 | Baseline: record hashes of frozen files; run frozen suites (separate test authorization) | step 0 | stored run log (interpreter path, Python version, tool versions, tzdata version, time) | stop on failure; nothing to roll back |
| 2 | Decimal context rule, exceptions, status and reason enums confirmed in Session 1 modules | OI-06, AMB-10, AMB-04, S4-OI-07 | rule recorded; types constructible | only Session 1 files under Session 1 rules |
| 3 | R0 and R1: types and state machine over supplied values | step 2; S4-OI-01, 02 | `TC-RSK-004`, `TC-RUIN-004/005` (fixtures permitting) | new files only; delete on failure |
| 4 | R2 `evaluate_risk_limits` and R5 HWM | step 3; S2 equity; S4-OI-10, 11 | `TC-RSK-001..003`, `005`, `006`, `TC-RUIN-001..003` (numeric inputs needed) | `risk.py` only |
| 5 | R3 snapshots and R4 reset | steps 3 and 4; S4-OI-09, 15, 20; tzdata | proposed `TC-SNP`, `TC-RST`, `TC-RSK-007` once approved | `risk.py` only; stays fail-closed without inputs |
| 6 | R6 entry gate | S4-OI-04 | `TC-RSK-004`, `TC-RUIN-004` | in whichever module the owner assigns |
| 7 | R7 liquidation: ordering, pending reasons, intent gate, then settlement | S2 settlement; S4-OI-05, 06, 13, 14, 17 | `TC-LIQ-001..010` (fixtures permitting); `TC-LIQ-007` stays unsupported | liquidation code only; no I/O |
| 8 | R8 audit and R9 recovery | journal interface (S4-OI-05); AMB-13, AMB-09 | `TC-REC-001..006`, proposed `TC-DUR` once approved | no journal writes inside core |
| 9 | Session 4 verification | all above | all owner-approved Session 4 tests pass with a stored run log; import and `float` guard; security scan; frozen hashes unchanged; frozen suites show no regression; completion report stating what was not verified | |

**Integration checkpoints:** after step 4 (equity values from Session 2 drive breakers), after step 7 (settlement of a liquidated trade reconciles with Session 2), after step 8 (replay of a journal rebuilds the same state). Phase 5 engine integration and Phase 12 broker evidence are outside Session 4.
**Failure containment and rollback:** see section 9. All code rollback is deletion of new files. Journal contents are not rolled back.

---

## 13. Acceptance criteria and required evidence (future, none satisfied now)
1. A written owner authorization naming Session 4, the interpreter, tzdata handling, the permitted files and the resolved items from section 10.2.
2. Sessions 1 to 3 verified first, each with its own evidence.
3. Only the planned files were created; no frozen file, baseline file or dependency file changed (hash comparison).
4. Session 4 modules import only the standard library, use no `float`, and perform no I/O (static check output).
5. All Session 4 tests the owner approved pass, with a stored run log (interpreter path, Python version, tool versions, tzdata version, time). No test is reported passed without one.
6. `TC-LIQ-007` is reported as unsupported until stated inputs exist. Tests needing numeric inputs are reported with their input source.
7. `FAILED_RUIN_FLOOR` demonstrably never leaves terminal under reset, restart and recovery paths.
8. `LIQUIDATED_SIMULATED` is demonstrably never presented as actual execution and excluded from actual-execution metrics.
9. Proposed tests (`TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM`, section 11.1) are reported as approved or not approved. None counts as passed before approval.
10. The security scan and frozen Phase 1 to 3B suites show no regression (separate test authorization).
11. Every open item in section 10 is either closed by a recorded owner decision or listed as still open in the completion report.
12. A completion report that states what was not verified.

---

## 14. Blockers and prerequisites
- **Absolute:** DEC-4-06 NOT AUTHORIZED. G2, G4 and G5 not satisfied (as recorded in the Session 1 draft). A16 remains deferred. E-01 to E-06 outstanding.
- **Upstream:** Sessions 1, 2 and 3 are drafts with many open interfaces (section 3).
- **Owner decisions for a complete Session 4 design:** S4-OI-01, 02, 04 to 09, 11 to 17, 20; AMB-04, AMB-09, AMB-10, AMB-13, AMB-16; OI-06, OI-07; the D2 and D10 configuration schemas.
- **Scope decisions outside Session 4:** which session defines the journal interface and builds `goldquant.persistence` and `goldquant.adapters` (S4-OI-05).
- **Evidence:** E-04 and E-02 for swap and Point on liquidated trades (indirect); the trusted execution evidence format (register §7, U-12). Session 4 policy logic needs none of E-01 to E-06 directly.
- **Environment:** an interpreter with pytest and tzdata for non-UTC behavior; no selection is made here.
- **Tests:** several Session 4 fixtures lack numeric inputs (section 11). Values need owner or reviewer sign-off. None is invented here.

---

## 15. What this document does not do
It does not authorize or begin implementation, create source or test files, run tests, install anything, change the environment, run Git commands, apply A16, authorize DEC-4-06, resolve or close any OPEN item, change any gate, edit any frozen artifact, design baseline or D14 addendum, or reorganize any canonical document. It does not invent a financial formula, requirement, fixture value, broker value, interface contract, decision approval or expected result, and it does not adopt a recommendation from the Session 1, 2 or 3 drafts. Where a design choice is needed and no approved decision makes it, the choice is left open and named.
