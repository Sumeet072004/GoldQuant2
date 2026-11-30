# GoldQuant v2.0: Phase 4 Accounting and Risk Design, M2 Supplement (A-2: DEC-4-02 scope for Session 2)

**Status:** Governed supplement (route M2, the route D14 Option A describes). Created 30 November 2026. **Approval:** the Project Owner's explicit approval, dated 2026-11-30, of A-2 **Option B, kind 3**, given in the working session and relayed to the assistant. **No transcript or signed artifact is established** (R1-D7c: the existing typed owner-approval process is retained; assistant-maintained records are not independent owner signatures).
**Scope:** one supersession row, M2-3, to `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` line 498 (the DEC-4-02 row of section 11). It follows `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md` (rows M2-1 and M2-2).

## 1. Governance
- `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` is **not edited**. Its SHA-256 (`a6c66be77c37eeb6667b93acb7a8bd2280b02ddbc737b0408217ad425a8f769d`) and that of `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` (`2a66eb63e3925b0a9e21aad5f829dfecc2be95835239acb4e8fbbd6d49c7af49`) are unchanged by this supplement.
- Where this supplement and the baseline differ on the cell below, this supplement governs, on the same footing as the D14 addendum.
- This supplement does not approve DEC-4-06, does not authorize implementation, and does not decide any other item.

## 2. Row

| # | Location (baseline) | Exact old text | Exact new wording | Implements | Type | Why required |
|---|---|---|---|---|---|---|
| M2-3 | line 498, DEC-4-02 row, last cell | `**YES** (Blocks fee accounting in Session 2)` | `**YES, for unevidenced fee behavior only.** For Session 2, DEC-4-02 blocks only the fee behavior that lacks evidence: identification of commission-bearing fills, the entry/exit leg split, any non-zero commission value, and any account other than the owner-confirmed Standard Demo. It does not block Session 2 from specifying commission calculation mechanics, accrual timing, commission as a component of the single net settlement, explicit-zero Standard Demo handling, and fail-closed rejection when a required non-zero commission schedule is unavailable or unapproved.` | A-2 approval; P-07 item 4, OD-1, P4, DEC-4-07 | Supersedes (kind 3) | The old cell blocked all fee accounting in Session 2, which over-blocked relative to approved P-07 item 4. |

## 3. Terms of the decision
1. **Permitted for Session 2 to specify:** commission calculation mechanics (Math Spec Eq. 8 as a function of a supplied rate); accrual timing (OD-1); commission as a component of the single net settlement (Eq. 10, DEC-4-07); explicit-zero Standard Demo handling; fail-closed rejection when a required non-zero commission schedule is unavailable or unapproved.
2. **Preserved requirement:** non-zero commission needs an owner-approved schedule entry (P-07 item 4). Until then only the Standard Demo owner-confirmed zero observation is used. No commission value, schedule or tier is created or approved here.
3. **Status of DEC-4-02 is unchanged:** "Partially Evidenced; Live/Tier Scope Unresolved" in the baseline, and "unresolved for closure" per D14 addendum A10. Only the blocker cell is superseded. Baseline line 71 (`commission_schedule` "blocks DEC-4-02") is read together with this row and is not changed.
4. **E-05 stays OPEN** (commission schedule and leg evidence). **G4 stays NOT MET.** G1 MET, G2 NOT MET, G3 MET, G5 NOT SATISFIED. DEC-4-06 remains NOT AUTHORIZED.
5. **Not an acceptance of the G4 fail-closed scoping.** This decision fixes Session 2 fee scope only. It does not accept the Readiness Tracker's proposed fail-closed scoping (Tracker lines 33 and 47), which R1-D7a left unaccepted, and it is not a route to satisfy G4 without E-05.
6. **S2-OI-16 stays OPEN.** Its acceptance condition is not shown to be met by recording this decision; closure needs its own verification under the reconciliation register's method.
