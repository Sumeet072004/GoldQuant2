# GoldQuant v2.0 — Master Project Roadmap

## 1. Project Lifecycle & Phased Execution

GoldQuant v2.0 is executed across **fourteen sequential, gate-governed phases**. Each phase represents an isolated milestone with clear entry criteria, specific technical deliverables, and a mandatory Phase Test Gate requiring explicit Project Owner sign-off typed in ChatGPT before subsequent work begins.

```mermaid
flowchart TD
    P1["Phase 1: Environment, Repository & Security Baseline\n[FROZEN - phase-1-frozen]"] --> P2["Phase 2: Charter, Architecture, Permissions & Governance\n[CURRENT ACTIVE PHASE]"]
    P2 --> P3["Phase 3: Data Engine: Synthetic Testing & Real-Data Audit"]
    P3 --> P4["Phase 4: Accounting, Position Sizing & Risk Controls"]
    P4 --> P5["Phase 5: Deterministic Backtest Engine"]
    P5 --> P6["Phase 6: Statistical Validation & Test Gates"]
    P6 --> P7["Phase 7: Read-Only Dashboard"]
    P7 --> P8["Phase 8: First Strategy P01"]
    P8 --> P9["Phase 9: Additional Strategies, One at a Time"]
    P9 --> P10["Phase 10: Strategy Selection & Protected Holdout Validation"]
    P10 --> P11["Phase 11: Python Paper Trading"]
    P11 --> P12["Phase 12: Separate Exness MT5 Demo Integration\n[LIVE TRADING EXCLUDED]"]
    P12 --> P13["Phase 13: Portfolio Simulation"]
    P13 --> P14["Phase 14: Operations, Recovery Drills & VPS Readiness"]
```

---

## 2. Complete 14-Phase Specifications

### Phase 1: Environment, Repository and Security Baseline
- **Status**: COMPLETE & FROZEN (`phase-1-frozen`, commit `483add6`).
- **Scope & Deliverables**: Clean workspace initialization (`C:\GoldQuant2`), Python 3.12.3 virtual environment (`.venv`), directory structure, `.gitignore`, `.env.example`, initial `DEPENDENCIES.md` (pip 24.0, zero app packages), baseline setup tests.
- **Exit Verification**: 7 setup tests passed; SHA-256 baseline verified; backup matched across local and cloud copies; owner approved.

### Phase 2: Charter, Architecture, Permissions and Governance
- **Status**: CURRENT ACTIVE PHASE.
- **Scope & Deliverables**: Formal governance and architectural documentation in `docs/`: Project Charter, Architecture, Permissions, Data Governance, Security Standard, Threat Model, Test Gate Standard, 14-Phase Roadmap, Strategy Spec Template, Experiment Registry Spec, Project State, Decisions Template.
- **Exit Verification**: Full test suite verifying document structure, locked decisions, accounting invariants, zero secret leakage, Phase 1 regression, SHA-256 manifest, Test Gate report submitted for owner review and approval typed in ChatGPT.

### Phase 3: Data Engine: Synthetic-Data Testing and Real-Data Audit
- **Prerequisites**: Phase 2 approval.
- **Scope & Deliverables**: `goldquant.data` package. Synthetic market data generator for edge-case testing. Offline ingestion and validation of owner-imported historical data for `XAUUSDm` (timeframes: M3, M5, M15, H1, H4, D1). The research engine operates 100% offline with zero automated outbound network requests. Cryptographic SHA-256 manifest generator. Monotonic timestamp validation. Bar aggregation with bar-close indexing. Future work items: programmatic M3 aggregation from M1/tick data, comparative audit of Exness data sources, and broker profile ingestion.
- **Exit Verification**: Deterministic bar construction tests; checksum integrity checks; gap handling and invalid tick filter tests; fail-closed behavior on corrupted files.

### Phase 4: Accounting, Position Sizing and Risk Controls
- **Prerequisites**: Phase 3 approval.
- **Scope & Deliverables**: `goldquant.core` package. Domain primitives: Tick, Bar, Order, Position, Trade, Account. Strict accounting engine: Buys at Ask + slippage, Sells at Bid - slippage, spread in fills, separate commission and swap deduction per broker convention, Long stops trigger on Bid, Short stops trigger on Ask. Same-bar stop/target ambiguity resolved conservatively (stop first). Floating equity evaluated at adverse bar extremes (Bid low for Long, Ask high for Short). Position sizing: floor volume to broker step, reject trade if minimum permitted volume exceeds the $100 risk budget. Ruin floor ($8,000) permanently marks status `FAILED_RUIN_FLOOR`. One unified sizing function shared by research and execution.
- **Exit Verification**: Mathematical precision tests; fill price verification under variable spreads; adverse bar extreme equity tests; minimum lot budget rejection tests.

### Phase 5: Deterministic Backtest Engine
- **Prerequisites**: Phase 4 approval.
- **Scope & Deliverables**: `goldquant.engine` package. Discrete event simulation engine. Priority event queue (ticks, bars, order requests, fills, cancellations). Order state machine. Portfolio state tracker. Integrated circuit breakers (2% daily loss limit, 4% weekly loss limit, 15% max drawdown, $8,000 ruin floor).
- **Exit Verification**: Zero wall-clock dependence tests; identical replay hash across multiple runs; circuit breaker trigger tests; ruin floor immediate halt test (`FAILED_RUIN_FLOOR`).

