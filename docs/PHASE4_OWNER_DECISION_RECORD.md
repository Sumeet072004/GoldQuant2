# GoldQuant v2.0 — Phase 4 Owner Decision Record

**Date:** 27 November 2026 (updated 28 November 2026 for D8-B)  
**Status:** Owner decisions D1–D15 approved by the Project Owner (communicated outside this repository); see the provenance note in §5.  
**Scope:** Unresolved Phase 4 design, governance and integration decisions  
**Authority:** Owner decisions only. This document does not authorize implementation, testing, commits, tags, pushes, or changes to frozen phases.

## 1. Previously approved decisions — not open for reconsideration

| Reference | Approved decision | Required treatment |
|---|---|---|
| DEC-4-07 | **Approved 27 November 2026.** Source: the Project Owner's explicit approval in the ChatGPT conversation on that date (the approval protocol in `PROJECT_STATE.md` §2). Policy: `ROUND_HALF_EVEN`, applied only to final USD ledger postings at $0.01 precision; retain full Decimal precision for intermediate calculations. *Record note:* the ChatGPT transcript is not stored in this repository, so this record cites the approval as stated by the owner. The repository has no signed approval file for it. *Stale-document inventory:* four documents still contain DEC-4-07 open or unresolved wording, which is out of date relative to this approval and requires governed reconciliation. None of them has been amended. (1) `PROJECT_STATE.md` §5 item 2 (line 118) and §6 item 6 (line 134). Any change follows D5 and needs separate authorization. (2) `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` lines 295, 503 and 513. This is the approved design baseline, so reconciliation is subject to D14 and a separate authorization to apply the amendment. (3) `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md`, for example lines 24, 26, 227 (finding G-01), 293, 319, 342, 348 and 352. (4) `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` line 26 (finding G-01, "Retain as Open Owner Decision"). The register's own DEC-4-07 entry (line 122 onward) already records "OWNER APPROVED (2026-11-27)", so only line 26 is stale there. Documents (3) and (4) are supporting documents and need separate explicit document-edit instructions. This inventory does not authorize editing any of the four documents, and recording it does not amend them. | Document and implement consistently. Do not request re-approval. Recording this approval does not reopen or change the decision. |
| Accounting settlement model | One net settlement per trade; quantize the net settlement once; update cash balance and realized net P&L from that posted amount. | Correct contradictory equations, particularly Eq. 11. |
| ADR-001 | On ruin-floor breach, transition to `FAILED_RUIN_FLOOR`; prohibit new entries; liquidate at the first executable quote using Bid for long closes and Ask for short closes. Do not fabricate fills when no executable quote exists. | Conform the state machine and tests to ADR-001. Do not replace the trigger with a close-of-bar-only rule. |
| Ruin floor | Equity at or below $8,000 triggers the ruin-floor policy. | Preserve the approved threshold and terminal account state. |
| Phase boundaries | Phase 1, Phase 2 and Phase 3A are frozen. Phase 3B Sessions 1–4 are owner-accepted. Its local Git freeze is complete (`ae98a83`, tag `phase-3b-frozen`, not pushed), but the Phase 3B test gate did not pass (69 tests: 66 passed, 1 skipped, 2 failed). | Preserve existing frozen artifacts and keep Phase 3B acceptance distinct from freeze completion. |
| Phase 4 authorization | Phase 4 implementation is not authorized. | No implementation or test execution under this record. |
| ADR-001 and `ARCHITECTURE.md` wording | ADR-001 is owner approved (design policy only). `ARCHITECTURE.md` §7 line 206 (Ruin Floor Hard Stop) still says existing-position handling is "pending owner ADR" and is stale relative to ADR-001. Lines 203–205 (daily, weekly and drawdown breakers) are not covered by ADR-001 and are not asserted stale here. | `ARCHITECTURE.md` is not edited by this record. Any change to it follows D5 and needs separate authorization. |

## 2. Owner decisions genuinely required

**Note on drafting-time text.** Every decision in this section was drafted before the owner approved it. Wording inside a decision's discussion such as "Pending", "not approved", "No option is approved", "suggested default", "recommendation" or "This decision is pending" is historical drafting-time text. It is superseded by the Approved status on each decision's "Owner decision" line and in the §5 table, and it does not override that status. The selected option of an approved decision is as communicated by the owner (see the §5 provenance note) and is not restated where this record does not say so. This note does not reopen any decision. Approval of a decision does not resolve the evidence items in §3 or the open sub-questions written inside the decision.

### D1 — GAP-05: Multi-position liquidation order

**Question:** When multiple positions must be liquidated, what order should the engine process them in?

- **Option A:** Oldest `entry_timestamp_ns` first; break ties using ascending `position_id`.
- **Option B:** Another explicitly defined deterministic ordering.
- **Option C:** Treat ordering as unspecified, while guaranteeing that every eligible position is processed.

**Suggested default:** Option A. It is deterministic and straightforward to test.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D2 — Slippage model

**Question:** What slippage model should Phase 4 use for simulated execution and forced liquidation?

- **Option A:** Fixed adverse slippage distance configured in price units.
- **Option B:** Fixed adverse slippage in ticks, converted using the instrument tick size.
- **Option C:** Another explicitly specified deterministic model.

The specification must define the units, execution side, direction, and whether slippage is always adverse. It must not allow forced liquidation to receive an accidentally favorable fill.

**Suggested default:** Option B, provided the tick-size conversion and instrument rules are verified.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D3 — Circuit-breaker behavior in backtests

**Question:** When a circuit breaker or terminal failure occurs during a backtest, should the run stop permanently?

- **Option A:** Halt the run and require a new run to restart.
- **Option B:** Permit resumption only through an explicit, separately defined recovery mechanism.

**Suggested default:** Option A, consistent with the no-automatic-resumption policy.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D4 — Drawdown interpretation

**What the documents already establish:**
- **The 15.0% peak-to-valley threshold is documented.** `ARCHITECTURE.md` §7 (Maximum Drawdown Circuit Breaker, line 205): "If peak-to-valley drawdown reaches 15.0% ($1,500.00), strategy execution is paused, new order creation is disabled, and existing-position handling is unresolved pending owner ADR." The same pairing "15.0% ($1,500.00 USD)" appears in `PROJECT_CHARTER.md` (line 53, Maximum Drawdown Threshold) and `PROJECT_STATE.md` §2 (line 41).
- **The calculation is documented as a percentage of the peak.** The owner-approved design (`PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`, line 360-362) says the threshold is "Evaluated as peak-to-valley equity decline: (PeakEquity − Equity) / PeakEquity ≥ 0.15", triggering `MAX_DRAWDOWN_BREACH`. This record does not reopen that.
- **Reference equity is documented separately.** `PROJECT_CHARTER.md` (line 48) fixes Reference Equity at $10,000 and the ruin floor at $8,000 (line 54).

**What is not established:** What the "$1,500.00" in "15.0% ($1,500.00)" means. It equals 15% of the $10,000 reference equity, but no document says it is derived from that figure. No document says whether it is an illustration at a $10,000 peak, a separate fixed dollar limit, or something else. With no compounding, equity can rise above $10,000, and at a higher peak the percentage and the dollar figure give different thresholds (for example, 15% of a $12,000 peak is $1,800). Only this dollar interpretation is left to the owner. The existing 15.0% peak-to-valley threshold is not in question here.

**Question:** What does the $1,500.00 figure mean alongside the documented 15.0% peak-to-valley threshold?

- **Option A — Illustration only.** The limit is 15% of the running equity peak. $1,500 is the value of that limit at a $10,000 peak and is not a separate cap.
  - *Consequence:* This matches the approved design formula as written. The dollar threshold grows with the peak, so a larger peak allows a larger dollar loss before the breaker acts.
- **Option B — Fixed dollar limit.** A $1,500 drawdown from the peak (or from the $10,000 reference, which the owner would have to specify) is the limit.
  - *Consequence:* The threshold no longer scales with the peak. It differs from the approved design formula (a percentage), so adopting it changes the approved design and would be governed by D14.
- **Option C — Both limits.** The breaker acts when either the 15% peak-relative limit or the $1,500 fixed limit is reached, whichever comes first.
  - *Consequence:* It is the most conservative, but it also differs from the approved formula and would be governed by D14. The owner would have to say which reference the $1,500 is measured from.
- **Option D:** Another explicitly defined interpretation.

**Suggested default:** Option A, because it is the only option consistent with the approved formula as written. This was a suggestion only, not an approval. It is historical drafting guidance and does not override the Approved status below.

**Owner decision:** Approved by the Project Owner (limited to the interpretation of the $1,500.00 amount); the selected option is as communicated by the owner outside this repository and is not restated here.

### D5 — Phase 2 governance-file discrepancy

**Question:** The working copies of `ARCHITECTURE.md` and `PROJECT_STATE.md` differ from their Phase 2 manifest hashes. How should this be resolved?

