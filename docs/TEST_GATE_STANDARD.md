# GoldQuant v2.0 — Phase Test Gate Standard

## 1. Purpose & Authority

The Phase Test Gate Standard defines the mandatory, non-negotiable verification protocol that governs transitions between phases of GoldQuant v2.0.

No phase may be declared complete, frozen, or advanced to the next phase without meeting the criteria set forth in this standard. **The Engineering Agent cannot approve its own work.** Approval is the sole prerogative of the Project Owner.

---

## 2. The 12 Mandatory Test Gate Components

Every Phase Test Gate submission must include the following twelve components:

```mermaid
flowchart TD
    subgraph Phase Test Gate Verification
        T1["1. New Phase-Specific Tests"]
        T2["2. Full Previous Regression"]
        T3["3. Golden-Vector Tests"]
        T4["4. Fault Injection Tests"]
        T5["5. Deterministic Hash Checks"]
        T6["6. Security & Boundary Tests"]
        T7["7. Changed Files & SHA-256 Manifest"]
        T8["8. Verbatim Raw Test Output"]
        T9["9. Unresolved Questions & Risks"]
        T10["10. Updated PROJECT_STATE.md"]
        T11["11. Git Freeze Tag Specification"]
        T12["12. Explicit Owner Chat Approval"]
    end

    T1 & T2 & T3 & T4 & T5 & T6 --> GateCheck{All Passed 100%?}
    GateCheck -->|Yes| DocPrep[Prepare Gate Report & Manifest]
    GateCheck -->|No| FailClosed[FAIL CLOSED - Halt & Report]
    DocPrep --> T7 & T8 & T9 & T10 & T11
    T11 --> OwnerReview[Submit to Owner for Review]
    OwnerReview --> T12
```

### Component Breakdown
1. **New Tests**: Comprehensive tests designed specifically for the deliverables of the current phase (unit, functional, integration).
2. **Full Previous-Phase Regression**: 100% execution of all tests from prior phases. Zero failures, errors, or regressions permitted.
3. **Golden-Vector Tests**: Fixed, deterministic reference vectors with known outputs to verify mathematical, accounting, or logic invariance.
4. **Fault Injection Tests**: Deliberate corruption of inputs, missing configs, boundary overflows, or network calls to verify fail-closed behavior.
5. **Deterministic Hash Checks**: Recalculation of SHA-256 hashes of critical project files to detect unauthorized drift or silent corruption.
6. **Security & Governance Tests**: Automated scanning for secrets, `.env` ignore status, unauthorized network calls, and unapproved dependencies.
7. **Changed-File Inventory & SHA-256 Manifest**: Exact list of every file modified, created, or deleted during the phase, with full 64-character SHA-256 hex checksums.
8. **Raw Test Output**: Complete, unedited output from the test runner (e.g., `unittest -v`), showing total test count, individual test statuses, and execution runtime.
9. **Unresolved Questions & Assumptions**: Explicit documentation of any open design questions, assumptions made, or deferred decisions requiring owner review.
10. **Updated `PROJECT_STATE.md`**: Reflection of phase progress, current status (`PENDING OWNER APPROVAL`), deliverables inventory, and next phase requirements.
11. **Git Freeze Tag Specification**: Exact tag name (`phase-N-frozen`) and commit target prepared for owner execution.
12. **Explicit Owner Approval Typed in ChatGPT**: The phase remains in a `PENDING` state until the owner explicitly approves it by typing approval in ChatGPT. The Engineering Agent cannot approve its own Test Gate.

---

## 3. Strict Pass / Review / Fail Gate Criteria

A Test Gate evaluates to one of three standardized audit outcomes:
- **PASS**: All requirements, evidence, tests, and manifests are 100% complete, verified, and ready for owner review.
- **REVIEW**: Incomplete evidence, open discrepancies, or ambiguous specifications exist. Corrections must be applied before approval.
- **FAIL CLOSED**: Any integrity violation, security failure, checksum mismatch, or unauthorized dependency detected. System halts immediately.

> **Mandatory Rule**: Incomplete evidence must always result in **REVIEW**, never **PASS**.

| Criterion | Passing Standard | Failing Condition |
|---|---|---|
| **Test Suite Results** | 100% Passing (0 failures, 0 errors); unique methods distinguished from executions | Any test failure, error, or unhandled exception |
| **Previous Regressions** | 100% Passing without duplicate inflation | Any regression in earlier phase tests |
| **Code Coverage** | All critical execution paths tested | Untested core logic or missing verification |
| **Hash Manifest** | Every file hash matches calculated value; no self-hashing | Any checksum mismatch or untracked file drift |
| **Secret Scanning** | 0 potential credentials or secrets found | Pattern match on secrets or `.env` tracking |
| **Dependency Check** | 100% match with `docs/DEPENDENCIES.md` | Any unapproved or unpinned package present |
| **Network Check** | 0 unauthorized network calls detected | Any network library imported in tests/engine |
| **Governance Approval** | Explicit approval typed by Owner in ChatGPT | Agent self-approval or silence from Owner |

---

## 4. Test Gate Report Format Standard

Every Phase Test Gate report must follow this standardized Markdown template:

```markdown
# GoldQuant v2.0 — Phase [N] Test Gate Report

Date: [YYYY-MM-DD]
Project: C:\GoldQuant2
Phase: [N] — [Phase Name]
Status: PENDING OWNER APPROVAL

## 1. Executive Summary
[Brief overview of deliverables produced, tests performed, and readiness status.]

## 2. Deliverables Inventory
[Table of all created/modified files with path, purpose, and review status.]

## 3. Full Test Suite Execution Results
- Command: [e.g., .\.venv\Scripts\python.exe -m unittest discover -s tests -v]
- Total Tests: [Total]
- Passed: [Total]
- Failures: 0
- Errors: 0
- Raw Test Output:
[Verbatim code block of test output]

## 4. Multi-Tier Verification Summary
- Unit Tests: [Status]
- Regression Tests: [Status]
- Golden Vector Tests: [Status]
- Fault Injection Tests: [Status]
- Security & Static Checks: [Status]

## 5. Security & Invariant Inspection
- Secret Pattern Scan: [Result]
- Dependency Register Match: [Result]
- Network Isolation Check: [Result]
- .gitignore Verification: [Result]

## 6. SHA-256 Hash Manifest
[Table or manifest of all changed files with full SHA-256 hashes.]

## 7. Open Questions & Unresolved Decisions
[Numbered list of open items, assumptions, or decisions required from Owner.]

## 8. Git Freeze Tag Recommendation
- Recommended Tag: phase-[N]-frozen
- Target Commit: [Pending Owner Action]

## 9. Gate Decision
Current status: PENDING OWNER APPROVAL.
[Agent statement affirming that the agent cannot approve its own work.]
```
