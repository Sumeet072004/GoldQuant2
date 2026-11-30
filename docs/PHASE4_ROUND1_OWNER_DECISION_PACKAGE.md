# GoldQuant v2.0: Phase 4 Round 1 Owner Decision Package

**Date:** 30 November 2026.
**Document status:** OWNER REVIEW PACKAGE, **updated 30 November 2026 to show the decisions approved for recording.** Eight decisions are approved for documentation recording with limits (R1-D2, R1-D4, R1-D5, R1-D6a, R1-D6b, R1-D7a, R1-D7b, R1-D7c); the authoritative record is `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`. **R1-D1, R1-D3a, R1-D3b and R1-D8 / A16 are not approved.** This file changes no frozen artifact, no gate and no issue status.

**Provenance (read this first).** This package is **reconstructed from project sources**. It is **not an exact copy of any earlier draft**: the earlier draft was only ever shown in chat, and was not available when this file was written. It was first written to disk as this file, with the corrections below already applied, so there is no earlier version of this file.

**Governance status (unchanged by this document)**

| Item | Status |
|---|---|
| G1 | MET |
| G2 | NOT MET (A16 deferred) |
| G3 | MET |
| G4 | **NOT MET** |
| G5 | NOT SATISFIED |
| DEC-4-06 | **NOT AUTHORIZED** |
| Open issues | 104 |
| Fixed / resolved | 4 |
| Reopened | 0 |

**Decision status.** Each decision below is marked either **APPROVED for recording** (limits stated in the record) or **OPEN**. Still **OPEN: R1-D1, R1-D3a, R1-D3b.** **A16 (R1-D8) is pending owner review** and is not approved or applied. Recording a decision closes no issue; issue statuses are unchanged.

**How to read each section.** Each decision keeps four kinds of statement apart:
- **Source fact:** something a project document says, with its location.
- **Recommendation (agent):** a suggestion from whoever prepared this package. It is not a decision.
- **Owner decision:** either "APPROVED for recording" (with limits, as set out in `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`) or "OPEN". A recommendation is never an approval unless this file says the matching decision was approved.
- **Unresolved:** a question the sources do not answer.

**Label note.** "D1 to D8" here are Round 1 labels. They collide with the register's approved D1 to D15 (register D1 is liquidation ordering, D7 the journal, D8 partial closes). Read them as "Round 1 D-n." In this package an unqualified `E-nn` always means the item of that number in the Evidence Acquisition Checklist (`Checklist E-nn`), not the Closure Register item of the same number.

**Line numbers.** Line references in this package to the Readiness Tracker, Decision Register, Contracts, Runbook and integration review were taken before the 30 November Round 1 documentation updates, which inserted lines in those files (for example Tracker line 98 is now line 100 and line 45 is now line 47). The quoted text is authoritative. The independent decision packages for the four open decisions are in `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md`.

## 1. Decision summary

| ID | Question | Recommendation (agent) | Owner decision | Governed document that would be needed |
|---|---|---|---|---|
| D1 | Who defines the journal interface and who builds persistence? | None firm | **OPEN** | Runbook (and Architecture if a module or session is added) |
| D2 | Session execution and authorization order | Sequential; design Session 3 independently of Session 2 | **APPROVED for recording** (sequential; Session 3 independent design only against Session 1; no Session 2 imports; no parallel implementation) | Runbook note (done) |
| D3a | Which session owns the adverse bar evaluator? | Session 2 | **OPEN** | Correction to baseline line 482 by a governed route |
| D3b | Where does `TC-ADV-003` belong? | Conditional lean to Session 4 | **OPEN** (assignment unchanged: Session 2) | Runbook and RTM if moved |
| D4 | Liquidation in `risk.py` or a separate `liquidation.py` | `risk.py` | **APPROVED for recording** (`risk.py`; no `liquidation.py`) | Runbook amendment (done) |
| D5 | Margin fields scope | Defer | **APPROVED for recording** (deferred to Phase 11/12; fields kept, unresolved; no defaults) | Contracts note (done) |
| D6a | Freeze Session 1 model shapes or allow governed additions | Allow governed additions | **APPROVED for recording** (governed additive changes; no silent defaults) | Procedure notes (done) |
| D6b | `AccountingEntry` responsibilities | Four-part split | **APPROVED for recording** (four-part separation) | Contracts note (done) |
| D7a | Approve a new meaning of G4? | None | **APPROVED for recording: Option A** (existing criteria preserved; G4 stays NOT MET) | Tracker paragraph (done) |
| D7b | Duplicate identifiers | Qualify by document name | **APPROVED for recording** (qualify; no renaming) | None |
| D7c | Approval provenance | None | **APPROVED for recording** (retain typed owner approval; no signed artifacts) | None |
| D8 | A16 wording | Option S (minimal) | **Pending owner review** (not approved, not applied) | D14 addendum, if approved |

