# GoldQuant v2.0 — Current Project State

**Last Updated**: 2026-11-24\
**Project Location**: `C:\GoldQuant2`\
**Current Active Phase**: Phase 2 — System Architecture, Governance & Threat Modeling\
**Overall Project Status**: PENDING OWNER TEST GATE APPROVAL\

---

## 1. System & Environment Baseline

| Parameter | Specification | Status |
|---|---|---|
| **Operating System** | Windows 64-bit | Verified |
| **Python Runtime** | 3.12.3 | Verified (`.venv`) |
| **Virtual Environment Isolation** | Isolated in `C:\GoldQuant2\.venv` | Enforced |
| **Package Installer** | pip 24.0 | Verified |
| **Approved Application Packages** | 0 packages approved (empty baseline) | Enforced |
| **Git Repository** | Initialized on `main` branch | Clean working tree (pre-Phase 2) |
| **Remote Repository** | `https://github.com/Sumeet072004/GoldQuant2.git` | Configured |
| **Phase 1 Freeze Tag** | `phase-1-frozen` (commit `483add6`) | Intact & Unaltered |

---

## 2. Locked Project Decisions Summary

- **Lifecycle Model**: Exactly 14 sequential phases.
- **Deployment Model**: Standalone project on a dedicated PC.
- **Broker Selection**: Exness (LOCKED). A new, separate Exness demo account will be used in Phase 12.
- **Legacy Account Isolation**: The existing GoldQuant project and its $2,000 B2 demo account must NEVER be reused, modified, connected to, or affected.
- **Execution Architecture**: Python research engine; MT5/MQL5 execution interface strictly in Phase 12.
- **Target Instrument**: `XAUUSDm` (Micro Gold) only initially.
- **Timeframes**: M3, M5, M15, H1, H4, and D1.
- **Reference Equity**: $10,000.00 USD.
- **Fixed Risk Per Trade**: $100.00 USD (1.0% of Reference Equity).
- **Compounding Policy**: No compounding.
- **Provisional Daily Loss Limit**: 2.0% ($200.00 USD).
- **Provisional Weekly Loss Limit**: 4.0% ($400.00 USD).
- **Maximum Drawdown Limit**: 15.0% ($1,500.00 USD).
- **Ruin Floor**: $8,000.00 USD. Stop all trading and mark `FAILED_RUIN_FLOOR` if reached.
- **Simulation Engine**: One shared deterministic engine across research and paper trading.
- **Accounting Convention**: One unified convention (Buys at Ask + slippage, Sells at Bid - slippage, spread included in fills, separate commission and swap deduction per broker schedule, Long stops trigger on Bid, Short stops trigger on Ask, same-bar stop-first resolution, floating equity at adverse bar extremes, volume floor to volume step, rejection if min volume exceeds risk budget).
- **Experiment Ledger**: One immutable, append-only experiment registry.
- **Optimization Policy**: No optimization initially; no parameter tuning after seeing results.
- **Version Control Policy**: Changed rules require a new strategy version and new experiment.
- **Retention Policy**: Failed experiments must be retained permanently.
- **Traceability Policy**: Every reported number must trace to a stored run.
- **Holdout Protection**: Holdout data must remain physically off the GoldQuant2 PC until Phase 10.
- **Network & Data Boundaries**: Strict 4-category classification. Historical data is imported offline by the owner. Automated outbound network calls are blocked by default. Phase 11 defaults to a stepped local historical replay stream. MT5 and broker connections strictly prohibited before Phase 12.
- **Open-Position Handling**: Unresolved policy pending formal owner ADR prior to Phase 4 or 12. Fail-closed default unconditionally disables new order generation during anomalies.
- **Approval Protocol**: Owner explicitly types approval in ChatGPT. The Engineering Agent cannot approve its own Test Gate. Incomplete evidence results in REVIEW, not PASS.
- **Safety Stance**: Fail closed whenever safety or integrity cannot be verified.
- **Trading Boundary**: Live trading is strictly excluded.

---

## 3. Phase Progress Tracker

