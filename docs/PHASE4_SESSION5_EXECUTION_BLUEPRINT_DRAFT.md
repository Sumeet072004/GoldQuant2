# Phase 4 Session 5 Execution Blueprint

**DRAFT. NOT OWNER-APPROVED. NOT IMPLEMENTATION AUTHORIZATION.** Date: 30 November 2026. Planning only.

**Headline finding: the Runbook defines no Session 5.** This blueprint therefore cannot state an approved or proposed Session 5 scope, and it does not invent one. It records what the documents say, lists the work items that exist but belong to no session, and marks which could be designed independently if the owner assigns them. Nothing here is a design decision, an owner decision or an interface contract.

**DEC-4-06 remains NOT AUTHORIZED.** This document does not apply A16, does not change G1 to G5, does not edit any frozen file, the frozen design baseline or the D14 addendum, and does not close, downgrade, merge away or resolve any OPEN issue.

**Labels.** **VERIFIED** = read directly in a repository document in this batch. **DERIVED** = my comparison over verified text. **SECOND-HAND** = repeated from another document without reading its source. **ASSUMPTION**, **RECOMMENDATION** (not an owner decision), **OPEN**, **NOT APPROVED**. "E-01" to "E-06" mean the evidence IDs in `PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` (AMB-02).

---

## 1. Baseline and sources

**Read directly in this step:** `PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` (read in full in this workflow; sections 2, 3 and 4 re-checked now); a search of every `docs/*.md` file for "Session 5" (no match anywhere). **Read directly earlier in this workflow:** the Session 3 and Session 4 blueprints (largely), `PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` (written by me, read back in full), the evidence checklist, the traceability matrix table, Contracts sections 3.3 to 3.7 and 4 to 5, state machine sections 4 to 6, the Architecture module table.

**Not read directly (second-hand wherever cited):** the Decision Register, the Math Specification, the frozen design baseline, the D14 addendum (A1 to A15), ADR-001, the Charter, the Test Catalog category bodies, the Fixture Sheet, the Owner Decision Record, the Session 1 and 2 blueprints (read only in part), the staged authorization package, `PROJECT_ROADMAP.md` (a case-insensitive search of the whole file for "session" returned no match; the file was not otherwise read). This blueprint is not a complete review.

**Gate state (as recorded in the tracker, SECOND-HAND from my earlier read of its gate rows; unchanged here):** G1 MET. G2 NOT MET (A16 deferred). G3 MET. G4 NOT MET (E-01 to E-06 outstanding, E-07 verified). G5 NOT SATISFIED. DEC-4-06 NOT AUTHORIZED.

---

## 2. Exact Session 5 scope (what the documents establish)

### 2.1 Findings (VERIFIED)
1. The Runbook's section 2 graph, section 3 ("Detailed Session Specifications") and section 4 (effort table) define **Sessions 1 to 4 only**.
2. The only post-Session-4 item is a row in the section 4 table: **"Regression & Test Gate Audit", 4 to 6 hours, owner action "Review Gate 4 report & sign off", dependency "Full test suite completion".** The section 2 graph shows it as "Phase 4 Test Gate Review (100% Pass, Zero Regression)". It has no modules, functions, interfaces or acceptance-test list. It is described as a review, not a numbered session.
3. The Runbook proposes `TC-REG-001..004` "to the Gate 4 regression review" (a proposal, not approved). Per the Runbook, `TC-REG-004` is no longer blocked by G3 and "is specified and not marked passed" (tracker, SECOND-HAND).
4. No document read assigns any further module, function or test to a fifth session. No `S5-OI-*` ID exists in any document (searched).

### 2.2 What this means for the requested confirmations
| Requested | Result |
|---|---|
| Modules | **None defined.** No `src/goldquant/core/` file or test file is planned for a Session 5 |
| Functions | **None defined** |
| Responsibilities | Only the Gate 4 review row (above); it is an owner review activity, not an implementation component |
| Dependencies | The only stated dependency is "Full test suite completion" (Sessions 1 to 4 tests all run) plus DEC-4-06 for any code |
| Approved acceptance tests | **None.** No test is owner-approved with a signed artifact for any session (AMB-14, SECOND-HAND via the Session 3 blueprint) |
| Proposed acceptance tests | `TC-REG-001..004` (proposed for the Gate 4 review, NOT APPROVED); the Session 2 and 4 proposed families (`TC-PCL`, `TC-COM`, `TC-EQ`, `TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM`) are proposed for their own sessions, not Session 5 |

