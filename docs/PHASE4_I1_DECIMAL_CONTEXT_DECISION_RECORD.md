# GoldQuant v2.0: Phase 4 I-1 Decision Record (Decimal context and numeric policy)

**Date:** 30 November 2026. **Status:** DOCUMENTATION RECORD of the proposed I-1 decision, recorded under the Project Owner's standing authorization to select the best technically justified recommendations. **PARTIAL: the precision value is NOT decided.** Not DEC-4-06, not implementation authorization. No transcript or signed artifact is established (R1-D7c).
**Baseline preserved:** G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. The Phase 4 baseline, the D14 addendum and all frozen Phase 1 to 3B material are unedited (`src/goldquant/data/decimal_contract.py` was read, not changed). DEC-4-07 (`ROUND_HALF_EVEN` to USD 0.01 on the single final net settlement) is untouched. **No issue status changed.**

## 1. Policies recorded (the proposed I-1 decision)
1. Use an **explicit local Decimal context**. Never rely on the caller's ambient context.
2. **Reject binary floating-point inputs** at financial calculation boundaries (consistent with Contracts 1.2: no `float` anywhere in the domain).
3. **Trap** `InvalidOperation`, `DivisionByZero` and `Overflow`.
4. **Do not globally trap `Inexact` or `Rounded`.** Division and other legitimately inexact operations need explicit, documented handling at their defined calculation boundaries.
5. **Do not round before risk-threshold comparisons.** Use exact Decimal comparison semantics and preserve full available precision.
6. **Positive volume sizing constrained to a permitted volume step rounds down to the step.** Never round in a way that increases exposure or risk.
7. **No precision number is selected.** The 19-significant-digit figure is only a lower bound for one product (price difference × volume × contract size under the approved bounds), not a safe engine-wide precision.
8. **No new canonical decimal grammar is invented.** The existing input contract is reconciled first (section 5); remaining ambiguity is recorded separately.

**Differences from earlier material.** Item 4 departs from the owner package Q4 recommendation (option (a) trapped inexact conditions) and from the earlier handoff wording. This is a deliberate change by the decision and is recorded as such. Items 1, 2, 3, 5, 6 and 8 are consistent with the Math Specification 1.1 (full available precision, no intermediate rounding), Architecture Rule 9 and baseline 5.2 (floor to the volume step), and Contracts 1.2.

## 2. Unresolved consequence of item 4 (stated, not resolved)
Math Spec 1.1 prohibits intermediate rounding. Python rounds a result silently when its significant digits exceed the context precision, and item 4 leaves that condition untrapped. So for multiplications and sums, where exactness is required, the only protection against silent rounding is **a precision large enough for every product and sum that can occur**, or a documented exactness check at those boundaries. Neither exists yet. This makes the precision value (item 7) a safety dependency, not a tuning choice, and the detection method for silent rounding on non-division operations an **open design question**. Nothing here selects either.

## 3. Missing bounds and approved scale of each numeric input
"Approved" means supported by an approved decision or frozen contract. "Evidence" means owner-provided specification not independently confirmed.

| Input | What the sources establish | Approved maximum digits or scale | Gap |
|---|---|---|---|
| Price | Frozen Phase 3B contract: text grammar, at most 11 digits, scale at most 5, no positive exponent, no trailing zeros, range (0, 100000] (`decimal_contract.py`; baseline 286, 415; Contracts section 2) | **Yes: 11 digits, scale 5** | None for prices as parsed. Derived values (differences, fills after slippage) have no stated bound |
| `digits` / `point` | Working value 3, invariant `digits in (2, 3)`; point 0.001 not broker-verified (E-02, U-10.9) | Scale 3 (working, profile input) | E-02 |
| Volume | min 0.01, max 200.00, step 0.01 (owner-provided MT5 spec; E-01/E-02 not stored) | Scale 2, at most 5 digits (evidence) | E-01, E-02 |
| Contract size | 100 (owner-provided) | 3 digits (evidence) | E-02 |
| Tick size | 0.001 (owner-provided platform reading, not independently confirmed) | Scale 3 (evidence) | E-01 |
| Tick value | Optional, volume basis unconfirmed, one reading 0.10 USD | **None** | E-01, `AMB-12` |
| Swap points / rate | Placeholders -437.8 and 0.0 (owner-provided profile information); only the points method is supported; schedule data model open | **None** (placeholders have scale 1, signed; the price grammar is unsigned) | E-02, E-04, U-07, `AMB-06`, `AMB-07` |
| Slippage | "Explicit price units", versioned configuration, no silent zero (D2); missing value fails closed (P-16) | **None** | No scale or maximum stated; D2 configuration |
| Commission | Standard Demo 0.00; `commission_per_lot_round_turn >= 0` | **None** beyond the zero observation | E-05 |
| Conversion rate X | 1.0 for confirmed USD (Math Spec Eq. 5); any other case fails closed pending a rate source | Identity only | Q7 / `S2-OI-12`, `AMB-16` |
| Account balance / equity | Reference equity $10,000 (Charter); ruin floor $8,000 | **No upper bound** | Needs an owner-stated bound or a rule that makes it irrelevant |
| Simultaneous positions | No cap in the Charter, Architecture, baseline or Decision Register as searched | **None** | Owner-stated cap, or an explicit decision that sums are unbounded |
| Ratios (drawdown, allocation, sizing quotient) | Inexact at any precision | n/a | Handling method (sections 4 and 5) |