## 2. D1 and D2: two decisions, one dependency

**D1 decides ownership.** It must settle:
1. Who defines the journal interface.
2. Who implements persistence.
3. Which session owns each of those.

**D2 decides order.** It must settle:
1. Session execution and authorization order.
2. Whether Session 3 may be designed independently of Session 2.
3. Whether any parallel implementation is actually supported by verified dependencies.

**The dependency runs one way.** D1 should come first, because it fixes what exists to be ordered. Settlements, audit flags, intents and results flow from Sessions 2 to 4 into the journal (integration review, line 133).
- If the interface lands in Session 1, it exists before everything else.
- If it lands in a new session ahead of Session 4, D2's order must include that session. No such session has been created.
- If it lands in Session 4, Session 2's posting shape (S2-OI-05) has to be settled without the interface.

### D1: Journal interface and persistence ownership

**Source facts**
- Architecture line 64 (as quoted in the integration review): `goldquant.persistence` "implements the journal interface defined in `core`". Tracked as S4-OI-05 and IX-OI-05, both OPEN.
- The integration review (line 254) names Session 1 or a new session ahead of Session 4 as candidate owners.
- The register §4A (line 392) says the journal interface "can be prepared without new architectural approval."
- `TC-REC-001..004`, `TC-REC-006` and proposed `TC-DUR` need journal behavior.

**Options:** (A) Session 1 defines the interface alongside shared types. (B) A new session ahead of Session 4 handles both (a governed change). (C) Session 4 does both.

**Consequences:** C adds persistence to Session 4's 6 to 8 hour estimate.

**Recommendation (agent):** none firm. C looks weakest.

**Owner decision:** **OPEN.** Persistence is not assigned to Session 4 and no new session is created. Journal ownership must be resolved before final downstream session ownership is established.

### D2: Session order

**Source facts**
- The Runbook §2 graph (lines 28 to 32) has Session 3 depending only on Session 1, and Session 4 needing both Session 2 and Session 3. The graph is described as "original draft and incomplete" (Runbook line 39).
- Whether the extended graph is authoritative is AMB-15 (OPEN).
- S3-OI-19 (OPEN) asks the order and whether Session 3 may import Session 2.
- Architecture Rule 14 requires one sizing function and is silent on P&L reuse (integration review, line 170).
- DEC-4-06 is unauthorized for every session. The Tracker (line 111) mentions that DEC-4-06 could be staged per session, which is an owner choice.

**Options:** (1) Sequential 1, 2, 3, 4. (2) Session 3 independently designable, parallel where verified dependencies permit.

**Consequences:** if Session 3 is to stay independently designable, it **must not import Session 2 modules**. That has not been checked function by function.

**What is not supported:** independent *design* may be possible, but **no verified dependency supports parallel *implementation***. Against it: DEC-4-06 is unauthorized; the graph's authority is open (AMB-15); shared items are open (Decimal context OI-06, shared time helper IX-OI-12); and Sessions 2 and 3 both need Session 1's models first.

**Recommendation (agent):** authorize and review sequentially, and design Session 3 against Session 1 only. Do not treat parallel implementation as ready.