I did **not** infer a scope from test names, and did not promote `TC-REG` or any other test group into a Session 5 acceptance list.

### 2.3 Documented work that belongs to no session (candidates for owner assignment, not scope)
These come from the Runbook, the Contracts and the integration review. Each is **unassigned**. Listing them here is not assigning them.

| Item | Source | Existing issue IDs |
|---|---|---|
| Journal interface and `goldquant.persistence` | Architecture line 64; S4 blueprint | S4-OI-05, IX-OI-05 |
| Phase 3B to core data adapters (`goldquant.adapters`) | Contracts section 5; P-09 (SECOND-HAND) | OI-04, S4-OI-09 |
| Closure orchestration and event ordering (engine is Phase 5, not Session 5) | Architecture module table | IX-OI-03, S4-OI-08 |
| Event ID, sequence and run ID rules | P-07, OD-10 (SECOND-HAND) | S4-OI-16, IX-OI-06 |
| Cross-session integration scenarios | integration review | IX-OI-14 |
| Eight catalog tests outside every session list | integration review (DERIVED) | IX-OI-15, S2-OI-01 |
| Gate 4 regression review (`TC-REG-001..004`) | Runbook | IX-OI-15 |
| Shared time/calendar helper, entry-eligibility composition, execution-mode fields, margin fields | integration review | IX-OI-12, IX-OI-08, IX-OI-09, IX-OI-17 |

**Naming caution (VERIFIED, Architecture module table):** "Phase 5" in the project means the `goldquant.engine` simulation phase. A "Session 5" of Phase 4 must not be confused with Phase 5.

### 2.4 Requirements with no named function, field, interface or acceptance test
All of section 2.3 qualifies. In addition, from the traceability matrix header (VERIFIED), the policies for partial close, commission, P4 equity, snapshots, resets, D1, D15 and journal durability have no REQ row (IX-OI-18).

---

## 3. Technical blueprint

Because no Session 5 scope exists, the headings requested are answered as follows. Nothing below is a contract.

| Requested topic | Treatment |
|---|---|
| Objective and boundaries | **OPEN.** No objective exists in any document. The only documented post-S4 objective is the Gate 4 review: confirm a full run is 100% pass with zero regression. RECOMMENDATION: the owner decides first whether a Session 5 exists and what it owns (see section 8) |
| Components and responsibilities | **None to define.** Describing components would invent scope |
| Interfaces, inputs, outputs | **None defined.** I do not invent signatures. The interfaces that unassigned items would need are the existing OPEN gaps: S4-OI-02, S4-OI-05, S4-OI-06, IX-OI-02 |
| Dependencies on Sessions 1 to 4 | Any Session 5 would sit after Session 4 (Runbook "Full test suite completion", VERIFIED) and inherit every unresolved interface: S3-OI-19 (S2/S3 order), S3-OI-01 (ADV ownership), S4-OI-01 (liquidation module), IX-OI-01, IX-OI-02, IX-OI-16 (Session 1 shape freeze). All stay OPEN |
| Governing decisions and evidence | Unchanged from earlier sessions: DEC-4-06 is the absolute gate; DEC-4-07 rounding; D2, D7, D8-B, D15, P-07, P-08, U-12 (all SECOND-HAND). Evidence E-01 to E-06 outstanding. The Exness email (partial, recorded in the checklist) satisfies none |
| Validation and fail-closed behaviour | Inherits the existing rules (no hardcoded broker values, no invented defaults, fail closed on missing profile fields). No new rule is proposed |
| Accounting, risk, execution, persistence, audit | Interactions exist only through unassigned items in 2.3. Persistence and audit are the largest (S4-OI-05, IX-OI-05, AMB-13). Not designed here |
| Decimal precision, determinism, replay | Inherited open root causes: OI-06, S2-OI-08, S3-OI-09, S4-OI-10, AMB-09. A regression or replay review would need a fixed Decimal context rule first. Not specified here |
| Failure, recovery, containment, rollback | Documented only for Session 4 (state machine section 6). Nothing Session 5 specific. If a Gate 4 review fails, the Runbook says nothing about rollback. That gap is recorded as S5-OI-03 |
| Acceptance criteria and prerequisites | Only the Runbook's "100% Pass, Zero Regression" and owner sign-off. Prerequisites: DEC-4-06 authorized, Sessions 1 to 4 implemented and tested, an interpreter able to run tests (E-07: the project `.venv` has no tzdata or pytest; Phase 4 interpreter undecided), gates G1 to G5 as the tracker defines them. None is met |

