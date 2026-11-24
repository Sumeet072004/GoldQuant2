# GoldQuant v2.0 — Threat Model & Risk Analysis

## 1. System Overview & Objective

The objective of this Threat Model is to identify, categorize, and mitigate security threats, operational risks, and statistical failure modes inherent in GoldQuant v2.0.

In quantitative trading, threats include not only malicious external adversaries, but also insidious internal failure modes: data contamination, mathematical lookahead bias, silent calculation drift, and autonomous agent hallucination.

---

## 2. Threat Modeling Framework (Quantitative STRIDE)

We adapt the institutional STRIDE methodology to encompass both cybersecurity and quantitative research integrity:

```mermaid
flowchart TD
    STRIDE[Quantitative STRIDE Framework]

    STRIDE --> S["Spoofing (Data Provenance & Broker Profile Tampering)"]
    STRIDE --> T["Tampering (Silent Data Corruption & Parameter Drift)"]
    STRIDE --> R["Repudiation (Untracked Experiments & Phantom Runs)"]
    STRIDE --> I["Information Disclosure (Secret Leaks & Holdout Leakage)"]
    STRIDE --> D["Denial of Service (Resource Exhaustion & Lockups)"]
    STRIDE --> E["Elevation of Privilege (Agent Self-Approval & Scope Creep)"]
    STRIDE --> Q["Quant Specific (Lookahead Bias, P-Hacking, Execution Divergence)"]
```

---

## 3. Threat Matrix & Detailed Analysis

### 3.1 Quant & Statistical Threats

| Threat ID | Category | Description | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **TH-Q01** | Lookahead Bias | Strategy accesses future bar close or high/low before historical arrival timestamp. | Overstated backtest returns; live financial loss. | Bars indexed strictly by completed close timestamp; data layer forbids future slicing; automated lookahead fault injection tests. |
| **TH-Q02** | Overfitting / P-Hacking | Repeatedly tuning strategy parameters after viewing test performance. | Strategy curve-fits historical noise and fails in production. | Strictly locked rule: **No tuning after seeing results.** Changed rules require new strategy version and new experiment. Initial phases prohibit optimization. |
| **TH-Q03** | Holdout Contamination | Research agent accesses or peeks at the reserved holdout dataset. | Premature invalidation of final out-of-sample test. | Holdout data must remain physically off the GoldQuant2 PC until Phase 10; zero agent read/mount access; released only under formal Phase 10 owner control. |
| **TH-Q04** | Execution Divergence | Simulation fills orders at optimistic prices (midpoint, zero spread, zero slippage). | Severe divergence between paper/live performance and research results. | Mandatory unified accounting: Buys at Ask + slippage, Sells at Bid - slippage, spread included in fills, commission/swap deducted separately. |
| **TH-Q05** | Ruin Floor Breach | Strategy suffers cascading losses exceeding capital risk limits. | Depletion of capital beyond acceptable tolerance. | Hardcoded circuit breakers: 2% daily loss limit, 4% weekly loss limit, 15% max drawdown, $8,000 hard ruin floor (`FAILED_RUIN_FLOOR`). |
| **TH-Q06** | Legacy Account Contamination | Inadvertent connection to or reuse of legacy GoldQuant $2,000 B2 demo account. | State corruption, distorted accounting baseline, breach of isolation. | Strict isolation: Exness locked for a separate demo account in Phase 12; legacy B2 account barred; exact account ID allowlist. |

---

### 3.2 Supply Chain & Software Integrity Threats

| Threat ID | Category | Description | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **TH-S01** | Supply Chain Attack | Malicious dependency installed via pip/npm containing backdoor or data exfiltration. | Remote code execution, credential theft, trade sabotage. | Explicit dependency register (`docs/DEPENDENCIES.md`). Zero unapproved packages. Pinned exact versions. Clean offline install verification. |
| **TH-S02** | Silent Data Corruption | Historical market data file is corrupted or altered on disk. | Inconsistent backtests, invalid statistical models. | SHA-256 cryptographic manifests for every raw and normalized dataset. Pre-run checksum verification. |
| **TH-S03** | Floating-Point Drift | Non-deterministic float arithmetic causes platform-dependent results. | Irreproducible simulation results; golden vector failures. | Monetary and lot sizing calculations use fixed-precision decimal arithmetic or integer units. |
| **TH-S04** | Untrusted Input Malformation | Corrupted or malicious strategy markdown files or data files ingested by parsers. | Parser crashes, memory corruption, unexpected execution flow. | Treat all strategy specs and imported data as untrusted inputs; enforce strict schema validation, bounds checking, and hash verification. |

