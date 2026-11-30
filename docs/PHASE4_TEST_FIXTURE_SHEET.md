# Phase 4 Test Fixture Sheet (Batch F)

**Date:** 30 November 2026. **Status:** PREPARATION DOCUMENT. It restates fixtures already written in `docs/PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` and adds nothing new. No test was written or run. No value, broker figure or expected result was invented. Documentation preparation is not owner acceptance and does not authorize implementation. **DEC-4-06 remains NOT AUTHORIZED.**

**Governing sources:** the test catalog (119 listed tests, 0 executed); `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` (Equations 1–15); `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md`; the Decision Register. Where the catalog and these sources disagree, the Decision Register governs and the conflict is in `PHASE4_AMBIGUITY_AND_CONFLICT_NOTES.md`.

**Status labels:**
- **COMPLETE:** the catalog gives inputs and expected outputs.
- **HYPOTHETICAL:** complete, but the inputs are labelled hypothetical fixtures in the catalog. They are not broker-verified.
- **INCOMPLETE:** the catalog does not state all inputs or the expected value. The missing item is named. Nothing is filled in here.
- **BLOCKED:** needs evidence or an owner decision.

**Arithmetic check:** every numeric result marked "checked" below was recomputed on 30 November 2026 with Python `Decimal` arithmetic in a one-off calculation. This was not a test run. Results matched the catalog.

**Exception types:** the exception names below are copied from the catalog. None is defined in the Contracts (AMB-10), so their module and base class are undecided. `FieldTypeError` and `DecimalNonCanonicalError` exist in the frozen Phase 3B `goldquant.data` package. `goldquant.core` may not import them: `ARCHITECTURE.md` (line 58) allows core the Standard Library only and no `goldquant.*` module, and Contracts section 1.2 says the same. Core must therefore define its own exception types, and their exact names and hierarchy are OPEN (AMB-10).

## Group scope

Covered here: MOD, DEC, PRC, PNL, FEE, SIZ (direct-monetary only), TRG, AMB, ADV, REC, REG. Not covered, with reasons: PRF (values unevidenced, AMB-06), RSK, RUIN and LIQ (need numeric inputs or owner decisions; see section 12), and the 19 proposed additions (not approved).

## 1. Domain models (`TC-MOD`), Session 1

| ID | Inputs | Expected | Formula or source | Status |
|---|---|---|---|---|
| MOD-001 | Positive Bid and Ask with Ask ≥ Bid | Immutable `Tick` created | Contracts, `Tick` | INCOMPLETE: no price values stated |
| MOD-002 | Ask < Bid | `InvalidSpreadError` | Contracts | INCOMPLETE: values not stated |
| MOD-003 | Bid ≤ 0 (negative bid) | `InvalidPriceBoundsError` | Price bounds (0, 100000] | INCOMPLETE: value not stated |
| MOD-004 | Price above 100000 | `InvalidPriceBoundsError` | Price bounds (0, 100000] | INCOMPLETE: value not stated |
| MOD-005 | OHLC with High ≥ Open, Close, Low | Valid `Bar` | Contracts, `Bar` | INCOMPLETE: values not stated |
| MOD-006 | High(bid) < Low(bid) | `BarStructureError` | Contracts | INCOMPLETE: values not stated |
| MOD-007 | Bid-only prices (Ask None) | `InvalidTwoSidedQuoteError` | Contracts; `TC-REG-003` | INCOMPLETE: values not stated |
| MOD-008 | Order volume 0.015 lots | `VolumeQuantizationError` | Volume step 0.01 | COMPLETE |
| MOD-009 | Order volume below 0.01 | `VolumeOutOfBoundsError` | Volume bounds [0.01, 200.00] | INCOMPLETE: exact value not stated |
| MOD-010 | `Position` with negative swap | Valid `Position`, accrued debit | Eq. 9 sign convention | INCOMPLETE: swap value not stated |

## 2. Decimal contract (`TC-DEC`)

