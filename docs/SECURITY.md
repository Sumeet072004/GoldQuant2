# GoldQuant v2.0 — Security & Risk Governance Standard

## 1. Security Philosophy & Threat Stance

GoldQuant v2.0 is designed under the core principle of **Zero-Trust Engineering and Fail-Closed Operation**. In an algorithmic quantitative trading system, a security breach or operational defect does not merely corrupt state—it can cause catastrophic financial ruin.

Every component, interface, and execution step must assume potential adversarial input, data corruption, or environment drift, defaulting to an immediate halt whenever system safety or integrity cannot be mathematically proven.

---

## 2. Secrets Management & Credential Isolation

### 2.1 Zero-Secret Repository Rule
1. **No Credentials in Source**: API keys, broker logins, passwords, private keys, or tokens must NEVER be committed to Git or stored in plain text anywhere within `C:\GoldQuant2`.
2. **Template-Only Commits**: Only `.env.example` is tracked by Git. It contains variable keys with strictly empty values.
3. **Strict Ignore Enforcement**: The `.gitignore` file explicitly excludes `.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, and `*.pfx`. Automated security tests run on every Test Gate to verify these exclusion rules.
4. **Runtime Injection**: If credentials are required (e.g., Telegram bot tokens or MT5 logins in Phase 12), they are injected strictly at runtime via environment variables managed exclusively by the Project Owner.

### 2.2 Broker Credential & Account Isolation
- **Broker Decision Locked**: Exness is locked for demo execution in Phase 12.
- **Dedicated Demo Account Only**: A new, separate Exness demo account will be used exclusively.
- **Legacy Account Isolation**: The existing GoldQuant project and its $2,000 B2 demo account must **never be reused, modified, connected to, or affected**.
- **No Agent Credential Access**: Broker connection details for MetaTrader 5 (MT5) must remain isolated to the dedicated execution environment. The Engineering Agent is strictly forbidden from generating, inspecting, or storing live or demo broker credentials.

---

## 3. Dependency Governance & Supply Chain Security

To eliminate third-party supply chain risks, package typosquatting, and malicious code injection:

1. **Explicit Whitelist in `docs/DEPENDENCIES.md`**: Every dependency admitted to the project must be documented with:
   - Exact pinned version (no dynamic version ranges like `^`, `~`, or `>=`).
   - Package name and official source.
   - Specific functional justification and purpose.
   - Explicit owner approval signature.
2. **Empty Baseline Preservation**: The current approved baseline (`requirements.txt`) contains zero application packages. Adding any new package requires a formal owner approval and an updated dependency register.
3. **Transitive Dependency Review**: Before approving any package, its full dependency tree must be audited for vulnerabilities, license compatibility, and network activity.
4. **Air-Gapped / Offline Installation**: Development and testing environments must verify that installations succeed deterministically from pre-vetted local wheels or cached distributions.

---

## 4. Network Boundaries, Execution Isolation & Protected Holdout

```mermaid
flowchart TD
    subgraph Host Machine [Dedicated Standalone PC]
        subgraph Isolated Research Environment
            Engine[Deterministic Engine]
            Data[Data Store - Offline Imported]
            Tests[Test Gate Suite]
        end

        subgraph Local Services
            API[Local Read-Only API\n127.0.0.1 Only]
            Dashboard[Read-Only Dashboard\nLocal Browser Only]
            ReplayFeed[Phase 11 Replay Stream\nLocal Offline Data]
        end

        subgraph Blocked Outbound Calls
            Internet[(External Internet / Web APIs\nBLOCKED in Ph 1-11)]
            UnauthBroker[(External Broker Services\nBLOCKED)]
            MT5Conn[(MT5 Terminal Connection\nBLOCKED in Ph 1-11)]
        end
    end

    Engine --> Local Services
    ReplayFeed --> Engine
    Tests -.->|Static Network Check: Prohibited| Internet
    Engine -.->|Forbidden in Ph 1-11| UnauthBroker
    Engine -.->|Forbidden in Ph 1-11| MT5Conn
