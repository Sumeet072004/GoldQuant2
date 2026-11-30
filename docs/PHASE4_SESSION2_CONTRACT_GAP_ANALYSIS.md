# GoldQuant v2.0: Phase 4 Session 2 Contract Completeness and Dependency Audit

**Date:** 30 November 2026.
**Document status:** DOCUMENTATION AUDIT, GAP ANALYSIS AND OWNER-DECISION PACKAGE. **Nothing here is an approval, a decision or an implementation authorization.** It is not DEC-4-06. It changes no frozen artifact, no gate and no issue status. **The Session 2 domain-level output contract is NOT complete, and this document does not label it complete.**

**Governance baseline (unchanged):** G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open issues 104, resolved 4, reopened 0.

**Ownership baseline (R1-D1, approved for recording, record §2A and §2C):** Session 2 owns accounting semantics and posting shape. Session 1 owns the broker-independent journal interface. The separate persistence session (after Session 3, before Session 4) owns mapping Session 2's accounting outputs to the finalized interface and the SQLite adapter. Session 4 owns integration and recovery orchestration. Session 2 must not finalize journal mapping or depend on persistence. This document designs no journal method, event ID, idempotency rule, storage schema or dispatch or receipt contract.

**Sources read for this audit** (the relevant sections, with cross-references followed): Runbook §2 to §4; Session 2 blueprint §2 to §13; Contracts §1.2, §3.5 to §3.8 and §4; Math Specification Equations 1 to 15; Decision Register §2 (D1 to D15, P-01 to P-16, U-04, U-10, OD-1, OD-9, PC-EQUITY, R1 rows); D14 addendum A4 to A8; Traceability Matrix rows REQ-04 to REQ-07, REQ-011 and REQ-027; Session 2 test mapping (blueprint §13); issue register §4; integration review IX-OI-02 to IX-OI-05; the Round 1 record and remaining-decisions package. **Not re-read line by line for this audit:** the full Test Catalog bodies (test status is taken from blueprint §13, which cites the catalog and fixture sheet), the Session 1 and Session 3 blueprints (checked by search for journal and Session 2 dependencies only), and the Traceability Matrix rows not listed above.

---

## 1. Result in one paragraph

The **accounting semantics** are largely settled by approved decisions: net settlement and the single quantization (DEC-4-07, Equation 10), the balance rule (Equation 11), the equity formulas (Equations 12 and 13, P4 invariant), partial-close and commission principles (D8, U-04, OD-1, P-07), and the unresolved-swap and correction policies (P-03, P-04). What is **missing** is the *shape* of the outputs: no function is named for settlement, aggregation, swap accrual or partial close; no field names exist for remaining volume, provisional realized P&L, the unresolved-swap marker or the adjustment record; the Decimal context, remainder rule, conversion-rate input, exception hierarchy and the ownership of `AccountingEntry` and `RiskSnapshot` are undecided. These are owner decisions or specification work, so **no issue can be closed** by this audit. A complete contract needs the decisions in section 7.

---

## 2. Contract inventory: 14 areas

Classes: **Fully specified** (an approved source states it), **Partial**, **Missing**, **Conflicting**, **Awaiting owner decision**.