**Owner decision: APPROVED for recording (30 November 2026).** Sessions are authorized and reviewed sequentially, 1 then 2 then 3 then 4. Session 3 may be designed independently against Session 1 outputs only, and must not import Session 2 modules if so. Parallel implementation is not authorized or established. No session's implementation is authorized. The Runbook was updated with a note; AMB-15 (authority of the extended graph) is not decided. R1-D1 stays OPEN.

## 3. D3a: Adverse bar evaluator ownership

**Source facts: the conflict**

| Assigns the evaluator to | Source | Status of that source |
|---|---|---|
| Session 3 | Baseline `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` line 482: "…same-bar stop-first resolver, and adverse bar extreme evaluator." It sits under the heading "Proposed Session 3 … (PROPOSED ONLY)" | Baseline scope is labelled **proposed only** |
| Session 2 | Runbook §3.2 line 74 (`calculate_adverse_bar_pnl()` in scope); RTM REQ-011; Contracts line 292 (`calculate_adverse_bar_pnl`, in the accounting interface) | All three are **DRAFT** documents |

**Neither assignment is owner-approved.** The conflict is open (S3-OI-01).

**D14 addendum A5 is not evidence for Session 2 ownership.** It was cited in earlier discussion as a Session 2 source, and that citation is **withdrawn**. A5 (baseline line 264) updates the **Adverse Equity formula** to `Balance + Provisional Realized P&L + Adverse Unrealized P&L + Signed Accrued Swap - Accrued Commission`, and states the **valuation basis** (Bid Low for longs, Ask High for shorts, remaining open volume only). It assigns nothing to any session, and the addendum states that it "changes no other design text", so line 482 is untouched. The Math Specification (Equation 6) likewise gives the valuation and no session.

**Golden-vector passage (baseline line 476).** It lists `tests/golden_vectors/test_accounting_golden_vectors.py` under Session 2. That is consistent with Session 2 ownership, so it needs no D3a correction. The frozen status of that file is a separate matter already noted in the Runbook. The scope of D3a is not expanded.

**Recommendation (agent):** Session 2. The support is the three draft documents above, not A5. This remains a recommendation, not a resolved issue.

**Passage needing a governed correction if Session 2 is chosen:** baseline line 482.

**Owner decision:** **OPEN.** Not approved. The conflict between baseline line 482 and the draft Runbook, RTM and Contracts is preserved.

## 4. D3b: `TC-ADV-003`

**Source facts: verified counts**
- Before moving: Session 2 = **32**, Session 4 = **30**.
- After moving: Session 2 = **31**, Session 4 = **31**.
- Session 2 (Runbook §3.2 line 78): `TC-PRC-001..008` (8), `TC-PNL-001..010` (10), `TC-FEE-001..007` plus `TC-FEE-009` (8), `TC-ADV-001..006` (6). `TC-FEE-008` is blocked and outside the list.
- Session 4 (Runbook §3.4 line 120): `TC-RSK-001..008` (8), `TC-RUIN-001..006` (6), `TC-LIQ-001..010` (10), `TC-REC-001..006` (6).
- The Test Catalog has no session column. Sessions come from the Runbook and RTM, which agree. Eight catalog tests are in no session's list (IX-OI-15). Proposed tests are not counted. No test has been run.

**Source fact: the test.** Catalog line 164: "Circuit breaker evaluation timing: Ruin floor triggers intra-bar if Low_bid causes adverse equity ≤ $8,000, even if bar closes above $8,000." It is no longer blocked by U-15, but it **still needs numeric inputs**.

| Part of the behavior | Where it lives |
|---|---|
| Adverse valuation at Low_bid | Session 2: `calculate_adverse_bar_pnl` (Contracts line 292, RTM REQ-011, Runbook §3.2) |
| Aggregating into Adverse Equity | **Unresolved.** A5 gives the formula but not the owner. `evaluate_risk_limits` takes `adverse_equity` as an input (Contracts lines 349 to 353), so something computes it first (S2-OI-05, S2-OI-11) |
| Detecting breach and entering `FAILED_RUIN_FLOOR` | Session 4: `evaluate_risk_limits` in `risk.py` (Contracts lines 349 to 357). RTM REQ-014 is Session 4, and the RTM reverse map also lists `TC-ADV-003` under REQ-014 |