| Phase | Description | Deliverables Status | Gate Status |
|---|---|---|---|
| **Phase 1** | Environment, repository and security baseline | Complete | **FROZEN** (`phase-1-frozen`) |
| **Phase 2** | Charter, architecture, permissions and governance | Corrected Deliverables | **PENDING OWNER APPROVAL** |
| **Phase 3** | Data engine: synthetic-data testing and real-data audit | Not Started | PENDING Phase 2 Gate |
| **Phase 4** | Accounting, position sizing and risk controls | Not Started | PENDING Phase 3 Gate |
| **Phase 5** | Deterministic backtest engine | Not Started | PENDING Phase 4 Gate |
| **Phase 6** | Statistical validation and Test Gates | Not Started | PENDING Phase 5 Gate |
| **Phase 7** | Read-only dashboard | Not Started | PENDING Phase 6 Gate |
| **Phase 8** | First strategy P01 | Not Started | PENDING Phase 7 Gate |
| **Phase 9** | Additional strategies, one at a time | Not Started | PENDING Phase 8 Gate |
| **Phase 10** | Strategy selection and protected holdout validation | Not Started | PENDING Phase 9 Gate |
| **Phase 11** | Python paper trading | Not Started | PENDING Phase 10 Gate |
| **Phase 12** | Separate Exness MT5 demo integration | Not Started | PENDING Phase 11 Gate |
| **Phase 13** | Portfolio simulation | Not Started | PENDING Phase 12 Gate |
| **Phase 14** | Operations, backup restoration, failure drills, security review and VPS readiness | Not Started | PENDING Phase 13 Gate |

---

## 4. Phase 2 Deliverables Inventory

The following documents have been authored inside `docs/` in strict conformance with the Master Plan:

1. `docs/PROJECT_CHARTER.md` — Project mission, boundaries, locked decisions, and stakeholder roles.
2. `docs/ARCHITECTURE.md` — System architecture, module boundaries, 14 accounting rules, and flow diagrams.
3. `docs/PERMISSIONS.md` — Segregation of duties, agent vs owner matrix, dual control, backup protection.
4. `docs/DATA_GOVERNANCE.md` — Data provenance, SHA-256 verification, raw immutability, off-machine holdout until Phase 10.
5. `docs/SECURITY.md` — Secret management, dependency whitelist, network boundaries, execution fail-closed matrix.
6. `docs/THREAT_MODEL.md` — STRIDE quantitative risk analysis, attack surfaces, mitigation strategies.
7. `docs/TEST_GATE_STANDARD.md` — 12-point Test Gate verification protocol and report formatting.
8. `docs/PROJECT_ROADMAP.md` — Complete 14-phase technical roadmap, dependencies, and exit criteria.
9. `docs/STRATEGY_SPEC_TEMPLATE.md` — Standardized declarative strategy specification template with anti-tuning rules.
10. `docs/EXPERIMENT_REGISTRY_SPEC.md` — Immutable ledger schema, storage design, and audit replay protocol.
11. `docs/PROJECT_STATE.md` — Live system state tracker (this document).
12. `docs/DECISIONS_TEMPLATE.md` — Architecture Decision Record (ADR) template.
13. `docs/PHASE1_COMMITTED_HASH_RECORD.md` — Post-commit hash reconciliation and baseline audit record.

Existing `docs/DEPENDENCIES.md` reviewed and preserved without modification.

Additionally, the Phase 2 test suite was refactored across `tests/`:
- `tests/unit/test_phase2_documentation.py` (13 tests: document structure, 14-phase roadmap order, locked decisions, network flow classification, unresolved open-position handling policy, absence of unapproved settled position assumptions, prohibition of automatic resumption on period reset or spread normalization, risk-response table specific requirements, fail-closed locked invariants and prohibitions)
- `tests/security/test_security_governance.py` (5 tests: secret patterns, .env exclusion, zero unapproved deps, network checks)
- `tests/fault_injection/test_governance_fault_injection.py` (4 tests: missing docs, tampered ruin floor, tampered risk, unapproved deps)
- `tests/golden_vectors/test_accounting_golden_vectors.py` (9 tests: synthetic fills, stops, same-bar stop-first, volume flooring, trade rejection, adverse extreme equity, ruin floor)
- `tests/regression/test_phase1_regression.py` (3 tests: frozen tag verification, baseline file hash immutability, reconciliation record)
- `tests/unit/test_project_setup.py` (7 tests: Phase 1 setup baseline tests)

**Test Execution Result**: **41 unique test method definitions**, **41 executions**, **0 duplicate executions**, **0 failures**, **0 errors**. Raw output documented in `docs/PHASE2_TEST_GATE.md`.

---

## 5. Next Steps Pending Owner Approval

1. Review revised Phase 2 Test Gate report and hash manifest.
2. Conduct independent audit of documentation and security invariants.
3. Provide explicit owner approval typed in ChatGPT.
4. Execute manual Git commit and freeze tag: `phase-2-frozen`.
