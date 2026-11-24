# Architecture Decision Record (ADR) Template

## ADR-[NUMBER]: [Title of Decision]

- **Status**: [PROPOSED / ACCEPTED / REJECTED / DEPRECATED / SUPERSEDED]
- **Date**: [YYYY-MM-DD]
- **Author**: [Engineering Agent / Author Name]
- **Decider**: **Project Owner** *(The Engineering Agent can propose ADRs, but only the Project Owner can accept or approve them)*
- **Consulted**: [Independent Reviewer / Stakeholders]
- **Supersedes**: [None / ADR-XXX]
- **Superseded By**: [None / ADR-YYY]

---

## 1. Context & Problem Statement

*Describe the context, technical challenge, or operational constraint that necessitates a decision. What problem are we attempting to solve? What are the relevant constraints imposed by the Master Plan and locked project decisions?*

---

## 2. Decision Drivers

*List the key drivers and evaluation criteria influencing the decision, for example:*
- Compliance with locked project decisions (Reference Equity $10k, Fixed Risk $100, Ruin Floor $8k).
- Strict mathematical and simulation determinism.
- Execution speed and computational efficiency.
- Elimination of lookahead bias and overfitting.
- Security and zero-secret governance.
- Maintainability and zero external unvetted dependencies.

---

## 3. Options Considered

### Option 1: [Name of Option 1 - e.g., Preferred Approach]
- **Description**: [Detailed technical description]
- **Pros**:
  - [Advantage 1]
  - [Advantage 2]
- **Cons / Risks**:
  - [Disadvantage / Trade-off 1]
  - [Disadvantage / Trade-off 2]

### Option 2: [Name of Option 2 - e.g., Alternative Approach]
- **Description**: [Detailed technical description]
- **Pros**:
  - [Advantage 1]
  - [Advantage 2]
- **Cons / Risks**:
  - [Disadvantage / Trade-off 1]
  - [Disadvantage / Trade-off 2]

---

## 4. Decision Outcome

### Chosen Option
**Option [X]: [Name of Selected Option]**

### Justification & Rationale
*Explain precisely why this option was selected over the alternatives. How does it satisfy the decision drivers and adhere to GoldQuant v2.0 governance?*

---

## 5. Architectural & Code Compliance Requirements

*Specify the exact structural, code, or configuration changes required across the repository to implement this decision:*
- **Affected Packages**: [e.g., `src/goldquant/engine`, `configs/`]
- **New Tests Required**: [e.g., Unit tests, Golden-vector tests, Fault injection tests]
- **Verification Invariant**: [e.g., Checksum matching, Zero network access]

---

## 6. Consequences & Impact

### Positive Consequences
- [Positive outcome 1]
- [Positive outcome 2]

### Negative Consequences / Trade-offs
- [Accepted cost or limitation 1]
- [Accepted cost or limitation 2]

---

## 7. Reversibility & Audit Trail

- **Reversibility**: [EASY / MODERATE / HARD / IRREVERSIBLE]
- **Rollback Protocol**: *Step-by-step procedure to revert this decision if required.*
- **Owner Sign-off**:
  - Decision: [APPROVED / REJECTED]
  - Owner Signature: _______________________
  - Date: _______________________