**Unresolved:** whether the test is valuation-only or trigger behavior. The Catalog's one-line description does not say.

**Recommendation (agent):** move it to Session 4 *if* it is read as trigger behavior. Session 4 follows Session 2 and can use Session 2's valuation function. Because the reading and the aggregation owner are unresolved, the choice stays open.

**Options:** keep in Session 2; move to Session 4; split into two tests (this would add unapproved catalog items, so it is not suggested without approval).

**Owner decision:** **OPEN.** Not approved. The current assignment is preserved (Session 2 = 32, Session 4 = 30). No test was moved, split or created. A move would need a Runbook and RTM amendment.

## 5. D4: Liquidation module placement

**Source facts**
- Baseline lines 484 to 487: `risk.py` only.
- Architecture line 58 names `core.risk` for risk evaluation and enforcement.
- RTM REQ-021: `goldquant.core.risk`.
- Runbook §3.4 lists `risk.py` and `liquidation.py`, with no liquidation test file.
- S4-OI-01 (OPEN): "conflict between authoritative documents."

**Options:** (1) `goldquant.core.risk` only. (2) Add a separate `liquidation.py`.

**Consequences:** the Runbook is a draft and should not override the frozen baseline and Architecture without approval. A second file inside `goldquant.core` would be an implementation detail, but the baseline's deliverable list would still need correcting, and the test home would need deciding.

**Recommendation (agent):** Option 1, `risk.py`. Three authoritative sources support it, and only the draft Runbook differs.

**Owner decision: APPROVED for recording (30 November 2026).** `goldquant.core.risk` / `risk.py` is the liquidation module location. No separate `liquidation.py` is added. The Runbook was reconciled; the frozen baseline was not edited (it already names `risk.py` only).

## 6. D5: Margin fields (an owner scope decision; approved for recording as option C, see below)

**Source facts**
- Contracts §3.7 defines `margin_used` ("Margin required by open positions") and `margin_free` (Equity minus MarginUsed). No session owns them (IX-OI-17, OPEN).
- Architecture Rule 12: margin requirement must come from an owner-exported broker profile.
- The Acceptance Gate body (an unapproved, partly superseded report) marks margin "Informational only" and notes `SYMBOL_CURRENCY_MARGIN` = "XAU".
- None of E-01 to E-07 covers margin.
- **Margin formulas and authoritative inputs are not established.** No source found declares margin out of Phase 4.

**Do not** invent zero defaults or margin calculations.

**Options:** (A) Include now, which needs formulas, semantics and evidence that do not exist. (B) Leave the fields defined but unpopulated; how an unpopulated field is represented is unresolved and cannot be zero. (C) Defer to the broker-integration phase (Phase 11/12) by a governed amendment. (D) Remove by a governed change.

**Recommendation (agent):** C, as the owner's scope call.

**Owner decision: APPROVED for recording (30 November 2026): option C.** Margin implementation is deferred to Phase 11/12 through a governed scope amendment. No margin formula or input is invented, no field is populated with zero or any fabricated default, and no existing Contracts field is removed. The fields stay explicitly unresolved for Phase 4.

## 7. D6a: Session 1 model shape

**Source facts:** the Session 1 blueprint cites Phase 3B's `@dataclass(frozen=True, slots=True)`. The Contracts leave OPEN: the provisional realized, swap and commission fields on `Account` ("names OPEN", Contracts line 229), the `"EQUITY"` entry type, event IDs, ownership of `RiskSnapshot` and `AccountingEntry` (OI-07), and margin.

**Implications:** with immutable dataclasses, a new required field breaks every constructor call. An additive field stays compatible only if optional, and a default can hide a gap under fail-closed rules. Freezing now would freeze unresolved fields.

**Options:** (A) Freeze the full model shape before implementation. (B) Permit additive, separately governed amendments.

**Recommendation (agent):** B, with each addition recorded and no silent defaults. No field list is created here and no model is frozen.

