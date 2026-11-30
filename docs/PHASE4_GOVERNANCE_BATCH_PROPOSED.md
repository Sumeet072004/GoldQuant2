# GoldQuant v2.0 — Phase 4 Governance Batch (PROPOSED DRAFTS, NOT APPLIED)

**Document status:** PROPOSED DRAFT TEXT. NOT APPROVED. NOT APPLIED. Prepared 30 November 2026. **[Batch D, 30 November 2026: superseded by `docs/PHASE4_P11_P13_OWNER_REVIEW.md`, whose rows A1 to A15, B1.1 to B1.9 and B2.1 to B2.5 were approved and applied. This draft is historical.]**
**What this is:** the exact text proposed for each separate governance route, so you can approve or amend it. Nothing in this file amends any document. No frozen artifact, no approved design baseline, no ADR and no owner record has been edited. Each route needs its own approval, listed in `docs/PHASE4_OWNER_DECISION_PACKET.md` (P-11 to P-14).
**Policy source:** `docs/PHASE4_DECISION_REGISTER.md`. **DEC-4-06 remains NOT AUTHORIZED.**
**Charter finding (2026-11-30 review batch):** `PROJECT_CHARTER.md` is in the Phase 2 manifest and still matches its hash, so section 2.3 below would have needed its own owner authorization. **E1 was adopted on 2026-11-30 (final bulk-fix instruction): no Charter change is made now, and section 2.3 is withdrawn** (see `docs/PHASE4_P11_P13_OWNER_REVIEW.md` Part E). Phase 2 tests also assert the phrase "counter reset does not automatically authorize" in the Charter and Architecture, so the wording in the review document supersedes the summaries below.

**Exact-wording document (30 November 2026, later batch):** the exact old text, exact proposed wording, files, reasons, implementing decisions and precedence notes for the D14 addendum and the D5 amendments are in `docs/PHASE4_P11_P13_OWNER_REVIEW.md`. **That document, not the summary tables in Sections 1 and 2 below, is the one to approve.** Where they differ, the review document governs.

**Status update (30 November 2026).** U-14 and U-15 were approved as decisions (register Batch C), so proposed addendum text for them is added below. **The D14 addendum (Section 1) and the D5 amendments (Section 2) have NOT been applied: the owner has not approved their exact text (the approval sentences in packet items P-11 and P-13 were not given).** The G-01 record (Section 3, route B) and the D13 supplement (Section 4) were created from these drafts under the owner's authorization. Section 3's text was extended with the P-16 slippage-source sentence. Section 5 is unchanged.

---

## 1. D14 addendum draft (design baseline `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md`, Option A)

The baseline stays unchanged. The addendum is a separate document that supersedes the listed text. Line numbers are from the register's U-10 table.

**Kinds.** Kind 1 implements an approved decision consistently. Kind 2 corrects a contradiction or stale status without changing the approved meaning. Kind 3 changes an approved policy or design choice and needs your explicit approval of the substantive change. **The kinds below are proposals.**