### Phase 6: Statistical Validation and Test Gates
- **Prerequisites**: Phase 5 approval.
- **Scope & Deliverables**: `goldquant.validation` package. Statistical hypothesis testing suite. Overfit detection algorithms (Deflated Sharpe Ratio, White's Reality Check, Combinatorial Purged Cross-Validation). Monte Carlo permutation tests with fixed deterministic seeds. Parameter sensitivity and slippage degradation audits.
- **Exit Verification**: Statistical test correctness on synthetic known datasets; fail-closed rejection of overfitted strategies.

### Phase 7: Read-Only Dashboard
- **Prerequisites**: Phase 6 approval.
- **Scope & Deliverables**: `dashboard` and `goldquant.api`. Private-network-only, localhost-bound (127.0.0.1) monitoring interface. Read-only visualization of equity curves, drawdown, active positions, experiment ledger records, and circuit breaker status. Strictly zero order placement, zero trading controls, zero risk modification endpoints.
- **Exit Verification**: Security penetration and bind tests (127.0.0.1 only); API read-only invariant tests; zero write methods.

### Phase 8: First Strategy P01
- **Prerequisites**: Phase 7 approval.
- **Scope & Deliverables**: Implementation of initial baseline strategy P01 for `XAUUSDm` (strictly following owner-approved declarative specification). Fixed parameter set; no optimization; deterministic signal generation; strict adherence to locked risk limits.
- **Exit Verification**: Lookahead bias checks; signal invariance tests; multi-timeframe alignment verification; zero parameter tuning after viewing results.

### Phase 9: Additional Strategies, One at a Time
- **Prerequisites**: Phase 8 approval.
- **Scope & Deliverables**: Sequential implementation of additional quantitative strategies, one strategy at a time. Each strategy requires an independent declarative specification, versioning, and isolated experiment run. No simultaneous batch fitting; permanent retention of all runs.
- **Exit Verification**: Strategy spec compliance; test gate execution per strategy; zero post-hoc parameter adjustment.

### Phase 10: Strategy Selection and Protected Holdout Validation
- **Prerequisites**: Phase 9 approval.
- **Scope & Deliverables**: Formal multi-strategy selection based on out-of-sample statistical metrics. Controlled, owner-supervised transfer and release of the protected holdout dataset (which remains **physically off the GoldQuant2 PC until this phase**). Single-pass evaluation on holdout data.
- **Exit Verification**: 100% bit-exact match against golden vectors; holdout evaluation executed exactly once without parameter adjustment; fail-closed rejection on performance degradation.

### Phase 11: Python Paper Trading
- **Prerequisites**: Phase 10 approval.
- **Scope & Deliverables**: `goldquant.paper` package. Forward feed simulation using a stepped local historical replay stream as the default compliant architecture (zero external network connections and zero broker connections), or an owner-approved read-only live market feed exception authorized via formal ADR. Virtual account matching identical to research engine. Daily/weekly circuit breaker live monitoring; automated Telegram alerts. Strictly zero broker connection and zero order execution.
- **Exit Verification**: Forward paper simulation runs continuously without state drift or memory leaks; automated circuit breaker verification.

### Phase 12: Separate Exness MT5 Demo Integration
- **Prerequisites**: Phase 11 approval.
- **Scope & Deliverables**: `goldquant.execution` package. Secure bridge to MetaTrader 5 on a **new, separate Exness demo account**. Exact account and symbol allowlists (`XAUUSDm` only). Health monitoring, heartbeat watchdog, and emergency disconnect protocol.
- **Strict Boundaries**: **Live trading is permanently excluded.** Existing GoldQuant project and its $2,000 B2 demo account must **never be reused, connected to, or affected**.
- **Exit Verification**: Demo order execution matches simulation fills within statistical slippage tolerances; emergency disconnect protocol verification.

### Phase 13: Portfolio Simulation
- **Prerequisites**: Phase 12 approval.
- **Scope & Deliverables**: Multi-strategy portfolio allocation engine. Aggregate portfolio risk management, cross-strategy capital allocation, portfolio-level drawdown constraints, and correlation monitoring.
- **Exit Verification**: Portfolio capital conservation tests; aggregate risk limit compliance; stress-testing against historical high-volatility events.

### Phase 14: Operations, Backup Restoration, Failure Drills, Security Review and VPS Readiness
- **Prerequisites**: Phase 13 approval.
- **Scope & Deliverables**: Operational hardening. Cold-start backup restoration drill from Tier 1 (local) and Tier 2 (isolated cloud) backups. Comprehensive failure injection drills (stale quotes, network drop, account mismatch, process death). Independent end-to-end security audit. VPS environment specification and deployment readiness checklist.
- **Exit Verification**: 100% clean restoration from backup in an isolated temporary environment; all disaster drills pass fail-closed; final owner sign-off in ChatGPT.