**Owner decision: APPROVED for recording (30 November 2026): option B.** Governed additive model changes. No silent defaults and no unapproved breaking changes. Every addition or incompatible change is documented and governed before implementation. The current field list is not frozen.

## 8. D6b: `AccountingEntry`

| Part | Can proceed now? | Needs |
|---|---|---|
| (a) Domain semantics | Yes | Already approved: only a final `TRADE_NET` settlement moves Balance; commission and swap are components of it; provisional partial-close amounts post no cash; independent fee debits need separate owner authorization |
| (b) Journal interface | Yes (register §4A) | Append with idempotency key, ordered read, atomic multi-event commit, recovery read, integrity verify |
| (c) Mapping of entries onto journal events | Needs (b) | Event IDs, idempotency keys, whether `balance_after` is stored or derived |
| (d) Persistence implementation and session assignment | Needs D1 | Ownership decision |

**Unresolved (do not freeze):** the draft field list, the `"EQUITY"` entry type, and storage fields. Session 2's I/O-free posting shape (S2-OI-05) depends on the model, not on D1.

**Owner decision: APPROVED for recording (30 November 2026): the four-part separation** (domain semantics; journal interface; mapping onto journal events; persistence implementation and session ownership). Approved accounting semantics are preserved, and no field, event ID, idempotency format or storage detail is invented. Part (d) still depends on R1-D1, which is OPEN.

## 9. D7a: G4

### 9.1 Source facts: what the three gate documents say

- **Acceptance Gate report.** It contains **no G1 to G5 definition.** Its "Gate 4" (§9 line 210) is the **Regression & Audit stage** ("complete test suite execution … Phase 3B regression"), a different thing from the G4 readiness gate. Which test count defines it is open (AMB-08; §12.5 lists 105, 109, 119 or 138). Its body evidence claims are superseded by §12.2, and its supplement says nothing about G4.
- **Readiness Tracker.**
  - Status table (line 15): G4 "evidence, or approved fail-closed scoping" is **NOT MET**. E-07 is verified; E-01 to E-06 are outstanding; the owner has not approved a fail-closed scoping statement.
  - Condition (§2, line 98): "E-01, E-02, E-04 either received **or** you accept in writing that Sessions proceed with those inputs as fail-closed schema fields (price-grid and swap accrual stay blocked)."
  - §2 is introduced as "proposals … not yet your decision" (line 91). Line 8 says the status table governs.
  - Option 1 (line 44): E-01, E-02 and E-04 delivered as stored artifacts.
- **Evidence Checklist.** It does not define G4. Its rule (line 4): until an artifact meets its criteria, the value "stays conditional and fail-closed." Lines 36 to 41: fail-closed operation "needs your written acceptance, not yet given." Line 71: "G4 stays NOT MET."
- No record was found that the owner approved the G4 definition itself. It is used as the working gate.

### 9.2 Option 2: existing text, kept as historical source text

The Tracker (line 45) reads, unchanged:

> *"I accept that Phase 4 sessions proceed with price-grid validation, tick-based valuation and swap accrual disabled or fail-closed, with non-zero commission rejected and non-UTC zones rejected if tzdata is unverified, until E-01, E-02, E-04, E-05 and E-07 are supplied."*

This text is preserved as written. It has not been accepted.

### 9.3 Which evidence items the existing route covers

| Item | In the §2 condition, option 1, and Tracker item (5) | In option 2 wording (line 45) | Status |
|---|---|---|---|
| E-01 | Yes | Yes | Outstanding |
| E-02 | Yes | Yes | Outstanding |
| E-04 | Yes | Yes | Outstanding |
| E-05 | No | Yes | Outstanding (only the zero-commission demo observation exists) |
| E-07 | No | Yes (stale, see below) | Verified for versions; interpreter undecided |
| E-03 | No | No | Outstanding |
| E-06 | No | No | Outstanding |