| ID | Inputs | Expected | Formula or source | Status |
|---|---|---|---|---|
| DEC-001 | Python `float` 2650.12 passed to `Tick` | `FieldTypeError` | Decimal contract | COMPLETE |
| DEC-002 | `tick.bid = Decimal("2651.000")` | `FrozenInstanceError` | `frozen=True` | COMPLETE |
| DEC-003 | Mutate `bar.open_bid` | `FrozenInstanceError` | `frozen=True` | COMPLETE (assigned value not stated) |
| DEC-004 | Mutate `trade.realized_pnl` | `FrozenInstanceError` | `frozen=True` | COMPLETE (assigned value not stated) |
| DEC-005 | String "2650.123" | `Decimal("2650.123")` | Canonical text grammar | COMPLETE |
| DEC-006 | String "2650.1230" | `DecimalNonCanonicalError` | Canonical text grammar | COMPLETE |
| DEC-007 | String "2.65E+3" | `DecimalNonCanonicalError` | Canonical text grammar | COMPLETE |
| DEC-008 | 100.005, 100.015, 100.025, 100.035 | 100.00, 100.02, 100.02, 100.04 | DEC-4-07, `ROUND_HALF_EVEN` to 0.01 | COMPLETE, checked |
| DEC-009 | −100.005, −100.015, −100.025, −100.035, 100.0049, 100.0051 | −100.00, −100.02, −100.02, −100.04, 100.00, 100.01 | DEC-4-07 | COMPLETE, checked |
| DEC-010 | 1,000 fractional-tick floating P&L steps | Unrounded sum at full precision; no cent quantization before posting | Eq. 12; DEC-4-07 | INCOMPLETE: the tick values and the expected sum are not stated |

## 3. Execution pricing (`TC-PRC`), Equations 1–4

| ID | Inputs | Expected fill (USD/oz) | Status |
|---|---|---|---|
| PRC-001 | Buy, Ask 2650.350, slippage 0.050 | 2650.400 | COMPLETE, checked |
| PRC-002 | Buy, Ask 2650.350, slippage 0 | 2650.350 | COMPLETE |
| PRC-003 | Sell, Bid 2650.100, slippage 0.050 | 2650.050 | COMPLETE, checked |
| PRC-004 | Sell, Bid 2650.100, slippage 0 | 2650.100 | COMPLETE |
| PRC-005 | Long exit, Bid 2655.200, slippage 0.020 | 2655.180 | COMPLETE, checked |
| PRC-006 | Short exit, Ask 2645.100, slippage 0.030 | 2645.130 | COMPLETE, checked |
| PRC-007 | Negative slippage | `InvalidSlippageError` (modeled path only; verified favorable actual executions are accepted and flagged, U-12, D2) | INCOMPLETE: the negative value is not stated |
| PRC-008 | Same quote; Buy and Sell entry | Buy fill − Sell fill = Spread + 2 × Slippage | INCOMPLETE: quote and slippage not stated. The identity follows from Eqs. 1–2. |

## 4. P&L (`TC-PNL`), Equations 5 and 7 (contract size 100, conversion rate 1.0)

| ID | Inputs | Expected (USD) | Status |
|---|---|---|---|
| PNL-001 | Long, entry 2650.000, Bid 2655.000, 1.0 lot | +500.00 | COMPLETE, checked |
| PNL-002 | Long, entry 2650.000, Bid 2642.000, 1.0 lot | −800.00 | COMPLETE, checked |
| PNL-003 | Short, entry 2650.000, Ask 2645.000, 0.50 lot | +250.00 | COMPLETE, checked |
| PNL-004 | Short, entry 2650.000, Ask 2658.000, 0.50 lot | −400.00 | COMPLETE, checked |
| PNL-005 | Long, 2650.400 → 2660.100, 0.10 lot | +97.00 | COMPLETE, checked |
| PNL-006 | Long, 2650.400 → 2640.200, 0.10 lot | −102.00 | COMPLETE, checked |
| PNL-007 | Short, 2650.050 → 2640.150, 0.20 lot | +198.00 | COMPLETE, checked |
| PNL-008 | Short, 2650.050 → 2662.250, 0.20 lot | −244.00 | COMPLETE, checked |
| PNL-009 | Two longs and one short at the same time | Sum of the individual P&Ls | INCOMPLETE: positions and prices not stated |
| PNL-010 | Entry = exit | 0.00 | INCOMPLETE: price not stated |

