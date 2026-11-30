# GoldQuant v2.0: Phase 4 I-2 Decision Record (fill record, trade settlement record, settlement function)

**Date:** 30 November 2026. **Status:** DOCUMENTATION RECORD (with the same-day clarification in section 1A) of an owner decision approved for recording under the Project Owner's standing authorization to select the best technically justified recommendations. Not DEC-4-06, not implementation authorization. No transcript or signed artifact is established (R1-D7c; `AMB-05` stays OPEN).
**Baseline preserved:** G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. The Phase 4 baseline, the D14 addendum and frozen Phase 1 to 3B material are unedited.

## 1. Decision recorded
1. An individual **fill/execution record** and a **completed-trade settlement record** are separate domain concepts and must not be conflated.
2. **Session 2** owns their accounting semantics and the domain-level settlement posting output.
3. A **dedicated pure settlement function** belongs in `goldquant.core.accounting`.
4. **Balance posting is a separate operation** from pure trade settlement.
5. The **persistence session** maps approved Session 2 domain outputs to the finalized journal interface and implements persistence. It does not redefine accounting semantics.
6. Previously approved partial-close, proportional-allocation, final-reconciliation and pending-liquidation policies are **preserved** (section 3).
7. **No field, identifier, event schema, idempotency rule, storage detail or default is invented.** Each is recorded as a separate unresolved contract question (section 4).
8. **No Decimal precision value is selected or assumed.** The partial I-1 decision applies with its unresolved precision dependencies (`PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`).

## 1A. Clarification recorded the same day (owner decision under the standing authorization)
1. The completed-trade settlement record **is** the domain-level settlement posting output.
2. It is **not** a second, separate value derived from another settlement-output type.
3. The pure settlement operation **produces** this completed-trade settlement record.
4. `AccountingEntry` remains a **separate type** under I-3. Session 2 owns its domain definition and accounting semantics.
5. `AccountingEntry` is the **journal-facing accounting entry derived from the approved settlement output**.
6. The persistence session maps `AccountingEntry` to the finalized journal interface and persists it. It does not redefine settlement semantics.
7. The individual fill record remains **separate** from the completed-trade settlement record.
This resolves the relationship question left open in section 4 item 2 (which previously asked whether the settlement record is the posting output). It adds **no field, function signature, return-type detail, identifier, event schema, idempotency rule or storage detail.** It refines decision items 2 and 5 of section 1: where section 1 item 5 says the persistence session maps "approved Session 2 domain outputs", the journal-facing output it maps is `AccountingEntry`.

## 2. Basis
Approved and unchanged: DEC-4-07 (`ROUND_HALF_EVEN` to USD 0.01 once, on the single final net settlement of a completely closed trade); register P-07 items 1 to 4; OD-1 (commission accrual); the P4 invariant; P-03 and P-04 (unresolved swap marker and separate adjustment); Math Spec Eq. 10 (net realized P&L) and Eq. 11 (balance changes only by finally posted settlements); Contracts 3.6 (principle that a per-fill record never carries its own quantized net); R1-D1 section 2C (Session 2 owns accounting semantics and posting shape; the persistence session maps and persists); R1-D6a and R1-D6b; the I-3 record (separate `AccountingEntry`, defined by Session 2); A-2 (Session 2 may specify commission mechanics, accrual timing and commission as a settlement component); the partial I-1 policies. The decision follows the owner package Q2 and Q3 recommendations (a split; a dedicated pure settlement function in `goldquant.core.accounting`; balance posting separate).

## 3. Approved policies this decision preserves (not changed)
- **Partial close (D8):** discretionary partial closes are supported and produce provisional realized P&L at full precision; the position counts as completely closed, and its single net settlement posts, only when remaining volume is exactly zero (P-07 item 2). The provisional settlement is a derived reporting view, never stored cash and never added to equity (P-07 item 3).
- **Proportional allocation:** commission and swap are allocated to closed volume proportionally; entry commission allocated to closed volume is attribution only and creates no second accrual (OD-1, U-04 Option A). The remainder rule for non-terminating ratios is **not** decided here (`S2-OI-15`).
- **Final reconciliation:** allocations and totals reconcile exactly (P4 item 13), and partial-close amounts reconcile exactly into the single net settlement (Contracts 3.6).
- **Pending liquidation (ADR-001, P-06, P-08, D8-B):** a `PENDING_EXECUTION` position becomes `CLOSED` only on confirmed full-volume execution with the result durably recorded; forced liquidation is not delayed by an unresolvable swap (P-03); that settlement stays unposted under the A7 rule. No pending-liquidation behavior is changed.
- **Single quantization and single deduction:** commission and swap enter realization only as components of the one net settlement (Contracts 3.8 C note, OD-1).