| Entry | Baseline text | Proposed addendum text | Proposed kind | Why |
|---|---|---|---|---|
| U-10.1 (line 273) | `Net Realized PnL = Gross − Commission_total − Accumulated Swap` | "For a completely closed trade: Net P&L = Gross P&L − Commission + Signed Swap. Gross P&L is signed. Commission is a nonnegative expense. Swap is signed (negative charge, positive credit). Full Decimal precision is kept, and the result is quantized once under DEC-4-07." | 2 | Aligns with the approved net-settlement form. The register records the contradictory equations as to be corrected. |
| U-10.2 (line 264) | `Adverse Equity = Balance + Σ Adverse PnL − Accumulated Fees` | "Adverse Equity = Balance + Provisional Realized P&L + Adverse Unrealized P&L + Signed Accrued Swap − Accrued Commission, using Bid Low for longs and Ask High for shorts." | 3 | Adds terms to an approved definition (approved in substance as the P4 invariant). |
| U-10.3 (line 219) | `equity = Balance + FloatingPnL` | "Economic Equity = Balance + Provisional Realized P&L + Unrealized P&L + Signed Accrued Swap − Accrued Commission. Balance is cash from completely closed, finally posted settlements only." | 3 | Same. |
| U-10.4 (line 278) | swap accrues "at the server rollover boundary (21:58–22:01 UTC)" | "Swap accrues at each rollover instant defined by the active dated, versioned schedule entry (D11). This document fixes no rollover time." | 3 | Replaces a fixed boundary with the approved schedule-driven design. |
| U-10.5 (lines 87, 278) | Wednesday "Triple Swap applied", "multiplied by 3" | "Weekday multipliers, including any Wednesday multiple, are schedule/profile data supplied by an owner-approved schedule entry. This document fixes none." | 3 | D11 forbids hardcoded multipliers. The Standard Demo Wednesday value of 3 stays owner-provided profile data. |
| U-10.6 (line 295) | final settlement rounding "OPEN OWNER DECISION (DEC-4-07)" | "DEC-4-07 approved 27 November 2026: `ROUND_HALF_EVEN` to USD 0.01, applied once to one net settlement per trade." | 2 | Stale status. |
| U-10.7 (line 503) | DEC-4-07 row "Open Owner Decision" | Same as U-10.6. | 2 | Stale status. |
| U-10.8 (line 513) | "All open items (DEC-4-01, DEC-4-02, DEC-4-03, DEC-4-07) remain strictly unresolved" | Remove DEC-4-07 from the list. State that DEC-4-01 is partially resolved and unresolved for closure, and that DEC-4-02 and DEC-4-03 remain subject to the evidence in the register. | 2 (DEC-4-07 part only) | |
| U-10.11 (line 356) | "Daily counter reset at session boundary does not automatically authorize trading resumption" | "A valid configured daily reset clears the daily restriction and restores entry eligibility only if drawdown and all other restrictions are inactive. `FAILED_RUIN_FLOOR` never auto-resumes. The reset, the clearance and the resulting eligibility are journaled. A reset does not override the uncertain-state rule (verification and owner authorization)." | 3 | D3, OD-5, U-03 (iii) and (iv). |
| U-10.12 (line 356) | reset "at session boundary" | "at the configured period boundary: configurable IANA timezone, default UTC, daily reset 00:00, weekly boundary Monday 00:00, with the tzdata version recorded. This is not equated with broker rollover." | 3 | The baseline did not say whether "session boundary" was chosen or undefined, so the safe classification is 3. |
| U-10.14 (lines 355, 358) | daily and weekly loss "cumulative realized + adverse floating loss" | "Loss = max(0, E_period_open − AdverseEquity_current), where E_period_open is economic equity at the scheduled period boundary." | 3 | OD-3, P1. |
| U-10.15 (line 360) | "Maximum Drawdown Threshold (15.0% / $1,500.00 USD)" | "15.0% of the high-water mark ($1,500.00 for an illustrative $10,000 HWM; not a separate fixed-dollar limit)." The equity bases are not stated here (see U-14). | 2 | The design formula already states the percentage form (owner record option A). |
| U-10.16 (line 195) | `liquidation_status`: `NONE`, `PENDING_EXECUTION`, `LIQUIDATED` | Add `LIQUIDATED_SIMULATED` (backtest only, never actual execution) and the pending reasons approved under P-08. | 3 | OD-8, U-08, OD-9. |
| U-14 (HWM basis) | none | **Proposed text (decision approved in Batch C, addendum text NOT yet approved):** "The HWM is updated from Economic Equity. Current drawdown compares the HWM with Adverse Equity. With OHLC-only data, Economic Equity for the HWM uses the conservative Bid Low / Ask High valuation, labelled OHLC-derived. The HWM is preserved across bars and restarts and is never reset at period boundaries." | 3 (proposed) | Policy approved P-01 |
| U-15 (ruin-floor basis) | lines 364, 381, 449 "Total Equity" / "Account Equity" | **Proposed text (decision approved in Batch C, addendum text NOT yet approved):** replace "Total Equity" and "Account Equity" with "Adverse Equity as defined in the P4 accounting invariant". | 3 (proposed) | Policy approved P-02 |
| U-10.9, U-10.10 | DEC-4-01 to DEC-4-03 statuses | **No addendum text.** Unresolved pending evidence (see the evidence checklist). | n/a | |
| U-10.13 | no fabricated fills | Handled under G-01 (Section 3). | n/a | |