| # | Area | Class | What is settled (source) | What is not |
|---|---|---|---|---|
| 1 | Domain entities and ownership | **Partial, with a conflict** | `Position`, `Trade`, `Account`, `ExecutionPrice`, `BrokerProfile` are Session 1 shapes (Runbook §3.1, Contracts §3.5 to §3.8 A). Accounting logic is Session 2 (Runbook §3.2). | `AccountingEntry` and `RiskSnapshot` have no session (`OI-07`). The `Trade` record mixes fill-level and trade-level data, and its split is open (Contracts §3.6, `AMB-03`). |
| 2 | Accounting event and posting semantics | **Fully specified (semantics); Missing (shape)** | Only a final `TRADE_NET` settlement moves Balance; commission and swap are components; provisional partial-close amounts post no cash; independent fee debits need separate owner authorization (Contracts §3.8 C note; Math Spec Eq. 8, 10, 11; register §1 settlement model; R1-D6b part 1). | How "posting" is expressed without I/O (`S2-OI-05`); whether `AccountingEntry` is the posting shape or something else (section 4). |
| 3 | Inputs and outputs | **Partial** | Four draft signatures: `calculate_fill_price`, `calculate_unrealized_pnl`, `calculate_adverse_bar_pnl`, `calculate_realized_trade` (Contracts §4.1, draft shapes, not approved). | `accrue_daily_swap` has no signature (`S2-OI-02`). No settlement, aggregation, partial-close or equity function (`S2-OI-02`, `S2-OI-05`, `S2-OI-11`). No conversion-rate input (`S2-OI-12`). `calculate_realized_trade` cannot express a partial close. |
| 4 | Required fields and types | **Partial** | `Position.accumulated_swap` (signed), `accumulated_commission` (nonnegative), `Account.balance`, `equity`, `adverse_equity`, `Trade.net_realized_pnl` have stated meaning (Contracts §3.5 to §3.7). All money is `Decimal`; timestamps are UTC nanosecond `int` (Contracts §1.2). | Field names for remaining volume, provisional realized P&L, accrued swap and accrued commission on `Account`, the unresolved-swap marker, close identifiers and the adjustment record (register U-04; Contracts §3.5, §3.7). `Position.liquidation_status` literals predate D14 A3 (`OI-10`). |
| 5 | Decimal precision and rounding | **Fully specified (rounding boundary); Awaiting owner decision (context, equity persistence)** | One `ROUND_HALF_EVEN` to USD 0.01 on the net settlement of a completely closed trade; full precision elsewhere; equity is not quantized (DEC-4-07; Math Spec Eq. 10 to 12; D14 A6, A8). | Decimal context precision, traps and local versus caller context (`OI-06`, `S2-OI-08`). Persisted or reported equity precision (`AMB-09`). |
| 6 | Accounting invariants | **Fully specified** | Equations 11 to 13; `Account` invariants (Contracts §3.7); P4 invariant items 1 to 13 (register §2); D14 A4 and A5. | The frozen baseline text on the ruin trigger still says "total equity" (`AMB-11`, A16 deferred, not part of this audit). |
| 7 | Partial-close and full-close treatment | **Fully specified (policy); Missing (representation); Awaiting owner decision (remainder)** | D8, U-04 Option A, PC-EQUITY, P-07 (identifiers from run ID, position ID and per-position sequence; remaining volume exact; completely closed means exactly zero). | Representation (U-04 details). A remainder rule for non-terminating allocation ratios, for example 0.01 of 0.03 lots (`S2-OI-15`). |
| 8 | Commission, swap, spread and slippage | **Partial** | Fill prices and spread in fills (Eq. 1 to 4, Architecture Rules 1 to 3). Modeled slippage adverse and from the versioned D2 configuration, missing value fails closed (D2, P-16). Commission timing (OD-1) and the Standard Demo zero-commission observation. Swap formula, points method only, signed, never quantized daily (Eq. 9, OD-7). | Which fills are commission-bearing and commission values beyond zero (`Checklist E-05`). `SYMBOL_POINT` and the swap schedule (`Checklist E-02`, `E-04`), the schedule data model, weekday attribution, Friday (`AMB-06`, `AMB-07`, U-10.5 part C). The modeled versus actual execution split and the U-12 fields (`S2-OI-04`). How a caller states "closing a long or short" (`S2-OI-07`). |
| 9 | Corrections and adjustments | **Fully specified (policy); Missing (representation)** | P-03: forced liquidation not delayed; unresolvable swap recorded with an explicit unresolved marker; settlement stays unposted. P-04: a correction recomputes the full-precision net, quantizes once and posts the difference as a separate visible adjustment; the original full-precision net is kept. | No function, field or test (`S2-OI-06`). Equity treatment of an unposted settlement (`S4-OI-17`, a Session 4 issue). |
| 10 | Deterministic calculation and ordering | **Partial** | Identifiers derive from run ID, position ID and sequence, never from time or randomness (P-07, OD-10). D1 liquidation order is Session 4. | "Pure function, no clock, no I/O" is a blueprint RECOMMENDATION and Contracts §1.2 wording, not a separate approval. Run ID has no field (`S4-OI-16`). Decimal context (area 5). |
| 11 | Error and invalid-input behavior | **Partial, awaiting owner decision** | The behaviors in blueprint §7, each tied to a cited decision (D2, P-16, P-03, Math Spec validity conditions, Architecture Rules 12 and 13). | The exception hierarchy and names (`AMB-10`, `AMB-16`, `IX-OI-01`). Which exception for an unsupported currency (`AMB-16`). |
| 12 | Relationship to `RiskSnapshot` and `AccountingEntry` | **Missing, awaiting owner decision** | `AccountingEntry` is a double-entry record appended to the D7 journal; commission and swap enter only inside `TRADE_NET` (Contracts §3.8 C). `RiskSnapshot` is a point-in-time evaluation of breakers (§3.8 B). R1-D6b separates domain semantics, interface, mapping and persistence ownership. | Which session defines each shape (`OI-07`). Whether the posting shape *is* `AccountingEntry`. The `"EQUITY"` entry type is a draft value with no approval. |
| 13 | Traceability to approved decisions | **Partial** | RTM rows REQ-04 to REQ-07, REQ-011 and REQ-027 cover fills, fees, adverse valuation and rounding. | No RTM rows for partial close, commission, P4 equity, snapshots, resets, D1, D15 or journal durability (`IX-OI-18`). `REQ-024` and `REQ-025` name `core.accounting` against other sessions. |
| 14 | Acceptance criteria and test coverage | **Partial, with a conflict** | Runbook §3.2 lists 32 tests (`TC-PRC` 8, `TC-PNL` 10, `TC-FEE` 8, `TC-ADV` 6). Fixture statuses are in blueprint §13. | `TC-DEC-008..010` are assigned by proposal only (`S2-OI-01`). `TC-PRC-007/008`, `TC-PNL-009/010`, `TC-FEE-007`, `TC-ADV-003/004/005` lack inputs (`S2-OI-10`). `TC-DEC-010` has no inputs (`S2-OI-09`). `TC-FEE-008` is blocked. `TC-ADV-003` mixes Session 2 and Session 4 behavior (`S2-OI-03`, R1-D3b open). Eight proposed tests (`TC-PCL`, `TC-COM`, `TC-EQ`) are not approved. |