---

### 3.3 Access Control & Operational Threats

| Threat ID | Category | Description | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **TH-A01** | Agent Self-Approval | AI Engineering Agent marks its own Phase Test Gate as passed and proceeds. | Unvetted defects, unverified assumptions, loss of owner governance. | Strict governance rule: **Agent cannot approve its own work.** Test Gate passes require explicit owner approval typed in ChatGPT. Dual control enforced. |
| **TH-A02** | Credential Exposure | Broker credentials or API tokens committed to Git repository or logs. | Account takeover, unauthorized trading by malicious actors. | `.env` strictly git-ignored; only `.env.example` committed. Static regex scanners test for tokens in codebase before every gate. |
| **TH-A03** | Unauthorized Trading | Premature connection to MT5 or live broker terminal. | Real capital placed at risk without completed validation. | MT5 connectivity is strictly excluded until Phase 12 on a separate Exness demo. Live trading is permanently excluded. |
| **TH-A04** | Dashboard Compromise | Web dashboard exposes remote command injection or write endpoints. | Unauthorized control of trading engine. | Dashboard is strictly read-only, local private network only (127.0.0.1), zero control/write endpoints. |
| **TH-A05** | Backup Wipe / Data Loss | Accidental or rogue deletion of local archives or cloud backup storage. | Permanent loss of verifiable project history and recovery baseline. | Immutability rule: Engineering Agent is strictly forbidden from wiping or deleting backups; multi-tier backup with independent cloud sync. |
| **TH-A06** | Execution Feed / Bridge Failure | Stale quotes, broker account mismatch, wrong symbol, or connection dropout. | Desynchronized order states, uncontrolled market exposure. | Fail-closed execution protocols: immediate halt and disabling of new order generation on stale quotes, account mismatch, or connection failure; existing-position handling unresolved pending owner ADR. |

---

## 4. Threat Surface Architecture & Boundaries

```mermaid
graph TD
    subgraph Untrusted External Zone
        Internet[Public Internet]
        Hacker[Malicious External Actor]
        MalPkg[Compromised Pip/NPM Packages]
    end

    subgraph Defense Perimeter
        FW[Firewall / Local Isolation]
        DepReg[Dependency Register & Hash Lock]
        GitIgnore[.gitignore & Secret Scanners]
    end

    subgraph Trusted Internal Zone (C:\GoldQuant2)
        Engine[Deterministic Research Engine]
        DataStore[Data Store - Read Only Raw]
        Registry[Immutable Experiment Ledger]

        subgraph Isolation Guard
            Holdout[Holdout Partition - LOCKED]
        end
    end

    Hacker -.->|Blocked by| FW
    MalPkg -.->|Blocked by| DepReg
    Internet -.->|Blocked by| FW
    GitIgnore -.->|Protects| Trusted Internal Zone
```

---

## 5. Security & Risk Invariants (Enforced by Tests)

Every automated Test Gate includes assertions testing these non-negotiable security invariants:
1. `INV-SEC-01`: No file tracked by Git contains strings matching sensitive credential patterns.
2. `INV-SEC-02`: No Python module outside approved standard library is imported without an entry in `docs/DEPENDENCIES.md`.
3. `INV-SEC-03`: No test or source file invokes unauthorized network sockets or HTTP clients.
4. `INV-SEC-04`: Any simulated account value dropping to or below $8,000.00 immediately terminates trading with status `FAILED_RUIN_FLOOR`.
5. `INV-SEC-05`: Any mismatch between dataset content and registered SHA-256 checksum immediately raises an exception and halts execution.
