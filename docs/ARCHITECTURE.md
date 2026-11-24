# GoldQuant v2.0 — System Architecture Specification

## 1. Architectural Vision & Core Principles

GoldQuant v2.0 is designed as a modular, deterministic, and strictly decoupled quantitative trading research system. The architecture guarantees that the same execution logic, accounting models, and risk rules govern every stage of the lifecycle—from historical tick/bar simulation to forward paper trading.

### Core Architectural Axioms
1. **Determinism by Design**: Given the same input dataset, broker profile, and strategy parameters, the simulation engine must produce byte-for-byte identical trade logs, equity curves, and metrics.
2. **Unidirectional Dependency Layering**: High-level modules may depend on lower-level modules; lower-level modules must have zero knowledge of higher-level modules. Circular dependencies are strictly forbidden.
3. **One Shared Engine**: A single deterministic engine (`goldquant.engine`) powers research simulation and paper execution.
4. **Single Source of Accounting Truth**: Execution fills, slippage, spread, commission, and swap calculations follow one unified convention across the entire codebase.
5. **Fail-Closed Execution**: Any invariant violation, missing parameter, or unverified data hash causes the system to immediately halt.

---

## 2. Repository Modular Structure

The codebase is organized into isolated packages under `src/goldquant/`:

```
C:\GoldQuant2\
├── .env.example                     # Environment template (names only)
├── .gitignore                       # Repository exclusion rules
├── requirements.txt                 # Approved dependency baseline
├── configs/                         # Versioned configuration profiles
├── docs/                            # Architectural, governance & gate specifications
├── scripts/                         # Operational automation and verification scripts
├── logs/                            # Ephemeral runtime logs (git-ignored)
├── backups/                         # Local verified backups (git-ignored)
├── dashboard/                       # Read-only private UI interface
├── tests/                           # Formal multi-tiered test suite
│   ├── unit/                        # Isolated unit tests
│   ├── golden_vectors/              # Deterministic reference verification
│   ├── regression/                  # Full backward regression tests
│   ├── fault_injection/             # Chaos & fail-closed behavior tests
│   ├── security/                    # Secret scanning & boundary tests
│   └── property/                    # Hypothesis-based property tests
└── src/
    └── goldquant/
        ├── core/                    # Domain models, primitives, accounting rules
        ├── data/                    # Ingestion, validation, caching & holdout isolation
        ├── engine/                  # Deterministic matching & accounting engine
        ├── strategies/              # Declarative strategy specifications & signals
        ├── validation/              # Statistical sanity, overfit audits, gate checks
        ├── registry/                # Immutable experiment ledger & run metadata
        ├── paper/                   # Simulated forward trading engine
        ├── execution/               # MT5/MQL5 gateway (Phase 12 only)
        ├── api/                     # Local read-only internal monitoring API
        └── alerts/                  # Hard risk circuit breakers & emergency alerts
```

---

## 3. Module Responsibilities & Boundaries

| Module | Core Responsibility | Permitted Imports | Prohibited Imports |
|---|---|---|---|
| `goldquant.core` | Domain primitives (Ticks, Bars, Orders, Positions, Trade, Account), fixed accounting rules, sizing primitives | Standard Library only | Any `goldquant.*` module |
| `goldquant.data` | Offline ingestion of owner-imported historical data, SHA-256 verification, validation, bar building, holdout isolation | `core`, Standard Library | `engine`, `strategies`, `execution` (automated network downloads prohibited) |
| `goldquant.engine` | Deterministic simulation, event queue, order matching, accounting application | `core`, Standard Library | `strategies`, `execution`, `paper`, `dashboard` |
| `goldquant.strategies` | Declarative strategy logic, signal generation, parameter schemas | `core`, Standard Library | `engine`, `execution`, `paper`, `dashboard` |
| `goldquant.validation` | Golden vectors, statistical tests, overfit detection, gate checks | `core`, `engine`, `strategies`, `data` | `execution`, `paper`, `dashboard` |
| `goldquant.registry` | Immutable experiment ledger, run metadata tracking, metric persistence | `core`, Standard Library | `execution`, `strategies` |
| `goldquant.paper` | Forward paper trading via stepped local historical replay stream (default) or owner-approved live feed, virtual account | `core`, `engine`, `data`, `alerts` | `execution` (direct broker calls; no broker connection before Phase 12) |
| `goldquant.execution` | MT5/MQL5 bridge (Phase 12 only), order translation, connection health | `core`, `alerts` | Direct strategy logic |
| `goldquant.alerts` | Telegram alerts, ruin floor shutdown, hard limit breakers | `core`, Standard Library | `strategies`, `engine` |
| `goldquant.api` | Local read-only REST/IPC interface for monitoring | `core`, `registry` | Write methods to engine/execution |
| `dashboard` | Read-only local dashboard UI (private network only) | API consumers only | Direct database writes, broker access |

