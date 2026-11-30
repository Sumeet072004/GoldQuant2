# Phase 4 Session 1 Execution Blueprint

**DRAFT — NOT OWNER-APPROVED.** Date: 30 November 2026. Engineering preparation and planning only.

**This document is not an implementation authorization, not a readiness approval and not owner acceptance. DEC-4-06 remains NOT AUTHORIZED.** No source file, test file, package or environment setting is created or changed by it. Every statement below that is not an approved decision is labelled as a recommendation, an observation or an OPEN item. Nothing here closes, downgrades or resolves an existing OPEN issue.

**Gate state at the time of writing (from the tracker, unchanged):** G1 MET. G2 NOT MET (A16 deferred). G3 MET. G4 NOT MET (E-01 to E-06 outstanding, E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED.

---

## 1. Baseline established

### 1.1 Precedence used
1. `docs/PHASE4_DECISION_REGISTER.md` is the policy source (stated in the Contracts, Runbook and closure register).
2. The D14 addendum (`PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md`, rows A1 to A15) governs over the frozen design baseline where they differ. A16 is deferred and not applied.
3. `docs/ARCHITECTURE.md` (module table, Rules 12 and 13) governs module boundaries.
4. The Phase 4 drafts (Contracts, Math Specification, State Machine, Runbook, Test Catalog) are DRAFT and "NOT OWNER APPROVED" (AMB-14). Where a draft conflicts with an approved decision, the approved decision is used and the conflict is listed in section 12.

### 1.2 Sources read (hashes are the first 16 hex digits at the time of reading)
| File | Hash |
|---|---|
| `docs/PHASE4_DECISION_REGISTER.md` | `691ab7e346b08903` |
| `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | `f09c9d7893780f7b` |
| `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | `9aea6f54d3dd9b9c` |
| `docs/PHASE4_SESSION1_STAGED_AUTHORIZATION_PACKAGE.md` | `541bc7a6abdea262` |
| `docs/PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` | `1269fa9d49b08b39` |
| `docs/PHASE4_FINAL_ENGINEERING_ACCEPTANCE_GATE.md` | `b4af6b7fe17476b6` |
| `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` | `6f5667a29c941481` |
| `docs/PHASE4_TEST_FIXTURE_SHEET.md` | `5cb4bcfd9507aaac` |
| `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md` | `5280736e8aab67a7` |
| `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (frozen baseline) | `a6c66be77c37eeb6` |
| `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` (frozen) | `2a66eb63e3925b0a` |
| `docs/ARCHITECTURE.md` | `e75fbd117775dd87` |
| `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` | `11f8988d244e8e18` |
| `docs/PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` | `643eb26a206d9b3b` |
| `src/goldquant/data/decimal_contract.py` (frozen, read-only) | `cf99a84ee68cde3c` |
| `src/goldquant/data/model.py` (frozen, read-only) | `37fa8a4f88989607` |
| `src/goldquant/data/exceptions.py` (frozen, read-only) | `123583e6f112d079` |
| `src/goldquant/data/__init__.py` (frozen, read-only) | `172cc7bf0c442529` |

Not all files were read in full. The Contracts, Runbook, Test Catalog, Gate, Tracker and Fixture Sheet were read in full earlier in this engagement. The Math Specification, State Machine and the register were read by section and search. The frozen data modules were read by head, class list and the relevant functions only.

### 1.3 Facts observed in the repository (read-only)
- `src/goldquant/core/` exists and is empty (no `__init__.py`). `src/goldquant/` itself has no `__init__.py` (namespace package). `src/goldquant/data/` has an `__init__.py`. Tests reach `src` through `tests/conftest.py` (adds `src` to `sys.path`).
- `tests/unit/test_project_setup.py` only requires that the directories exist. `tests/unit/core/` does not exist.
- `tests/security/test_security_governance.py` scans every `.py` file under `src/` and `tests/` for the text patterns `import requests`, `from requests`, `import urllib.request`, `import socket`, `from socket`, `httpx`, `websocket`, `aiohttp` and similar. New files, including comments and strings, must not contain those patterns.
- The frozen Phase 3B code uses `@dataclass(frozen=True, slots=True)` (seen on `CanonicalTick`), strict `type(x) is T` checks, an error base class with stable codes (`GQE-nnn`), and a canonical decimal grammar (no trailing zeros, no positive exponent, scale ≤ 5, at most 11 digits, price in (0, 100000]).
- Frozen `CanonicalTick` fields: `symbol, dataset_id, epoch_ns, bid, ask, bid_volume (int), ask_volume (int), flags, fidelity_grade`. Frozen `CanonicalBar` fields: `symbol, timeframe (str), dataset_id, start_epoch_ns, end_epoch_ns, availability_epoch_ns, bid/ask OHLC (Decimal), volume (int), tick_count, gap_prior, fidelity_grade, structural_completeness, source_completeness`.

---

## 2. Session 1 objective and boundaries

**Objective (Runbook 3.1, unchanged):** implement immutable domain models, custom exceptions and the broker-profile schema for `goldquant.core`, when and if the owner authorizes it.

**In scope (Runbook 3.1):** `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, `BrokerProfile`, `ExecutionPrice`, `LiquidationEvent`, `AuditEvent`, plus the exceptions they need. Invariants: price bounds (0, 100000], volume bounds and step, immutability, standard library only. Planned files: `src/goldquant/core/__init__.py`, `exceptions.py`, `models.py`; `tests/unit/core/test_models.py`, `test_broker_profile.py`.

**Out of scope for Session 1 (by the Runbook and approved decisions):**
- Accounting formulas, fill pricing, P&L, swap accrual, commission accrual (Session 2).
- Position sizing and trigger evaluation (Session 3).
- Risk circuit breakers, ruin floor, liquidation, recovery, period snapshots, resets (Session 4).
- The journal and SQLite persistence (D7, new `goldquant.persistence`, not Session 1).
- Conversion of Phase 3B data to core objects (D15, new `goldquant.adapters`, not Session 1).
- Event queues, replay, matching (Phase 5).
- Broker connections (Phase 12).
- Any hardcoded broker value (Architecture Rules 12 and 13, register U-10.9).

**Hard preconditions (none is met today):** DEC-4-06; an interpreter able to run the tests (environment draft, OPEN); gates G1 to G5 as the tracker defines them. Planning continues without them.

---

## 3. Components, responsibilities and governing decisions

Classification codes used in this section and in section 6:
**FS** fully specified and independently designable; **PS** partially specified; **BD** blocked by an owner decision; **BE** blocked by external evidence; **BV** blocked by an environment prerequisite; **X** blocked by DEC-4-06. Every component is **X** for code. The code letters below describe the design status only.

### C0. Package scaffolding
- **Responsibility:** make `goldquant.core` an importable package and `tests/unit/core` a test package.
- **Files:** `src/goldquant/core/__init__.py` (planned in Runbook 3.1); `tests/unit/core/__init__.py` (recommendation, matching the other test directories, which have an `__init__.py`).
- **Governing decisions:** P-09 (layout approved, B1.1 applied, no module created).
- **Design status:** FS. Detail open: what the package exports (OI-09).

### C1. Exception module (`core/exceptions.py`)
- **Responsibility:** typed errors for every validation failure. All failures must be typed and must propagate (fail closed).
- **Known names:** `BrokerProfileValidationError`, `InvalidTwoSidedQuoteError` (Contracts); `InvalidSpreadError`, `InvalidPriceBoundsError`, `BarStructureError`, `VolumeQuantizationError`, `VolumeOutOfBoundsError`, `UnsupportedCurrencyError`, `FieldTypeError`, `DecimalNonCanonicalError` (catalog, Session 1 tests); others belong to later sessions (`InvalidSlippageError`, `InvalidStopDistanceError`, `InvalidStopLossDirectionError`, `MissingBrokerSpecificationError`, `CircuitBreakerHaltError`, `AccountTerminalStateError`, `AuditIntegrityError`).
- **Constraint (settled):** core may not import `goldquant.data` (Architecture line 58; Contracts 1.2), so the Phase 3B exception classes cannot be reused by import.
- **Governing decisions:** D15 (boundary), Architecture module table.
- **Design status:** **BD** for the hierarchy and base classes (AMB-10, AMB-16). Not invented here. Observation only: the frozen data package uses a single base class with stable codes. Whether core follows that pattern is for the owner.

### C2. Numeric primitives and validators
- **Responsibility:** reject `float`, `bool` used as int, NaN and infinity; enforce Decimal type; price domain (0, 100000]; volume step; timestamp type and range (non-negative `int`, ≤ 2^63−1).
- **Governing decisions:** Contracts 1.2 invariant 3 (no `float`, Decimal for price, volume and money), Contracts section 2 (type table); DEC-4-07 (no quantization of intermediates, quantize once at final ledger posting, not Session 1).
- **Design status:** **PS.** Open: whether core re-implements the canonical text grammar (no trailing zeros, no positive exponent) or leaves it to the adapter boundary (OI-05); the Decimal context precision implied by "full available precision" (OI-06); the exact volume bounds source (OI-01).
- **Note:** `TC-DEC-005` to `007` expect `Decimal("2650.123")` for a canonical string, and `DecimalNonCanonicalError` for `"2650.1230"` and `"2.65E+3"`. Where that parsing function lives (core or adapter) is not stated (OI-05).

### C3. `Tick`
- **Fields (Contracts 3.2):** `timestamp_ns:int, symbol:str, bid:Decimal, ask:Decimal, volume:Decimal, flags:int`. Invariants: `timestamp_ns > 0`; `0 < bid <= 100000`; `0 < ask <= 100000`; `ask >= bid`; `volume >= 0`. Frozen.
- **Governing decisions:** DEC-3B-16 (two-sided truth), D2, D15.
- **Failure behavior:** each violation raises a typed error (`InvalidSpreadError`, `InvalidPriceBoundsError`, `FieldTypeError` per the catalog).
- **Design status:** FS for the core model. **PS** for use: the mapping from the frozen `CanonicalTick` (`bid_volume`, `ask_volume` ints; `epoch_ns`) to `core.Tick` (`volume` Decimal, `timestamp_ns`) is not defined (OI-04). The mapping belongs to the adapter module, not Session 1.

### C4. `Bar`
- **Fields (Contracts 3.3):** `timestamp_ns, timeframe_s:int, symbol, open/high/low/close for bid and ask (Decimal), volume:Decimal`. Invariants: OHLC order relations per side; `ask >= bid` for open, high, low, close. Frozen.
- **Governing decisions:** DEC-3B-16, D12 (two-sided OHLC for liquidation), U-08a (trigger-bar extremes).
- **Failure behavior:** `BarStructureError` for structure; `InvalidTwoSidedQuoteError` for a missing ask side (`TC-MOD-007`, `TC-REG-003`).
- **Design status:** FS for the core model. **PS** for mapping from frozen `CanonicalBar` (`timeframe` str vs `timeframe_s` int; `volume` int vs Decimal; `availability_epoch_ns` and fidelity grades absent from core `Bar`) (OI-04). Whether fidelity and evidence grades (D9) travel with a core `Bar` is not stated; U-05 acceptance needs them at run time (Session 4).

### C5. `ExecutionPrice`
- **Fields (Contracts 3.8A):** `quote_price, slippage, fill_price (Decimal), side:OrderSide`.
- **Governing decisions:** D2 (deterministic adverse slippage, explicit price units, never silently zero), U-12 (favorable actual executions are accepted and flagged; modeled slippage stays adverse).
- **Design status:** **PS.** The Contracts state no invariant relating `fill_price` to `quote_price` and `slippage`. Because U-12 allows a verified favorable actual execution, a model-level rule "slippage ≥ 0" cannot be assumed. The non-negativity rule belongs to the modeled path (Equations 1 to 4, Session 2, `TC-PRC-007`). Not decided here.

### C6. `Order` (and enums `OrderSide`, `OrderType`, `OrderReason`, `OrderStatus`)
- **Fields (Contracts 3.4):** `order_id, timestamp_ns, symbol, side, order_type, volume, price, stop_loss, take_profit, reason, status`. Invariants: `volume > 0` and `volume % volume_step == 0`; stop-loss direction relative to `entry_price`.
- **Governing decisions:** Architecture Rules 12 and 13 (lot limits come from the owner-exported profile, never hardcoded); P-07 (deterministic identifiers from run ID, position ID and a per-position sequence number).
- **Design status:** **PS / BD.** Open: the stop-loss invariant refers to `entry_price`, which is not an `Order` field (OI-02); the volume bounds are hardcoded in the Runbook and catalog (0.01, 200.00) while the Architecture forbids hardcoded lot limits and the profile has `min_volume`, `max_volume`, `volume_step` (OI-01). The identifier format for orders is not specified beyond P-07's principle.

### C7. `Position` (and `PositionSide`, `LiquidationStatus`)
- **Fields (Contracts 3.5):** `position_id, symbol, side, volume, entry_timestamp_ns, entry_price, current_stop_loss, current_take_profit, accumulated_swap, accumulated_commission, liquidation_status`; concepts without field names: remaining open volume (exact Decimal), provisional realized P&L (signed, full precision, not a cash posting).
- **Governing decisions:** D8 (partial closes), U-04 Option A and P-07 (provisional accounting, exact remaining volume, completely closed means remaining volume exactly zero, provisional settlement is a derived view), PC-EQUITY, OD-1 (commission accrual), U-10.1 (signed swap), D1 (liquidation order key `entry_timestamp_ns` then `position_id`), D14 addendum A3 (the status literal set adds `LIQUIDATED_SIMULATED`; a `PENDING_EXECUTION` position carries a reason), P-08 (reason names proposed: `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, `EXECUTION_UNCERTAIN`), OD-8 and U-08 (`LIQUIDATED_SIMULATED` backtest only), P-03 (unresolvable swap recorded with an explicit unresolved marker).
- **Design status:** **PS / BD.** Field names for the concepts above are OPEN (Contracts, register U-04); the exact literal set and reason representation depend on the OD-9 state-wording residual (AMB-04). The sign and precision rules for swap, commission and provisional P&L are approved.

### C8. `Trade`
- **Fields (Contracts 3.6):** `trade_id, order_id, position_id, timestamp_ns, symbol, side, volume, price, slippage, commission, swap, realized_pnl, net_realized_pnl, reason_code`.
- **Governing decisions:** DEC-4-07, U-10.1, P-04 (A7 correction posting as a separate visible adjustment), P-03, OD-10 (simulated ticket reference).
- **Design status:** **BD.** The draft mixes fill-level and trade-level data and the split is flagged OPEN (AMB-03, register U-04); a per-fill record never carries its own quantized net (DEC-4-07). The record split and names are not decided.

### C9. `Account` (and `AccountStatus`)
- **Fields (Contracts 3.7):** `account_id, currency, reference_equity, balance, floating_pnl, equity, adverse_equity, margin_used, margin_free, realized_daily_loss, realized_weekly_loss, peak_equity, status`; concepts without field names: provisional realized P&L, signed accrued swap, accrued commission, period-opening snapshots.
- **Governing decisions:** P4 accounting invariant (Economic and Adverse Equity formulas; balance changes only through finally posted settlements), U-13 and U-14 (HWM from Economic Equity, never reset), U-15 (ruin trigger on Adverse Equity), OD-2, OD-3, P1, D3, D10, U-05 and P-05 (snapshot rules; behavior is Session 4).
- **Design status:** **PS / BD.** Session 1 would carry the data shape only; formulas are Session 2 and 4. State names are OPEN (AMB-04). The Contracts field `realized_daily_loss` is marked "[CORRECTED / OPEN]" because the approved measure is `max(0, E_period_open − AdverseEquity_current)`, not a cumulative counter. Equity persistence precision is OPEN (AMB-09).

### C10. `BrokerProfile` and the session schedule
- **Fields (Contracts 3.1):** `symbol, account_currency, profit_currency, margin_currency, contract_size, digits, point, trade_tick_size, tick_value (Optional), min_volume, max_volume, volume_step, spread_mode, profit_calc_mode, commission_per_lot_round_turn, swap_calc_mode, swap_long_points, swap_short_points, triple_swap_day, swap_rollover_summer_utc, swap_rollover_winter_utc, active_swap_rollover_utc (Optional), server_timezone, stops_level_points, freeze_level_points (Optional), session_schedule`.
- **Governing decisions:** Architecture Rules 12 and 13 and register U-10.9 (broker values are schema inputs, never hardcoded), D11 and OD-7 (schedule data is dated, versioned and owner-approved; points method only; no hardcoded weekday multiplier), D14 addendum A2 and A7, P-07 item 4 (commission-bearing fills come only from approved broker or profile schedule data; non-zero commission fails closed unless a schedule entry is supplied), D10 and OD-6 (reset timezone is separate from `server_timezone`).
- **Design status:** the schema and its validation shell are **PS**. Values are **BE** (E-01 tick size and value; E-02 point, digits, volume limits, freeze and stops levels; E-03 symbol string; E-04 swap schedule and rollover; E-05 commission; E-06 freeze level). Open: invariants that depend on unevidenced values (`digits in (2, 3)`, `server_timezone == "GMT+0"`, the rollover invariant, all marked OPEN in the Contracts); the schedule-entry data model (register U-07, U-11); the error type for an unsupported account currency (AMB-16); `SessionInterval` and `is_trading_open()` are used by `TC-PRF-006` to `008` but are not defined in the Contracts (OI-03); the session times conflict across documents (AMB-06).
- **Rule that holds regardless:** no default values for `point`, `trade_tick_size`, `tick_value`, `digits`, rollover times or weekday multipliers inside core. A missing value is an error, not a guess.

### C11. `LiquidationEvent`
- **Fields (Contracts 3.8D):** `event_id, timestamp_ns, position_id, event_type ("ATTEMPT", "EXECUTION"), quote_available, quote_bid, quote_ask, outcome, failure_reason, equity_at_event`.
- **Governing decisions:** ADR-001, D8-B, OD-9 and its durability addendum (a durable `LIQUIDATION_INTENT` precedes dispatch), P-08, OD-10.
- **Design status:** **PS / BD.** The `INTENT` event type and storage representation are OPEN implementation details; the audit-record field list against ADR-001 §3 is undecided (AMB-13). Session 1 would define a data shape only; no dispatch, journal write or retry logic.

### C12. `AuditEvent`
- **Fields (Contracts 3.8E):** `event_id, timestamp_ns, subsystem, event_name, details: dict[str, str]`.
- **Governing decisions:** D7 (journal, unique event IDs, idempotency), OD-9 (integrity rules).
- **Design status:** **PS.** Observation (not a decision): a `dict` stored in a frozen dataclass remains mutable; how to make it immutable is a design choice not made by any approved decision (OI-08).

### C13. Items in the Contracts but not in the Runbook's Session 1 list
`RiskSnapshot` and `AccountingEntry` (Contracts 3.8B and 3.8C). Their session assignment is not stated (OI-07). They are excluded from this blueprint's Session 1 scope until the owner assigns them.

---

## 4. Dependency direction and permitted imports

- **Core imports:** the Python standard library only (`dataclasses`, `decimal`, `typing`, `enum`, `math`, `datetime`, `json`, `uuid`, and similar). **Core imports no `goldquant.*` module** and no third-party package (Architecture module table, line 58: "Standard Library only", prohibited "Any `goldquant.*` module"; Contracts 1.2).
- **Who may import core:** per the Architecture table, `data`, `engine`, `strategies`, `registry`, `paper`, `execution`, `alerts` and `adapters` list `core` among their permitted imports. None does today, because core is empty.
- **Direction inside core (recommendation):** `exceptions` ← primitives/validators ← value models (`Tick`, `Bar`, `ExecutionPrice`) ← `Order`, `Position`, `Trade`, `BrokerProfile` ← `Account` ← `LiquidationEvent`, `AuditEvent`. No cycles. A single `models.py` is planned by the Runbook; a split into several files would be a design change for the owner.
- **Boundary to the data layer:** the data layer is not imported. Conversion from `CanonicalTick` and `CanonicalBar` to core objects is the adapter's job (D15, P-09), outside Session 1. Therefore `TC-REG-001` and `TC-REG-002` cannot be implemented in Session 1.
- **Boundary to persistence:** core defines no I/O and no SQLite access. The journal is a separate module reached through an interface that core does not own (D7).
- **Static guard (proposed, not in the catalog):** a test that scans `core/*.py` for imports outside the standard library, and for `goldquant.` imports. It would need owner approval as an addition to the catalog.

---

## 5. Public interfaces, contracts and cross-cutting rules

### 5.1 Public surface (proposed from the Contracts, nothing implemented)
- Frozen value types for each model above and the enums used by their fields.
- `BrokerProfile.validate()` raising `BrokerProfileValidationError` on any invariant violation (Contracts 3.1 failure behavior).
- Optional `from_dict()` / `to_dict()` helpers for `BrokerProfile`: this is closure-register item A-05, an **improvement proposal that is not approved**. It is listed here as a candidate only.
- Exports from `core/__init__.py`: not specified (OI-09).

### 5.2 Input validation and failure behavior
- Strict type checks; no implicit coercion (a `float` is never converted to `Decimal`; a `bool` is not accepted as an `int`). The Phase 3B code uses `type(x) is T`. Following that pattern in core is a recommendation, not an approved rule.
- Every invariant violation raises a typed error at construction. A partially valid object is never returned.
- Fail closed: a missing, `None` (where not Optional), ambiguous or unsupported value is an error. In particular, no default is substituted for a broker value, a slippage value (D2, P-16) or a schedule entry (D11 A2).

### 5.3 Decimal precision and serialization
- All prices, volumes and money are `decimal.Decimal`; no `float` anywhere in core (Contracts 1.2).
- No intermediate quantization. USD-cent quantization with `ROUND_HALF_EVEN` happens once, at the final net settlement of a completely closed trade (DEC-4-07). That is Session 2 work; `TC-DEC-008` to `010` are proposed for Session 2 (Runbook, not approved).
- Timestamps are UTC nanoseconds as non-negative `int` (Contracts 1.2 and section 2).
- Serialization format for Decimals and its precision rules are **not specified** (AMB-09; `TC-REC-005` is a Session 4 test). Session 1 requires only that no model forces a lossy representation. A recommended format (decimal text, not `float`) is a candidate for owner decision.

### 5.4 Journal and persistence boundaries
- Session 1 models are plain data. They write no journal entry, open no file and make no network call.
- Journal rules that Session 1 models must not contradict (all approved): unique event IDs and idempotency, same ID with a different payload is an integrity failure, no financial action proceeds without a durable commit (D7, OD-9). Their enforcement is outside Session 1.

### 5.5 Error propagation
- Errors are raised and never swallowed or converted into default values. No broad `except` in core. Callers decide handling; core never logs-and-continues over a validation failure.

### 5.6 Logging and audit
- Session 1 requires no logging. The audit shapes (`LiquidationEvent`, `AuditEvent`) are data carriers only.
- No secret, credential or personal data may appear in model fields, error messages or test fixtures. No network import (the repository's security test enforces the text patterns listed in section 1.3).

---

## 6. Dependency and blocker matrix

| Component | Design status | Blocked by owner decision | Blocked by external evidence | Environment | DEC-4-06 |
|---|---|---|---|---|---|
| C0 scaffolding | FS (export list OI-09) | no | no | tests need an interpreter | yes |
| C1 exceptions | BD | hierarchy and names (AMB-10), currency error type (AMB-16) | no | tests | yes |
| C2 primitives | PS | canonical-grammar location (OI-05), Decimal context (OI-06), volume-bound source (OI-01) | no | tests | yes |
| C3 `Tick` | FS (mapping PS) | mapping to `CanonicalTick` (OI-04) is adapter-side | no | tests | yes |
| C4 `Bar` | FS (mapping PS) | grade carriage, mapping (OI-04) | no | tests | yes |
| C5 `ExecutionPrice` | PS | slippage invariant scope | no | tests | yes |
| C6 `Order` | PS | `entry_price` invariant (OI-02), volume bounds (OI-01) | no (volume limits come from the profile, E-02) | tests | yes |
| C7 `Position` | PS | field names (U-04), status wording (AMB-04) | no | tests | yes |
| C8 `Trade` | BD | record split (AMB-03) | no | tests | yes |
| C9 `Account` | PS | state names (AMB-04), precision (AMB-09), field names | no | tests | yes |
| C10 `BrokerProfile` | PS | currency error (AMB-16), `SessionInterval` and `is_trading_open` (OI-03), schedule data model (U-07, U-11) | **yes**: E-01, E-02, E-03, E-04, E-05, E-06 for values; schema itself is not | tests; non-UTC time handling needs tzdata (D10) | yes |
| C11 `LiquidationEvent` | PS | audit fields (AMB-13), `INTENT` type | no | tests | yes |
| C12 `AuditEvent` | PS | mutability choice (OI-08) | no | tests | yes |
| C13 `RiskSnapshot`, `AccountingEntry` | unassigned | session assignment (OI-07) | no | tests | yes |

**Independently designable now (no owner decision needed for the design text):** C0, C3, C4. **Designable with the open items kept open:** C2, C5, C6, C7, C9, C10, C11, C12. **Needs an owner decision before the design can be completed:** C1, C8, parts of C6, C7, C9, C10.

---

## 7. Approved decisions used (register references)

DEC-4-07 (rounding, once, one net settlement); D1 (liquidation ordering key); D2 (adverse slippage, explicit units, versioned configuration); D3 (reset and clearing); D7 (journal in a separate layer); D8 and D8-B (partial closes, all-or-nothing liquidation); D9 (fidelity and evidence grades); D10 (IANA reset, tzdata prerequisite); D11 and OD-7 (schedule data, points only); D12 (simulated liquidation); D14 Option A and addendum rows A1 to A15 (A2, A3, A4, A5, A6, A7 relevant); D15 (adapters outside core); P4 accounting invariant; P1 snapshot policy; U-01 and U-13 (HWM); U-04 Option A and P-07 (partial-close and identifier principles); PC-EQUITY; U-05 and P-05 (60-second snapshot age); U-08, U-08a to U-08c (execution semantics, simulated status); U-10.1 (net P&L and signed swap); U-10.9 (broker values are schema inputs); U-12 (favorable actual executions); U-14 and U-15 (HWM and ruin basis); OD-1 (commission accrual); OD-2 (close-only); OD-3 (period loss measure); OD-5 and OD-6 (clearing and calendar defaults); OD-8 and OD-10 (simulated status and ticket reference); OD-9 and its durability addendum, P-08 (pending reasons); OD-11 (alerts do not decide eligibility, via Architecture B1.2); P-03, P-04 (swap marker, correction posting); P-06; P-09 (module placement); P-10; P-16 (slippage configuration, fail closed). Architecture Rules 12 and 13 and the module table (line 58).

Provenance caveat carried with these decisions (AMB-05): many are conversation-approved with no signed artifact.

---

## 8. Test coverage mapping for Session 1

Test statuses come from `docs/PHASE4_TEST_FIXTURE_SHEET.md` (counted on 30 November 2026). No test was run and no expected value was invented here. "Approved behavior" means the catalog states the expected behavior; it does not mean the test is approved.

### 8.1 Runbook acceptance for Session 1 (`TC-MOD-001..010`, `TC-PRF-001..008`, `TC-DEC-001..007`)
| Test group | Component | Approved expected behavior | Fixture completeness (fixture sheet) | Blocked by |
|---|---|---|---|---|
| `TC-MOD-001..007` | C3, C4, C1 | yes (exception type named) | INCOMPLETE: no input values stated | exception names (AMB-10); value choice needs owner or reviewer sign-off |
| `TC-MOD-008` | C6, C2 | yes | COMPLETE (0.015 lots) | `VolumeQuantizationError` name; volume step source (OI-01) |
| `TC-MOD-009` | C6, C2 | yes | INCOMPLETE: exact value not stated | `VolumeOutOfBoundsError` name; bounds source (OI-01) |
| `TC-MOD-010` | C7 | yes | INCOMPLETE: swap value not stated | field naming (OD) |
| `TC-DEC-001` | C2, C3 | yes (`FieldTypeError`) | COMPLETE | exception home (AMB-10); core may not import the Phase 3B type |
| `TC-DEC-002..004` | C3, C4, C8 | yes (`FrozenInstanceError`, a standard-library error) | COMPLETE (assigned value not stated) | `Trade` split for 004 (AMB-03) |
| `TC-DEC-005..007` | C2 | yes | COMPLETE | where canonical parsing lives (OI-05) |
| `TC-PRF-001` | C10 | conditional | uses hypothetical profile values | E-01, E-02, E-03, E-04, E-06 |
| `TC-PRF-002..004` | C10 | yes (`BrokerProfileValidationError`) | partly stated; digits depend on E-02 | E-02 for digits |
| `TC-PRF-005` | C10 | conflict: catalog `UnsupportedCurrencyError` vs Contracts `BrokerProfileValidationError` | `"EUR"` stated | AMB-16 (OPEN) |
| `TC-PRF-006..007` | C10 | hypothetical | session times unevidenced | E-04, AMB-06, OI-03 |
| `TC-PRF-008` | C10 | yes (Saturday closed) | no time inputs needed | OI-03 (`is_trading_open` undefined) |

### 8.2 Other catalogued tests with a Session 1 touchpoint
- `TC-DEC-008..010` (rounding, precision): proposed for Session 2, not approved. Not Session 1.
- `TC-REG-001..003` (Phase 3B integration, bid-only rejection): need the adapter module; not Session 1. `TC-REG-003` also touches `InvalidTwoSidedQuoteError` (C4).
- `TC-REG-004` (Phase 3B suite regression): G3 is MET. It is specified and not marked passed; running it needs separate authorization.
- `TC-REC-005` (Account JSON round trip) and `TC-RUIN-006` (status serialization): Session 4; they depend on the serialization format (AMB-09).

### 8.3 Missing scenarios (proposed, not in the catalog, not approved)
Boundary: price exactly 100000 and just above; price just above zero; `ask == bid`; volume exactly 0.01, 200.00 and just outside; timestamp 0, 1 and 2^63−1. Negative and type: `float`, `bool`, `str`, `None`, NaN and infinity for every numeric field; negative zero. Immutability: assignment to every field of every model; effect on nested mutable values (`AuditEvent.details`). Profile: each invariant at and beyond its boundary; each field missing; a non-zero commission with no schedule entry fails closed (P-07 item 4); rollover value outside the allowed set (open invariant). Structure: `Bar` with ask below bid on each side; mixed-sign cases. Boundary rules: a static import check (section 4) and a `float`-free scan. Equality, hashing and copying of frozen values. Fixtures need reviewer-approved values: none are invented here.

### 8.4 Test infrastructure observations
- New tests would live under `tests/unit/core/` with an `__init__.py`.
- They must pass the repository's security scan (no prohibited network-module text, section 1.3).
- Frozen Phase 1–3B tests must be re-run before and after any future implementation, under a separate test authorization, to show no regression.

---

## 9. Proposed implementation sequence (all steps blocked by DEC-4-06)

Nothing below may start without DEC-4-06 and the owner decisions noted. Each step ends in a checkpoint; a failed checkpoint stops the sequence.

| Step | Work | Needs before it | Checkpoint (evidence to produce) |
|---|---|---|---|
| 0 | Preconditions: DEC-4-06; interpreter decision and, if chosen, the tzdata and pytest prerequisite (environment draft); owner answers on C1 and C8 | owner | written authorization naming scope, interpreter and files |
| 1 | C0 scaffolding: `core/__init__.py`, `tests/unit/core/__init__.py` | step 0 | the frozen suites still pass (separate test authorization); no frozen file changed (hash check) |
| 2 | C1 exceptions | hierarchy decision (AMB-10, AMB-16) | each exception constructible; names match the approved list |
| 3 | C2 primitives and validators | OI-01, OI-05, OI-06 | `TC-DEC-001..007` once fixtures are approved |
| 4 | C3 `Tick`, C4 `Bar`, C5 `ExecutionPrice` | step 3 | `TC-MOD-001..007`, `TC-DEC-002..003` |
| 5 | C6 `Order` | OI-01, OI-02 | `TC-MOD-008..009` |
| 6 | C10 `BrokerProfile` (schema and validation only, no values) | AMB-16, OI-03; values stay evidence-blocked | `TC-PRF-002..005`, `TC-PRF-008`; `TC-PRF-001`, `006`, `007` stay conditional |
| 7 | C7 `Position`, C8 `Trade`, C9 `Account` | field names, AMB-03, AMB-04, AMB-09 | `TC-MOD-010`, `TC-DEC-004` |
| 8 | C11, C12 | AMB-13, OI-08 | shape tests only |
| 9 | Session 1 verification | all above | all Session 1 tests pass; import guard; security scan; no float; frozen hashes unchanged; owner review report |

**Containment and rollback (recommendations):** all new files live only under `src/goldquant/core/` and `tests/unit/core/`. Rollback is deleting those new files; no frozen or existing file is edited, so there is nothing to revert elsewhere. Commit or tag points are the owner's decision and are not part of this plan. No dependency or environment change is part of Session 1 (standard library only).

**What could be implemented independently once DEC-4-06 exists:** C0, C3, C4, and the schema-only parts of C10 and C2 with the open items kept open. **What cannot proceed without owner decisions:** C1 (hierarchy), C8 (record split), the status and state wording in C7 and C9, and the invariants listed under C10.

---

## 10. Acceptance criteria and evidence requirements for a future Session 1 completion

None of these is satisfied now. They describe what would have to be shown:
1. A written owner authorization naming Session 1, the interpreter and the permitted files.
2. Only the planned files were created; no frozen file, baseline file or dependency file changed (hash comparison).
3. Core imports only the standard library (static check output).
4. All Session 1 tests the owner approved pass, with a stored run log that records the interpreter path, Python version, test tool versions and the time (D10 recording rule). No test may be reported passed without such a log.
5. The conditional tests (`TC-PRF-001`, `006`, `007`) are reported as conditional, with the evidence IDs they wait for.
6. The security scan and the frozen Phase 1–3B suites show no regression (separate test authorization).
7. Every open item in section 12 is either closed by a recorded owner decision or listed as still open in the completion report.
8. A completion report that states what was not verified.

---

## 11. Blockers and prerequisites summary

- **Absolute:** DEC-4-06 NOT AUTHORIZED; G2, G4 and G5 not satisfied (tracker).
- **Owner decisions needed for a complete Session 1 design:** exception hierarchy and names (AMB-10), currency error type (AMB-16), `Trade` record split (AMB-03), state and status wording (AMB-04), equity serialization precision (AMB-09), audit-record fields (AMB-13), volume-bound source (OI-01), `Order` stop-loss invariant (OI-02), `SessionInterval` and `is_trading_open` (OI-03), canonical-grammar location (OI-05), Decimal context (OI-06), session assignment of `RiskSnapshot` and `AccountingEntry` (OI-07), `AuditEvent` immutability (OI-08), package exports (OI-09), A16.
- **Evidence for profile values:** E-01 to E-06 (G4). Session 1 needs none of them for the schema; the profile tests that use their values stay conditional.
- **Environment:** an interpreter with pytest (and tzdata for any time-zone behavior). `.venv` lacks both; the system interpreter has both. No selection is made (environment draft).

---

## 12. Open issues retained

### 12.1 Existing issues, kept OPEN and not changed
AMB-01 to AMB-18 in `docs/PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`, and the OPEN items of the register and checklist: A16; E-01 to E-06; `TC-LIQ-007`; the interpreter and installation decision; the 19 proposed tests; the route for new golden vectors; approval status of the engineering drafts (AMB-14). The frozen D14 addendum, section 4 ("A1 and the later full run"), still says the owner has not accepted the 30 November run; the tracker records the acceptance (G3 MET). That frozen text is not edited and is noted as a stale statement that stays open.

### 12.2 New issues found while preparing this blueprint (OPEN, none resolved)
| ID | Issue | Where found |
|---|---|---|
| OI-01 | Volume bounds are written as constants (0.01, 200.00, step 0.01) in the Runbook and catalog, while Architecture Rule 13 forbids hardcoded lot limits and the profile carries `min_volume`, `max_volume`, `volume_step`. The source of truth for model-level bounds is not stated. | Runbook 3.1; Architecture line 114; Contracts 3.1, 3.4 |
| OI-02 | `Order` invariant "for BUY, `stop_loss < entry_price`" refers to `entry_price`, which is not an `Order` field. | Contracts 3.4 |
| OI-03 | `TC-PRF-006` to `008` call `is_trading_open()`; `SessionInterval`, `session_schedule` semantics and `is_trading_open()` are not defined in the Contracts. | Contracts 3.1; catalog Category 2 |
| OI-04 | Mapping between the frozen `CanonicalTick` and `CanonicalBar` and core `Tick` and `Bar` is undefined (`bid_volume`/`ask_volume` ints vs `volume` Decimal; `timeframe` str vs `timeframe_s`; availability time and fidelity grades). | frozen `model.py`; Contracts 3.2, 3.3 |
| OI-05 | Whether core re-implements the Phase 3B canonical decimal grammar (needed by `TC-DEC-005` to `007`) or leaves parsing to the adapter is not stated. Core cannot import the data package. | Contracts 1.2; catalog Category 3 **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-06 | The Decimal context precision behind "full available Decimal precision" is not specified. | catalog `TC-DEC-010`; DEC-4-07 wording **[I-1 (recorded 30 November 2026 under the standing authorization; PARTIAL): explicit local Decimal context, never the caller's; reject binary floats; trap InvalidOperation, DivisionByZero and Overflow; do not globally trap Inexact or Rounded; no rounding before risk-threshold comparisons; volume sizing rounds down to the volume step; **the precision number is NOT decided** (19 significant digits is a lower bound for one product only); no new decimal grammar invented. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. `OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` stay OPEN.]** |
| OI-07 | `RiskSnapshot` and `AccountingEntry` appear in the Contracts but not in the Runbook's Session 1 list or any other session list. | Contracts 3.8; Runbook 3.1 to 3.4 **[I-3 (approved for recording, 30 November 2026): Session 2's posting output and `AccountingEntry` are separate types; Session 2 owns the domain definition and accounting semantics of `AccountingEntry`; the separate persistence session owns mapping it to journal events and persistence and does not define the type; `RiskSnapshot` is assigned to Session 4 only if distinct from `RiskAssessment`, and that reconciliation is unresolved and OPEN (S4-OI-02). R1-D6a applies; no field, default, identifier, schema or storage detail is authorized. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. `OI-07` stays OPEN.]** |
| OI-08 | `AuditEvent.details` is a `dict`; a frozen dataclass does not make it immutable. | Contracts 3.8E |
| OI-09 | Package exports and structure details: `src/goldquant/` has no `__init__.py` (namespace package), `core/` has none yet; whether `tests/unit/core/` needs its own `__init__.py` and what `core/__init__.py` exports are not specified. | repository observation; Runbook 3.1 |
| OI-10 | The Contracts' `Position.liquidation_status` literal set (`NONE`, `PENDING_EXECUTION`, `LIQUIDATED`) predates D14 addendum A3 (adds `LIQUIDATED_SIMULATED` and a pending reason). Addendum A3 governs; its reason names are "proposals" under P-08. Final wording is part of AMB-04. | Contracts 3.5; addendum A3; register P-08 |
| OI-11 | The timestamp type allows 0 (Contracts section 2: range [0, 2^63−1]) while the `Tick` invariant requires `timestamp_ns > 0` (Contracts 3.2). Whether other models (`Bar`, `Order`, `Position`, events) follow the type range or the stricter `Tick` rule is not stated. | Contracts section 2, 3.2 |

---

## 13. What this document does not do

It does not authorize or begin implementation, create source or test files, run tests, install anything, change the environment, apply A16, resolve any OPEN item, change any gate, or invent any requirement, fixture value, broker value or expected result. Where a design choice is needed and no approved decision makes it, the choice is left open.