**Baseline and current differences (read-only, checked for this record):** The comparison baseline is the committed version at `HEAD` (`bd8945f`). For both files, `HEAD` is identical to the `phase-2-frozen` tag (`28a6161`), and its hashes match `docs/PHASE2_HASH_MANIFEST.txt`. Current differences from that baseline:
- `ARCHITECTURE.md`: one added blank line at the end of the file (+1 line). No content change.
- `PROJECT_STATE.md`: +63 / −41 lines. The `HEAD` version is the Phase 2-era text. The Phase 3A freeze commit did not update it. *Count note:* `PHASE4_OWNER_DECISION_RECORD_D5_ADDENDUM.md` §2 records the corrected count as 62 insertions and 41 deletions. The 63 figure above is retained as the original drafting-time text; neither figure has been re-measured for this note.

**What the `PROJECT_STATE.md` working copy adds relative to the baseline:**
- Last-updated date 2026-11-27, and the current phase and overall status: Phase 3B owner accepted, ADR-001 owner approved, Phase 4 design owner approved (implementation not authorized). The baseline says Phase 2 is pending owner test-gate approval.
- Freeze tag records for Phase 2 (`phase-2-frozen`) and Phase 3A (`phase-3a-frozen`) with commit hashes, and the phase tracker (Phase 2 and 3A frozen, 3B owner accepted, Phase 4 design approved). The baseline shows Phase 2 pending and Phase 3 and 4 "Not Started".
- ADR-001 approval and its policy summary (open-position handling). The baseline says that policy is unresolved.
- The Phase 3B Sessions 1–4 deliverables, the reported test status (138 static test definitions, with a claimed 135 passed and 3 skipped that no execution log supports; see EVD-01 in §3) and the staged raw-evidence hashes.
- The M1 timeframe in the locked decisions, the broker-evidence summary, the unresolved-limitations list, and the next-steps list.

**What the working copy removes relative to the baseline:** The Phase 2 deliverables inventory (the list of 13 documents and the Phase 2 test-suite description) and the Phase 2 test-execution result line (41 tests, 0 failures, referring to `docs/PHASE2_TEST_GATE.md`). Keeping the working copy therefore also loses that text unless it is preserved elsewhere. `docs/PHASE2_TEST_GATE.md` still exists. I did not check whether it covers everything the removed text said.

**Caveat:** Some working-copy statements are themselves stale relative to later approvals. For example, §5 still lists DEC-4-07 as open (see the DEC-4-07 row in §1 and D14).

**Question:** The working copies of `ARCHITECTURE.md` and `PROJECT_STATE.md` differ from their Phase 2 manifest hashes. How should this be resolved?

- **Option A:** Revert the working copies to the exact Phase 2 frozen versions.
  - *Consequence:* This restores the frozen Phase 2 baseline and its manifest hashes. It also removes all of the later governance information listed above unless it is first preserved elsewhere and formally reintroduced. After a revert, `PROJECT_STATE.md` would again say Phase 2 is pending test-gate approval, Phase 3 and 4 are "Not Started", and open-position handling is unresolved. That contradicts the approved ADR-001, the Phase 3A freeze tag, the Phase 3B acceptance, and the approved Phase 4 design. A revert of `ARCHITECTURE.md` removes only the blank line. Restoring a frozen artifact and preserving later owner-approved governance records are different things, and a revert does only the first.
- **Option B:** Preserve the changes through a formally governed amendment, with a new manifest and clear version history.
  - *Consequence:* The later governance information is kept. The files no longer match the Phase 2 frozen hashes, so the amendment must say that the Phase 2 baseline is superseded or amended and what replaces it. It must not be presented as the unchanged Phase 2 baseline. The removed Phase 2 inventory and test-result text should be preserved in the amendment record if the owner wants it kept.
- **Option C:** Another owner-directed resolution after reviewing the exact diffs.
  - *Consequence:* Depends on the choice, for example restoring the frozen files and keeping the later information as a separate, governed status record. The owner should review the diffs first.

**Important:** Do not overwrite, revert, or amend either file before the owner reviews the differences.

**Historical drafting-time text (superseded by the Approved status below):** at the time of drafting, no option was approved. This documentation correction does not authorize a revert, an amendment, or a restoration of either file.

**Owner decision:** Approved. Recorded in `PHASE4_OWNER_DECISION_RECORD_D5_ADDENDUM.md` §3.

### D6 — Phase 3B Git freeze authorization

**Question:** May the accepted Phase 3B files be formally included in Git and frozen?

**Historical pre-freeze material.** The proposed method, the file inventory and the test-run authorization analysis below (down to the "Owner decision" line) were written before the Phase 3B freeze and are preserved as the pre-freeze record. They are superseded as to current status by the "Phase boundaries" row in §1, by the owner decision line below, and by EVD-01 in §3 (the 69-test run: 66 passed, 1 skipped, 2 failed, and the test gate did not pass). Phrases below such as "currently outside version control", "No such test-run authorization was found" and "pending explicit owner command" describe the pre-freeze state. For the later facts, see `docs/PHASE3B_COMPLETION_RECORD.md` §2 (an owner-authorized limited test run on 2026-11-27, as that record states) and `docs/PHASE3B_COMPLETION_RECORD_SUPPLEMENT.md` (local freeze and failed gate).

Proposed method:
- Leave `.gitignore` unchanged because it is covered by Phase 1 integrity checks.
- Explicitly force-add only the identified Phase 3B source files and four Phase 3B test files.
- Create and verify the Phase 3B hash manifest.
- Commit and create the annotated `phase-3b-frozen` tag after a separately authorized test run and evidence review. (No such test-run authorization was found; see "Test run authorization" below.)

**Files in scope (repository-relative paths).** These are the files the freeze plan refers to. All are currently outside version control: the eight source files are ignored by `.gitignore` line 24 (`data/`), and the four tests are untracked.

Source files (ignored):
1. `src/goldquant/data/raw_manifest.py`
2. `src/goldquant/data/dst_compiler.py`
3. `src/goldquant/data/adapters.py`
4. `src/goldquant/data/quarantine.py`
5. `src/goldquant/data/cleaner.py`
6. `src/goldquant/data/pipeline.py`
7. `src/goldquant/data/ingest/__init__.py`
8. `src/goldquant/data/ingest/exceptions.py`

Test files (untracked):
9. `tests/unit/test_phase3b_session1.py`
10. `tests/unit/test_phase3b_session2.py`
11. `tests/unit/test_phase3b_session3.py`
12. `tests/unit/test_phase3b_session4.py`

*Evidence for the inventory.* Files 1 to 6 and 9 to 12 are the session deliverables listed in `PROJECT_STATE.md` §4 (Sessions 1 to 4), and `git status --ignored` and `git check-ignore` confirm their ignored or untracked status. Files 7 and 8 are the `goldquant.data.ingest` package. They are present on disk and ignored by Git. They are not named in `PROJECT_STATE.md` §4, but they are supported by the Phase 3B design package (`PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md`, the `goldquant.data.ingest` namespace and exceptions module) and by the package's own docstring. The owner should confirm that these two files belong in the freeze. No path is unresolved. Unrelated files (for example `revision20_parts*/` and the Phase 4 documents) are not part of this list.

**Test run authorization (not inferred).** Three things are separate and none implies another:
1. *Authorization to execute the tests.* I found no explicit owner authorization to run the Phase 3B tests for the freeze. `PROJECT_STATE.md` §4 (line 83) says the four sessions were "sequentially authorized and verified", which concerns the implementation sessions, not a freeze test run. Test execution therefore needs explicit owner authorization, and it must not be inferred from the freeze prerequisites or from completion claims.
2. *Evidence that tests were run, and their results.* `PROJECT_STATE.md` §4 reports 138 tests with 135 passed, 3 skipped, 0 failed. 138 matches a static count of test definitions; it is not a pytest collection or execution result. At drafting time I found no execution log, command, date or report in the repository to support the pass, skip and fail figures. They are a documented claim, not verified evidence (see EVD-01 in §3).
3. *Authorization to freeze and tag Phase 3B.* This is what D6 asks for. `PROJECT_STATE.md` §6 (item 7) says the freeze tag is pending explicit owner command. It is not given, and it is a separate authorization from the other two.

**Owner decision:** Approved, including D6.1. D6.1 is the scope inclusion recorded in `docs/PHASE3B_COMPLETION_RECORD.md` §1 ("Approved Scope Inclusions (D6.1)"): the `goldquant.data.ingest` modules (`src/goldquant/data/ingest/__init__.py` and `src/goldquant/data/ingest/exceptions.py`) are included alongside the six root data modules in the Phase 3B freeze scope. This record does not create a new decision for it. The local freeze was executed as `ae98a83` (tag `phase-3b-frozen`, not pushed). The repository does not record the owner's authorization wording. The Phase 3B test gate did not pass.

