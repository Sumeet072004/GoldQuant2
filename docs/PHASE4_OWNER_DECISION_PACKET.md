# GoldQuant v2.0 — Phase 4 Owner Decision Packet

**Document status:** PROPOSAL FOR OWNER REVIEW. NOT AN OWNER-APPROVED RECORD. Prepared 30 November 2026.
**Policy source:** `docs/PHASE4_DECISION_REGISTER.md`. This packet changes no register entry, no Batch A or Batch B decision and no other approved decision.
**Status update (30 November 2026).** The owner approved P-01 to P-10 and P-16 in conversation (recorded in the register as Batch C). **P-05 was approved with a 60-second maximum period-opening snapshot valuation age (the number was supplied in a later message, 2026-11-30).** P-12, P-14 and P-17 were authorized and carried out. P-15 was authorized in a narrowed form (the two failing tests plus the skip candidate, three node IDs, not the full suite) and carried out; the full gate remains unrun (see the tracker). **P-11 (D14 text) and P-13 (D5 text) were not approved in exact wording and are not applied.** **[Batch D, 2026-11-30: P-11 (rows A1 to A15) and P-13 were approved and applied; D14 row A16 is deferred. Part F of `docs/PHASE4_P11_P13_OWNER_REVIEW.md` replaces the P-11 approval line below. Statements below that P-11 and P-13 are not approved or not applied are historical.]** The body below is the original packet, preserved as proposed.
**Authority (original wording):** Every option and recommendation below stays **OPEN** until the Project Owner approves it in conversation. Nothing here authorizes implementation, tests or Git operations. **DEC-4-06 remains NOT AUTHORIZED.**

**How to reply.** Each item ends with an exact approval line. You can approve all recommendations with one line: *"I approve the recommended option for P-01 to P-10, and P-12 to P-14, with these exceptions: …"*. P-05 needed one number from you [historical: 60 seconds was supplied on 2026-11-30]. P-11 and P-15 are described in `docs/PHASE4_GOVERNANCE_BATCH_PROPOSED.md` and `docs/PHASE3B_GATE_REMEDIATION_PLAN.md`.

| ID | Subject | Register | Blocks |
|---|---|---|---|
| P-01 | HWM update and drawdown comparison basis | U-14 | Session 4 risk |
| P-02 | Ruin-floor trigger equity basis | U-15 | Session 4 risk |
| P-03 | Forced-closure swap treatment | U-07 (D11 A6) | Session 2 and 4 |
| P-04 | Correction posting after a quantized settlement | U-07 (D11 A7) | Session 2 |
| P-05 | Accepted-data and freshness criteria | U-05 | Sessions 3 and 4 |
| P-06 | `LIQUIDATED_SIMULATED` closed-state counting | U-08c | Session 4 |
| P-07 | Partial-close and settlement implementation details | U-04 | Session 2 |
| P-08 | Uncertain-execution identifiers, retry rules, evidence | OD-9 residual | Session 4 |
| P-09 | Persistence, data-boundary module placement, tzdata record | U-11 | Sessions 1 and 4 |
| P-10 | Weekly expiry and non-UTC DST rules | U-03, U-06 | Session 4 |
| P-11 | D14 addendum item text and classification | U-10 | Governance only |
| P-12 | ADR-001 reconciliation route | G-01 | Governance only |
| P-13 | D5 amendment text (Architecture, Project State, Charter) **[Charter dropped: E1 adopted 2026-11-30, no Charter change; Architecture and Project State text still awaits approval]** | §6 | Governance only |
| P-14 | D13 supplement authorization | U-02 | Governance only |
| P-15 | Phase 3B gate remediation (test authorization) | §7, §8 | Test gate |
| P-16 | Slippage source for Phase 4 simulated liquidation (defined in `docs/PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`) | D2, D12 | Session 4 |
| P-17 | Register maintenance edit for errata 1 to 5 (same file, section 3) | §6, §8, §10 | Documentation only |

---

## P-01 · HWM update basis and current drawdown comparison basis (U-14) ⚑