## 4. Unresolved contract questions (recorded separately; none decided here)
1. **Names and representation of the two records.** Whether the fill record keeps `trade_id` or any other draft field, the names of both records, and the field lists (Contracts 3.6 states names are implementation details and OPEN). A split of the draft `Trade` is a governed Session 1 model addition under R1-D6a; its hosting is undecided.
2. **Relationship of the three concepts: DECIDED in section 1A** (settlement record = posting output; `AccountingEntry` separate and derived from it; fill record separate). **Still open:** the operation that derives `AccountingEntry` from the settlement record (its name, and whether it sits in Session 2 or is part of the persistence mapping), the field correspondence between the two types, and `AccountingEntry`'s fields (R1-D6b, I-3). The rule that no duplicate type may be introduced stands.
3. **Settlement function:** its name, signature, inputs, return type and its handling of the I-1 precision and inexact-operation rules.
4. **Balance posting operation:** how "posting" is expressed without I/O (for example, whether it returns a new `Account` value) is **not decided**. Only its separation from pure settlement is decided. The live account-state owner is `S4-OI-12`.
5. **P-03 and P-04 representation:** the unresolved-swap marker, the unposted status and the separate adjustment record (`S2-OI-06`).
6. **Full-precision net:** P-04 requires keeping the original full-precision net; where it is carried is part of item 1.
7. **Identifiers:** P-07 item 1 approves the principle (run ID, position ID, per-position sequence); no format is defined, and no core model has a run ID (`S4-OI-16`, `IX-OI-06`).
8. **Journal event schema, idempotency rule, storage detail, dispatch and receipt contract:** none exist (`S4-OI-05`, `IX-OI-05`).
9. **Aggregation** across positions and equity (`S2-OI-11`), the remaining Session 2 functions and signatures (`S2-OI-02`), and `reason` versus `reason_code` (`S2-OI-14`).
10. **Decimal precision and non-division exactness:** the I-1 dependencies (precision value, silent-rounding detection, bounds for tick value, swap, slippage, commission, equity and position count).
11. **Allocation remainder rule** (`S2-OI-15`, group D-1) and **equity precision for persistence** (`AMB-09`, group D-2).

## 5. Issue reconciliation against complete acceptance criteria
| Issue | Acceptance criterion (from its source) | Result | Status |
|---|---|---|---|
| `AMB-03` | "Owner decision required: confirm whether P-07 closes the `Trade` split, or leave it OPEN with a stated route" (Ambiguity Notes AMB-03; register row: "Whether P-07 items 1 to 4 close the Trade split") | **Met.** P-07 items 1 to 4 approve identifiers, exact remaining volume, the provisional reporting view and commission sourcing; they do not decide a record split. This decision states that explicitly and decides the split itself (item 1 above), with the settlement function home in Session 2. The Contracts 3.6 flag ("split is OPEN") and the Session 2 blueprint rows are updated in this pass. The names and fields are not part of the issue and are tracked by `S2-OI-05`, `S2-OI-06`, `IX-OI-16` | **RESOLVED** (approved owner decision; closure record in reconciliation register section 17) |
| `S2-OI-05` | A function must be named for net settlement, quantization and balance posting; where the single `ROUND_HALF_EVEN` happens and how posting is expressed without I/O must be defined (Session 2 blueprint, Runbook 3.2, Contracts 3.6 and 3.8 C) | **Partly met.** Home decided (a dedicated pure function in `goldquant.core.accounting`) and the posting separated from it. No function is named, no signature or return type exists, and the I/O-free expression of posting is not decided | **OPEN** Clarification (section 1A): the settlement record is the posting output and is produced by the pure settlement operation, but this still names no function, signature or return-type detail, and does not define the I/O-free form of balance posting. |
| `S2-OI-02` | Functions for equity, partial close, commission accrual, net settlement and balance update, and a `accrue_daily_swap` signature; reconcile the Contracts' four functions with the Runbook's five | **Partly met** for net settlement and balance update (roles decided, no names or signatures). Equity, partial close, commission accrual and swap accrual remain unspecified, and the function lists are not reconciled | **OPEN** |
| `S2-OI-06` | A function, field and test for P-03 and P-04 | Not met. Principles approved earlier; representation undecided | **OPEN** |
| `S2-OI-11`, `S2-OI-14`, `S2-OI-15`, `S2-OI-09`, `S2-OI-10` | Aggregation function; reason constraint; remainder rule; fixture inputs | Not addressed | **OPEN** |
| `IX-OI-16` | Whether Session 1 may be accepted with deferred field needs | Not decided; the split's hosting and names remain open | **OPEN** |
| `OI-07`, `IX-OI-05`, `S4-OI-05`, `IX-OI-06`, `S4-OI-16`, `S4-OI-17` | See I-3 and the journal group | Unchanged | **OPEN** |
**Status changes this pass: one.** `AMB-03` OPEN to RESOLVED. Counts: **103 open, 5 resolved, 0 reopened.**

## 6. Documentation updated
Decision Register (section 2 rows and notes, including the clarification); Contracts (notes at 3.6 and 4.1); Runbook (note at 3.2 and a note under the R1-D1 persistence-session paragraph); Session 2 blueprint (rows `AMB-03`, `S2-OI-02`, `S2-OI-05`); Traceability Matrix (REQ-07 and REQ-027); remaining-decisions file (persistence-session planning note); reconciliation register (section 17 with the `AMB-03` closure record, and section 18 for the clarification); owner-decision handoff (I-2). All are dated annotations; no field, signature or test was added or removed.

## 7. Next decision group in dependency order
`D-1` (remainder rule, `S2-OI-15`), which extends this decision and needs only the I-1 context behavior (not a precision value); then `D-2` (equity precision, `AMB-09`), then `D-3` (Session 1 acceptance with deferred fields, `IX-OI-16`, now unblocked by I-2 and I-3 but needing the hosting decision). `D-4` (journal interface and identifiers) still needs the unapplied persistence-session Runbook amendment.
