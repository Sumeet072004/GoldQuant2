# GoldQuant v2.0 — Permission & Governance Matrix

## 1. Principles of Segregation & Dual Control

To guarantee security, data integrity, and strict adherence to scientific methodology, GoldQuant v2.0 enforces a strict segregation of duties between the **Project Owner** and the **Engineering Agent** (Antigravity).

### Fundamental Governance Principles
1. **The Agent Cannot Approve Its Own Work**: Every Phase Test Gate, architectural change, dependency introduction, and parameter update requires explicit written sign-off from the Project Owner in chat.
2. **Dual-Control Operation**: Sensitive operations (holdout unlocking, credential provision, Git commit freezing, remote publishing) require owner action.
3. **Least Privilege**: The Engineering Agent operates under sandbox constraints and minimal filesystem and network permissions.
4. **Fail Closed**: In any scenario where permissions, parameters, or instructions are ambiguous or unverified, the agent must halt and request owner intervention.

---

## 2. Comprehensive Permission Matrix

| Capability / Action | Project Owner | Engineering Agent | Independent Reviewer | Condition / Protocol |
|---|---|---|---|---|
| **Phase Test Gate Sign-Off** | **APPROVES (Typed in ChatGPT)** | PROPOSES ONLY | AUDITS | Agent provides evidence; Owner explicitly types approval in ChatGPT |
| **New Dependency Approval** | **APPROVES** | PROPOSES ONLY | AUDITS | Pinned exact version, purpose documented in `DEPENDENCIES.md` |
| **Broker Specification Export** | **SIGNS & EXPORTS** | READ-ONLY | AUDITS | Owner exports profile from MT5; Agent never invents constants |
| **Holdout Dataset Access** | **CONTROLS (Off-PC)** | **FORBIDDEN** | AUDITS | Must remain physically off this PC until Phase 10; zero agent access |
| **Risk Parameters Modification** | **AUTHORIZES** | **FORBIDDEN** | AUDITS | Locked parameters require formal ADR and owner sign-off |
| **Strategy Logic Specification** | **AUTHORIZES** | IMPLEMENTS | AUDITS | Declarative template, no post-hoc tuning |
| **Code Implementation** | REVIEWS | **EXECUTES** | AUDITS | Inside `C:\GoldQuant2` only, follows architecture guidelines |
| **Automated Test Execution** | OBSERVES | **EXECUTES** | AUDITS | Full regression, unit, fault injection, security tests |
| **SHA-256 Manifest Generation** | VERIFIES | **EXECUTES** | AUDITS | Computed on all changed files per phase |
| **Git Commit / Push / Tag** | **EXECUTES** | PROPOSES ONLY | AUDITS | Agent never auto-commits, pushes, or tags |
| **Credential & Secret Provision** | **MANAGES** | **FORBIDDEN** | AUDITS | Never stored in repository; `.env` excluded |
| **Protected Backups Management** | **CONTROLS** | **FORBIDDEN TO WIPE** | AUDITS | Agent cannot delete, overwrite, or wipe local or cloud backups |
| **MT5 / Broker Connectivity** | **CONTROLS** | **FORBIDDEN (Ph 1-11)** | AUDITS | Exness separate demo only in Ph 12; legacy B2 account barred; live excluded |
| **Live Order Placement** | **FORBIDDEN** | **FORBIDDEN** | AUDITS | Live trading is completely out of scope |
| **Local Read-Only Dashboard** | OBSERVES | IMPLEMENTS | AUDITS | Localhost/private network only, zero order placement or write access |

---

## 3. Detailed Agent Boundaries & Restrictions

### 3.1 Prohibited Actions (Zero Tolerance)
The Engineering Agent is explicitly prohibited from:
- Self-approving any Phase Test Gate or advancing phases. Approval must be explicitly typed by the Project Owner in ChatGPT.
- Deleting, overwriting, purging, or wiping local backups (`backups/`) or cloud backups (OneDrive `GoldQuant2-Backups`).
- Accessing, downloading, copying, mounting, inspecting, or processing holdout data prior to authorized Phase 10 procedures. Holdout data must remain physically off this PC.
- Connecting to, modifying, importing from, or reusing the existing legacy GoldQuant project or its $2,000 B2 demo account.
- Running `git commit`, `git push`, or creating `git tag` automatically without explicit owner direction.
- Connecting to external network resources, APIs, or downloading third-party data during research phases (Phases 1 through 11). Historical market data is imported offline by the owner.
- Connecting to MT5, broker terminals, or financial exchange interfaces prior to Phase 12 (which is demo-only on Exness).
- Inventing open-position handling heuristics during disconnects, partial fills, reconciliation mismatches, or risk limit breaches. Position handling is an unresolved policy requiring formal owner decision via ADR.
- Fabricating broker contract details (contract size, tick value, spread, swap rates, commissions).
- Modifying locked risk thresholds (Reference Equity $10,000, Fixed Risk $100, Ruin Floor $8,000).
- Overwriting historical experiment runs or deleting failed experiment logs.
- Modifying `.env` or creating files containing sensitive credentials.
- Placing trading orders or modifying risk thresholds from the dashboard or internal API.
- Modifying files outside `C:\GoldQuant2`.

### 3.2 Required Agent Actions
The Engineering Agent must:
- Verify SHA-256 hashes for all modified and newly created files.
- Run complete regression test suites on every phase without duplicate executions.
- Perform static analysis to detect secret leakage or unauthorized network calls.
- Treat external data files and strategy specifications as untrusted inputs requiring validation.
- Document all open questions, assumptions, and unresolved risks in the Phase Test Gate report.
- Report raw test runner outputs verbatim to the owner.
- Default to fail closed whenever integrity, security, or data validity cannot be verified.

---