**a. Question.** Which equity feeds the HWM update, and which equity is compared with the HWM to measure current drawdown?

**b. Options.**
- **A.** HWM is updated from **Economic Equity**. Current drawdown compares the HWM with **Adverse Equity**.
- **B.** Both use Adverse Equity.
- **C.** Both use Economic Equity.

**c. Recommendation: A.** It matches the pattern you approved for the daily and weekly loss measure (ordinary economic equity at the reference point against current adverse equity), so one rule governs all three limits. It is conservative: the peak is not lowered by adverse valuation, and the current value is the worst case. B lowers the peak, which hides drawdown. C ignores adverse excursion, which conflicts with Architecture Rule 8.

**d. Consequences.** U-13 is preserved unchanged. U-13 fixes the valuation (tick by tick when accepted tick data exists, Bid Low for longs and Ask High for shorts with OHLC-only data, labelled OHLC-derived). With OHLC-only data, "Economic Equity" for the HWM is computed using that U-13 valuation, so Option A selects the formula, not a different price. Unblocks `TC-RSK-006` and Eq 14. Depends on U-05.

**e. Approval wording.** *"I approve U-14 Option A: the HWM is updated from Economic Equity, and current drawdown compares the HWM with Adverse Equity. U-01 and U-13 stay unchanged."*

---

## P-02 · Ruin-floor trigger equity basis (U-15) ⚑

**a. Question.** Which equity triggers the $8,000 ruin floor?

**b. Options.** **A.** Adverse Equity. **B.** Economic Equity. **C.** Another basis you name.

**c. Recommendation: A.** `ARCHITECTURE.md` Rule 8 (as quoted in the owner record) says ruin-floor evaluation must never wait for bar close if an adverse extreme breaches a limit. The design (line 258) and `TC-ADV-003` take the same view. A is the fail-closed choice and matches D12's Bid Low / Ask High valuation. B could miss an intrabar breach.

**d. Consequences.** An intrabar breach on adverse valuation triggers the `FAILED_RUIN_FLOOR` restriction immediately (OD-9). Mandatory liquidation still follows ADR-001 and D8-B. Some breaches will trigger on a price that closed back above $8,000. Unblocks `TC-RUIN-001` to `003`, `TC-ADV-003`, `TC-LIQ-007`. Depends on P-01 for consistency only.

**e. Approval wording.** *"I approve U-15 Option A: the ruin-floor trigger uses Adverse Equity as defined in the P4 accounting invariant."*

---

## P-03 · Forced-closure swap treatment (D11 A6) ⚑

**a. Question.** If a mandatory liquidation occurs when the swap schedule is missing, uncovered or unverifiable, how is swap treated? Liquidation must not be delayed, and no swap amount may be invented, omitted or assumed.

**b. Options.**
- **A.** Execute the liquidation immediately. If a verified schedule covers every rollover, include the signed swap normally. Otherwise record an explicit `SWAP_UNRESOLVED` marker, **hold the trade's final net settlement unposted** (provisional only, no cash posting) and surface it in reports until the swap is determined from evidence under the A7 correction route.
- **B.** Execute immediately and post a settlement without the unresolved swap term, then adjust later under A7.
- **C.** Treat missing swap as zero. **Not recommended: prohibited by your constraint.**

**c. Recommendation: A.** It never delays execution and never posts a number that may be wrong, and it keeps DEC-4-07's single quantization intact. B posts a settlement known to be incomplete.

**d. Consequences.** Needs a defined unresolved status (name and representation are implementation details). The account is in `FAILED_RUIN_FLOOR`, so the unposted settlement does not restore trading. Economic equity must show the swap term as unresolved, not zero. Depends on P-04, U-05 and the schedule evidence (E-04).

**e. Approval wording.** *"I approve D11 A6 Option A: forced liquidation executes without delay. If swap cannot be established from a verified schedule, an explicit unresolved marker is recorded and the trade's final settlement stays unposted until resolved under A7. No zero or invented swap is used."*

