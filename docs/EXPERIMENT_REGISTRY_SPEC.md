# Immutable Experiment Registry Specification

## 1. Purpose & Core Principles

The Experiment Registry is the central, tamper-evident ledger for all quantitative research conducted within GoldQuant v2.0. In accordance with the scientific method, research results are only valid if every number reported can be independently audited and reproduced bit-for-bit from stored execution state.

### Core Architectural Invariants
1. **One Immutable Experiment Ledger**: A single append-only ledger records all simulation, validation, and paper trading runs.
2. **Permanent Retention of Failed Experiments**: Negative results, flawed hypotheses, and underperforming strategies must never be purged, hidden, or overwritten. They provide critical defense against publication bias and survivorship bias.
3. **No Tuning After Seeing Results**: Backtest results are treated as fixed observational outcomes. Adjusting parameters in response to results invalidates the experiment.
4. **Complete Traceability**: Every reported metric (Sharpe ratio, Drawdown, Profit Factor) must trace directly back to a cryptographically verified Run ID in the ledger.
5. **Deterministic Replay Guarantee**: Given a Run ID, the system must checkout the exact Git commit, load the exact dataset hash, apply the recorded parameter set, and reproduce the identical trade log.

---

## 2. Experiment Record Schema

Every experiment recorded in the registry must conform to the following relational/document schema:

| Field Name | Type | Description | Invariance / Constraint |
|---|---|---|---|
| `run_id` | UUIDv4 | Unique identifier for the experiment run | Globally unique, immutable primary key |
| `timestamp_utc` | ISO 8601 String | UTC timestamp when the experiment began | Monotonically recorded |
| `strategy_id` | String | Formal strategy identifier (e.g., `STRAT-XAU-001`) | Must exist in strategy registry |
| `strategy_version` | String | SemVer strategy version (e.g., `v1.0.0`) | Explicit versioning |
| `git_commit_sha` | String (40 hex) | Full Git commit SHA of the codebase at run time | Must correspond to a clean commit |
| `dataset_id` | String | Identifier of the input dataset | E.g., `XAUUSDm_M5_2024_IS` |
| `dataset_sha256` | String (64 hex) | Cryptographic SHA-256 hash of input data file | Verifies raw data integrity |
| `broker_profile_id` | String | Identifier of owner-exported broker profile | E.g., `EXNESS_REAL_XAUUSDm_2026_11` |
| `broker_profile_sha256` | String (64 hex) | Cryptographic SHA-256 hash of broker profile | Verifies broker specification integrity |
| `engine_version` | String | Version string of the deterministic engine | Core simulation version |
| `parameters_json` | JSON String | Complete dictionary of strategy parameters | Exact parameters used |
| `parameters_sha256` | String (64 hex) | SHA-256 hash of canonicalized JSON parameters | Fast parameter identity verification |
| `execution_status` | Enum | Final status of the run | `COMPLETED`, `FAILED_RUIN_FLOOR`, `HALTED_CIRCUIT_BREAKER`, `REJECTED_VALIDATION`, `HALTED_STALE_QUOTES`, `HALTED_ACCOUNT_MISMATCH`, `HALTED_CONNECTION_LOST`, `HALTED_RECONCILIATION_MISMATCH` |
| `total_trades` | Integer | Total count of closed round-turn trades | Exact integer |
| `net_profit_usd` | Decimal (2 dp) | Net realized profit/loss in USD | Exact fixed-decimal currency |
| `max_drawdown_usd` | Decimal (2 dp) | Peak-to-valley drawdown in USD | Must not exceed $1,500.00 |
| `max_drawdown_pct` | Decimal (4 dp) | Peak-to-valley drawdown as a percentage | Must not exceed 15.0000% |
| `final_equity_usd` | Decimal (2 dp) | Final balance plus equity | Must remain > $8,000.00 |
| `ruin_floor_breached` | Boolean | Flag indicating if equity hit $8,000.00 | If true, status is `FAILED_RUIN_FLOOR` |
| `daily_loss_breaches` | Integer | Number of days daily 2% limit was triggered | Circuit breaker count |
| `weekly_loss_breaches` | Integer | Number of weeks weekly 4% limit was triggered | Circuit breaker count |
| `sharpe_ratio` | Decimal (4 dp) | Annualized Sharpe ratio | Traceable calculation |
| `sortino_ratio` | Decimal (4 dp) | Annualized Sortino ratio | Traceable calculation |
| `profit_factor` | Decimal (4 dp) | Gross Profits / Gross Losses | Exact ratio |
| `win_rate` | Decimal (4 dp) | Winning trades / Total trades | Percentage [0.0000, 1.0000] |
| `total_commission_usd` | Decimal (2 dp) | Total broker commissions deducted | Exact fixed-decimal |
| `total_swap_usd` | Decimal (2 dp) | Total overnight financing charged | Exact fixed-decimal |
| `total_slippage_usd` | Decimal (2 dp) | Total realized slippage penalty | Exact fixed-decimal |
| `trades_artifact_sha256` | String (64 hex) | SHA-256 hash of detailed trade log artifact | Links to full trade-by-trade log |
| `equity_artifact_sha256` | String (64 hex) | SHA-256 hash of time-series equity curve | Links to high-resolution equity curve |

---

## 3. Storage Architecture & Immutability Enforcement

```mermaid
flowchart TD
    Run[Simulation Run Execution] --> Checksum[Compute Run & Artifact Checksums]
    Checksum --> AppendDB[(Append-Only SQLite Ledger\ngoldquant/registry/ledger.db)]
    Checksum --> WriteJSONL[Audit Trail JSONL\ngoldquant/registry/audit.jsonl]
    Checksum --> StoreArtifacts[Compressed Artifact Store\ngoldquant/registry/artifacts/]

    AppendDB -.->|Read Only Queries| Reporting[Reports & Dashboards]
    WriteJSONL -.->|SHA-256 Manifest Verification| SecurityAudit[Integrity Verification]
```

### 3.1 Dual-Storage Format
1. **Relational Ledger (`ledger.db`)**: An append-only SQLite database used for high-speed indexing, filtering, and cross-experiment queries.
2. **Flat Audit Stream (`audit.jsonl`)**: An append-only, line-delimited JSON log where each line represents a signed experiment record. This file acts as a disaster-recovery ledger that can rebuild `ledger.db` from scratch.
3. **Artifact Directory (`artifacts/`)**: Stores detailed trade logs (CSV/Parquet) and equity curves for every run, indexed by `run_id`.

### 3.2 Immutability Rules
- The registry API (`goldquant.registry`) exposes only `record_experiment()` and read-only query methods (`get_run()`, `list_runs()`).
- Database `UPDATE` and `DELETE` operations are strictly prohibited and disabled at the connection/trigger level.
- Attempts to overwrite or delete existing records cause an immediate `LedgerIntegrityError` and halt the system.

---

## 4. Run Audit & Reproduction Workflow

To verify any reported quantitative result:

1. **Query**: Retrieve record by `run_id`.
2. **Codebase Checkout**: Verify working tree matches `git_commit_sha`.
3. **Input Verification**: Recalculate SHA-256 on market data file and confirm match with `dataset_sha256`. Confirm broker profile matches `broker_profile_sha256`.
4. **Replay Execution**: Execute deterministic engine with recorded `parameters_json`.
5. **Output Verification**: Compare generated trade log and equity curve SHA-256 hashes against `trades_artifact_sha256` and `equity_artifact_sha256`.
6. **Pass Criteria**: All outputs and performance metrics must match 100% bit-for-bit.
