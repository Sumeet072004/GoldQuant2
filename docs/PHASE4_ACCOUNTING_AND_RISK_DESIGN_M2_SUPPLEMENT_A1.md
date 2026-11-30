# GoldQuant v2.0: Phase 4 Accounting and Risk Design, M2 Supplement (A-1: adverse bar evaluator ownership)

**Status:** Governed supplement (route M2, the route D14 Option A describes). Created 30 November 2026. **Approval:** the Project Owner's explicit approval of A-1 (Session 2 owns `calculate_adverse_bar_pnl`, with a supplement row covering baseline lines 482 and 443), given in the working session of 30 November 2026 and relayed to the assistant. **No transcript or signed artifact is established** (R1-D7c: the existing typed owner-approval process is retained; assistant-maintained records are not independent owner signatures).
**Scope:** two supersession rows, M2-1 and M2-2, to `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`. Nothing else.

## 1. Governance
- `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` is **not edited**. Its SHA-256 (`a6c66be77c37eeb6667b93acb7a8bd2280b02ddbc737b0408217ad425a8f769d`) and that of `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` (`2a66eb63e3925b0a9e21aad5f829dfecc2be95835239acb4e8fbbd6d49c7af49`) are unchanged by this supplement.
- Where this supplement and the baseline differ on the two lines below, this supplement governs, on the same footing as the D14 addendum (addendum section 1).
- This supplement does not approve DEC-4-06, does not authorize implementation, and does not decide R1-D3b, A-2, A16 or anything else.

## 2. Rows

| # | Location (baseline) | Exact old text | Exact new wording | Implements | Type | Why required |
|---|---|---|---|---|---|---|
| M2-1 | line 482 (Proposed Session 3, `Proposed Scope`) | `- Proposed Scope: Implements fixed $100 risk sizing function, volume step flooring, min-lot budget rejection, stop/target trigger evaluators, same-bar stop-first resolver, and adverse bar extreme evaluator.` | `- Proposed Scope: Implements fixed $100 risk sizing function, volume step flooring, min-lot budget rejection, stop/target trigger evaluators, and same-bar stop-first resolver. The adverse bar extreme evaluator is not Session 3 scope. It is owned by Session 2 (`calculate_adverse_bar_pnl` in `goldquant.core.accounting`).` | R1-D3a, A-1 approval | Supersedes (kind 3) | The line assigned the evaluator to Session 3; the owner assigned it to Session 2. |
| M2-2 | line 443 (section 9.1 item 4, test list for `tests/unit/core/test_triggers.py`) | `   - Adverse extreme equity evaluates at $Low_{bid}$ for longs and $High_{ask}$ for shorts.` | `   - (Moved to Session 2.) The adverse extreme equity check, which evaluates at $Low_{bid}$ for longs and $High_{ask}$ for shorts, belongs to the adverse bar evaluator and is tested with it in `tests/unit/core/test_accounting.py`, not in `test_triggers.py`.` | R1-D3a, A-1 approval | Supersedes (kind 3) | The test bullet sat under the Session 3 trigger test file; the evaluator it tests is now Session 2's. |

## 3. What this supplement decides and what it leaves open
- **Decided:** the owner of the adverse bar extreme evaluator (Math Spec Eq. 6, feeding Eq. 13 Adverse Equity) is **Session 2**. Behavior and formulas are unchanged. Session 3 needs nothing from it.
- **Line 477** (Session 2 scope, "equity tracking") is read together with this supplement and is not changed.
- **Not decided:** the placement and ownership of `TC-ADV-003` (R1-D3b, `S2-OI-03`, still OPEN). M2-2 moves only the baseline's adverse-extreme-equity bullet. Which of `TC-ADV-001..006` stay in `test_accounting.py` and where `TC-ADV-003`'s intra-bar ruin-trigger assertion lives remain with R1-D3b. No test is created, moved or split by this supplement.
- **`S3-OI-01`:** the valuation-ownership part is satisfied. The issue stays OPEN because its "and its tests" part depends on R1-D3b.