**Approval route.** You approve each row's text and kind. The addendum is created only after that approval and a separate authorization to create the file.

---

## 2. D5 amendment drafts (separate approval per document)

For each document, the exact current text is captured at application time. These drafts state the **intended replacement content**. Nothing is applied until you approve the specific document.

### 2.1 `docs/ARCHITECTURE.md`

| Location (register §6) | Intended amendment |
|---|---|
| §7 lines 203–205, 208–224 (close-only, resumption) | Daily, weekly and drawdown restrictions put the account in close-only mode: no new entries, existing positions keep SL/TP and strategy exits, adverse-equity monitoring continues (OD-2). Clearing follows D3, OD-5 and U-03 (iii) and (iv). `FAILED_RUIN_FLOOR` never auto-resumes. The uncertain-state clause "disabled until verified and owner-authorized" is preserved. |
| lines 203–204, 221–223 | D3 conditional automatic reset against "no automatic resumption": reconcile as above. D3 applies as a core risk policy in backtest and paper (OD-4). Phase 12 demo behavior is deferred. |
| line 204 "calendar boundary" | Default calendar timezone UTC, daily reset 00:00, weekly boundary Monday 00:00 in the configured timezone, not equated with broker rollover (OD-6). |
| §3 lines 58, 66 | `core.risk` owns risk evaluation and enforcement. `alerts` publishes notifications and never decides eligibility. Orchestration coordinates workflows. Persistence records authoritative events and state transitions (OD-11). |
| §3 module table | Add the persistence layer and the data-boundary adapter modules at the names approved under P-09, with allowed and forbidden dependencies. (Proposed: persistence depends on `core` and the standard library. Adapters depend on `core` and `data`.) |
| line 206 | Update the stale ADR and DEC-4-07 statuses. |

### 2.2 `docs/PROJECT_STATE.md`

| Location | Intended amendment |
|---|---|
| §5–§6 stale statuses | DEC-4-07 approved 27 November 2026. D1 and D8-B approved. DEC-4-01 partially resolved and unresolved for closure. DEC-4-06 not authorized. |
| §4 test statement (the 138 / 135-passed claim) | Replace with the evidenced result: the only authorized full Phase 3B run on record is 69 tests, 66 passed, 1 skipped, 2 failed. A 3-test diagnostic on 30 November 2026 (2 passed, 1 skipped) did not re-run the gate. 138 is a static definition count, not an executed result (as the Phase 3B supplement already states). |
| line 41 | "15.0% ($1,500.00)" becomes "15.0% of the HWM ($1,500.00 for an illustrative $10,000 HWM)". |
| Phase 3B gate | State that the gate did not pass and the freeze is local. |

### 2.3 `docs/PROJECT_CHARTER.md` (WITHDRAWN under E1: no Charter change now; reference only)

| Location | Intended amendment (not proposed for application) |
|---|---|
| lines 51–52, 65 | Same reset and resumption reconciliation as 2.1. |
| lines 54, 67 | Same close-only handling of existing positions. |
| line 53 | Same HWM wording as PROJECT_STATE line 41. |

---

**Note (30 November 2026).** The "(not created)" file labels in Sections 3 and 4 are historical: both files now exist and the labels below are updated. The Section 2.2 test statement has been updated to mention the 3-test diagnostic.

