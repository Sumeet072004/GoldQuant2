# GoldQuant v2.0 — Project Charter

## 1. Executive Summary & Mission

GoldQuant v2.0 is a next-generation quantitative research engine and systematic evaluation platform built from first principles for algorithmic trading of Gold (**XAUUSDm**).

The primary mission is to establish a rigorous, mathematically sound, deterministic, and verifiable quant pipeline that eliminates data snooping, lookahead bias, execution divergence, and overfitting. GoldQuant v2.0 treats trading strategies not as speculative guesses, but as falsifiable scientific hypotheses tested under an immutable ledger of experiments and strict risk governance.

GoldQuant v2.0 is an entirely NEW, standalone project located exclusively at:
`C:\GoldQuant2`

---

## 2. Mandatory Project Restrictions

To preserve complete structural integrity and avoid historical contamination:

1. **Workspace Boundary**: Work strictly and exclusively inside `C:\GoldQuant2`.
2. **Absolute Legacy Isolation**: Never modify, import, reuse, or connect to the existing legacy GoldQuant project. The existing $2,000 B2 demo account and its configuration must never be reused, connected to, or affected.
3. **Broker Isolation**: Do not connect to MetaTrader 5 (MT5) or any external broker during research and validation phases (Phases 1 through 11). MT5/MQL5 demo execution is strictly reserved for Phase 12 on a **new, separate Exness demo account**.
4. **Zero Trading Operations**: Do not place live or simulated broker orders or perform live trading operations.
5. **No Market Data Downloads**: Do not download live or unverified market data outside approved, owner-verified ingestion procedures.
6. **No Premature Strategies**: Do not create strategy implementations or backtests prior to the formal architecture, data, and engine validation phases.
7. **Dependency Freezing**: Do not install, update, or add dependencies without explicit, documented owner approval.
8. **Holdout Partition Protection**: Holdout data must remain **physically off the GoldQuant2 PC until Phase 10**. Do not download, copy, mount, inspect, or access holdout data.
9. **Zero Secret Storage**: Do not create actual credentials or modify `.env` with live values.
10. **No Invention of Parameters**: Never invent owner decisions, broker specifications, strategy parameters, or statistical thresholds.
11. **Phase 1 Preservation**: Preserve all Phase 1 files, the baseline commit `483add6`, and the existing `phase-1-frozen` Git tag immutably.
12. **Master Plan Authority**: Treat the supplied Master Plan as the authoritative, binding specification across all 14 phases.
13. **Fail Closed on Ambiguity**: Ask the owner whenever an important decision is missing, conflicting, or ambiguous.
14. **Live Trading Exclusion**: Live trading is strictly excluded from the scope of this project.

---

## 3. Locked Project Decisions

The following foundational decisions are permanently locked and govern all system specifications:

| Parameter / Decision | Specification | Rationale & Enforcement |
|---|---|---|
| **Lifecycle Model** | Exactly 14 sequential phases | Full Master Plan roadmap from baseline setup to VPS readiness |
| **Deployment Model** | Standalone project on a dedicated PC | Physical and logical separation from legacy environments and untrusted systems |
| **Broker Selection** | Exness (LOCKED) | Exness is locked for demo execution. Specific account login, server, and specs verified by owner |
| **Demo Account Policy** | New, separate Exness demo account in Phase 12 | The legacy GoldQuant $2,000 B2 demo account must NEVER be reused or touched |
| **Execution Architecture** | Python research engine; MT5/MQL5 execution only in Phase 12 | Guarantees rigorous research tooling before any execution interface is engaged |
| **Target Asset** | `XAUUSDm` (Micro Gold) only initially | Single-instrument focus to establish deterministic market mechanics |
| **Standard Timeframes** | M3, M5, M15, H1, H4, and D1 | Fixed temporal grid; arbitrary or unaligned timeframes are prohibited |
| **Reference Equity** | $10,000 USD | Fixed baseline capital for all simulation and accounting |
| **Fixed Risk per Trade** | $100.00 USD (1.0% of Reference Equity) | Absolute dollar risk constraint per trade; no variable risk scaling |
| **Compounding Policy** | No compounding | Position sizing is strictly uncoupled from accumulated profits |
| **Provisional Daily Loss Limit** | 2.0% ($200.00 USD) | Daily hard circuit breaker; halts new entries upon breach. Counter reset does not automatically authorize trading resumption |
| **Provisional Weekly Loss Limit** | 4.0% ($400.00 USD) | Weekly hard circuit breaker; halts trading for remainder of week. Counter reset does not automatically authorize trading resumption |
| **Maximum Drawdown Threshold** | 15.0% ($1,500.00 USD) | Global system distress threshold; triggers immediate strategy pause |
| **Ruin Floor** | $8,000.00 USD | Absolute stop-loss on capital. Stop all trading and mark `FAILED_RUIN_FLOOR` if reached; existing-position handling unresolved pending owner ADR |
| **Simulation Engine** | One shared deterministic engine | Single source of truth for research, validation, and paper trading |
| **Accounting Convention** | One unified accounting convention | Identical fill, slippage, spread, and fee mechanics across all modules |
| **Experiment Tracking** | One immutable experiment ledger | Append-only registry; every run is permanently traceable |
| **Optimisation Policy** | No optimisation initially | Grid searches and unconstrained parameter scans are prohibited |
| **Parameter Tuning** | No tuning after seeing results | Post-hoc adjustments are strictly classified as data snooping |
| **Strategy Versioning** | Changed rules require a new strategy version and new experiment | Strategies are immutable once tested; logic changes require new IDs |
| **Failure Retention** | Failed experiments must be retained permanently | Negative results are mandatory scientific evidence; never deleted |
| **Data Traceability** | Every reported number must trace to a stored run | No untracked summaries, verbal estimates, or manual spreadsheets |
| **Holdout Location** | Physically off GoldQuant2 PC until Phase 10 | Protected holdout data cannot be accessed, mounted, or inspected until Phase 10 |
| **Approval Protocol** | Owner explicitly types approval in ChatGPT | The Engineering Agent cannot approve its own Test Gate |
| **Safety Default** | Fail closed whenever safety or integrity cannot be verified | Any checksum mismatch, missing config, or exception halts the system; counter reset or spread normalization alone never automatically authorizes resumption when system state or position status is uncertain |
| **Network Boundaries** | Strict 4-category classification | Offline owner-imported data; automated outbound blocked; MT5 Ph 12 only; demo execution Ph 12 only |
| **Open-Position Handling** | Unresolved policy (pending owner ADR) | New order generation disabled fail-closed; position handling during failures requires owner ADR; no unapproved assumptions of liquidation or stop reliance |
| **Live Trading** | Strictly excluded | Project scope is confined to research, validation, and controlled demo simulation |

---

## 4. Stakeholder Roles & Governance Boundaries

```mermaid
flowchart TD
    Owner["Project Owner (Sole Approval Authority)"]
    Agent["Engineering Agent (Implementation & Verification)"]
    Reviewer["Independent Reviewer (Audit & Compliance)"]

    Owner -->|Sets Specs, Approves Gates, Holds Keys| Agent
    Agent -->|Provides Code, Tests, Hashes, Reports| Owner
    Reviewer -->|Audits Artifacts, Validates Gates| Owner
    Agent -.->|Forbidden from self-approving| Agent
```

### 4.1 Project Owner
- Holds sole authority to approve Phase Test Gates by explicitly typing approval in ChatGPT.
- Holds sole authority to approve dependency additions.
- Exports and signs real broker contract profiles.
- Manages encryption keys, holdout data release, and credentials.
- Retains absolute veto and decision authority.

### 4.2 Engineering Agent (Antigravity)
- Executes implementation strictly inside `C:\GoldQuant2`.
- Formulates tests (unit, regression, golden vector, fault injection, security).
- Computes SHA-256 manifests and generates Test Gate reports.
- **Strictly prohibited from approving its own work or advancing phases unilaterally.**
- Halts execution and escalates to the Owner when decisions are needed.

### 4.3 Independent Reviewer
- Audits phase deliverables, code changes, and hash manifests.
- Verifies that agent self-approvals have not occurred.
- Confirms compliance with locked project decisions and governance standards.

---

## 5. Phase Transition & Completion Standard

No phase shall be deemed complete or transitioned to subsequent phases until:
1. All phase deliverables exist and comply with the Master Plan.
2. The phase test suite passes with 100% success (0 errors, 0 failures).
3. Previous-phase regression tests pass completely.
4. SHA-256 manifests are generated and verified.
5. Incomplete evidence must result in REVIEW, not PASS.
6. The Test Gate report is delivered to the Project Owner.
7. The Project Owner grants explicit, unambiguous approval typed explicitly in ChatGPT.