```

### 4.1 Strict Classification of Network and Data Flows

To eliminate contradictions between network isolation and project data ingestion / paper-trading milestones, the architecture enforces four distinct categories of data and network flows:

1. **Owner-Downloaded Historical Data Imported Offline (Phases 1–10)**:
   - Historical market data (tick data, M1 bars) is downloaded or exported out-of-band by the Project Owner on the host machine.
   - The owner transfers files into `data/raw/` via local filesystem copy.
   - The research engine (`goldquant.data`), scripts, and tests operate **100% offline**, performing only local file ingestion and SHA-256 verification.
   - No automated script, tool, or library connects to external servers, APIs, or broker terminals to fetch historical data.
2. **Automated External Market-Data Connections (Strictly Prohibited by Default)**:
   - Outbound network requests (HTTP, WebSocket, socket connections) by automated research or backtest code are **strictly prohibited** in Phases 1 through 11.
   - Any future external market-data connection is an explicit exception, requiring:
     - A formal Architecture Decision Record (ADR) approved by the Project Owner typed in ChatGPT.
     - Documented security and dependency review in `docs/DEPENDENCIES.md`.
     - Static and dynamic firewall whitelisting.
   - The engineering agent cannot silently authorize, script, or assume external market-data connections.
3. **MetaTrader 5 (MT5) Terminal Connections (Phase 12 Only)**:
   - Connection to MT5 (via IPC, socket, pipe, or library) is **strictly forbidden during Phases 1 through 11**.
   - MT5 connection is permitted exclusively in Phase 12, restricted strictly to a **dedicated Exness demo account** on `XAUUSDm`.
   - The legacy GoldQuant project and its $2,000 B2 demo account remain strictly isolated and barred from connection.
4. **Broker Order Execution (Phase 12 Demo Only; Live Trading Excluded)**:
   - Live order placement is permanently excluded from GoldQuant v2.0.
   - Demo order routing is restricted exclusively to Phase 12 under strict owner-verified demo account credentials and symbol allowlists.

### 4.2 Compliant Phase 11 Paper-Trading Feed Architecture

Phase 11 (Python Paper Trading) requires a streaming market data feed to test real-time state machines, circuit breakers, and virtual fills. To maintain strict compliance with network boundaries without assuming an unapproved third-party data provider or premature broker connection:

- **Default / Baseline Architecture (Local Historical Replay Stream)**:
  - Phase 11 defaults to a **stepped local replay stream**. A local simulation engine reads owner-imported offline historical tick/bar data and emits events with calibrated inter-arrival timing.
  - This architecture requires **zero network connectivity**, zero external dependencies, and zero broker connections, while fully exercising asynchronous event queues, order matching, and circuit breakers.
- **Local IPC / Localhost Stream (Alternative)**:
  - An isolated replay service binding strictly to `127.0.0.1` streaming local offline datasets into the paper engine.
- **Owner-Approved Live Feed (Strict Exception Path Only)**:
  - If a live or delayed external market data feed is introduced in Phase 11, it must be an owner-approved, read-only data feed (NOT MT5, NOT a broker trading API).
  - It requires prior owner authorization via an ADR, pinned dependency approval, dedicated sandboxing, and strict prohibition of any order-routing capabilities.

### 4.3 General Boundary & Isolation Rules
1. **Dedicated Standalone PC**: The system operates on a dedicated machine physically and logically isolated from personal, shared, or legacy environments.
2. **Protected Holdout Off-Machine Rule**: Protected holdout data must remain **physically off the GoldQuant2 PC until Phase 10**. The Engineering Agent is strictly forbidden from accessing, mounting, or downloading holdout datasets.
3. **Static Network Inspection**: All test and source code is statically scanned for network-accessing libraries (`requests`, `urllib`, `httpx`, `socket`, `websocket`, `aiohttp`, `urlopen`). Any unauthorized occurrence causes immediate test gate failure.
4. **Exact Allowlists (Phase 12 Integration)**:
   - **Symbol Allowlist**: `XAUUSDm` (Micro Gold) only. Any order or quote outside this allowlist causes immediate rejection.
   - **Account Allowlist**: Dedicated Exness demo account ID only. Any connection mismatch causes immediate bridge termination.
5. **Dashboard & API Read-Only Restrictions**: The local monitoring dashboard (Phase 7) and local API bind strictly to `127.0.0.1` (localhost). They are strictly **read-only** with zero trading write endpoints, zero order placement capabilities, and zero ability to alter risk parameters.
6. **Untrusted Input Invariant**: All strategy specifications, configuration files, and market data files are treated as untrusted inputs requiring strict type, schema, and checksum validation.

---

## 5. Multi-Tier Backup & Recovery Protocol

To ensure disaster recovery and prevent data loss without exposing secrets:

1. **Dual-Tier Backup Strategy**:
   - **Tier 1 (Local Archive)**: Compressed zip archive of the project repository (excluding `.venv`, `.git`, `logs`, `data/raw`), accompanied by a SHA-256 hash manifest.
   - **Tier 2 (Isolated Cloud Backup)**: Encrypted backup stored in an owner-controlled cloud location (e.g., OneDrive `GoldQuant2-Backups`).
2. **Backup Immutability & Anti-Wipe Rule**: The Engineering Agent and automated scripts are **strictly prohibited from deleting, overwriting, purging, or wiping** protected local archives (`backups/`) or cloud backups.
3. **Cryptographic Verification**: The local archive hash and cloud-downloaded archive hash must match identically:
   $$\text{Hash}_{\text{Local}} = \text{Hash}_{\text{Cloud}}$$
4. **Zero Secret Inclusion**: Backups must be scanned prior to archiving to guarantee that no ephemeral logs, `.env` files, or raw credentials are packaged.
5. **Recovery Drill**: The project recovery protocol must be verified by restoring the codebase into a clean temporary directory and verifying that unit tests pass completely (formalized in Phase 14).

---

## 6. Independent Review & Dual Control

1. **Separation of Roles**: The Engineering Agent writes code and generates test artifacts; the Agent **cannot** approve its own work.
2. **Owner Explicit Sign-Off in ChatGPT**: Phase Test Gates must be approved by the Project Owner explicitly typing approval in ChatGPT. Incomplete evidence results in a verdict of `REVIEW`, not `PASS`.
3. **Independent Review Requirement**: Before any phase is declared complete, an Independent Reviewer or the Project Owner must audit:
   - Changed files and commit diffs.
   - SHA-256 file integrity manifests.
   - Raw test suite execution logs.
   - Absence of self-approvals or unauthorized parameter changes.

---

## 7. Fail-Closed Response Matrix (Execution & System Specifications)

> **Specification Notice**: The operational and execution failure conditions below represent specifications for future implementation and testing (Phases 3–14). They default to safe, stopped states.

| Trigger / Condition | Detection Mechanism | Immediate System Response | Position Reconciliation | Owner Notification | Recovery Authorization |
|---|---|---|---|---|---|
| **SHA-256 Checksum Mismatch** | Pre-run manifest verification | Immediate execution halt; lock pipeline | N/A | Log / console alert | Owner investigates data tampering |
| **Unapproved Dependency** | Manifest & requirements check | Block build; fail Test Gate | N/A | Test Gate report | Remove package or obtain owner ADR |
| **Network Call in Tests** | Static pattern scanner | Terminate test runner; fail Test Gate | N/A | Test Gate report | Refactor code to deterministic mock |
| **Ruin Floor Breach ($\le \$8,000$)** | Portfolio state evaluation | Stop all trading; permanently mark `FAILED_RUIN_FLOOR`; disable all new order generation | Existing-position handling unresolved (pending owner ADR; do not prescribe closing positions) | High priority Telegram alert | Permanent strategy termination; zero automatic recovery |
| **Daily Loss Limit ($\ge 2\%$)** | Daily PnL tracker | Disable new order generation for trading day | Existing-position handling unresolved (pending owner ADR; do not prescribe maintaining stops or flattening positions) | Telegram alert | A counter reset does not automatically authorize trading resumption; if position state, fill status, or data integrity is uncertain, new orders remain disabled until verified and owner-authorized |
| **Weekly Loss Limit ($\ge 4\%$)** | Weekly PnL tracker | Disable new order generation for trading week | Existing-position handling unresolved (pending owner ADR; do not prescribe maintaining stops or flattening positions) | Telegram alert | A counter reset does not automatically authorize trading resumption; if position state, fill status, or data integrity is uncertain, new orders remain disabled until verified and owner-authorized |
| **Maximum Drawdown ($\ge 15\%$)** | High-water mark tracker | Pause strategy execution; disable all new order generation | Existing-position handling unresolved (pending owner ADR; no unapproved position action) | Critical Telegram alert | Formal owner review and approval; zero automatic recovery |
| **Stale Market Quote** | Quote timestamp delta > threshold | Disable new order generation; halt order processing | Existing-position handling unresolved (pending owner ADR) | High priority alert | Quote freshness alone does not automatically authorize trading resumption; recovery requires data stream verification and applicable owner authorization; zero automatic recovery |
| **Broker Account Mismatch** | Account ID != Exness Demo Allowlist | Emergency halt of execution bridge; disable all new order generation | Freeze all actions; existing-position handling unresolved (pending owner ADR) | Critical emergency alert | Requires owner intervention and re-verification; zero automatic recovery |
| **Wrong Trading Symbol** | Symbol != `XAUUSDm` | Reject order immediately; halt order gateway; disable new order generation | Existing-position handling unresolved (pending owner ADR) | Critical alert | Owner verification of symbol configuration; zero automatic recovery |
| **Duplicate Order Submission** | Client Order ID / signal hash duplicate | Drop duplicate order; log security event; disable new order generation pending state audit | Existing-position handling unresolved (pending owner ADR) | Warning log / alert | Distinct new signals only after verified state; zero blind resumption |
| **Terminal Disconnection** | Heartbeat watchdog timeout | Disable all new order generation; halt execution bridge | Existing-position handling unresolved (pending owner ADR) | Critical alert | Reconnect handshake verified by owner; zero automatic recovery if status uncertain |
| **Network Connection Loss** | Socket disconnect / packet loss | Halt execution bridge; disable all new order generation | Existing-position handling unresolved (pending owner ADR) | Critical alert | Owner verification; zero automatic recovery when status is uncertain |
| **Abnormal Spread** | Spread > Strategy Max Spread Limit | Disable new order generation | Existing-position handling unresolved (pending owner ADR) | Log warning | Spread normalization alone does not automatically restart execution; recovery requires verified system state, confirmed data integrity, and applicable owner authorization |
| **Rejected / Partial Fill** | Broker order rejection / partial fill | Disable new order generation; record execution failure event | Existing-position handling unresolved (pending owner ADR) | High priority alert | Manual owner review & reconciliation; zero automatic recovery |
| **Reconciliation Mismatch** | Local registry state != MT5 state | Halt all trading operations immediately; disable all new order generation | Existing-position handling unresolved (pending owner ADR) | Emergency alert | Manual owner review & sign-off; zero automatic recovery |
| **Unverified Emergency Close Execution** | Disconnect or timeout before close fill confirmation | Halt execution bridge; disable all new order generation | Existing-position handling unresolved (pending owner ADR; duplicate opposing orders prohibited) | Critical emergency alert | Manual owner broker-terminal audit; zero automatic recovery or resumption |
| **Ambiguous Specification** | Validation parser / agent check | Agent halts execution immediately | N/A | Prompt / chat escalation | Owner clarifies decision |

### 7.1 Unresolved Open-Position Handling Policy (Pending Owner Decision)

While the system enforces an absolute fail-closed default—**immediately disabling all new order generation** whenever safety, market data integrity, or position state cannot be verified—the exact operational handling of **currently open positions** during execution anomalies and risk limit breaches remains an **unresolved policy decision** that must not be decided or assumed by the Engineering Agent.

Specifically, formal Project Owner decisions via an Architecture Decision Record (ADR) are required prior to implementation in Phase 4 (Accounting & Risk Controls) or Phase 12 (Execution Bridge) for the following operational scenarios:

1. **Ruin Floor Breach ($\le \$8,000$)**:
   - *Confirmed Requirements*: Trading must immediately stop, new order generation is permanently disabled, and the run is marked `FAILED_RUIN_FLOOR`.
   - *Unresolved Decision*: Whether existing open positions must be subjected to automated emergency liquidation at market, left to pre-existing broker-side stops, or frozen awaiting manual owner intervention in the broker terminal.
2. **Risk Limit Breach with Open Positions (Daily 2%, Weekly 4%, Max Drawdown 15%)**:
   - *Confirmed Requirements*: New order generation is disabled for the affected period, and strategy execution is paused.
   - *Unresolved Decision*: Whether existing open positions are left to run to their defined stop-loss/take-profit levels, immediately flattened via automated market closes, or frozen awaiting owner review.
3. **Terminal Disconnection with Open Positions**:
   - *Scenario*: The execution bridge loses MT5 terminal heartbeat or network connectivity while one or more positions remain open on the broker server.
   - *Unresolved Decision*: Does the engine rely entirely on pre-set broker-side Stop Loss / Take Profit orders, or must an independent secondary watchdog attempt emergency closure? What occurs if broker-side stops cannot be confirmed?
4. **Rejected or Partially Filled Emergency Close Orders**:
   - *Scenario*: An emergency close order issued upon a critical risk limit or ruin floor breach is rejected by the broker or only partially filled due to market volatility or slippage.
   - *Unresolved Decision*: Does the system re-quote immediately at market with wider slippage tolerance, loop continuously, or freeze all automated actions and escalate to the Project Owner for manual broker-terminal intervention?
5. **Position State Reconciliation Mismatch**:
   - *Scenario*: Local internal registry state differs from broker terminal state (e.g., ticket number mismatch, volume discrepancy, or phantom position detected).
   - *Unresolved Decision*: Does the engine adopt broker state as ground truth, adopt local ledger state, or freeze all actions, inhibit all trading, and demand manual owner reconciliation before resuming?
6. **Unverified Emergency Close Execution**:
   - *Scenario*: An emergency close instruction is sent to the terminal/broker, but connection drops before receiving execution confirmation or fill receipt.
   - *Unresolved Decision*: How does the engine verify execution status without risking duplicate opposing market orders upon reconnection?

#### Locked Invariants Pending Owner Decision
- **Disabled Order Generation**: In all failure conditions, **new order generation is immediately and unconditionally disabled**.
- **No Automatic Resumption**: There is strictly **no automatic recovery or resumption** whenever position state, execution fill status, or market data integrity is uncertain.
- **Period Counter Reset Limitation**: Daily and weekly loss-limit period counters may reset at their defined session/calendar boundaries, but a counter reset does not automatically authorize trading resumption. If position state, execution/fill status, or market-data integrity is uncertain, new order generation must remain disabled until full verification and required owner authorization.
- **Spread Normalization Limitation**: Spread normalization alone must not automatically restart execution after a safety halt. Resumption requires verified system state, validated quote feeds, and applicable authorization without inventing an open-position handling policy.
- **Prohibition of Invention**: The Engineering Agent and automated systems are strictly forbidden from choosing, assuming, or implementing specific position-handling heuristics (such as automated emergency liquidation, server-side stop reliance, or broker-truth adoption) until the Project Owner formally signs off on an ADR specifying exact broker-level behavior.