**Note:** This is a Git-operation authorization, not a change to the already accepted Phase 3B design.

### D7 — Persistence journal architecture

**Question:** Where should the Phase 4 append-only journal and recovery implementation reside?

- **Option A:** A dedicated persistence/infrastructure layer outside the pure core.
- **Option B:** Another explicitly defined layer with documented dependency boundaries.

The design must specify crash recovery, record ordering, idempotency, partial writes, and integrity verification. A plain SHA-256 hash chain alone must not be described as protection against an attacker who can rewrite and recompute the entire chain.

**Suggested default:** Option A, preserving the pure-core dependency boundary.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D8 — Partial-close scope

**Question:** Are discretionary partial closes part of Phase 4's supported trading behavior?

- **Option A:** Exclude discretionary partial closes from the supported feature scope.
- **Option B:** Include discretionary partial closes with explicit accounting, swap allocation, remaining-volume, and idempotency rules.

This question covers discretionary partial closes during ordinary trading only. Partial execution during forced liquidation is a separate question, D8-B below. The choice made here does not settle D8-B.

**Suggested default:** Option A.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

#### D8-B — Partial execution during forced liquidation

**Superseded by the owner's approval.** The owner approved Option B (all-or-nothing forced liquidation) on 28 November 2026; see the "Owner decision" line below. The discussion from here down to that line is historical drafting-time text and is retained for reference. The broker partial-fill evidence question and the D12-C end-of-dataset reporting question stay open.

**Why this is open:** ADR-001 approves closing every open position at the first executable quote. It does not say what happens if only part of a position's volume can be executed. ADR-001 §2.1 (note, line 81) leaves "retry intervals" and "guaranteed execution mechanisms" explicitly unresolved. `ARCHITECTURE.md` §7.1 item 3 lists "Rejected or Partially Filled Emergency Close Orders" as an unresolved owner decision, and its "Prohibition of Invention" (line 224) bars engineering from inventing or assuming position-handling behavior without owner approval. An earlier draft of this record described partial liquidation support as mandatory. That was not supported by those documents, and it is withdrawn. Whether partial forced-liquidation execution is supported is **not decided**.

**Question:** Does Phase 4 support partial execution of a forced liquidation, or must a forced closure be all-or-nothing?

- **Option A — Support partial execution.** Part of a position's volume may be executed at the first executable quote, with the remainder kept open.
  - *Consequence:* This reflects partial fills but needs rules that are not defined anywhere yet (see the list below). It adds accounting and recovery complexity.
- **Option B — All-or-nothing.** A forced closure executes the full volume or not at all. If full execution is unavailable, the position stays open with liquidation status `PENDING_EXECUTION`, and each attempt is logged per ADR-001 §2.1.
  - *Consequence:* It is simpler and keeps the position accounting whole. A position that could be partly executed stays fully exposed until full execution is possible, which can worsen losses below $8,000. Whether that matches the owner's intent is for the owner to decide.
- **Option C:** Another explicitly defined owner policy.

**Suggested default:** Option B, because it needs the fewest new rules and does not assume a partial-fill behavior the documents do not define. This was a suggestion only, not an approval. It is historical drafting guidance and does not override the Approved status below.

**Owner decision:** Approved by the Project Owner on 28 November 2026 — **Option B (all-or-nothing forced liquidation)**. If full execution is unavailable, the position remains open with liquidation status `PENDING_EXECUTION`. The existing safeguards above are preserved: no fill is ever assumed or fabricated, and a position is never marked fully closed without confirmed execution of its full volume. *Provenance:* the approval was communicated by the owner outside this repository; the repository holds no transcript or signed approval artifact for it. The remaining evidence question (whether the broker returns partial fills) and the end-of-dataset reporting question in D12-C are not resolved by this approval.

**Fixed whichever option is chosen (already approved in ADR-001, not reopened here):**
- The account is `FAILED_RUIN_FLOOR` at breach, and new entries stay prohibited.
- Closing uses the first executable quote, with Bid for long and Ask for short.
- No fill is fabricated, full execution is never assumed, and a position is never marked closed unless confirmed execution covers its full volume. A partly executed position must not be recorded as closed.

**Not applicable under the approved Option B (28 November 2026).** The following conditional text applied only if Option A (or a partial-support variant of Option C) had been chosen. It is retained for reference only:

**If Option A (or a partial-support variant of Option C) is chosen, these semantics must also be defined before any implementation:**
1. Executed volume against remaining volume, and how the remainder is represented.
2. Multiple execution attempts: whether each attempt uses the first executable quote available at that time, and how attempts are logged.
3. Settlement: whether each partial execution is its own net settlement under the approved single-net-settlement model, and the idempotency key for each.
4. Swap and commission allocation across partial executions, without losing or duplicating any amount.
5. Final closure criteria: what shows that the position is fully closed.

**Evidence needed (not an owner choice):** Whether the broker actually returns partial fills for this instrument and account type (the reported filling modes are FOK and IOC) and what the broker does with an unfilled remainder. No such evidence is stored in the repository. Do not assume it.

### D9 — Accepted data-fidelity grades

**Question:** Which Phase 3B data-fidelity grades are acceptable as inputs to Phase 4?

The decision must explicitly identify:
- Grades permitted for execution-sensitive calculations.
- Grades permitted only for analytical or diagnostic use.
- Grades that must be rejected.
- How gaps, incomplete bars, and unavailable timestamps are handled.

**Suggested default:** Do not silently promote lower-fidelity data. Require an explicit mapping and reject data that cannot satisfy the relevant execution requirement.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D10 — Daily-loss reset versus swap rollover

**Question:** Should the daily-loss reset boundary be independent of the broker's seasonal swap-rollover boundary?

- **Option A:** Define an independent, fixed daily-loss reset schedule.
- **Option B:** Tie the reset to the verified broker rollover schedule.
- **Option C:** Use another explicitly defined schedule.

The existing 21:58 session boundary must not be assumed to be the swap rollover time.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

### D11 — Seasonal swap-rollover lifecycle (ROL-01)

**Traceability:** ROL-01 (lifecycle policy, this decision); ROL-02 (broker evidence, see D11-B and §3); related decisions D7 (journal architecture) and D10 (daily-loss reset). Existing source text: `PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` Eq. 9; `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` §3.1 (`BrokerProfile`); `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` DEC-4-03.

**Why this is open:** The broker has reported a seasonal rollover of 21:00 GMT+0 (summer) and 22:00 GMT+0 (winter), with the server timezone fixed at GMT+0, a Wednesday multiplier of 3, and no published transition dates. The current documents only say that `active_swap_rollover_utc` must be "supplied via configuration" and that the system must fail closed if it is missing or invalid. They do not say who supplies it, how it changes over time, where it is stored, what happens after a restart or outage, or how a change is treated for positions that are already open. Until those points are decided, the rollover mechanism is a fail-closed placeholder, not a complete specification.

**What this decision does not do:** It does not set any transition date, does not change DEC-4-07, ADR-001, the ruin-floor trigger or the liquidation semantics, and does not decide D7 or D10. Every option and suggested default below is **PENDING** and is not approved. *(Historical drafting-time text; D11 is now Approved. See the note at the start of §2.)*

#### D11-A — Owner policy choices

**D11-A1 — Schedule source, ownership and activation**

**Question:** Who may supply or change a rollover schedule entry, what must exist before it becomes active, and how is its approval recorded?

- **Option A:** Only the Project Owner supplies entries. An entry becomes active only after the owner's recorded approval and a stored primary-evidence reference.
- **Option B:** Engineering prepares entries from stored evidence, and the owner approves each one before activation.
- **Option C:** Another explicitly defined arrangement.

**Suggested default:** Option A or B, with owner approval typed in ChatGPT as `PROJECT_STATE.md` §2 (Approval Protocol) requires. No entry may be activated by engineering alone.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A2 — Schedule versioning and selection**

**Question:** What metadata must each schedule entry carry, and how is the entry for a given rollover instant selected?

Required metadata (proposed, pending approval; historical drafting-time wording, D11 is now Approved):

| Field | Meaning |
|---|---|
| `effective_from_utc` | Instant from which the entry applies. |
| `rollover_utc` | Rollover time of day, currently `21:00` or `22:00`. |
| `evidence_ref` | Reference and hash of the stored primary evidence. |
| `recorded_at` | When the entry was recorded. |
| `supplied_by` | Who supplied it. |

- **Option A:** Use the entry with the latest `effective_from_utc` not later than the rollover instant. If no entry covers the instant, fail closed.
- **Option B:** As Option A, but allow the last known entry to continue for a bounded period. The owner would have to define the period.
- **Option C:** Another explicitly defined rule.