What the bounds do establish: one position's price difference × volume × contract size (X = 1) is at most 11 + 5 + 3 = 19 significant digits (a lower bound only). Nothing bounds the sums, the tick-value-based sizing arithmetic, swap accrual or slippage, so no engine-wide precision can be derived.

## 4. Reconciliation of `S3-OI-09`, `S4-OI-10`, `OI-05` with the policies
**`S3-OI-09` (how the floor is applied to an inexact quotient).**
- *Answered:* item 6 and the approved text agree on direction: Architecture Rule 9 (`Lot = Floor(RawLot / LotStep) * LotStep`) and baseline 5.2 (`ROUND_FLOOR`; min-lot budget breach rejected; maximum clamped, `S3-OI-07`). Nothing may round up.
- *Not answered:* the issue asks how the floor behaves when the quotient is inexact and exact-boundary results depend on the context. If an inexact quotient is first rounded by the context and then floored, a value just below a step boundary can round up to the boundary and increase volume, which item 6 forbids. A compliant method must decide the floor from the **exact** quotient rather than an already-rounded one. This is a constraint stated by the decision; the method and its test inputs are not specified. The raw-lot inputs are also undecided (`S3-OI-04` entry price meaning, `S3-OI-05` reference equity, tick value, E-01).
- **Status: OPEN.** Remaining: the floor-on-exact-quotient method, the raw-lot definition, and the precision (item 7).

**`S4-OI-10` (boundary comparison semantics).**
- *Answered:* item 5 fixes that no rounding precedes a threshold comparison and that exact Decimal comparison is used. Loss at or above 200.00 (and 400.00) and equity at or below 8,000.00 are differences and comparisons of Decimals, with no division, so they stay exact (Math Spec Eq. 15, baseline thresholds).
- *Not answered:* drawdown at or above 0.150 (Eq. 14) is a ratio. Comparing a division result already rounded to the context is not an exact comparison of the true ratio, which conflicts with item 5 unless the quotient is handled under item 4's explicit documented handling. Whether the test divides or cross-multiplies is not decided; this record does not choose. Engineering observation, not a decision: a comparison form that avoids the inexact quotient satisfies item 5 most directly.
- **Status: OPEN.** Remaining: the comparison form for the drawdown boundary, and the precision (item 7). `TC-RSK-006` and `TC-RUIN-002` still need numeric inputs.

**`OI-05` (does core re-implement the canonical decimal grammar).**
- *Existing input contract found (read-only):* the frozen Phase 3B `goldquant.data.decimal_contract` defines the price grammar `^(?:0|[1-9]\d{0,5})(?:\.\d{0,4}[1-9])?$`, at most 11 digits, scale at most 5, finite, no positive exponent, no negative zero, no trailing fractional zeros, with price domain (0, 100000]. Baseline sections 286 and 415 and the catalog (`TC-DEC-005..007`) already require core to follow the same rules. Item 8 therefore means: no new grammar; core uses these rules as they stand.
- *Not answered:* (a) core may not import `goldquant.data` (Architecture), so whether core duplicates the same rules, or receives only already-validated `Decimal` values from adapters and checks the canonical form on arrival, is not decided. (b) The exception names raised (`DecimalGrammarError`, `DecimalNonCanonicalError`, ...) live in `goldquant.data.exceptions`; core's exception hierarchy is open (`AMB-10`, `IX-OI-01`). (c) The frozen grammar covers **prices only**. No approved grammar exists for volume, money, swap points (signed), tick value, slippage or commission; this record does not invent one.
- **Status: OPEN.** Remaining grammar ambiguity: (a), (b), (c) above, recorded separately from precision.

## 5. Remaining precision dependencies
| Dependency | Source issue IDs |
|---|---|
| The precision number itself (item 7) | `OI-06`, `S2-OI-08` |
| Account equity bound and simultaneous-position bound | `OI-06`, `S2-OI-08` (no issue of its own; owner statement needed) |
| Tick value scale, tick size confirmation | `AMB-12`, `S3-OI-16`, `S3-OI-09` (E-01, E-02) |
| Swap rate/point scale and schedule model | `AMB-06`, `AMB-07`, `S2-OI-02` (E-02, E-04) |
| Slippage scale and maximum | D2 configuration; `S4-OI-13` (fill pricing) |
| Commission scale | `S2-OI-16` context, E-05 |
| Silent-rounding detection on non-division operations (section 2) | `OI-06`, `S2-OI-08` |
| Floor-on-exact-quotient method; raw-lot definition | `S3-OI-09`, `S3-OI-04`, `S3-OI-05` |
| Drawdown comparison form | `S4-OI-10` |
| Allocation ratio handling (remainder rule) | `S2-OI-15` (D-1, depends on this decision) |
| Equity precision for persistence | `AMB-09` (D-2, depends on this decision) |
| Grammar duplication, non-price grammars, exception names | `OI-05`, `AMB-10`, `IX-OI-01` |

## 6. Issue effects (no status changed)
`OI-06`, `S2-OI-08`, `S3-OI-09`, `S4-OI-10`, `OI-05` all stay **OPEN**. The owner package had said `OI-06` and `S2-OI-08` become closable on approval of Q4; that no longer holds, because the decision leaves the precision undecided. `S2-OI-15`, `AMB-09` stay OPEN and still depend on this group. Counts: **104 open, 4 resolved, 0 reopened.**