### 3.1 What could be designed independently now (RECOMMENDATION, NOT APPROVED)
Only the **Gate 4 review checklist**: a list of what a reviewer must confirm (full-suite result, 119 listed tests versus what ran, zero regression against the Phase 3B suite of 68 passed and 1 skipped per the owner-accepted run, no frozen-file change, no hardcoded broker value). This is a review procedure, not code and not an expected value. Everything else in 2.3 waits for the owner to assign an owner session.

---

## 4. Test mapping

### 4.1 Mapping of Session 5 acceptance tests
There are **no Session 5 acceptance tests** in any document, approved or proposed. The closest set is below. It is not a Session 5 list.

| Test | Component | Requirement | Fixture status | Governing decision | Blocker | Standing |
|---|---|---|---|---|---|---|
| `TC-REG-001` | none (adapter boundary, `goldquant.adapters` does not exist) | not stated in what I read | not read (Fixture Sheet not read; Session 2 blueprint says REG is covered there, SECOND-HAND) | D15 (SECOND-HAND) | no adapter; DEC-4-06 | PROPOSED to Gate 4 review, NOT APPROVED |
| `TC-REG-002` | same | not stated | not read | D15 | same | same |
| `TC-REG-003` | `core.accounting` two-sided quote handling | REQ-025 (RTM, VERIFIED: Bid-only bars rejected) | not read | DEC-3B-16 | DEC-4-06; Session 1 or 2 implementation | same |
| `TC-REG-004` | Phase 3B regression | not stated | specified, not marked passed (tracker, SECOND-HAND) | G3 MET | DEC-4-06 | same |
| `TC-DEC-008..010`, `TC-FEE-008` | Session 2 (proposed / blocked) | REQ-027 for DEC-008/009 | `TC-DEC-010` incomplete (S2-OI-09); `TC-FEE-008` BLOCKED (E-04) | DEC-4-07; E-04 | E-04 | outside every acceptance list (IX-OI-15) |

Component, requirement and fixture cells marked "not stated" or "not read" are gaps in my reading, not statements about the catalog.

### 4.2 Missing coverage (all NOT APPROVED; no expected values invented)
Proposed headings only. Each needs owner approval and stated inputs before it can become a test.
- **Cross-session scenario** from trigger through settlement, equity, breaker, liquidation, journal and restart (IX-OI-14).
- **Boundary:** exact threshold equality across sessions (200.00, 400.00, 15%, 8,000.00) using one Decimal context (S4-OI-10, OI-06).
- **Failure:** journal unavailable during a closure; uncertain execution is never redispatched (P-08 reasons, SECOND-HAND).
- **Recovery and replay:** identical journal replayed twice gives identical account state; duplicate event ID with different payload fails closed (state machine 6.1).
- **Determinism:** the same event stream through the Session 2 and Session 3 order permutations gives the same result (S3-OI-19).
- **Regression:** frozen Phase 3B source and the 68-passed/1-skipped suite unchanged; a static check for hardcoded 0.001 or 0.01 and for `float` in core (the "static guard" is already a RECOMMENDATION NOT APPROVED in the Session 2 blueprint).
- **Price scale:** a profile with two decimals and one with three (IX-OI-13).

---

## 5. Governance and restrictions (restated)
Planning only. No source, test, configuration, dependency or environment change. No tests run, no installs, no Git commands. A16 not applied. No OPEN issue resolved. G1 to G5 unchanged. This draft is neither owner-approved nor an implementation authorization.

---

## 6. Open issues

### 6.1 Carried forward unchanged (all OPEN; nothing closed, downgraded, merged or resolved)
Full one-line texts are in section 10 of `PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` (AMB, OI, S2-OI, S3-OI, S4-OI) and section 7 of that file (IX-OI). Counts: **AMB-01 to AMB-18 (18), OI-01 to OI-11 (11), S2-OI-01 to S2-OI-16 (16), S3-OI-01 to S3-OI-20 (20), S4-OI-01 to S4-OI-20 (20), IX-OI-01 to IX-OI-18 (18): all OPEN.** Also preserved: **A16** (deferred, not applied); **E-01 to E-06** (outstanding; E-07 verified); **TC-LIQ-007** (no supported expected value); **DEC-4-06** NOT AUTHORIZED; the readiness blockers G2 (A16), G4 (evidence or approved fail-closed scoping, with AMB-01 on which list applies) and G5; the interpreter and installation decision; the 19 proposed tests; the route for new golden vectors; the stale D14 section 4 statement; `TC-SIZ-004` and `TC-FEE-008` BLOCKED.