**E-03 and E-06 are not in the existing route, and this package does not add them.** Adding them would need the owner's explicit approval. (The Tracker's proposed scoping list, lines 28 to 34, says digits and freeze-level validation stay blocked until E-02 and E-06. That list is "proposed scoping, not yet approved", and the option 2 wording does not name them.)

### 9.4 Why part of the existing wording is stale

E-07 is **verified for interpreter and package versions** (`docs/evidence/E07_ENVIRONMENT_20261130.txt`, SHA-256 `fa433ea1f6296f1b363d157010992f23e22db8352ae96469dcfe9a8c89f85b25`). The system Python 3.12.3 has tzdata 2026.2, pytest 8.3.3 and pytest-asyncio 0.24.0. The project `.venv` has no tzdata and no pytest, and `ZoneInfo('UTC')` fails there.

So "until … E-07 [is] supplied" no longer describes the situation. **What remains open is which interpreter Phase 4 will use. That choice is unresolved.** Because of it, the tzdata clause ("non-UTC zones rejected if tzdata is unverified") still has meaning.

### 9.5 Proposed corrected wording (a proposal, not an owner decision)

> *"I accept that Phase 4 sessions proceed with price-grid validation, tick-based valuation and swap accrual disabled or fail-closed, with non-zero commission rejected and non-UTC zones rejected if tzdata is unverified for the interpreter used, until E-01, E-02, E-04 and E-05 are supplied."*

- It removes E-07 from the "until" list and qualifies the tzdata clause by the interpreter used.
- This is a proposed amendment to the owner's typed wording. It is **not approved and not recorded.** If the owner prefers, the original wording in 9.2 can be used instead.

### 9.6 Status and choices

- **G4 is NOT MET.** Fail-closed handling does not by itself satisfy G4, and it never satisfies an evidence item. The only existing alternative to the evidence route is the owner's explicit written acceptance (option 2). That acceptance has not been given.
- G4 stays NOT MET until the owner selects a route **and** that route's requirements are verified. This package records no status change.
- **Three states stay separate:** evidence received and verified (today only E-07); evidence unavailable but handled by explicitly accepted fail-closed scope (**no acceptance given**); evidence still required.
- **Proposed interpretation (new, not existing):** "all six items, each received or covered by named fail-closed handling." It differs from option 2, which names five items and omits E-03 and E-06. Adopting it would change what G4 means. That is a **governance and gate decision**, not a documentation clarification. Even if approved, it would not make G4 MET.

**Choices (no recommendation):**
- **A.** Leave the criteria as they are; both existing routes remain available.
- **B.** Approve the six-item interpretation as a recorded governance change.
- **C.** Accept existing option 2 (9.2) as written. Using the corrected wording in 9.5 would be an amendment and moves into B territory.

**Owner decision: APPROVED for recording (30 November 2026): Option A.** The existing G4 criteria are preserved and no new six-item interpretation is created. The existing option 2 wording (9.2) is not accepted, no fail-closed scoping is recorded as accepted, and `Checklist E-03` and `Checklist E-06` are not added to any route. **G4 remains NOT MET.** The corrected wording in 9.5 remains a **proposal, not an approval.**

## 10. D7b: Duplicate identifiers

**Source facts:** `E-01` means liquidation ordering in the Evidence and Decision Closure Register and tick size in the Evidence Checklist. Round 1's D1, D7 and D8 collide with the register's D1, D7 and D8. The scan is not exhaustive.

**Options:** (A) Qualify by document name in this package ("Checklist E-01", "Closure Register E-01", "R1-D1"). (B) Rename in project documents.

**Recommendation (agent):** A. It needs no edits and preserves existing issue IDs. B touches many files and cross-references.

**Owner decision: APPROVED for recording (30 November 2026): option A.** Identifiers are qualified by source document name in owner-facing packages and new documentation. No existing issue ID is renamed and no broad migration is performed.

## 11. D7c: Approval provenance

**Source facts**
- DEC-4-06 needs "explicit owner sign-off typed in ChatGPT" (baseline line 502). That wording may be stale. It is preserved as written.
- Other approvals are recorded from the owner's conversation, with "No transcript, signature or meeting record" (D14 addendum, §2) and "no signed artifact" (Ambiguity Notes, lines 34 to 35).
- Decision records are assistant-maintained, so they are not independent owner signatures.