## 5. Fees and swap (`TC-FEE`), Equations 8–10. **All swap vectors are CONDITIONAL.**

Assumptions of the catalog, none broker-verified: Point = 0.001 (`SYMBOL_POINT` not retrieved), contract size 100, long swap −437.8 points, short swap 0.0 points (owner-observed), Wednesday multiplier 3 (owner-provided), rollover times unconfirmed.

| ID | Inputs | Expected | Status |
|---|---|---|---|
| FEE-001 | Standard Demo commission 0 per lot | 0.00 debited | COMPLETE for the zero-commission demo only |
| FEE-002 | Hypothetical 3.50 per lot round-turn, 2.0 lots | 7.00 debited | HYPOTHETICAL (3.50 is not an evidenced broker value), checked |
| FEE-003 | Tuesday, multiplier 1, −437.8 points, Point 0.001, contract 100, 0.01 lot | −0.4378 at full precision, not quantized | HYPOTHETICAL, checked |
| FEE-004 | Wednesday, multiplier 3, same inputs | −1.3134 | HYPOTHETICAL, checked |
| FEE-005 | Tuesday, short swap points 0.0 | 0.00 | HYPOTHETICAL |
| FEE-006 | Closed trade: gross +100.00, commission 0.00, swap −1.3134 | Net 98.6866, posted +98.69 (one `ROUND_HALF_EVEN`) | HYPOTHETICAL (swap from FEE-004), checked |
| FEE-007 | Net settlement posted to balance | Exact parity between trade P&L and cash movement, no double rounding | INCOMPLETE: no numbers stated |
| FEE-008 | Friday rollover | none | BLOCKED: Friday multiplier unevidenced (AMB-07, E-04). The old expectation is withdrawn. |
| FEE-009 | Position closed before vs held past the Wednesday rollover | Before: no Wednesday multiplier. After: the schedule's Wednesday multiplier (3 in the profile) | HYPOTHETICAL, conditional on the schedule entry and the rollover time |

## 6. Sizing (`TC-SIZ`), direct monetary risk only: V = $100 / (ΔP × 100)

Tick size and tick value are not used. All values are hypothetical fixtures.

| ID | Inputs | Expected | Status |
|---|---|---|---|
| SIZ-001 | Entry 2650.000, stop 2640.000 (ΔP 10.000), budget $100.00 | 0.10 lot | HYPOTHETICAL, checked |
| SIZ-002 | Raw volume 0.147 lots, step 0.01 | 0.14 lots (`ROUND_FLOOR`) | INCOMPLETE: the ΔP that gives raw 0.147 is not stated |
| SIZ-003 | ΔP 150.000 | Rejected, `RISK_EXCEEDS_BUDGET` (risk at 0.01 lot = 150.00 > 100.00) | HYPOTHETICAL, checked |
| SIZ-004 | ΔP 0.004 → raw 250.00 lots > 200.00 max | Clamped to 200.00 | BLOCKED: depends on tick size (E-01); ΔP 0.004 is not a multiple of 0.01. The earlier ΔP 0.040 vector was wrong (gives 25.00 lots, checked). |
| SIZ-005 | Entry = stop 2650.000 | `InvalidStopDistanceError` | COMPLETE |
| SIZ-006 | Long entry 2650.000, stop 2655.000 | `InvalidStopLossDirectionError` | COMPLETE |
| SIZ-007 | Short entry 2650.000, stop 2645.000 | `InvalidStopLossDirectionError` | COMPLETE |
| SIZ-008 | Account equity 12,500.00 | Reference equity stays 10,000.00 | INCOMPLETE: no expected size stated |
| SIZ-009 | Budget | Stays exactly 100.00 | INCOMPLETE: scenario not stated |
| SIZ-010 | Unvalidated broker profile | `MissingBrokerSpecificationError` | COMPLETE |