**Prerequisites outside Session 2 that also affect its final scope:** R1-D3a (does Session 2 own `calculate_adverse_bar_pnl`?) and R1-D3b (`TC-ADV-003`) are OPEN. The Session 2 contract cannot be final while R1-D3a is open. This audit does not decide either.

---

## 3. Consolidated Session 2 domain-level output inventory (partial, not a complete contract)

"Approval" means the status of the source. "Name" means whether a field or function name exists. Nothing below adds a mandatory field, default, event identity, formula or guarantee.

| Output or behavior | Source | Approval status | Name status |
|---|---|---|---|
| Modeled fill price: Ask plus slippage for buys, Bid minus slippage for sells, exits on the adverse side | Math Spec Eq. 1 to 4; Architecture Rules 1 to 3 | Approved policy (D2, P-16) | `calculate_fill_price` and `ExecutionPrice` are draft shapes |
| Floating P&L on remaining open volume | Eq. 5; P4 invariant item 3 | Approved policy | `calculate_unrealized_pnl` (draft shape) |
| Adverse unrealized P&L at bar extremes | Eq. 6; Rule 8; U-13 | Approved policy; **function ownership is R1-D3a (OPEN)** | `calculate_adverse_bar_pnl` (draft shape) |
| Gross realized P&L (signed, full precision) | Eq. 7; U-10.1 | Approved policy | Inside `calculate_realized_trade` (draft); record split open |
| Commission accrual (nonnegative, accrues at the fill, no second deduction) | Eq. 8; OD-1; P4 invariant items 5 to 7 | Approved policy; values only for the Standard Demo zero observation | Field `Position.accumulated_commission` (draft); function none |
| Swap accrual (signed, points method, never quantized daily, no accrual without an approved schedule entry) | Eq. 9; D11 A1 to A7; OD-7; D14 A7 | Approved policy; values blocked by evidence | `accrue_daily_swap` named, no signature; field `Position.accumulated_swap` (draft) |
| Provisional realized P&L from a partial close (signed, full precision, enters economic equity at once, posts no cash) | PC-EQUITY; U-04 Option A; P4 invariant item 2 | Approved policy | **Name missing** |
| Remaining open volume (exact `Decimal`; completely closed means exactly zero) | P-07 item 2 | Approved principle | **Name missing** |
| Single net settlement: gross minus commission plus signed swap, quantized once, `ROUND_HALF_EVEN` to USD 0.01, only for a completely closed trade | Eq. 10; DEC-4-07; D14 A6, A8 | Approved | **Function and return type missing** (`S2-OI-05`); `Trade.net_realized_pnl` is a draft field |
| Balance update from posted net settlements only | Eq. 11; P4 invariant item 1 | Approved | Shape of "posting" missing (`S2-OI-05`) |
| Economic Equity and Adverse Equity values | Eq. 12, 13; P4 invariant; D14 A4, A5 | Approved | **No aggregation function** (`S2-OI-11`); `Account.equity` and `adverse_equity` exist; provisional, swap and commission terms have no `Account` field |
| Unresolved-swap marker and unposted settlement | P-03 | Approved policy | **Representation missing** (`S2-OI-06`) |
| Correction as a separate visible adjustment (the difference) | P-04 | Approved policy | **Representation missing** (`S2-OI-06`) |
| Typed errors for invalid input | Blueprint §7 (sources cited) | Behaviors approved where cited; blueprint list is a draft | Hierarchy open (`AMB-10`) |