**Options:** (A) Keep the current process; DEC-4-06 still needs explicit typed owner approval. (B) Add a dated approval log (a documentation improvement; still assistant-maintained). (C) Require signed artifacts: a **new governance requirement, not an existing rule**.

DEC-4-06 does not require a signed artifact unless the owner chooses C.

**Owner decision: APPROVED for recording (30 November 2026): option A.** The existing typed owner-approval process is retained. No signed-artifact requirement is introduced. Assistant-maintained records are not claimed to be independent owner signatures.

## 12. D8: A16 (pending owner review; not approved, not applied)

A16 is not part of the D14 addendum. **No approval line is recorded or created here.** The baseline and addendum are unchanged. The proposal in `PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` §1 stays as it is in that file; any approval line would have to cite the exact wording the owner chooses.

### 12.1 Replacement 1: baseline line 364

**Original baseline text (exact):**
`If total equity drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.`

**Option S (recommended minimal replacement):**
`If Adverse Equity (as defined in the P4 accounting invariant) drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.`

**Option S+ (alternative; additionally states immediate entry blocking):**
`If Adverse Equity (as defined in the P4 accounting invariant) drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH` and immediately block new entries.`

**Why lines 365 to 367 already cover the rest.** Baseline lines 363 to 367 read:
```
4. **Ruin Floor Hard Stop ($8,000.00 USD)**:
   - If total equity drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.
   - Permanent transition to terminal state `FAILED_RUIN_FLOOR`.
   - Zero automated recovery, resumption, or counter-reset overrides.
   - Activates ADR-001 Forced Liquidation Policy.
