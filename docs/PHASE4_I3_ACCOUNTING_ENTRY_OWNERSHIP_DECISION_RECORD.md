# GoldQuant v2.0: Phase 4 I-3 Decision Record (`AccountingEntry` and `RiskSnapshot` ownership)

**Date:** 30 November 2026. **Status:** DOCUMENTATION RECORD of an owner decision approved for recording. **Not DEC-4-06, not implementation authorization.**
**Approval:** the Project Owner's instruction in the working session of 30 November 2026, relayed to the assistant, to execute I-3 under the Owner's standing authorization to proceed with the best technically justified recommendations. **No transcript or signed artifact is established** (R1-D7c: the existing typed owner-approval process is retained; assistant-maintained records are not independent owner signatures).
**Baseline preserved:** G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. No frozen file, the Phase 4 baseline or the D14 addendum was edited. **No issue status changed.**

## 1. Decision recorded
1. **Separate types.** Session 2's accounting posting output and `AccountingEntry` are separate types.
2. **Session 2 owns the domain definition and accounting semantics of `AccountingEntry`.**
3. **The separate persistence session owns** mapping `AccountingEntry` to journal events and implementing persistence (R1-D1 section 2C, R1-D6b parts 3 and 4). It does **not** define the accounting domain type.
4. **`RiskSnapshot`.** Session 4 owns `RiskSnapshot` **only if it is distinct from the existing `RiskAssessment` contract.** The reconciliation required by this decision was attempted from existing project evidence (section 3). **It could not be resolved. The sub-question is recorded as open, and no `RiskSnapshot` assignment is made.**
5. **R1-D6a applies:** changes are governed and additive. This decision authorizes **no field, default, identifier, schema or storage detail.** The `AccountingEntry` field list, the `"EQUITY"` value, `entry_id`, `balance_after` and all storage fields stay OPEN (R1-D6b).

## 2. Basis (what is approved and what is inference)
- **Approved and unchanged:** R1-D1 (Session 2 owns accounting semantics and posting shape; the persistence session maps Session 2's outputs and implements the adapter after Session 3 and before Session 4; Session 1 owns the journal interface); R1-D6b (four-part separation of `AccountingEntry`); R1-D6a; DEC-4-07 and the settlement rules (only a final `TRADE_NET` settlement moves Balance).
- **Inference, now adopted by the owner's decision:** that R1-D6b part 1 (domain semantics) belongs to Session 2. No earlier source stated it. The technical review and the evidence addendum recommended it. `TC-REC-006` is not relied on.
- **Where the owner decision differs from the owner package (Q1b):** the package recommended the persistence session as definer of `AccountingEntry`. This decision follows the technical review instead; the persistence session maps and persists only.

## 3. `RiskSnapshot` versus `RiskAssessment`: reconciliation result (S4-OI-02)
Evidence read (all draft or working documents; no approved decision names either type):
| Source | What it says |
|---|---|
| Contracts 3.8 B | `RiskSnapshot`: "Point-in-time evaluation of all circuit breakers", with draft fields `timestamp_ns, equity, adverse_equity, daily_loss_pct, weekly_loss_pct, drawdown_pct, breach_flags` |
| Contracts 4.4 | `evaluate_risk_limits(account, adverse_equity, profile) -> RiskAssessment`, which "evaluates 2% daily loss, 4% weekly loss, 15% max drawdown, and $8,000 ruin floor" |
| Session 4 blueprint R2 and section 5.1 | R2 is the breaker evaluation; its result type is open (S4-OI-02); "`RiskAssessment` is never defined, and `RiskSnapshot` has no stated relationship to it" |
| Session 4 blueprint R3, State Machine 3.1, Math Spec Eq. 15 | "snapshot" means the **period-opening equity capture**, a different thing that shares the word |
| Integration review (IX-OI-02) | Neither type has a stated owner or definition |

**Finding.** By description both types stand for the result of a breaker evaluation, so they may be the same responsibility. But `RiskAssessment` has no definition anywhere, so identity, containment or distinctness cannot be shown from the evidence. Inventing a definition to decide would break the instruction not to guess.
**Conflict recorded:** the Contracts name two result types for what looks like one evaluation (`RiskSnapshot` in 3.8 B, `RiskAssessment` in 4.4), and neither is defined as to relationship.
**Consequence under item 4:** no duplicate type is to be introduced. Whether Session 4 reuses `RiskAssessment`, keeps `RiskSnapshot` as a distinct type, or reconciles them into one is **open** and is settled by Session 4's design (S4-OI-02) or a further owner decision. The period-opening snapshot is not a `RiskSnapshot` (naming collision noted).

## 4. Issue effects (no status changed)
| Issue | Effect | Status |
|---|---|---|
| `OI-07` | The `AccountingEntry` assignment is recorded. The `RiskSnapshot` half is **not** assigned (open sub-question), and no assignment is yet recorded in every place the issue names (Runbook list, Contracts). Its complete acceptance criteria are not met | **OPEN** |
| `S4-OI-02` | Reconciliation attempted; `RiskSnapshot`/`RiskAssessment` unresolved; the other signatures (`process_ruin_liquidation`, `reconstruct_account_state`) are untouched | **OPEN** |
| `S2-OI-05`, `S2-OI-06` | Not decided. The settlement function, marker and adjustment shapes still need I-2 (AMB-03) | **OPEN** |
| `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `IX-OI-02`, `IX-OI-16` | Not decided. No interface, identifier rule, mapping, schema or hosting decision is made | **OPEN** |
Counts: **104 open, 4 resolved, 0 reopened.**

## 5. Documentation updated by this record
Decision Register (section 2 row and revision note); Contracts (notes at 3.8 B and 3.8 C); Runbook (notes at 3.2 and 3.4); Session 1, Session 2 and Session 4 blueprints (OI-07 and S4-OI-02 rows); reconciliation register (section 15); owner-decision handoff (I-3). Each edit is a dated annotation; no field, signature or test was added or removed.

## 6. Remaining ambiguity
- `RiskSnapshot` versus `RiskAssessment` (above).
- Hosting of the `AccountingEntry` dataclass (Session 1 `models.py` or a Session 2 module) is a separate R1-D6a decision and is not made here.
- Whether `AccountingEntry` stays in its draft form, changes, or is retired in favor of the settlement record plus the journal event payload is open (technical review section 4.2); this decision fixes who defines it, not what it contains.
- The persistence session has no name, scope, tests or estimate; the structural Runbook amendment for it is still unapplied.
- The Q2/Q3 settlement record shape (I-2) is still undecided, which the `AccountingEntry` derivation depends on.