## 3. G-01 reconciliation record draft (route B: ADR-001 unchanged)

**File (created 30 November 2026, owner-authorized):** `docs/ADR_001_RECONCILIATION_RECORD.md`. The quoted text below is the original draft. The created file is authoritative.

> This record reconciles ADR-001 (owner approved 27 November 2026) with approved decisions D12, D8-B and OD-9. **ADR-001 is unchanged.**
> 1. ADR-001 §2.1 item 3 and the note at its line 81, and design line 397, forbid fabricated fills. This rule continues to govern every **actual** execution: a position is closed only by a confirmed full-volume execution at an executable quote.
> 2. An OHLC-derived simulated liquidation (D12) is a modeled result, not a market event. It is permitted in backtests only, uses the trigger bar's extreme (Bid Low for longs, Ask High for shorts) with separate adverse slippage, carries the distinct status `LIQUIDATED_SIMULATED` and is never represented as actual broker execution or genuine settlement. It carries a deterministic synthetic ticket reference marked `SIMULATED`. This is not a fabricated fill in the ADR-001 sense.
> 3. `PENDING_EXECUTION` and the all-or-nothing rule (D8-B) are preserved. Paper execution on bar data alone fails closed.
> 4. OD-9: a forced liquidation needs a durably committed `LIQUIDATION_INTENT` before dispatch. Confirmed-but-unrecorded execution is not marked closed and is not redispatched automatically.
> 5. The ADR-001 §3 audit record (8 numbered categories) applies to actual forced closures. A simulated closure carries the same content plus the simulation label.

**Route.** Route B was approved (P-12) and the file was created. No further action is needed.

---

## 4. D13 supplement draft (route A approved; file created 30 November 2026)

**File (created, owner-authorized; the created file is authoritative and states the full verified hash):** `docs/PHASE3A_COMPLETION_RECORD_SUPPLEMENT.md`. Modeled on `docs/PHASE3B_COMPLETION_RECORD_SUPPLEMENT.md`.

> **Supplements:** `docs/PHASE3A_COMPLETION_RECORD.md`. That record is unchanged and reflects the state when it was written.
> **A. Git freeze.** The original record states "Freeze Commit & Tag Status: PENDING PROJECT OWNER AUTHORIZATION". The local repository later received the commit `bd8945f` ("Freeze Phase 3A data engine implementation") and the tag `phase-3a-frozen`. *[The full commit hash is inserted at authorization from a read-only check. It is not stated here because it has not been verified in this task.]* The pending-status statement is superseded. No push was performed, and the remote state is unverified.
> **B. Unchanged.** The commit and tag are not moved (owner record D13 constraints). This supplement amends no frozen record and authorizes no Git operation.

**Route.** P-14 was authorized and the supplement was created. Any Git operation needs a separate authorization.

---

## 5. Stale 135-test claims

| Location | Status |
|---|---|
| Phase 4 draft documents (Test Catalog `TC-REG-004`, runbook) | **Corrected** (Batch 2 and 4). |
| `docs/PHASE4_COMPREHENSIVE_READINESS_AUDIT.md` `TC-CORE-25` | Point-in-time report. Preserved, with a dated supplement (audit §19). |
| `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` line 15 ("135 passed tests") | Approved baseline. Corrected only through the D14 addendum. Not covered by Section 1 above, so **it is a proposed addendum row (row A1 in `docs/PHASE4_P11_P13_OWNER_REVIEW.md`, kind 2, replace with the evidenced 69-test result).** Needs your approval. |
| `docs/PROJECT_STATE.md` | Section 2.2 above. |
| `docs/PHASE4_OWNER_DECISION_RECORD.md` | Owner record. Not edited. It already records the 69-test log (EVD-01). |

**Traceability matrix rebuild:** done in `docs/PHASE4_REQUIREMENTS_TRACEABILITY_MATRIX.md` §5 (proposed mapping, not approved).