Relevance to Session 5 (planning note, ranks nothing): S3-OI-19, S3-OI-01, S4-OI-01 (what a post-S4 review must cover), S4-OI-05, S4-OI-06, S4-OI-08, S4-OI-12 (unassigned runtime pieces), AMB-08 (119/138 total count, the review's pass criterion), IX-OI-14 and IX-OI-15 (the review's coverage).

### 6.2 New issues found while preparing this blueprint (all OPEN)
| ID | Issue | Source |
|---|---|---|
| S5-OI-01 | **No Session 5 is defined.** The Runbook lists four sessions plus a "Regression & Test Gate Audit" row. A request for a Session 5 blueprint has no document-backed scope. Whether Session 5 should be the Gate 4 audit, a new session for the unassigned items in 2.3, or nothing is an owner decision. | Runbook sections 2 to 4; search of all docs **[Closure sprint, 30 November 2026: `S5-OI-01` RESOLVED (no Session 5 created, S-6). See `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 2.]** |
| S5-OI-02 | **The Gate 4 audit has no definition.** It has an effort estimate, a pass criterion ("100% Pass, Zero Regression") and an owner action, but no component list, no named tests (only the proposed `TC-REG-001..004`), no report format and no statement of what "full test suite" counts (119, 138 with proposed tests, or the 111 in the session lists; see AMB-08, IX-OI-15). | Runbook section 2 and 4 |
| S5-OI-03 | **No failure path for the Gate 4 audit.** Nothing says what happens if the audit fails: which session is reopened, whether acceptance of earlier sessions is revoked, or how a regression in a frozen Phase 3B file is contained. | Runbook (no text found) |
| S5-OI-04 | **Naming ambiguity between Session 5 and Phase 5.** Phase 5 is the engine phase in the Architecture. Several unassigned items (closure orchestration, event order, replay) are described as Phase 5 matters. Whether any belongs to a Phase 4 session is undecided. | Architecture module table; IX-OI-03 |
| S5-OI-05 | **Effort and total estimate.** The Runbook total of 23 to 33 hours covers the four sessions plus the audit. Adding persistence, adapters and integration tests (IX-OI-05, OI-04, IX-OI-14) is not estimated anywhere. Estimates are unvalidated (Runbook). | Runbook section 4 |

**Count of new issues: 5 (S5-OI-01 to S5-OI-05).**

---

## 7. Implementation prerequisites (none met; none is authorized)
DEC-4-06 authorization. Owner decision on whether Session 5 exists and what it owns. Sessions 1 to 4 implemented and passing. A working test interpreter (E-07 detail above). Decisions for the "None" rows in the integration review. Evidence E-01 to E-06 or an accepted fail-closed scoping statement. G2 (A16), G4 and G5 satisfied as the tracker defines them.

---

## 8. Recommendations (NOT APPROVED) and owner-only decisions

**Recommendations**
1. Do not write a Session 5 implementation plan until the owner answers S5-OI-01. A blueprint built on an invented scope would add false precision.
2. If the owner wants a fifth session, the candidate is a session for the unassigned persistence, journal-interface and ID rules (S4-OI-05, IX-OI-05, IX-OI-06), placed **before** Session 4 in order even if it is numbered later. This is a planning preference. It resolves nothing.
3. Keep the Gate 4 audit as a review activity with its own checklist (section 3.1) and name its test set explicitly (S5-OI-02).
4. Reread the unread authoritative documents (section 1) before treating any Session 5 plan as ready.

**Owner-only decisions:** whether a Session 5 exists and its scope (S5-OI-01); what the Gate 4 audit contains and its failure path (S5-OI-02, S5-OI-03); who owns each unassigned item in 2.3; whether Phase 5 items stay in Phase 5 (S5-OI-04); and the existing decisions listed in the integration review section 8. DEC-4-06 is not authorized.

---

## 9. What this document does not do
It does not create any source, test, configuration, dependency or environment change, and runs no test. It does not use Git or install anything. It does not edit any frozen file, the frozen baseline or the D14 addendum. It does not apply A16, authorize DEC-4-06, change G1 to G5, or resolve any OPEN issue. It does not invent a scope, interface, formula, expected value or owner decision.