```
A16 replaces only line 364, so lines 365 to 367 remain. They already state the terminal status (365) and the ADR-001 liquidation (367). A longer line 364 that also said "mark the run `FAILED_RUIN_FLOOR`" and "activate ADR-001 Forced Liquidation Policy" would repeat both, and "mark" followed by "Permanent transition" could read as two events. The baseline also says "Account Status" where such wording says "run".

**Entry blocking.** It is not stated in lines 364 to 367. It is stated in baseline line 382 ("Unconditionally Prohibit All New Orders / Entries"), ADR-001 specification item 2 (lines 41 to 42), and Architecture Rule 11. Option S relies on those. Option S+ puts it in the line.

**Terminal status versus closure of positions.** These stay distinct. "Terminal state" means the `FAILED_RUIN_FLOOR` restriction is active and new entries are blocked. It does **not** mean positions are closed. Each stays open as `PENDING_EXECUTION` until confirmed full execution (Test Catalog `TC-RUIN-003`, line 184; ADR-001 §2.1). Neither option uses the word "terminal", so neither can be read as meaning closure.

**Open wording point:** "as defined in the P4 accounting invariant" names no document. A pointer to D14 addendum A5 is possible and is the owner's call.

### 12.2 Replacement 2: baseline line 381 (diagram node)

**Original (exact):** `Breach["Account Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"]`
**Proposed:** `Breach["Adverse Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"]`
Effect: same trigger basis in the diagram.

### 12.3 Replacement 3: baseline line 449

**Original (exact):** `Equity drop to $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.`
**Proposed:** `Adverse Equity at or below $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.`
Effect: the threshold wording matches replacements 1 and 2. Only this one line of the baseline was read, not its surrounding fault-injection text.

### 12.4 Baseline line 386: outside A16

Line 386 reads `Record Realized Equity (< $8,000)`. It sits in the post-liquidation audit node, not in the trigger. It is kept outside A16 as a **separate unresolved audit-field question**, and A16 does not change it:
- Should the audit record store a *realized* equity, or Adverse Equity at trigger?
- "Realized Equity" is not defined in the sources checked.
- This overlaps the audit-field question in `PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` §4 (which equity value the record stores at trigger).

**Recommendation (agent):** Option S. **Owner decision:** **not given. A16 is pending owner review.** Not approved, not applied, no approval line, and baseline lines 364, 381, 386 and 449 are unchanged.

## 13. Exness email draft (not sent)

> Subject: Contract specification details for XAUUSDm (Standard account)
>
> Hello,
>
> I'm using a Standard demo account on server `Exness-MT5Trial6` and need written confirmation of a few things for XAUUSDm. Could you please send me:
>
> 1. The tick size and tick value (for profit and for loss), the lot volume the tick value refers to, and whether it changes.
> 2. The full swap and rollover schedule: rollover times, the daylight-saving rule with transition dates, weekend and holiday handling, swap long and short, and effective dates.
> 3. The commission per lot per leg for this account type, or a statement that it is zero.
> 4. Whether the freeze level is enforced for this symbol, and its value.
>
> Please include the date and sender name in your reply. Thank you.

## 14. MT5 collection procedure (**uncompiled and unverified**)

**Warning: no MT5 script has been compiled, run or verified, and no evidence has been collected.** The script source is not reproduced here.

1. The owner runs one read-only script in their own terminal on the target account.
2. It prints: the symbol name exactly as returned, `SYMBOL_POINT`, `SYMBOL_DIGITS`, `SYMBOL_TRADE_TICK_SIZE`, `SYMBOL_TRADE_TICK_VALUE` with `_PROFIT` and `_LOSS`, `SYMBOL_TRADE_CONTRACT_SIZE`, `SYMBOL_TRADE_FREEZE_LEVEL`, `SYMBOL_TRADE_STOPS_LEVEL`, `SYMBOL_VOLUME_MIN/MAX/STEP`, `SYMBOL_SWAP_LONG`, `SYMBOL_SWAP_SHORT`, `SYMBOL_SWAP_MODE`, `SYMBOL_SWAP_ROLLOVER3DAYS`, the account server, currency and time.
3. Redact the account number and any secret. Save the script source and raw output unedited.
4. Hand the files over for storage under `docs/evidence/` with SHA-256, retrieval time and source. Values are transcribed only from stored files.

**Evidence mapping**

| Evidence | Covered by |
|---|---|
| E-01 | Exness reply, plus the MT5 numbers |
| E-02 | MT5 run |
| E-03 | MT5 run |
| E-04 | Exness reply, plus the specification screenshot the owner holds |
| E-05 | Exness reply |
| E-06 | MT5 run, plus the Exness reply on enforcement |

This mapping describes where evidence would come from. It does not say any item is satisfied.

## 15. Remaining uncertainties

- This is a reconstruction from sources, not a copy of an earlier draft.
- No record was found that the owner approved the G4 definition itself; the Tracker marks §2 as proposals.
- The Tracker's G4 condition (three items), option 2 (five items) and status line (E-01 to E-06 outstanding) are not consistent with each other.
- Neither the baseline's nor the drafts' session assignment for the adverse bar evaluator is owner-approved.
- `TC-ADV-003`: whether it is valuation-only or trigger behavior, and which session aggregates Adverse Equity.
- No source declares margin out of Phase 4; margin formulas and inputs are not established.
- Session 3 independence has not been checked function by function.
- The D7b duplicate scan is not exhaustive.
- The "typed in ChatGPT" wording in DEC-4-06 may be stale.
- Baseline line 449 was read in isolation. The A16 wording options still leave "as defined in the P4 accounting invariant" without a named document.

## 16. Confirmation

This document restates the decisions recorded in `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` (R1-D2, R1-D4, R1-D5, R1-D6a, R1-D6b, R1-D7a, R1-D7b, R1-D7c, approved for recording with limits). R1-D1, R1-D3a and R1-D3b are OPEN and R1-D8 / A16 is pending owner review. It closes or reclassifies no issue, and changes no gate, DEC-4-06, frozen document, addendum, source file, test or environment. G1 MET, G2 NOT MET, G3 MET, G4 NOT MET, G5 NOT SATISFIED, DEC-4-06 NOT AUTHORIZED. Open 104, resolved 4, reopened 0.