---

## 4. Architecture Accounting Convention

To eliminate execution divergence between simulation and real-world trading, the system enforces the following **exact accounting rules** across all phases:

```mermaid
flowchart LR
    Order[Order Placement] --> CheckSide{Order Side?}

    CheckSide -->|BUY| BuyFill[Fill Price = Ask + Slippage]
    CheckSide -->|SELL| SellFill[Fill Price = Bid - Slippage]

    BuyFill --> SpreadInFill[Spread is Included in Fill]
    SellFill --> SpreadInFill

    SpreadInFill --> Fees[Deduct Commission & Swap Separately]
    Fees --> MonitorStop{Monitor Stops}

    MonitorStop -->|Long Stop Loss| TriggerBid[Triggers on BID Price]
    MonitorStop -->|Short Stop Loss| TriggerAsk[Triggers on ASK Price]
```

### 4.1 Exact Execution & Accounting Rules

The system documents and enforces these fourteen exact rules across all research, validation, and paper simulation:

1. **Buy Fills at Ask + Slippage**: Long entry and short cover orders execute strictly at `Ask + Slippage`.
2. **Sell Fills at Bid - Slippage**: Short entry and long exit orders execute strictly at `Bid - Slippage`.
3. **Spread Included in Fills**: Spread is naturally accounted for in the difference between Bid and Ask; synthetic zero-spread or midpoint fills are strictly prohibited.
4. **Separation of Fees & Swap Accrual**: Commission and swap must each be charged exactly once according to the broker's verified charging convention. Broker commissions are charged separately and accounted for exactly once per trade round-turn. Overnight swaps apply strictly per the broker's rollover schedule and must never be double-counted or mixed into gross fill prices.
5. **Long Stops Trigger on Bid**: Stop-loss and stop-limit triggers for Long positions monitor and trigger strictly on the **Bid** price.
6. **Short Stops Trigger on Ask**: Stop-loss and stop-limit triggers for Short positions monitor and trigger strictly on the **Ask** price.
7. **Conservative Same-Bar Stop/Target Resolution (Stop First)**: If both stop-loss and take-profit price levels are penetrated within the same bar, the engine resolves ambiguity conservatively: **stop loss triggers first**.
8. **Floating Equity Evaluated at Adverse Bar Extremes**: Floating equity and intra-bar drawdown must be evaluated at adverse bar extremes:
   - For Long positions: evaluated at the **adverse Bid low** (`Low_bid`).
   - For Short positions: evaluated at the **adverse Ask high** (`High_ask`).
   Intra-bar circuit breakers and ruin floor evaluations must never wait for bar close if an adverse extreme breaches a limit.
9. **Volume Floored to Broker Volume Step**: Calculated position sizes are floored to the broker's verified `LotStep` (`Lot = Floor(RawLot / LotStep) * LotStep`).
10. **Trade Rejection on Minimum Volume Budget Breach**: If the broker's minimum permitted volume (`MinLot`) would result in a dollar risk exceeding the fixed risk budget ($100.00 USD), **the trade is rejected immediately**.
11. **Ruin Floor at $8,000**: Total equity reaching or falling below $8,000.00 USD permanently marks the run `FAILED_RUIN_FLOOR` and terminates all trading operations immediately.
12. **Owner-Exported Broker Profile**: Contract specifications (contract size, tick size, tick value, margin requirement, minimum lot, lot step, swap rates, commission schedule) must originate from an **owner-exported broker profile** from Exness.
13. **Prohibition of Invention**: Engineering agents and developers are strictly forbidden from inventing, assuming, or hardcoding contract sizes, tick values, tick sizes, lot limits, or commission rates.
14. **One Shared Sizing Function**: Exactly one position sizing function must be defined in `goldquant.core` and shared identically across research simulation, validation, paper trading, and future execution.