## 4. Owner Decision & Approval Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Owner as Project Owner
    participant Agent as Engineering Agent
    actor Reviewer as Independent Reviewer

    Note over Agent: Completes Phase Work
    Agent->>Agent: Runs Full Test Suite (Unit, Regression, Fault Injection, Security)
    Agent->>Agent: Generates SHA-256 Manifest
    Agent->>Owner: Delivers Phase Test Gate Report & Evidence
    Note over Agent: AGENT STOPS AND WAITS

    opt Independent Audit
        Owner->>Reviewer: Requests Verification of Deliverables
        Reviewer-->>Owner: Delivers Audit Verdict (PASS / REVIEW / FAIL)
    end

    alt Incomplete Evidence or Open Discrepancies
        Owner-->>Agent: Issues REVIEW Verdict (Corrections Required)
        Agent->>Agent: Corrects Deliverables & Resubmits Gate Report
    else Owner Approves
        Owner->>Agent: Types Approval Explicitly in ChatGPT ("Phase X Approved")
        Owner->>Owner: Performs Manual Git Commit, Freeze Tag & Push
        Owner->>Agent: Authorizes Start of Phase X+1
    end
```

---

## 5. Execution Failure Conditions & Fail-Closed Protocols (Phase 12 Specification)

The following execution failure conditions represent mandatory operational boundaries for future execution integration:

| Failure Condition | Detection Condition | Immediate Response | Position Reconciliation | Owner Alert | Recovery Authorization |
|---|---|---|---|---|---|
| **Stale Market Quote** | No tick/quote received within configured threshold (e.g., > 10s during active session) | Disable new order generation; halt order processing | Existing-position handling unresolved (pending owner ADR) | High priority Telegram / log alert | Quote freshness alone does not automatically authorize trading resumption; recovery requires data stream verification and applicable owner authorization; zero automatic recovery |
| **Broker Account Mismatch** | Terminal account login does not match authorized Exness demo account ID | Immediate emergency halt of execution bridge; disable all new order generation | Freeze all actions; existing-position handling unresolved (pending owner ADR) | Critical Telegram alert | Requires owner intervention and re-verification; zero automatic recovery |
| **Wrong Trading Symbol** | Order or quote symbol differs from exact allowlist (`XAUUSDm`) | Reject order immediately; halt order gateway; disable new order generation | Existing-position handling unresolved (pending owner ADR) | Critical Telegram alert | Owner verification of symbol configuration; zero automatic recovery |
| **Duplicate Order Submission** | Client order ID or signal hash matches an already active or pending order | Drop duplicate order; log security event; disable new order generation pending state audit | Existing-position handling unresolved (pending owner ADR) | Warning log / alert | Distinct new signals only after verified state; zero blind resumption |
| **Terminal Disconnection** | MT5 IPC or socket heartbeat lost / timeout exceeded | Disable all new order generation; halt execution bridge | Existing-position handling unresolved (pending owner ADR) | Critical Telegram alert | Reconnect handshake verified by owner; zero automatic recovery if status uncertain |
| **Network Connection Loss** | Socket disconnect or packet loss to broker infrastructure | Halt execution bridge; disable all new order generation | Existing-position handling unresolved (pending owner ADR) | Critical alert | Owner verification; zero automatic recovery when status is uncertain |
| **Abnormal Spread** | Spread exceeds strategy maximum permissible spread threshold | Disable new order generation | Existing-position handling unresolved (pending owner ADR) | Log warning | Spread normalization alone does not automatically restart execution; recovery requires verified system state, confirmed data integrity, and applicable owner authorization |
| **Rejected / Partial Fill** | Order rejected by broker or partially filled contrary to IOC/FOK policy | Disable new order generation; record execution failure event | Existing-position handling unresolved (pending owner ADR) | High priority alert | Manual owner review and reconciliation; zero automatic recovery |
| **Reconciliation Mismatch** | Position state in local registry differs from MT5 broker terminal report | Halt all trading operations immediately; disable all new order generation | Existing-position handling unresolved (pending owner ADR) | Emergency alert | Manual owner review and reconciliation sign-off; zero automatic recovery |
| **Unverified Emergency Close Execution** | Disconnect or timeout before close fill confirmation | Halt execution bridge; disable all new order generation | Existing-position handling unresolved (pending owner ADR; duplicate opposing orders prohibited) | Critical Telegram alert | Manual owner broker-terminal audit; zero automatic recovery or resumption |

### 5.1 Unresolved Open-Position Handling Policy (Pending Owner Decision)

Operational handling of open positions during execution anomalies (ruin floor breach, risk limit breaches, terminal disconnection, rejected or partial emergency close fills, state reconciliation mismatches, and unverified emergency close execution) is an **unresolved policy decision**.

In all cases, the following locked invariants apply:
- **Fail-Closed Order Invariant**: **New order generation is immediately and unconditionally disabled** whenever safety, market data integrity, or position state cannot be verified.
- **No Automatic Resumption**: There is strictly **no automatic recovery or resumption** when position state, execution fill status, or market data integrity is uncertain.
- **Period Counter Reset Limitation**: A counter reset does not automatically authorize trading resumption; new order generation remains disabled if position state, fill status, or data integrity is uncertain.
- **Spread Normalization Limitation**: Spread normalization alone must not automatically restart execution after a safety halt; recovery requires verified system state and applicable authorization without inventing an open-position handling policy.
- **Prohibition of Invention**: The Engineering Agent and automated systems are strictly forbidden from choosing, assuming, or implementing specific position-handling heuristics (such as automated emergency liquidation, server-side stop reliance, or broker-truth adoption) until the Project Owner formally signs off on an ADR prior to Phase 4 (Accounting & Risk Controls) or Phase 12 (Execution Bridge).