**Suggested default:** Option A. It matches the existing fail-closed rule in the contracts (§3.1) and does not guess.

**Constraint:** Seasonal transition dates must come from the broker. Nobody may infer them from a regional calendar.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A3 — Persistence of schedule history and per-position watermark**

**Question:** Where are the schedule history and each position's last processed rollover instant (watermark) stored?

- **Option A:** In the Phase 4 append-only journal, as the schedule history plus a per-position watermark carried with each accrual record.
- **Option B:** In a separate schedule store.
- **Option C:** Another explicitly defined arrangement.

**Suggested default:** Option A, but this depends on D7 and cannot be approved before the journal architecture is decided.

**Constraint:** Whatever is chosen must make a duplicate accrual for the same position and rollover instant impossible, and must be auditable.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A4 — Restart recovery**

**Question:** After a restart, how does the system establish the active schedule and each position's watermark?

- **Option A:** Reconstruct both from the persisted records. If either cannot be verified, fail closed and do not accrue.
- **Option B:** Reconstruct from persisted records, and pause for owner reconciliation if any mismatch is found.
- **Option C:** Another explicitly defined arrangement.

**Suggested default:** Option A.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A5 — Missed rollover and outage handling**

**Question:** If the system was not running across one or more rollover instants, how are the missed accruals handled?

- **Option A:** Catch up deterministically from each position's watermark, using only schedule entries that cover every missed instant. If any instant is not covered, stop and fail closed.
- **Option B:** Do not catch up automatically. Halt and require owner reconciliation.
- **Option C:** Another explicitly defined arrangement.

**Suggested default:** Option A where the schedule history fully covers the gap, otherwise Option B.

**Constraint:** No option may silently skip an instant, accrue one twice, or create an accrual for an instant the schedule does not cover.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A6 — Stale or unavailable schedule data**

**Question:** What happens when schedule data is missing, not covering the instant, or cannot be verified?

- **Option A:** Fail closed for new entries and for swap accrual. Report the condition.
- **Option B:** Another explicitly defined arrangement.

**Interaction with ADR-001 (unresolved):** A missing schedule must not delay, block or alter a forced closure required by ADR-001, and must not lead to a fabricated fill or fabricated swap. How the swap component of a forced closure is determined when schedule coverage is missing is **not decided here and needs an owner choice**.

**Suggested default:** Option A for new entries and accrual; the forced-closure interaction has no suggested default and stays open.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**D11-A7 — Schedule changes that affect open positions**

**Question:** How are changes treated when positions are already open?

Two cases are kept separate:

1. **Ordinary future update** (a new entry whose `effective_from_utc` is later than both its `recorded_at` and every affected position's watermark).
   - **Option A:** Applies only to rollover instants after its `effective_from_utc`. Earlier instants are untouched.
   - **Option B:** Another explicitly defined rule.
2. **Correction of previously published data** (an entry that would change instants already processed or positions already settled).
   - **Option A:** Not permitted.
   - **Option B:** Permitted only by an owner-signed correction record that produces a separate, visible adjustment. It never rewrites journal records already written.
   - **Option C:** Another explicitly defined rule.

**Suggested default:** Option A for ordinary updates. For corrections, Option B, which still leaves open how an adjustment to an already-quantized settlement is posted under DEC-4-07.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

#### D11-B — Broker evidence required (not an owner choice)

These need primary evidence. The owner should not decide them by preference. Cross-reference: ROL-02 in §3.

| Item | Evidence needed |
|---|---|
| Rollover boundary | Whether a position opened or closed exactly at the rollover instant is charged, and on which side of the instant the boundary falls. |
| Weekday attribution | Which date (server date of the rollover instant, or another) determines the multiplier. |
| Weekday multipliers | Written confirmation of Monday to Friday and Saturday/Sunday values. The reported Wednesday value is 3. The project documents disagree on Friday (`PROJECT_STATE.md`/design: Friday = 1; `PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md` TC-FEE-008: no Friday swap). |
| Seasonal transition dates | The dates (or the rule) as published by the broker, and how a change is announced. No date may be inferred. |
| Scope | That the 21:00/22:00 schedule applies to the `XAUUSDm` Standard Demo profile only. |
| Evidence storage | Primary confirmation and MT5 specification stored in the repository with a hash, so `evidence_ref` can point to them. |

#### D11-C — Engineering requirements (conditional; not a mechanism approval)

These follow from statements already in the project documents. They do not select a persistence or catch-up mechanism, which remained pending in D11-A at drafting time (historical wording; D11 is now Approved).

1. The rollover schedule must stay separate from the daily-loss reset and from the 21:58–23:01 session break. 21:58 must not be assumed to be the swap rollover time. Whether the daily-loss reset depends on the rollover is D10.
2. Seasonal dates must never be invented, and a missing or invalid schedule must fail closed (`PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` Eq. 9; contracts §3.1).
3. Accrual must be idempotent for each position and rollover instant, and must not be quantized daily (`PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md` Eq. 9, DEC-4-07).
4. Once D11 is approved, the contracts need interface signatures and test vectors for restart, outage, schedule change, each weekday multiplier (including Wednesday = 3) and the boundary cases. These are not created by this record.

### D12 — Ruin-floor trigger and bar-replay execution semantics (RSK-03)

**Traceability:** Audit finding R-2 / RSK-03; `ARCHITECTURE.md` §4.1 Rule 8 (line 104: floating equity and intra-bar limits are evaluated at the adverse Bid low for longs and the adverse Ask high for shorts, and ruin-floor evaluation "must never wait for bar close if an adverse extreme breaches a limit"); `ARCHITECTURE.md` Rule 11 and §7 (the $8,000 floor and `FAILED_RUIN_FLOOR`); ADR-001 §2 and §2.1 (approved liquidation policy). Related: D2 (slippage model), D9 (accepted data-fidelity grades).

**Why this is open:** Two approved statements apply at different moments. Rule 8 says the floor is evaluated at adverse bar extremes. ADR-001 says forced closure happens at the first executable quote, with Bid for longs and Ask for shorts. In a historical bar, the extreme (`Low_bid` or `High_ask`) is a value the bar reached. The documents do not say it was an executable quote at a known instant, and they do not say which quote the forced closure uses when the bar is the only data available. This record does not decide that. Every option and suggested default is **PENDING** and is not approved. *(Historical drafting-time text; D12 is now Approved. See the note at the start of §2. The detection, executability-evidence and end-of-dataset questions in D12-A, D12-C and D12-D remain open evidence or reporting questions.)*

**What this decision does not do:** It does not change the $8,000 threshold, the `FAILED_RUIN_FLOOR` outcome, the prohibition on new entries, the closing sides (Bid for long, Ask for short), the ban on fabricated fills, or the first-executable-quote requirement. It does not reopen DEC-4-07 or the single-net-settlement model.

#### D12-A — Trigger and execution semantics to be defined

The specification must treat these four items separately and must not merge them.

| Item | Question to be answered |
|---|---|
| Detection event | What event establishes the breach? For example, floating equity computed at the adverse extreme (Rule 8), at a tick, or at a bar close. |
| Detection point | At what timestamp or point within the bar is the breach considered detected? A bar carries no timestamp for its high or low, so the point must be defined or declared unknown. |
| Execution quote | Which quote is used to close each position, and on which side (Bid for long, Ask for short, per ADR-001)? |
| Executability evidence | What evidence shows that this quote was executable (a recorded two-sided quote with a timestamp after detection)? |

The bar's low, high, close, open, or any synthetic price must not be assumed to be an executable quote. If a bar-derived value is ever used as an approximation, it must be labelled as a simulation approximation and kept apart from executable-quote evidence.

#### D12-B — Owner choices for historical bar replay

**Question:** When an adverse bar extreme triggers the floor, but the first executable quote after the trigger cannot be identified from the data, how should historical replay proceed?

- **Option A — Reject for execution-sensitive validation.** The replay is declared insufficiently granular. It is not accepted as authoritative evidence of liquidation behavior. The run may be kept only for non-execution analysis and must be labelled that way.
  - *Consequence:* No approximate liquidation result enters validation, so no fabricated price is introduced. Bar-only datasets cannot support floor-sensitive results, which may limit what can be tested.
- **Option B — Separately approved conservative simulation convention.** The owner approves, in a later and separate decision, a specific convention for the closing price, clearly labelled as a simulation approximation, never as an executable quote.
  - *Consequence:* Results are available from bar data, but they depend on an approximation that must be defined, justified and recorded in every audit record. It must never be reported as an executed fill. No convention is proposed or approved here.
- **Option C — Require tick or quote-level data for authoritative liquidation validation.** Bar data may detect the breach for flagging, but the liquidation outcome is authoritative only when two-sided tick or quote data after the detection point is available (see D9 for data fidelity).
  - *Consequence:* Results are the most faithful to ADR-001, but they need tick-level datasets and are limited to periods where that data exists.
- **Option D:** Another explicitly defined approach.

**Suggested default:** Option C for authoritative validation, with Option A applied to any bar-only replay until Option B is separately approved. This is a suggestion only.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

#### D12-C — Live and historical behavior

1. ADR-001's first-executable-quote requirement applies unchanged to live and paper execution. A bar-replay convention, if approved, applies to historical simulation only and must not redefine live behavior.
2. Where the needed quote is unavailable, the system must not fabricate an execution price and must not record the position as closed or the liquidation as executed.
3. The account still becomes `FAILED_RUIN_FLOOR` and new entries stay prohibited, as ADR-001 §2 and §2.1 already approve.
4. The unresolved execution state is recorded consistently with ADR-001 §2.1: the position remains open with liquidation status `PENDING_EXECUTION`, and each attempt is logged with its timestamp, quote availability and outcome. The final position state and realized impact are recorded only after confirmed execution.

**Open question (needs the owner):** At the end of a dataset, a position may still be `PENDING_EXECUTION` because no later quote exists. How the run reports this (for example, as an unliquidated exposure with no realized result) is not specified in ADR-001 and is not decided here.

#### D12-D — Evidence and traceability

- **Evidence needed (not an owner choice):** what data granularity exists for each dataset (tick or bar-only), whether Phase 3B bars carry enough information to identify the quote after the detection point, and how Phase 3B treats gaps. This depends on D9 and on Phase 3B evidence items EVD-01 to EVD-05 in §3.
- **Traceability:** R-2 / RSK-03; `ARCHITECTURE.md` Rule 8 and Rule 11; ADR-001 §2, §2.1 and §3; the approved $8,000 ruin-floor policy (§1 of this record).

### D13 — Phase 3A completion-record discrepancy (G-06)

**Traceability:** Audit finding R-4 / G-06. Relates to D5 (Phase 2 governance-file discrepancy), which is a separate decision for different files.

**What was found (read-only):**
- `docs/PHASE3A_COMPLETION_RECORD.md`, header, "Freeze Commit & Tag Status", says "PENDING PROJECT OWNER AUTHORIZATION (Zero files staged, zero commits created, zero tags created)". Its §1 shows `HEAD` at `28a6161…`.
- The annotated tag `phase-3a-frozen` exists and points to commit `bd8945f740e871e34f1ac8e79da526e0ad12dce8`, which is also recorded in `PROJECT_STATE.md` §1.
- The completion record is committed inside that tagged commit, and the working copy is identical to the tagged version.
- No hash manifest or test lists this file, so a change would not break an existing integrity check. It is still part of the frozen Phase 3A baseline.

The statement describes the project as it stood when the record was written, before the freeze. It is out of date, not a recorded error in the frozen software. How to correct that is a governance question, not an ordinary documentation fix.

**Question:** How should the out-of-date status in the frozen Phase 3A completion record be handled?

- **Option A — Leave the record unchanged and add a separate supplemental correction record.** A new, dated document states that the freeze commit and tag now exist, with the commit hash and tag name, and refers back to the original.
  - *Consequence:* The frozen artifact stays byte-identical to the tagged version. A reader of the original alone still sees "pending", so the supplement must be discoverable (for example, referenced from `PROJECT_STATE.md`, which is itself a Phase 2 document, see D5).
- **Option B — Issue a formally approved amendment to the record, with preserved history and integrity evidence.** The record is edited under an owner-approved amendment that keeps the original text visible or recoverable, and records the old and new hashes and the approval.
  - *Consequence:* The record reads correctly in one place. The working copy then differs from the tagged blob, so the amendment needs its own commit and a clear manifest entry, and must not be presented as a change to the frozen tag.
- **Option C:** Another explicitly defined owner-directed approach.

**Suggested default:** Option A. It leaves frozen content untouched. This was a suggestion only, not an approval. It is historical drafting guidance and does not override the Approved status below.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**Constraints that hold under every option:**
- No Phase 3A file, including `docs/PHASE3A_COMPLETION_RECORD.md`, may be edited until the owner explicitly authorizes the chosen method.
- The existing commit `bd8945f…` and the tag `phase-3a-frozen` must not be moved, deleted or recreated.
- The supplemental record or amendment is a Git operation and a documentation change. It needs its own separate authorization and does not follow from approving this choice.

### D14 — Amendment procedure for the approved Phase 4 design baseline (R-5 / G-02)

**Traceability:** Audit finding R-5 and G-02. Related findings: ACC-01 (signed commission and swap convention), ROL-01 (rollover wording, see D11). Related decisions: D5 (Phase 2 governance files), D13 (Phase 3A record). Governing document: `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`, marked "OWNER APPROVED — GOVERNING DESIGN BASELINE" (line 7, approved 2026-11-27).

**Why this is open:** The approved design contains statements that conflict with other approved material or are out of date. Nothing in the project documents defines how an owner-approved design may be corrected. Until the owner decides, none of the corrections below may be made to that document.

**Discrepancies observed in the approved design (read-only):**

| Design reference | Statement | Conflict or status |
|---|---|---|
| line 273 | Net Realized PnL = Gross − Commission − Accumulated Swap | Conflicts with the approved net-settlement model as written in the mathematical specification (Eq. 10: `+ Σ swap` with swap carried as a signed value). The sign convention is not stated in the design. |
| line 264 | Adverse Equity = Balance + Σ Adverse PnL − Accumulated Fees | Same sign-convention ambiguity for fees. |
| line 219 | `equity` = Balance + FloatingPnL | Does not state whether accrued swap and applicable costs are included. |
| line 278 | Swap accrues at "the server rollover boundary (21:58–22:01 UTC)" | Conflicts with the broker-reported seasonal rollover of 21:00 or 22:00 GMT+0, and with the rule that 21:58 must not be assumed to be the swap rollover (see D11). |
| lines 58-59 | Tick size and tick value marked "UNRESOLVED" | Later broker evidence is reported in the closure register; the underlying primary support artifact was not available in the repository for independent inspection (see the DEC-4-01 evidence row in §3). |
| lines 295 and 503 | Final settlement rounding shown as an open owner decision (DEC-4-07) | DEC-4-07 is approved (§1 of this record). The design's decision table is stale. This is a governance discrepancy. DEC-4-07 is **not reopened**. |
| lines 497-499 | DEC-4-01 to DEC-4-03 shown as partially evidenced or unresolved | For DEC-4-01, later broker evidence is reported in the closure register; the underlying primary support artifact was not available in the repository for independent inspection (see the DEC-4-01 evidence row in §3), so this row does not treat the design's DEC-4-01 status as confirmed stale. For DEC-4-02 and DEC-4-03, later evidence is recorded in other Phase 4 documents, this row makes no finding on its underlying sources, and the design's table is stale relative to them. |

Whether each row is a contradiction, a stale status or a design change is set out in the next section. I did not check every line of the design, so this table lists only the items found during the audit.

**Three kinds of change, kept separate:**
1. **Implementing an approved decision consistently with its meaning.** Writing code or a draft specification so that it follows the approved text. No change to the approved document. If the implementation would contradict the approved text, it falls under kind 2 or 3.
2. **Correcting an internal contradiction or stale status in the approved design.** The meaning the owner approved is not changed, but the approved document's text is. This needs an amendment under D14.
3. **Changing an approved policy or design choice.** This needs an amendment under D14 and the owner's explicit approval of the substantive change. Approving the amendment procedure here does not approve any substantive change.

**Proposed classification (pending owner confirmation, not approved; historical drafting-time wording, D14 is now Approved):** the line 273 and 264 sign wording, the line 278 rollover wording, and the stale DEC statuses look like kind 2. The equity wording at line 219 may be kind 2 or kind 3 depending on whether the owner intended accrued swap to be inside equity. The owner decides each classification.

**Question:** How may the approved design baseline be amended?

- **Option A — Keep the approved design byte-identical and add a separately approved amendment or addendum.** The addendum lists each correction, cites the superseded lines, and states which text prevails.
  - *Consequence:* The approved text is never altered, so what the owner approved stays exactly as approved. Readers must consult both documents, so the addendum has to be discoverable and its supersession references precise.
- **Option B — Create a formally versioned revised design baseline.** The original is preserved, old and new hashes are recorded, and the owner explicitly approves the revision.
  - *Consequence:* There is one document to read, but there are now two baselines to govern, and the approval must say which one is authoritative. The new text needs a full owner review, not only a review of the changes.
- **Option C:** Another explicitly defined owner-directed method.

**Suggested default:** Option A. It preserves the approved text exactly. This was a suggestion only, not an approval. It is historical drafting guidance and does not override the Approved status below.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**Constraints that hold under every option:**
- `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` is not edited until the owner authorizes the chosen method.
- The design file is untracked in Git (it appears as `??` in `git status`). Its SHA-256 therefore has to be recorded in full before any amendment, or "byte-identical" cannot be shown. At the time of this record it begins `a6c66be77c37eeb6`.
- ADR-001, DEC-4-07 and the approved settlement policy are not changed by D14.
- `PROJECT_STATE.md` and `ARCHITECTURE.md` carry their own stale statuses (for example `PROJECT_STATE.md` §5 still lists DEC-4-07 and the tick evidence as open). They are Phase 2 documents, and any change to them follows D5, not D14. D14 does not authorize editing them.
- The amendment or addendum itself is a documentation change and a Git operation. It needs its own separate authorization.

### D15 — Placement of the Phase 3B-to-Phase 4 conversion adapter (R-6 / INT-02)

**Traceability:** Audit finding R-6 / INT-02. Related findings: INT-01 (field mapping, timestamps and fidelity). Related decisions: D6 (Phase 3B Git freeze), D9 (accepted fidelity grades), D5 (Phase 2 governance files, which include `ARCHITECTURE.md`), D7 (a comparable layering question for the journal).

**Terminology:** In this record, "conversion adapter" means the component that turns Phase 3B canonical data (`CanonicalTick`, `CanonicalBar` in `src/goldquant/data/model.py`) into Phase 4 domain objects (`Tick`, `Bar`). It is different from the Phase 3B vendor-format adapters (`ExnessM1Adapter`, `ExnessTickAdapter` in `src/goldquant/data/adapters.py`), which read Exness CSV files into canonical data.

**What the documents establish (read-only):**
- `ARCHITECTURE.md` §3 (module table) says `goldquant.core` may import the standard library only and may import no `goldquant.*` module. `goldquant.data` may import `core`. `goldquant.engine` may import `core` only, so it may not import `data`. `goldquant.paper` and `goldquant.validation` may import both `core` and `data`. `goldquant.execution` may import `core` and `alerts` only, and its documented role is MT5 order translation in Phase 12 only.
- `ARCHITECTURE.md` §1, Axiom 2, says lower-level modules must have zero knowledge of higher-level modules and circular dependencies are forbidden.
- The module table does not name any module as owner of the conversion from canonical data to core objects. It does not list an integration or infrastructure module.
- `PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` §5 (a draft, not owner approved) says `goldquant.core` defines the adapters that accept `CanonicalBar` and `ExnessTick`. That conflicts with the module table, since `core` may not import `data`. The draft also names `ExnessTick`, which does not appear in `src/goldquant/data/`.
- The owner-approved design (`PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`) contains no adapter text (searched for "adapter", `CanonicalBar`, `CanonicalTick`). The Phase 3B design package describes vendor-format adapters only. No existing document specifies how Phase 3B canonical data reaches Phase 4.

**What is not established:** The suggestion in the audit to place the adapter in the data layer is not an approved decision. This decision was pending at drafting time (historical wording; D15 is now Approved), and choosing a placement does not authorize implementation.

**Question:** Where does the conversion adapter live?

- **Option A — In the data layer** (a new file in `goldquant.data`).
  - *Consequences:* It fits the module table without an architecture amendment, since `data` may import `core`. `engine` stays free of `data`. It adds Phase 4 code to a package that is frozen (Phase 3A) or accepted (Phase 3B). The package directory is ignored by `.gitignore`, so a new file would be hidden from Git until force-added, which depends on D6. Any new file there should be sequenced after the Phase 3B freeze, or it falls outside the Phase 3B manifest. The adapter would need `core` to exist first. Fidelity and gap handling follow D9.
  - *Approvals needed:* The draft contracts §5 must be corrected. No change to `ARCHITECTURE.md` or the approved design is required on the evidence read. D6 sequencing applies. Phase 3A/3B source files must not be modified.
- **Option B — In the core layer.**
  - *B1, core imports data types:* This violates the module table and Axiom 2, and creates a cycle, because `data` may import `core`. It would need an owner-approved amendment to `ARCHITECTURE.md`, a Phase 2 document (D5 governs how that is done). I found no basis for it.
  - *B2, core defines the conversion over a structural input (for example a standard-library `typing.Protocol`) and imports nothing from `data`:* The import table permits it. Core would still encode the field names of higher-layer data, which the owner may or may not consider consistent with Axiom 2. The mapping would need to be kept in step with Phase 3B model changes. The owner must say whether B2 is acceptable under Axiom 2. If so, only the draft contracts need changing, and the interpretation of Axiom 2 should be recorded.
- **Option C — A separate integration or infrastructure boundary, or another owner-directed placement.**
  - *C1, a new module such as an integration layer:* This needs a formal amendment to `ARCHITECTURE.md` §3, a Phase 2 document (D5), with its own import rules. It keeps `core` and `data` unchanged, and adds a new module to govern.
  - *C2, an existing module:* `paper` or `validation` may import both layers, but they belong to later phases and `engine` (Phase 5) could not use the adapter without importing `data`. `execution` may not import `data` and is limited to Phase 12 MT5 translation. I found no support for either.
  - *C3, another approach defined by the owner.*

**Recommendation (not an approved choice):** The documents support Option A, and only Option A fits the current module table without amending a Phase 2 document. I recommend it subject to the D6 sequencing and force-add points above. This is an engineering recommendation only. The owner may prefer B2 or C1 and accept the cost of an interpretation or amendment.

**Owner decision:** Approved by the Project Owner; the selected option is as communicated by the owner outside this repository and is not restated here.

**Constraints under every option:**
- No adapter is moved, written or placed by this record, and no import is changed.
- Choosing a placement does not authorize implementation (DEC-4-06 remains not authorized).
- Phase 3A and Phase 3B source files, `ARCHITECTURE.md`, `PROJECT_STATE.md` and the approved design are not edited under D15.
- Preserving timestamps, volume information, fidelity grades and gaps is required whatever the placement. The field-level policy depends on D9.

## 3. Evidence gaps — not owner decisions to guess

These require primary evidence or engineering verification rather than an arbitrary owner choice:

| Reference | Required evidence |
|---|---|
| EVD-01 | A Phase 3B test execution log now exists (`docs/evidence/PHASE3B_TEST_EXECUTION_20261127.txt`): 69 tests, 66 passed, 1 skipped, 2 failed, pytest exit code 1. It does not support the previously reported 135 passed and 3 skipped out of 138, and it does not identify the skipped test. The 138 figure is a static inventory of `def test_` definitions across tracked test files, not an executed result; parametrized collection has not been verified. The test gate did not pass and the cause of the two `PermissionError` failures is unverified (see `PHASE3B_COMPLETION_RECORD_SUPPLEMENT.md`). *Historical pre-run text, retained for context:* the requirement was a log confirming the reported 135 passed and 3 skipped out of 138. Explicit owner authorization to run the tests had not been found at drafting time and was required first (see D6); `docs/PHASE3B_COMPLETION_RECORD.md` §2 now records an owner-authorized limited run on 2026-11-27. The reported 135/3 figures in `PROJECT_STATE.md` §4 remain unsupported, because the log that exists shows a different result. Authorization to run the tests, the log of the run, and authorization to freeze and tag are three separate items. |
| EVD-02 | Verified Phase 3B file hash manifest. |
| EVD-03 | Codec round-trip evidence for `GQTICK01` and `GQDATA01`. |
| EVD-04 | Raw-data file hashes and integrity evidence. |
| EVD-05 | Evidence of raw CSV price precision and compatibility with the instrument price grid. |
| G-03 / ACC-08 | Primary broker evidence for swap and contract calculations, including an observed real-position example where available. |
| ACC-09 | Verified instrument calculation mode and profit-currency behavior before deciding whether tick value can be diagnostic-only. |
| DEC-4-01 (point and tick-size evidence status) | **The Phase 4 documents disagree.** `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md` lists `point`, `trade_tick_size` and `tick_value` as UNRESOLVED (line 136 for tick size and tick value; lines 192-194 for all three). `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md` records Exness Support written confirmation, dated 2026-11-27, of `SYMBOL_POINT = 0.001`, `SYMBOL_TRADE_TICK_SIZE = 0.01` and a contract size of 100 (lines 33 and 36-57), and reports `tick_value` as position-dependent with no single confirmed fixed value. The primary Exness Support artifact behind the register's confirmation was not available in the repository for independent inspection. This record neither accepts those claims as independently verified nor rejects them. Until the primary evidence can be inspected and reconciled with the audit, the evidence status of `point` and `trade_tick_size` remains unresolved. No universal tick value is selected. This note does not authorize any broker value, calculation mode, storage schema, design change or implementation. |
| ROL-02 | Verified weekday multiplier attribution and exact rollover boundary. |
| G-06 | Reclassified. This is not an evidence gap or an ordinary engineering correction, because the document concerned is a frozen Phase 3A artifact. See D13 in §2. |
| G-02 | Governance discrepancy, not an evidence gap. The approved design baseline and `PROJECT_STATE.md` still show decisions as open that are recorded elsewhere as approved or evidenced (for example DEC-4-07). DEC-4-07 is not reopened. Correcting the approved design needs an amendment under D14. Changes to `PROJECT_STATE.md` fall under D5. See D14 in §2. |

## 4. Engineering corrections — some are conditional on D14

Nothing in this section authorizes editing any document or writing any code. Corrections that affect only draft Phase 4 documents or test material are not changes to an approved baseline, but they are not authorized here either. Each still needs a separate instruction to edit, and any item that depends on a pending decision cannot be actioned until that decision is approved. This section does not authorize creating test files or running tests. A future implementation authorization (DEC-4-06) does not by itself authorize editing or amending any approved, frozen or other governed document. Corrections that would change the owner-approved design baseline (`docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`) are **conditional on the owner's approval of D14 and on a separate authorization to apply the chosen amendment method**. They are not ordinary engineering corrections, and they must not be applied to the approved design until D14 is decided. Changes to `PROJECT_STATE.md` or other governed documents are not authorized here.

1. Use one consistent signed-cash-impact convention for commission and swap calculations. *Conditional on D14 insofar as it changes the approved design text (lines 264 and 273).*
2. Correct Eq. 11 to reflect the approved per-trade net settlement posting model.
3. Define Decimal arithmetic context and safe lot-step sizing without rounding position size upward.
4. Make equity calculations consistent with accrued signed swap and applicable costs. *Conditional on D14 insofar as it changes the approved design text (lines 219 and 264).*
5. Correct the known sizing and swap test-vector errors.
6. Correct the Friday swap test-vector conflict after the broker schedule evidence is established.
7. Correct the test count and generate traceability from one authoritative machine-readable test source.
8. Define the Phase 4 conversion adapter so that it preserves timestamps, volume information, fidelity grades, and gaps. *Where the adapter lives is not decided here and is conditional on D15. The field-level policy depends on D9.*
9. Keep the existing Phase 2 golden-vector file untouched; use a separate Phase 4 test path (source label G-04; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). *Reason:* the draft runbook (`PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` §3.2) plans a Session 2 test at `tests/golden_vectors/test_accounting_golden_vectors.py`. That file already exists, is tracked, and is hashed in `docs/PHASE2_HASH_MANIFEST.txt` (line 19). Writing to it would change a frozen baseline file. *Proposed path (a proposal, not approved):* `tests/golden_vectors/test_phase4_accounting_vectors.py`. The runbook entry is a draft and may be corrected without D14. No file is created by this record.
10. Preserve ADR-001 exactly unless the owner separately approves a formal amendment.
11. Record the stale decision statuses in the approved design for DEC-4-02 (line 498), DEC-4-03 (line 499) and DEC-4-07 (lines 295, 503 and 513) as a governance discrepancy (G-02). Other Phase 4 documents record later evidence for DEC-4-02 and DEC-4-03, and this item makes no finding on that evidence's underlying sources. DEC-4-01 (lines 58-59 and 497) is treated separately: the closure register reports Exness Support confirmation for `point` and `trade_tick_size`, but the underlying primary support artifact was not available for independent inspection, so their evidence status remains unresolved pending inspection and reconciliation (see the DEC-4-01 evidence row in §3). The design's DEC-4-01 status is not declared stale or confirmed correct here. *Conditional on D14 for any change to the approved design. DEC-4-07 is not reopened.*
12. Correct the swap accrual wording in the approved design (line 278, "21:58–22:01 UTC") so it no longer conflicts with the broker-reported seasonal rollover. *Conditional on D14 and on the D11 evidence. 21:58 must not be assumed to be the swap rollover time.*

Items 13 to 19 below cover A-05, which is recorded in `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md` and `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md`, and the source labels IFC-01, RSK-05, ACC-07, TST-07, TST-08 and OPS-01, which are retained from earlier audit/remediation material. The original source documents for those six labels were not located in the repository documentation reviewed, so their identifiers and provenance have not been independently verified against repository sources. They are documentation and test-preparation tasks. None of them authorizes writing code, creating test files, or running tests.

13. Complete the interface list in the draft contracts (source label IFC-01; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). The draft contracts (`PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` §4) give no signatures for swap accrual, forced liquidation, state recovery or `submit_order()`. These functions are named elsewhere (the runbook §3.2 and §3.4: `accrue_daily_swap`, `process_ruin_liquidation`, `reconstruct_account_state`; the state machine §4.1 and TC-RUIN-004: `submit_order()`). *Dependencies:* the signatures depend on pending decisions and must not be invented before them: swap accrual on D11, liquidation on D1, D8-B and D12, recovery on D7, and `submit_order()` on D3. *Not conditional on D14,* because these are draft documents and the approved design is not changed.
14. Add the trade-ticket reference to the draft forced-closure audit record (source label RSK-05; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). ADR-001 §3 item 1 requires "`position_id`, `symbol`, and trade ticket references". The draft schema in `PHASE4_RISK_AND_LIQUIDATION_STATE_MACHINE.md` §5 has `position_id` and `instrument` but no ticket field. ADR-001 is preserved and not reinterpreted. *Open point:* no document says which simulated identifier (for example `trade_id` or `order_id`) counts as a "trade ticket reference" before broker tickets exist, and that needs the owner's confirmation. *Not conditional on D14.*
15. Make Phase 4 field names consistent across the Phase 4 documents (source label ACC-07; the original remediation-plan source is unavailable in the repository, so this attribution has not been independently verified). Observed differences: the approved design uses `balance`, `floating_pnl` and `accumulated_swap`, and names the long and short swap fields differently within itself: `swap_long_rate` and `swap_short_rate` in its profile table (design lines 73-74) but `swap_long` and `swap_short` in its `BrokerProfile` dataclass (design lines 115-116). The draft mathematical specification uses `cash_balance`, `realized_equity` and `realized_net_pnl`. The draft contracts use `net_realized_pnl`, and `swap_long_points` and `swap_short_points` (contracts lines 81-82). This item describes the three swap-field names and does not choose between them or decide how the rates are stored. The approved design's `Trade` has `realized_pnl`, `commission` and `swap` but no net-P&L field. *Rule:* align draft-document names to the approved design only where the approved design provides one unambiguous name for the field. Adding a field the approved design lacks (such as a net-P&L field on `Trade`), or renaming a design field, changes the approved baseline and is *conditional on D14*. Not verified: field names in every Phase 4 document.
16. Prepare the missing test vectors in the draft test catalog (source label TST-07; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). Missing: Monday, Thursday and Friday swap; Saturday and Sunday (multiplier 0); the seasonal change; recovery after an outage across a rollover; a half-cent swap case; repeated settlement. This is vector drafting only, and every expected value must be recomputed independently of the code under test. *Dependencies:* weekday, seasonal and outage vectors depend on D11 and the D11-B evidence; repeated-settlement and partial-close vectors depend on D8 and D8-B. Half-cent rounding follows approved DEC-4-07 and does not depend on a pending decision. *Not conditional on D14* unless a vector would change the approved design. **Drafting vectors is separate from running tests, which is not authorized.**
17. Keep TC-LIQ-006 conditional on D1 (source label TST-08; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). The test (`PHASE4_TEST_CATALOG_AND_GOLDEN_VECTORS.md`, CAT-13) states "liquidated in order of oldest `entry_timestamp_ns`" as fact. That ordering is the unapproved GAP-05 proposal. Until D1 is decided, the test must be marked conditional. The original audit evidence supports no other treatment.
18. Identify the operational requirements Phase 4 needs and record them as requirements or as deferred (source label OPS-01; the original source documents were not located in the repository documentation reviewed, so this attribution has not been independently verified against repository sources). The Phase 4 draft documents do not address secret handling, log redaction, clock assumptions, corruption and partial writes, or duplicate events. This record does not create any such policy. *Dependencies:* corruption, partial-write and duplicate-event handling depend on D7. Any new policy content needs owner approval. *Not conditional on D14* unless it would change the approved design.

19. **Define the BrokerProfile construction and serialization interface** (source finding A-05, `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md`, line 90; `PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md`, line 24).

    The approved design §2.3 defines the `BrokerProfile` dataclass but does not specify how an instance is constructed from or serialized to external data. The draft formal contracts must clarify the construction and serialization boundary, including the expected validation behavior. The closure register recommends `from_dict()` and `to_dict()` helpers; their exact signatures and data contract remain to be specified. No implementation or interface signature is authorized by this item.

    The following related matters remain unresolved and are not decided here:

    - Whether the external representation is JSON only or also YAML, including any required dependency approval.
    - Which layer owns file reading and parsing.
    - How Decimal values are represented and converted without passing through `float`.
    - How validation errors are raised consistently with the approved design and draft contracts.
    - Consistent field names and the required/optional status of `tick_value` (see item 15 and ACC-09).
    - How `active_swap_rollover_utc` relates to the dated rollover schedule under D11.

    Any change to the approved design baseline remains subject to D14 and separate authorization. Any YAML dependency or new owner-level layering decision must be handled through the applicable approval process. This item does not authorize code changes, tests, or implementation.

This list covers the audit findings named above and the earlier items. It is not claimed to be exhaustive beyond that scope. The sole LOW-severity finding in `PHASE4_COMPREHENSIVE_READINESS_AUDIT.md`, A-05 (BrokerProfile construction and serialization interface), has been reviewed for owner-record coverage and is represented by item 19. This documentation disposition does not resolve the interface or authorize implementation.

## 5. Approval record

**Provenance note.** The Project Owner's approvals of D1–D15, including D8-B, were communicated outside this repository. The repository does not record the communication channel, the complete wording, a transcript or a signed artifact for them, except where a specific document records it: the D5 addendum for D5, `docs/PHASE3B_COMPLETION_RECORD.md` §1 for D6.1, and the DEC-4-07 row in §1, which cites a ChatGPT conversation for DEC-4-07 only. No approval is attributed to ChatGPT elsewhere in this record, and D8-B is not attributed to it. No approval date or signature is inferred. The only approval dates recorded here are 27 November 2026 (DEC-4-07) and 28 November 2026 (D8-B, Option B). The selected options are as communicated by the owner and are not restated where a decision line does not say so. Wording written before approval is historical drafting-time text; see the note at the start of §2. The status lines and the table below govern. This note does not reopen or alter any decision. Open evidence items (§3) and the sub-questions written inside decisions (for example D11-B, D12-D, and the forced-closure questions in D11-A6 and D12-C) are not resolved by approval of the parent decision and remain unchanged. D8-B itself was approved separately on 28 November 2026 (Option B). Its broker partial-fill evidence question and the D12-C end-of-dataset reporting question remain open.

A suggested default shown earlier in this record is historical drafting guidance. It is not itself an approval, and it does not override the Approved statuses in the table below, which rest on the owner's communicated approvals.

**Approval protocol.** This record applies the existing protocol in `PROJECT_STATE.md` §2 ("Owner explicitly types approval in ChatGPT. The Engineering Agent cannot approve its own Test Gate. Incomplete evidence results in REVIEW, not PASS."). It does not create a new approval mechanism. Accordingly:
1. A decision stays **Pending** until the Project Owner explicitly approves it in ChatGPT. (This is the protocol's stated channel. The repository does not record which channel was used for each approval in the table below.)
2. A recommendation or suggested default, whether in this record or elsewhere, is not an approval.
3. An agent's interpretation, silence, the passage of time, or the completion of documentation work is not an approval.
4. An approval covers only the specific decision and scope the owner explicitly approves.
5. An approval of a decision does not by itself authorize implementation, test execution, Git operations, document amendments or any other action. Each of those still needs its own authorization wherever the governing records require one.
6. An approval of one decision is not approval of any decision that depends on it, or that depends on it only in part.

Nothing in this section authorizes any work.

| Decision | Owner response |
|---|---|
| D1 — Liquidation order | Approved (owner; communicated outside repository) |
| D2 — Slippage model | Approved (owner; communicated outside repository) |
| D3 — Backtest breaker behavior | Approved (owner; communicated outside repository) |
| D4 — Drawdown interpretation | Approved (owner; communicated outside repository; limited to the $1,500.00 interpretation) |
| D5 — Phase 2 document disposition | Approved (see D5 addendum §3) |
| D6 — Phase 3B Git freeze authorization | Approved (local freeze executed as `ae98a83`; test gate not passed) |
| D7 — Journal architecture | Approved (owner; communicated outside repository) |
| D8 — Discretionary partial-close scope | Approved (owner; communicated outside repository) |
| D8-B — Partial execution during forced liquidation | Approved 28 November 2026 — Option B, all-or-nothing (owner; communicated outside repository) |
| D9 — Accepted fidelity grades | Approved (owner; communicated outside repository) |
| D10 — Daily-loss reset boundary | Approved (owner; communicated outside repository) |
| D11 — Seasonal swap-rollover lifecycle (D11-A1 to D11-A7) | Approved (owner; communicated outside repository) |
| D12 — Ruin-floor trigger and bar-replay execution semantics | Approved (owner; communicated outside repository) |
| D13 — Phase 3A completion-record discrepancy (G-06) | Approved (owner; communicated outside repository) |
| D14 — Amendment procedure for the approved design baseline (G-02) | Approved (owner; communicated outside repository) |
| D15 — Placement of the Phase 3B-to-Phase 4 conversion adapter (INT-02) | Approved (owner; communicated outside repository) |

**Authorization boundary:** Approval of individual design decisions does not authorize Phase 4 implementation, tests, broker connectivity, MT5 execution, trading, Git commits, tags, pushes, or modifications to frozen project phases. Those activities require separate explicit authorization.

**Final status:** Phase 4 remains NOT READY and NOT AUTHORIZED for implementation until the applicable decisions, evidence, documentation corrections, and independent audit gates are complete.

## 6. Traceability to the original remediation plan (L-7)

**Source and limitation.** The numbered decisions below (plan D1 to D10) come from the "Phase 4 Audit Remediation Plan" report, §5 ("Owner decisions, with recommendations"), which was delivered in the project conversation. That plan is **not stored as a file in this repository**, so it cannot be cited by path, and this mapping was established from that report and from the D1–D15 text in §2 of this record, not from a stored document. The plan's numbering differs from this record's numbering. Matches below are by subject and scope, not by number. This section records traceability only. It changes no decision's substance, options or status, and it approves nothing.

| Original plan item | Subject | Current record decision | Mapping type | Note |
|---|---|---|---|---|
| Plan D1 | GAP-05 multi-position liquidation order | D1 | Direct | Same subject. |
| Plan D2 | Slippage model | D2 | Direct | Same subject. |
| Plan D3 | Ruin-floor trigger and first-quote semantics (RSK-03) | D12 | Direct, renumbered (added to the record later, after audit item R-2) | **Not current D3.** The plan's suggested default (trigger on close-quote equity) is not carried into D12, which sets out its own options and is consistent with `ARCHITECTURE.md` Rule 8. |
| Plan D4 | Circuit-breaker resumption in backtests | D3 | Direct, renumbered | The record's D3 is this item, not the plan's D3. |
| Plan D5 | Drawdown definition | D4 | Direct, renumbered; scope narrowed | After audit item L-2, D4 leaves only the meaning of the $1,500.00 amount pending. |
| Plan D6 | Phase 3B freeze method | D6 | Direct | D6 also records the file inventory and the separate test-run authorization (audit item L-5). |
| Plan D7 | Disposition of the modified Phase 2 documents | D5 | Direct, renumbered | The record's D5 is this item. |
| Plan D8 | Journal module location and the related `ARCHITECTURE.md` amendment | D7 | Direct, renumbered; partial | D7 covers the journal architecture. The plan's `ARCHITECTURE.md` amendment aspect is not stated in D7 as a separate point. Related: D15 and D5. |
| Plan D9 | Partial closes in scope | D8 and D8-B | Split | D8 covers discretionary partial closes. D8-B (a linked sub-decision, not a separate D-number) covers partial execution during forced liquidation, added after audit item R-3. |
| Plan D10 | Accepted data-fidelity grades | D9 | Direct, renumbered | Same subject. |

**Current decisions with no numbered plan counterpart.** The plan did not assign these a decision number, so no plan ID is invented for them. Where a plan finding relates to the decision, it is named.

| Current decision | Subject | Related plan finding | Mapping type |
|---|---|---|---|
| D10 | Daily-loss reset versus swap rollover | ROL-03 (a finding, not a numbered decision) | Added later |
| D11 | Seasonal swap-rollover lifecycle | ROL-01 and ROL-02 (findings) | Added later (audit item R-1) |
| D13 | Phase 3A completion-record discrepancy | G-06 (the plan classed it as a correction, not an owner decision) | Added later; reclassified (audit item R-4) |
| D14 | Amendment procedure for the approved design baseline | G-02 (finding) | Added later (audit item R-5) |
| D15 | Placement of the Phase 3B-to-Phase 4 conversion adapter | INT-02 (finding) | Added later (audit item R-6) |

**Plan items with no corresponding decision:** None among plan D1 to D10. Every one maps to a current decision, with the partial note on plan D8 above. Plan findings that were not owner decisions (for example the engineering corrections) are in §4, and the evidence items are in §3.

**Coverage check.** Current D1–D15 are all accounted for above: D1 to D9 (with D8-B) and D12 map to plan items in the first table, and D10, D11, D13, D14 and D15 appear in the second table. This table adds no decision and changes no approval state.