---

## 5. High-Level Dependency Diagram

```mermaid
graph TD
    subgraph Storage & External Profiles
        DataStore[Immutable Raw Data Store\nSHA-256 Verified]
        BrokerProfile[Owner Broker Profile\nJSON/YAML Export from Exness]
        LedgerStore[Immutable Experiment Ledger\nSQLite / Parquet]
    end

    subgraph Core Domain
        Core[goldquant.core\nDomain Models & Sizing Primitives]
    end

    subgraph Data Layer
        Data[goldquant.data\nIngestion, Partitioning & Synthetic Engine]
    end

    subgraph Simulation & Strategy
        Engine[goldquant.engine\nDeterministic Matching & Accounting]
        Strategies[goldquant.strategies\nDeclarative Logic & Parameter Schema]
        Validation[goldquant.validation\nGolden Vectors & Statistical Audits]
    end

    subgraph State & Registry
        Registry[goldquant.registry\nRun Tracking & Traceability]
        Alerts[goldquant.alerts\nCircuit Breakers & Ruin Alerts]
    end

    subgraph Forward Simulation & Execution
        Paper[goldquant.paper\nForward Virtual Trading Engine]
        Exec[goldquant.execution\nMT5/MQL5 Bridge - Phase 12 Separate Demo]
    end

    subgraph Portfolio & Operations
        Portfolio[goldquant.portfolio\nPhase 13 Multi-Strategy Simulation]
        Ops[goldquant.ops\nPhase 14 Disaster Recovery & VPS Readiness]
    end

    subgraph User Interface
        API[goldquant.api\nLocal Read-Only Service]
        Dashboard[dashboard\nPhase 7 Read-Only UI - 127.0.0.1 Only]
    end

    BrokerProfile --> Core
    DataStore --> Data
    Core --> Data
    Core --> Engine
    Core --> Strategies
    Core --> Alerts

    Data --> Engine
    Strategies --> Engine
    Engine --> Validation
    Engine --> Registry
    Registry --> LedgerStore

    Core --> Paper
    Engine --> Paper
    Alerts --> Paper

    Core --> Exec
    Alerts --> Exec

    Paper --> Portfolio
    Exec --> Portfolio
    Portfolio --> Ops

    Registry --> API
    API --> Dashboard
```

---

## 6. Deterministic Execution & Replay Guarantees

1. **Discrete Event Simulation**: Market ticks and bars are processed in strict chronological order with monotonic timestamp validation.
2. **Deterministic Arithmetic**: Monetary calculations must utilize fixed-precision decimals (`decimal.Decimal` or integer cents/points) to avoid floating-point drift across platforms.
3. **Randomness Control**: Where stochastic processes are used (e.g., Monte Carlo validation in Phase 7), seeds are explicitly fixed, recorded in the experiment metadata, and fully reproducible.
4. **Zero Ambient Dependencies**: Engine execution cannot depend on system clock, ambient environment variables, or asynchronous network calls.

---

## 7. Fail-Closed Safety Mechanisms

The architecture integrates automated circuit breakers directly into the simulation and paper loops:
- **Daily Loss Circuit Breaker**: If realized plus unrealized daily loss reaches 2.0% ($200.00), new order creation is blocked for the rest of the trading day. Counter reset at the session boundary does not automatically authorize trading resumption; if position state, fill status, or data integrity is uncertain, new order generation remains disabled until verified and owner-authorized. Existing-position handling is unresolved pending owner ADR.
- **Weekly Loss Circuit Breaker**: If realized plus unrealized weekly loss reaches 4.0% ($400.00), new order creation is blocked for the rest of the trading week. Counter reset at the calendar boundary does not automatically authorize trading resumption; if position state, fill status, or data integrity is uncertain, new order generation remains disabled until verified and owner-authorized. Existing-position handling is unresolved pending owner ADR.
- **Maximum Drawdown Circuit Breaker**: If peak-to-valley drawdown reaches 15.0% ($1,500.00), strategy execution is paused, new order creation is disabled, and existing-position handling is unresolved pending owner ADR.
- **Ruin Floor Hard Stop**: If total equity drops to or below $8,000.00 USD, all trading is stopped immediately, new order creation is permanently disabled, the run is permanently marked `FAILED_RUIN_FLOOR`, and existing-position handling is governed by the unresolved open-position policy pending owner ADR.