---

## 4. The ownership questions this audit cannot settle

**`OI-07` exact unresolved question.** Which session defines the immutable data shapes `RiskSnapshot` and `AccountingEntry`? Runbook §3.1 lists the Session 1 models and omits both. No session scope names them. R1-D1 now says Session 2 owns "accounting semantics and posting shape" and the persistence session owns the mapping. It does not say whether the posting shape **is** `AccountingEntry`, or whether `AccountingEntry` is a journal-side record that the persistence session defines. That is the exact gap.

**Recommendation (not a decision, and not an assignment).** If the owner wants the smallest change: Session 2 defines the I/O-free posting output as part of its domain contract, and the owner states whether that output is the `AccountingEntry` of Contracts §3.8 C or a different value; `RiskSnapshot` is produced by the Session 4 risk logic, so its shape would be specified with Session 4 and added to Session 1 only through R1-D6a (governed additive change). This follows the producer-defines-shape pattern, but no source states it.

**`IX-OI-05` / `S2-OI-05` boundary (clarified earlier, record §2B and §2C):** the posting *shape* is Session 2's; the *mapping* to journal operations belongs to the persistence session. The persistence session therefore consumes Session 2's output contract, which does not exist yet (this document's section 3 shows why).

---

## 5. Dependency matrix

| Dependency | Required by | Prerequisite | Current status | Blocking effect |
|---|---|---|---|---|
| Session 1 domain models (`Position`, `Trade`, `Account`, `ExecutionPrice`, `BrokerProfile`) | Session 2 | Governed field additions for remaining volume, provisional realized P&L, accrued swap and commission terms, marker (R1-D6a; U-04) | Draft; field names open | Session 2 cannot finalize signatures or returns |
| Session 1 broker-independent journal interface | Persistence session; Session 4 | Owner-approved interface text, defined by Session 1 (R1-D1); event and identifier rules (`IX-OI-06`) | Not defined | Persistence mapping and Session 4 journal-dependent work cannot be finalized. **Session 2 is not blocked by it** (R1-D1) |
| Session 2 domain-level output contract | Persistence session (mapping); Session 4 (equity inputs) | Decisions in section 7 (items 1 to 8) | **Incomplete** (this document) | Persistence session has nothing to map and cannot start its mapping |
| Session 2 scope (`calculate_adverse_bar_pnl`, `TC-ADV-003`) | Session 2 contract; Session 4 | R1-D3a, R1-D3b | OPEN | Scope and test list for Session 2 cannot be final |
| Decimal context rule | Sessions 1, 2, 3, 4 | Owner decision (`OI-06`) | Open | Determinism and "no intermediate rounding" cannot be tested |
| Conversion-rate input and currency set | Session 2 (Eq. 5 to 9), Session 3 | `S2-OI-12`, `AMB-16` | Open | Non-USD behavior cannot be specified; USD is 1.0 |
| Swap schedule data model, `SYMBOL_POINT`, swap evidence | Session 2 (swap) | `Checklist E-02`, `E-04`; U-07, U-11 | Missing | Swap stays fail-closed; `TC-FEE-003..006`, `009` stay hypothetical; `TC-FEE-008` blocked |
| Commission schedule evidence | Session 2 (non-zero commission) | `Checklist E-05` | Missing | Only the Standard Demo zero observation is usable |
| Session 3 independence | Session 3 | R1-D2: design against Session 1 only; no Session 2 import | Approved limit | Session 3 cannot reuse Session 2 arithmetic; if R1-D3a moves the adverse evaluator to Session 3 the arithmetic is duplicated |
| Persistence-session entry conditions | Persistence session | Governed Runbook amendment; scope, tests and estimate specification; finalized Session 1 interface; complete Session 2 output contract; DEC-4-06 | None met | The structural Runbook amendment stays **unapplied** |
| Session 4 journal-dependent integration and recovery | Session 4 | Finalized interface; the persistence adapter; `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `S4-OI-17` | Open | `TC-REC`, `TC-DUR`, `TC-LIQ-009/010` fixtures cannot be finalized |
| `IX-OI-05`, `S4-OI-05` | Session 4; persistence session | Interface, identifier and idempotency rules, mapping, scope, Runbook amendment | OPEN | See section 6 |

---

## 6. Issue review against full acceptance conditions

**No issue is closed or reopened.** Counts stay **104 open, 4 resolved, 0 reopened**. IDs are not renamed or merged.

| Issue | Acceptance condition (from the register) | Exact remaining gap | Status |
|---|---|---|---|
| `S2-OI-05` | A function (or shape) for net settlement, quantization and balance posting, without I/O | The semantics are settled; no function, return type or posting shape exists; `Trade` split open (`AMB-03`); depends on owner decision 2 and 3 below | OPEN |
| `S2-OI-06` | Function, field and test for P-03 and P-04 | Policy approved; no representation or test; the catalog's "new proposed vector for P-03" is not in the proposed list | OPEN |
| `IX-OI-05` | An owner and a defined cross-session journal interface | Ownership answered by R1-D1; no interface, identifiers, atomic groups or mapping exists | OPEN |
| `S4-OI-05` | A session or component that defines the journal and persistence | Ownership answered; no interface, no persistence-session scope, no Runbook entry or estimate | OPEN |
| `OI-07` | Session assignment for `RiskSnapshot` and `AccountingEntry` | Not decided (section 4) | OPEN |
| `S2-OI-02`, `S2-OI-11` | Functions and signatures for equity, partial close, commission, settlement and swap; an aggregation function | None defined | OPEN |
| `S2-OI-03` | Owner of `TC-ADV-003` | R1-D3b is OPEN | OPEN |
| `S2-OI-04` | Session for the modeled and actual execution paths and U-12 fields | No assignment | OPEN |
| `S2-OI-07`, `S2-OI-12`, `S2-OI-13`, `S2-OI-14` | Closing-side expression; conversion rate input; quote freshness limit; `reason` constraint | Each needs a specification or owner decision (section 7) | OPEN |
| `S2-OI-08`, `OI-06` | Decimal context behavior | Owner decision | OPEN |
| `S2-OI-15` | Remainder rule for non-terminating allocation ratios | Owner decision | OPEN |
| `S2-OI-01`, `S2-OI-09`, `S2-OI-10`, `S2-OI-16` | Test assignment; fixture inputs; whether DEC-4-02 gates Session 2 | Owner decision or fixture specification | OPEN |
| `AMB-03`, `AMB-09`, `AMB-10`, `AMB-16`, `IX-OI-02`, `IX-OI-04`, `IX-OI-18` | `Trade` split; equity persistence precision; exception hierarchy; currency error type; shared result types; equity aggregation owner; RTM rows | Open decisions or specification gaps | OPEN |

---

## 7. Minimal owner-decision package (questions; recommendations are separate and are not decisions)

| # | Decision needed | Issues | Recommendation (engineering view, not a decision) |
|---|---|---|---|
| 1 | Is Session 2's posting shape the `AccountingEntry` of Contracts §3.8 C, or a different I/O-free value? Which session defines `AccountingEntry` and `RiskSnapshot`? | `OI-07`, `S2-OI-05` | Session 2 defines the posting output; the owner states whether it is `AccountingEntry`; `RiskSnapshot` is specified with Session 4 (section 4) |
| 2 | How the `Trade` record splits fill-level and trade-level data, and where the settlement function lives | `AMB-03`, `S2-OI-05` | Separate fill record from completed-trade settlement record, as Contracts §3.6 already implies; names to be supplied by the owner |
| 3 | Where the single quantization happens and what it returns (a settlement function or inside `calculate_realized_trade`) | `S2-OI-05`, `S2-OI-02` | One named settlement function that quantizes once and returns a value, with no I/O |
| 4 | Decimal context: precision, traps, rounding, local versus caller context | `OI-06`, `S2-OI-08` | Decide once for all sessions before Session 1 validators are written |
| 5 | Remainder rule for non-terminating allocation ratios | `S2-OI-15` | Assign the residue to the final closing allocation so totals reconcile exactly (an engineering proposal; no source states it) |
| 6 | Representation of the unresolved-swap marker and the A7 adjustment record | `S2-OI-06` | Add them to the domain contract as governed additions (R1-D6a), names from the owner |
| 7 | Conversion-rate input, accepted currency set and the exception for an unsupported currency | `S2-OI-12`, `AMB-16`, `AMB-10` | Add an explicit rate input that fails closed when missing; USD stays 1.0 |
| 8 | Persisted and reported equity precision | `AMB-09` | Keep full precision in domain values; decide any rounding only at the persistence boundary |
| 9 | R1-D3a and R1-D3b (prerequisites for Session 2 scope) | `S3-OI-01`, `S2-OI-03` | See `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` §2 and §3 |
| 10 | `accrue_daily_swap` signature and the schedule data model, once swap evidence exists | `S2-OI-02`, U-07, U-11 | Defer until `Checklist E-02` and `E-04` exist; keep fail-closed |
| 11 | Session 2 acceptance list: `TC-DEC-008..010` assignment; modeled versus actual split; whether DEC-4-02 still gates Session 2 | `S2-OI-01`, `S2-OI-04`, `S2-OI-16` | Assign `TC-DEC-008/009` to Session 2 (their inputs are complete); the rest needs the owner |

Nothing in this table is approved.

---

## 8. Consistency findings (no correction made)

- **Package §8 versus IX-OI-05:** reconciled by the clarification in the Round 1 record §2B. Original texts untouched.
- **Session 2 blueprint versus Contracts:** consistent that the draft signatures are four and the Runbook names five functions (`S2-OI-02`).
- **Contracts `Position.liquidation_status` literal set versus D14 A3:** the Contracts text predates A3 (`OI-10`, open). Not a Session 2 correction.
- **Runbook §3.2 scope and R1-D3a:** the Runbook and RTM assign the adverse evaluator to Session 2; the frozen baseline line 482 assigns it to Session 3. Unchanged, open.
- No document was corrected, because every correction would need a decision above.

---

## 9. What this document does not do

It does not approve or decide anything, close or reopen any issue, apply A16, change a gate or authorize DEC-4-06. It does not edit the frozen baseline, the D14 addendum, the Runbook, the Contracts, the Traceability Matrix, the Test Catalog or any source file. It does not apply the structural Runbook amendment, create the persistence session, or design a journal method, event ID, idempotency rule, storage schema or dispatch or receipt contract.