---

## P-04 · Correction posting after a quantized settlement (D11 A7)

**a. Question.** When an owner-signed correction changes a trade already posted at a quantized net settlement, how is the visible adjustment computed?

**b. Options.**
- **A.** Recompute the trade's full-precision net with the correction, quantize once (`ROUND_HALF_EVEN`), and post the **difference** from the previously posted amount as a separate adjustment.
- **B.** Quantize the correction amount on its own and post it.

**c. Recommendation: A.** The total posted for the trade always equals one rounding of the true net, as DEC-4-07 requires. B can leave the total one cent away from that.

**d. Consequences.** The journal must keep the original full-precision net. Corrections never rewrite journal records (A7 Option B, already approved). Replay must reproduce balances exactly.

**e. Approval wording.** *"I approve D11 A7 posting Option A: a correction recomputes the trade's full-precision net, quantizes it once under DEC-4-07, and posts the difference as a separate visible adjustment, without rewriting journal records."*

---

## P-05 · Accepted-data and freshness criteria (U-05) ⚑

**a. Question.** What makes a tick, bar or valuation acceptable for execution-sensitive use, snapshot capture and HWM updates, and how stale may a valuation be?

**b. Options.**
- **A.** A datum is accepted only if it is from a published Phase 3B dataset that passed admission, is two-sided (Bid and Ask present, Ask ≥ Bid), and carries an approved fidelity grade (`GOLD` or `SILVER`) and evidence grade A. Evidence grade is assigned per dataset manifest. `BRONZE`, `SYNTHETIC` and grade B or C are analytical or diagnostic only, never used for execution-sensitive decisions or snapshots. The maximum valuation age is a **mandatory configuration value with no default**. If it is absent, the system fails closed. Gaps, incomplete bars and unavailable timestamps are rejected, not interpolated.
- **B.** Same as A, but allow `BRONZE` with a flag.
- **C.** Defer, and keep snapshots and HWM updates fail-closed until decided.

**c. Recommendation: A.** It is the fail-closed reading of D9 and D12 and needs no invented threshold.

**d. Consequences.** *(Status: the owner supplied 60 seconds on 2026-11-30.)* The maximum valuation age for a snapshot at a boundary was left to the owner and Phase 4 did not choose one. This unblocks P1 snapshot validity and the `TC-SNP-*` numeric vectors. The 60 seconds applies to period-opening snapshot valuation age only: HWM tick acceptance and any other freshness use are not covered by this value (register §2, P-05). The mapping uses fields the frozen model already carries (`fidelity_grade`, completeness flags). Evidence grade is stored outside the frozen model (D9).

**e. Approval wording.** *"I approve U-05 Option A. The maximum valuation age for period-opening snapshots is [N] [seconds/minutes], configurable, with no default."* (Replace [N] with your number.) **[Historical: the owner approved 60 seconds, configurable, no default, on 2026-11-30.]**

---

## P-06 · `LIQUIDATED_SIMULATED` closed-state counting (U-08c)

**a. Question.** In a backtest run, does a `LIQUIDATED_SIMULATED` closure count as a closed position, and how is it kept out of actual-execution metrics?

**b. Options.** **A.** It counts as closed for run state (exposure removed, settlement posted and flagged simulated). It is excluded from every actual-execution metric and always reported under the simulated label. **B.** It does not count as closed. The position stays `PENDING_EXECUTION` in the run.

**c. Recommendation: A.** A backtest must be able to finish and report. A simulation that never closes positions cannot produce settlements. The label keeps it out of execution quality metrics, and it is never represented as broker execution.

**d. Consequences.** Backtest-only. Paper bar-only execution still fails closed (U-08). End-of-dataset reporting still shows remaining unliquidated exposure. Closes U-08, apart from U-08d (deferred).

**e. Approval wording.** *"I approve U-08c Option A: a LIQUIDATED_SIMULATED closure counts as closed in backtest run state, is always labelled simulated, and is excluded from actual-execution metrics."*

---