### 7.1 Unresolved Open-Position Handling Policy (Pending Owner Decision)

While the fail-closed response to risk limit breaches and execution anomalies immediately halts **new order generation**, the exact operational handling of **currently open positions** during execution failures and risk breaches remains an unresolved business policy that requires formal Project Owner decision via an Architecture Decision Record (ADR) prior to Phase 4 (Accounting & Risk Controls) or Phase 12 (Execution Bridge).

Specifically, the following operational scenarios require owner resolution:
1. **Ruin Floor and Risk Limit Breaches with Open Positions**: Automated emergency liquidation vs. server-side stop reliance vs. manual owner terminal intervention.
2. **Terminal Disconnection with Open Positions**: Relying on broker server-side stop loss/take profit vs. secondary emergency monitor/watchdog.
3. **Rejected or Partially Filled Emergency Close Orders**: Re-quoting with wider slippage vs. freezing automated actions for manual owner intervention.
4. **Position State Reconciliation Mismatch**: Adopting broker terminal state vs. local ledger state vs. freezing all operations for manual reconciliation.
5. **Unverified Emergency Close Execution**: Resolving unconfirmed close orders without risking duplicate opposing market positions upon reconnection.

**Locked Invariants**:
- In all failure conditions, **new order generation is immediately and unconditionally disabled**.
- **No Automatic Resumption**: Trading and order routing cannot automatically recover or resume while position state or execution status is uncertain.
- **Period Counter Reset Limitation**: A counter reset does not automatically authorize trading resumption; new order generation remains disabled if position state, fill status, or data integrity is uncertain.
- **Spread Normalization Limitation**: Spread normalization alone does not automatically restart execution after a safety halt; resumption requires verified system state and applicable authorization without inventing position-handling policies.
- **Prohibition of Invention**: The Engineering Agent must not invent, assume, or implement position-handling heuristics (such as automated emergency liquidation, server-side stop reliance, or broker-truth adoption) without formal owner approval via an ADR.

---

## 8. Network and Data Flow Architecture

To eliminate contradictions between offline research isolation and data ingestion/paper-trading phases, the architecture strictly classifies all network and data interactions into four categories:

1. **Owner-Downloaded Historical Data Imported Offline (Phases 1–10)**:
   - Historical market data (ticks, M1 bars) is acquired out-of-band by the Project Owner.
   - Files are copied locally into `data/raw/` with immutable filesystem permissions.
   - The engine and scripts operate 100% offline with zero outbound network calls.
2. **Automated External Market-Data Connections (Prohibited by Default)**:
   - Automated outbound network calls are strictly blocked in Phases 1–11.
   - Any external market data connection requires an explicit owner ADR, dependency review, and security audit.
3. **MetaTrader 5 (MT5) Terminal Connections (Phase 12 Only)**:
   - Strictly forbidden in Phases 1–11.
   - Permitted exclusively in Phase 12, restricted to a new, dedicated Exness demo account on `XAUUSDm`.
   - The legacy GoldQuant project and its $2,000 B2 demo account remain strictly isolated.
4. **Broker Order Execution (Phase 12 Demo Only; Live Trading Excluded)**:
   - Live trading is permanently excluded.
   - Demo execution is restricted to Phase 12 under strict symbol and account allowlists.

### 8.1 Compliant Phase 11 Paper-Trading Feed Architecture
- **Baseline Architecture**: Stepped local historical replay stream reading owner-imported offline datasets. Zero network calls, zero broker connections.
- **Exception Path**: An owner-approved read-only live market feed may be authorized only via a formal ADR signed off by the owner in ChatGPT.