## 7. Triggers (`TC-TRG`) and ambiguity (`TC-AMB`)

| ID | Inputs | Expected | Status |
|---|---|---|---|
| TRG-001 | Long, stop 2645.000, Bid 2645.100 → 2645.000 | `STOP_LOSS_TRIGGERED` | COMPLETE |
| TRG-002 | Long, stop 2645.000, Bid gaps to 2644.200 | `STOP_LOSS_TRIGGERED` | COMPLETE |
| TRG-003 | Long, stop 2645.000, Ask 2644.800, Bid 2645.100 | No trigger | COMPLETE |
| TRG-004 | Long, TP 2660.000, Bid touches 2660.000 | `TAKE_PROFIT_TRIGGERED` | COMPLETE |
| TRG-005 | Short, stop 2655.000, Ask touches 2655.000 | `STOP_LOSS_TRIGGERED` | COMPLETE |
| TRG-006 | Short, stop 2655.000, Ask gaps to 2655.800 | `STOP_LOSS_TRIGGERED` | COMPLETE |
| TRG-007 | Short, stop 2655.000, Bid 2655.200, Ask 2654.800 | No trigger | COMPLETE |
| TRG-008 | Short, TP 2640.000, Ask touches 2640.000 | `TAKE_PROFIT_TRIGGERED` | COMPLETE |
| AMB-001 | Long, stop 2645, TP 2655, Low(bid) 2640, High(bid) 2660 | `STOP_LOSS` | COMPLETE |
| AMB-002 | Short, stop 2655, TP 2645, High(ask) 2660, Low(ask) 2640 | `STOP_LOSS` | COMPLETE |
| AMB-003 | Long, only the stop is penetrated | `STOP_LOSS` | INCOMPLETE: prices not stated |
| AMB-004 | Long, only the target is penetrated | `TAKE_PROFIT` | INCOMPLETE: prices not stated |
| AMB-005 | Long, neither penetrated | `NO_TRIGGER` | INCOMPLETE: prices not stated |
| AMB-006 | Stop-first resolution | Audit flag `CONSERVATIVE_AMBIGUITY_RESOLVED_STOP_FIRST` | COMPLETE |

(In test IDs "AMB-nnn" means the catalog test `TC-AMB-nnn`, not the ambiguity notes.)

## 8. Adverse valuation (`TC-ADV`), Equations 6, 12, 13 (contract size 100, 1.0 lot; the volume is an assumption added in the catalog)

| ID | Inputs | Expected | Status |
|---|---|---|---|
| ADV-001 | Long, entry 2650.000, Low(bid) 2642.000, Close(bid) 2649.000 | Adverse −800.00 (at close would be −100.00) | HYPOTHETICAL volume, checked |
| ADV-002 | Short, entry 2650.000, High(ask) 2658.000, Close(ask) 2651.000 | Adverse −800.00 (at close −100.00) | HYPOTHETICAL volume, checked |
| ADV-003 | Ruin floor triggers intra-bar when Low(bid) gives Adverse Equity ≤ 8,000 though the bar closes above | Breach triggered intra-bar | INCOMPLETE: no numeric inputs (not blocked by U-15) |
| ADV-004 | One long at Low(bid), one short at High(ask) | Evaluated simultaneously | INCOMPLETE: positions and prices not stated |
| ADV-005 | Positive spreads | Adverse Equity ≤ Close equity | INCOMPLETE: no numbers stated |
| ADV-006 | Zero open positions | Adverse Equity = Balance | COMPLETE |

## 9. Recovery (`TC-REC`) and regression (`TC-REG`)