## P-07 · Partial-close and settlement implementation details (U-04)

**a. Question.** Approve the principles for these four details: (1) close and accrual event identifiers and idempotency keys, (2) how remaining volume and "completely closed" are defined, (3) how the provisional cash settlement view is represented, (4) which fills are commission-bearing.

**b. Options and c. Recommendation (one package, recommended).**
1. Deterministic identifiers built from run ID, position ID and a per-position sequence number (the same pattern you approved for simulated tickets in OD-10).
2. Remaining volume is an exact `Decimal` volume. A position is completely closed only when remaining volume is exactly zero after fills, never by tolerance.
3. The provisional settlement is a derived reporting view, not a stored cash balance, and is never added to equity.
4. Commission-bearing fills are determined only from owner-approved broker or profile schedule data. Until E-05 evidence exists, only the Standard Demo owner-confirmed zero-commission observation is used, and any non-zero commission input fails closed unless a schedule entry is supplied.

**d. Consequences.** Field names stay implementation details. Item 4 stays evidence-dependent for non-zero commission. Unblocks `TC-PCL-*` and `TC-COM-*`.

**e. Approval wording.** *"I approve the U-04 implementation-detail package P-07 as recommended (items 1 to 4)."*

---

## P-08 · Uncertain-execution identifiers, retry rules and evidence (OD-9 residual)

**a. Question.** How are ordinary pending execution and uncertain execution named and retried, and what counts as authoritative evidence to reconcile an uncertain execution?

**b. Options and c. Recommendation (one package, recommended).**
- Both are `PENDING_EXECUTION` with a **reason**: `NO_EXECUTABLE_QUOTE`, `JOURNAL_UNAVAILABLE`, or `EXECUTION_UNCERTAIN`.
- `NO_EXECUTABLE_QUOTE`: retry automatically on the first subsequent executable quote.
- `JOURNAL_UNAVAILABLE`: retry only after the journal is verified healthy and the `LIQUIDATION_INTENT` is durably committed.
- `EXECUTION_UNCERTAIN`: **never** redispatched automatically. It needs reconciliation against authoritative evidence and, under U-03 (iv), owner authorization before trading eligibility returns.
- Authoritative evidence in Phase 4 (backtest and paper): the journal-committed execution record matched to its intent ID. Broker-side evidence (deal tickets) is deferred to Phase 11 and 12 with the trusted-execution-evidence format.

**d. Consequences.** Reason names are proposals and become the state-machine wording once approved. Phase 12 will need its own evidence gate.

**e. Approval wording.** *"I approve the OD-9 residual package P-08 as recommended: three pending reasons, the stated retry rules, journal-committed records as Phase 4 authoritative evidence, and broker evidence deferred to Phase 11/12."*

---

## P-09 · Persistence and data-boundary module placement, tzdata record (U-11)

**a. Question.** Where do the D7 persistence layer and the D15 data-boundary conversion live, and how is the tzdata prerequisite recorded without editing Phase 1 frozen files?

**b. Options.**
- **Persistence:** **A.** new module `goldquant.persistence` (depends on `core` and the standard library, including `sqlite3`; `core` defines the journal interface and persistence implements it). **B.** extend `goldquant.registry`. **C.** other.
- **Data boundary:** **A.** new module `goldquant.adapters` (depends on `core` and `data`). **B.** add files inside frozen `goldquant.data`. **C.** other.
- **tzdata:** **A.** record it in a new Phase 4 environment prerequisite document. **B.** amend frozen `DEPENDENCIES.md` and `requirements.txt` by a governed route.

**c. Recommendation: persistence A, data boundary A, tzdata A.** `registry` is an experiment ledger, and `data` is frozen, so A avoids editing frozen packages. Module names are proposals only.

**d. Consequences.** Needs a D5-style amendment to add the two modules to the Architecture module table (drafted in the governance batch, not applied). No files are created by this approval.

**e. Approval wording.** *"I approve U-11 as recommended: persistence in a new goldquant.persistence module, the data boundary in a new goldquant.adapters module, and the tzdata prerequisite in a new Phase 4 environment document, subject to the D5 amendment route."*

---

## P-10 · Weekly expiry and non-UTC DST rules (U-03, U-06)

**a. Question.** How is "weekly period expires" evaluated, and how are skipped or repeated local times handled for a non-UTC zone?

**b. Options.** **A.** The weekly period expires at the next Monday 00:00 boundary in the configured timezone. A skipped boundary uses the first valid instant after the gap, a repeated boundary uses its first occurrence, and each rule is covered by a DST test. **B.** Phase 4 accepts UTC only and fails closed for any other configured zone.

**c. Recommendation: A.** It keeps D10's configurability and the rules are simple and testable. B is the fastest fallback if you prefer.

**d. Consequences.** Unblocks `TC-RST-001`. The tzdata version stays recorded.

**e. Approval wording.** *"I approve U-03/U-06 Option A: weekly expiry at the next Monday 00:00 in the configured timezone, first valid instant after a skipped boundary, first occurrence of a repeated boundary."*

---

## P-11 · D14 addendum item text and classification (U-10)

See `docs/PHASE4_GOVERNANCE_BATCH_PROPOSED.md` §1. It gives the proposed kind (1, 2 or 3) and the exact addendum text for each U-10 entry. The draft is not applied.

**e. Approval wording.** *"I approve the D14 addendum draft in the governance batch §1, with the stated kinds, for items U-10.1 to U-10.8, U-10.11, U-10.12, U-10.14 to U-10.16, except: [list]. U-10.4, U-10.5, U-10.9 and U-10.10 wait for evidence."*

---

## P-12 · ADR-001 reconciliation route (G-01)

**a. Question.** How is ADR-001's "no fabricated fills" rule reconciled with the approved OHLC-simulated liquidation (D12)?

**b. Options.** **A.** Formal ADR-001 amendment. **B.** A separate supplemental reconciliation record that leaves ADR-001 unchanged (the route you chose for D13). **C.** Handle only in the D14 addendum and state machine.

**c. Recommendation: B.** It keeps the approved ADR unchanged, matches the D13 route and the register's stated default. Draft text is in the governance batch §3.

**d. Consequences.** Only wording. D12 and D8-B are not reopened.

**e. Approval wording.** *"I approve G-01 route B: a supplemental reconciliation record, with ADR-001 unchanged."*

---

## P-13 · D5 amendment text (Architecture, Project State, Charter)

See governance batch §2. Each document is a separate amendment with its own approval. **[Update 2026-11-30: E1 was adopted, so `PROJECT_CHARTER.md` is not amended and needs no approval. The Architecture and Project State texts are in `docs/PHASE4_P11_P13_OWNER_REVIEW.md` and are not approved.]**

**e. Approval wording (per document).** *"I approve D5 amendment text for [ARCHITECTURE.md / PROJECT_STATE.md / PROJECT_CHARTER.md] as drafted in the governance batch §2, and authorize applying it."* Without that sentence nothing is applied.

---

## P-14 · D13 supplement authorization (U-02)

Option A is already approved. The draft is in governance batch §4. Creating the file needs a separate authorization. Any Git operation needs another.

**e. Approval wording.** *"I authorize creating docs/PHASE3A_COMPLETION_RECORD_SUPPLEMENT.md from the governance batch §4 draft. This does not authorize any Git operation."*

---

## P-15 · Phase 3B gate remediation (test authorization)

See `docs/PHASE3B_GATE_REMEDIATION_PLAN.md`. The plan proposes one authorized read-only diagnostic run of the two failing tests and `-rs` for the skipped test, in your normal user context, with no edits to frozen files.

**e. Approval wording.** *"I authorize the diagnostic test run described in section 4 of docs/PHASE3B_GATE_REMEDIATION_PLAN.md, and nothing more."*

---

**After DEC-4-06.** This packet does not ask for DEC-4-06. It stays a separate, final, explicit authorization after the readiness gates in `docs/PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md`.