| ID | Scenario | Expected | Status |
|---|---|---|---|
| REC-001 | Cold start from `FAILED_RUIN_FLOOR` | Terminal state loaded; trading prohibited | INCOMPLETE: state name wording OPEN (AMB-04) |
| REC-002 | Restart with a `PENDING_EXECUTION` position | Loaded as pending, awaits quote | COMPLETE |
| REC-003 | Tampered audit log | `AuditIntegrityError` | INCOMPLETE: tamper method not stated |
| REC-004 | Replay of the trade log | No double credit | INCOMPLETE: no numbers stated |
| REC-005 | `Account` JSON round-trip | Identical `Decimal` fields | INCOMPLETE: field precision OPEN (AMB-09) |
| REC-006 | Ledger entries | Sum to the final balance | INCOMPLETE: no numbers stated |
| REG-001 | `GQTICK01` stream into `core.Tick` | Zero loss of precision | COMPLETE as a rule; depends on the frozen Phase 3B decoder |
| REG-002 | `GQDATA01` stream into `core.Bar` | Zero loss of precision | COMPLETE as a rule |
| REG-003 | Phase 3B `ExnessM1BidBar` into Phase 4 execution | `InvalidTwoSidedQuoteError` | COMPLETE |
| REG-004 | Phase 3B suite regression | G3 is MET (68 passed, 1 skipped, 0 failed on 30 November 2026, owner accepted) | Not restated as a Phase 4 pass criterion. Open: whether Phase 4 requires a fresh full run at Gate 4 (needs separate authorization). |

## 10. Worked hypothetical equity fixtures (proposed, not approved; from the catalog section 4)

`TC-EQ-001`: Balance 10000.00, provisional realized +250.00, remaining unrealized −40.00, signed swap −0.4378, accrued commission 3.50 → Economic Equity 10206.0622 (checked). `TC-EQ-002`: adverse unrealized −90.00 → Adverse Equity 10156.0622 (checked). Both are HYPOTHETICAL and sit in the 19 unapproved additions.

## 11. Cross-checks of catalog statements (all checked)

`TC-PRC-008`'s identity follows from Eqs. 1–2. `TC-SIZ-004`'s corrected arithmetic is right (25.00 lots at ΔP 0.040; 250 at 0.004). No catalog arithmetic error was found in the groups above.

## 12. Excluded groups and their open inputs

- **PRF-001 to 008:** hypothetical profile values and schedule times (E-02, E-04; AMB-06). `TC-PRF-005` expects `UnsupportedCurrencyError` while the Contracts say `BrokerProfileValidationError` (AMB-16, OPEN).
- **RSK-001 to 008, RUIN-001 to 006:** need numeric inputs on the Adverse Equity basis and a valid period-opening snapshot (60-second configured age). State names OPEN (AMB-04). RUIN wording still reads "Total Equity" (AMB-11).
- **LIQ-001 to 010:** LIQ-007 has no supported expected value. The others need numeric inputs. The audit-field list is undecided (AMB-13).

## 13. Summary count (this sheet's own classification)

Counted from the status cells of sections 1 to 9 (87 tests, 11 groups; this sheet's own labels, not test results):

| Status | Count |
|---|---:|
| COMPLETE | 45 |
| HYPOTHETICAL | 10 |
| INCOMPLETE | 29 |
| BLOCKED | 2 (`TC-FEE-008`, `TC-SIZ-004`) |
| Not restated as a Phase 4 pass criterion | 1 (`TC-REG-004`) |
| **Total covered** | **87** |

By group: MOD 1 complete, 9 incomplete; DEC 9 complete, 1 incomplete; PRC 6 complete, 2 incomplete; PNL 8 complete, 2 incomplete; FEE 1 complete, 6 hypothetical, 1 incomplete, 1 blocked; SIZ 4 complete, 2 hypothetical, 3 incomplete, 1 blocked; TRG 8 complete; AMB 3 complete, 3 incomplete; ADV 1 complete, 2 hypothetical, 3 incomplete; REC 1 complete, 5 incomplete; REG 3 complete, 1 not restated.

Caveats: "COMPLETE" means the catalog states inputs and expected output; it includes `TC-DEC-003` and `TC-DEC-004` (assigned value not stated), `TC-FEE-001` (zero-commission demo only) and `TC-REG-001` and `TC-REG-002` (complete as a rule only). The 32 tests not covered are PRF 8, RSK 8, RUIN 6 and LIQ 10 (section 12). 87 + 32 = 119, the catalog total, which is unchanged. 0 tests are executed or passed.
