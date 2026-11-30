# GoldQuant v2.0: Phase 4 Round 1 Owner Decision Record

**Date recorded:** 30 November 2026.
**Document status:** DOCUMENTATION RECORD of eight Round 1 decisions approved for recording, with the limits stated below. It is **not** DEC-4-06, **not** implementation authorization, and not a signed artifact. **Later addition:** R1-D1 (journal interface and persistence ownership) was approved for recording afterwards and is recorded in §2A, with the Session 2 verification in §2B and the mapping-ownership clarification in §2C. R1-D3a, R1-D3b and R1-D8 / A16 remain open.

**Provenance.** The Project Owner's instruction, relayed to the assistant in the working session on 30 November 2026, was to proceed with the recommendations in `docs/PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` for the eight decisions in section 2, subject to the limits recorded here. No transcript, meeting record or signature is established or invented. This follows the convention in `docs/PHASE4_DECISION_REGISTER.md` §0 for conversation-approved decisions. The decision records are assistant-maintained and are **not** independent owner signatures (R1-D7c).

**Identifier note (R1-D7b).** Round 1 decisions carry the prefix `R1-` so they do not collide with the register's approved D1 to D15 (register D1 is liquidation ordering, D7 the journal, D8 partial closes). Other identifiers in this record are qualified by source document where they would otherwise be ambiguous, for example `Checklist E-01` (tick size, `docs/PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`) and `Closure Register E-01` (multi-position liquidation ordering, `docs/PHASE4_EVIDENCE_AND_DECISION_CLOSURE_REGISTER.md`).

**Status carried through unchanged:** G1 MET, G2 NOT MET (A16 deferred), G3 MET, **G4 NOT MET**, G5 NOT SATISFIED. **DEC-4-06 NOT AUTHORIZED.** Open issues 104, fixed/resolved 4, reopened 0.

## 1. What this record does not do

- It does not authorize implementation of any session, any module or any test.
- It does not authorize DEC-4-06.
- It does not change any gate.
- It does not close, reopen or reclassify any issue. Recording a decision does not by itself resolve an issue in `docs/PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md`; those statuses are unchanged (section 5).
- It does not edit the frozen design baseline, the D14 addendum, ADR-001, `docs/ARCHITECTURE.md`, any evidence file, source code, tests or environment.

## 2. Approved decisions (recorded, with limits)

### R1-D2: Session order

**Approved**
- Sessions are authorized and reviewed **sequentially: Session 1, then Session 2, then Session 3, then Session 4.**
- Session 3 may be **designed independently, against Session 1 outputs only.**
- If independent design is used, **Session 3 must not import Session 2 modules.**

**Limits**
- **Parallel implementation is not authorized and not established.** No verified dependency supports it.
- No session's implementation is authorized by this decision.
- It does not resolve R1-D1. Journal and persistence ownership is unresolved. Persistence implementation is **not** assigned to Session 4, and no new session is created.

This addresses the **ordering part** of `S3-OI-19` only. It does not decide whether Session 3 may import Session 2 when it is **not** designed independently. The issue's register status is unchanged (section 5).

### R1-D4: Liquidation module location

**Approved:** the Phase 4 liquidation module location is **`goldquant.core.risk` / `risk.py`.**

**Limits**
- **No separate `liquidation.py` is added.**
- The draft Runbook was reconciled to this decision (`docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` §3.4). The frozen baseline was **not** edited, and did not need to be: baseline line 485 lists `src/goldquant/core/risk.py` as the only Session 4 deliverable (with the ADR-001 forced liquidation engine in the scope on line 487), Architecture line 58 names `core.risk` for "risk evaluation and enforcement" (it does not name liquidation separately), and Traceability Matrix REQ-021 places forced liquidation in `goldquant.core.risk`.
- Test module placement for liquidation is not decided by this record.

### R1-D5: Margin fields

**Approved:** margin implementation is **deferred to the broker-integration stage (Phase 11/12)** through a governed scope amendment. This record and the matching note in `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` §3.7 are that documentation route.

**Limits**
- **No margin formula and no authoritative margin input is invented.**
- **No margin field is populated with zero or any other fabricated default.**
- **The existing Contracts fields `margin_used` and `margin_free` are not removed.**
- The deferred fields stay **explicitly unresolved for Phase 4** until their future scope is governed.
- `docs/ARCHITECTURE.md` was not amended. If the owner also wants a formal Architecture amendment through the D5 route, that is a separate request.

### R1-D6a: Session 1 model evolution

**Approved:** **governed additive model changes.**

**Limits**
- **No silent defaults.** A default that fills in a missing value is itself a governed change.
- **No unapproved breaking changes.**
- Every addition or incompatible change must be **documented and governed before implementation.**
- This **does not freeze the current model field list.** The unresolved fields in the Contracts stay unresolved.

### R1-D6b: `AccountingEntry` responsibilities

**Approved:** the four-part separation.

| Part | Scope |
|---|---|
| 1 | Domain semantics |
| 2 | Journal interface |
| 3 | Mapping `AccountingEntry` records onto journal events |
| 4 | Persistence implementation and session ownership |

**Limits**
- Already approved accounting semantics are preserved: only a final `TRADE_NET` settlement moves Balance; commission and swap are components of that settlement; provisional partial-close amounts post no cash; independent fee debits need separate owner authorization.
- **No field, event ID, idempotency format or storage detail is invented.** The draft field list, the `"EQUITY"` entry type and storage fields stay unresolved.
- Part 4 depends on R1-D1, which is OPEN. **[Update: R1-D1 was approved afterwards, see §2A. This line is kept as history.]**

### R1-D7a: G4 interpretation

**Approved: Option A.** The existing G4 criteria are preserved. **No new six-item interpretation is created.**

**Limits**
- **The existing option 2 wording in the Readiness Tracker is not accepted** (it is stale as to E-07).
- **No fail-closed scoping is recorded as accepted.**
- **`Checklist E-03` and `Checklist E-06` are not added to any alternative route.**
- **G4 remains NOT MET.**
- The corrected option 2 wording in the Round 1 package (§9.5) **remains a proposal, not an approval.** It does not appear in any Tracker or Checklist text as accepted wording.

### R1-D7b: Duplicate identifiers

**Approved:** identifiers are **qualified by source document name** in owner-facing packages and new documentation (examples: `Checklist E-01`, `Closure Register E-01`, `R1-D1`).

**Limits:** no existing project issue ID is renamed, and no broad identifier migration is performed.

### R1-D7c: Approval provenance

**Approved:** the existing **typed owner-approval process** is retained.

**Limits:** no signed-artifact requirement is introduced. Assistant-maintained records are not claimed to be independent owner signatures. DEC-4-06 still requires explicit typed owner approval, as stated in the design baseline's decision table.

## 2A. R1-D1: Journal interface and persistence ownership (APPROVED for recording; added after the first eight)

**Provenance.** The Project Owner explicitly approved all four recommended R1-D1 ownership answers in an instruction to the assistant in the working session of 30 November 2026, after the R1-D1 package in `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` §1 was presented. No transcript, signature, timestamp or external approval artifact is established or invented. As with the other decisions here, this is an assistant-maintained record and not an independent owner signature (R1-D7c). Recording this approval is documentation only.

**Approved ownership assignments**
1. **Journal interface definition: Session 1.** Session 1 defines the broker-independent journal interface, its required operations and the domain-facing boundary. It must not implement persistence.
2. **Persistence adapter implementation: a separate, explicitly scoped persistence session.** It occurs after Session 3 and before Session 4. It implements the SQLite-backed persistence adapter behind the Session 1 interface. Persistence implementation stays outside `goldquant.core`. It is not assigned to Session 4.
3. **Integration and recovery orchestration: Session 4.** Session 4 owns integration and recovery orchestration using the finalized interface and the persistence adapter. Session 4 is not expanded to implement the persistence infrastructure.
4. **Earliest session permitted to depend on the finalized interface: Session 4**, for journal-dependent risk, liquidation and recovery integration. Earlier sessions may define their domain-level contracts independently. They must not depend on the persistence implementation. Session 2's domain-level accounting semantics may be designed independently. Journal mapping and persistence integration must wait until the interface is finalized.

**Limits**
- **Ownership only.** This authorizes no implementation of any session, interface or adapter, does not start the persistence session, and is not DEC-4-06.
- **No session is created in the Runbook by this record.** The persistence session has no name, number, file list, test list or estimate here. The Runbook (§2 order, §3 session entries, §4 effort table) was **not** amended. A governed Runbook amendment is needed (proposed, unapplied, in `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` §1.9). No Session 5 scope is invented. **[Update (§2C): a minimal dated ownership and ordering note was later added to Runbook §2; the structure is still not amended.]**
- **No detail is invented:** no `AccountingEntry` field, event ID, idempotency format, sequence rule, storage detail or interface signature is defined. Those stay open (R1-D6b limits still apply).
- **The R1-D2 decision above is not rewritten.** Its statement "Persistence implementation is **not** assigned to Session 4" records the scope of the R1-D2 decision at that time. It is not an independent permanent prohibition on later ownership decisions. R1-D1 now assigns persistence implementation to a separate session and not to Session 4.
- **Session 2 clarification (see §2B).** Domain-level accounting semantics and the I/O-free posting shape are separate from journal mapping. Whether Session 2 may perform the mapping once the interface is finalized, or the mapping falls to Session 4's integration, is **not decided** by the four assignments and is left as an OPEN clarification. **[Update: answered for Session 2's outputs in §2C: the persistence session performs the mapping.]**
- R1-D6b part 4 (persistence implementation and session ownership) is now answered as to ownership, but its mapping part 3 and every field-level detail remain open.

## 2B. Session 2 and IX-OI-05: verification result (30 November 2026)

The sources were reread. The apparent disagreement is a difference of what each statement is about, and the evidence supports the approved boundary.

| Source | Exact position | What it speaks to |
|---|---|---|
| Round 1 package §8 | "Session 2's I/O-free posting shape (S2-OI-05) depends on the model, not on D1." | **A:** domain-level posting shape |
| Integration review IX-OI-05 | The journal requirement "also" reaches Session 2: the rule that "balance changes only through finally posted settlements" needs a durable posting | **B:** a requirement on the journal that Session 2's output feeds |
| Session 2 blueprint (A10 balance rule) | "posting to a journal is D7 and outside core. Core is a pure calculator. How 'posting' is expressed without I/O ... is not specified (S2-OI-05)" | Keeps A and B apart; the shape (A) is S2-OI-05, the journal write is D7 |
| Contracts §3.8 C and R1-D6b | Domain semantics (part 1) are separate from the journal interface (part 2), the mapping onto journal events (part 3) and persistence ownership (part 4); entries are appended to the D7 journal; event IDs and storage fields are OPEN | B is a distinct step |

Result: the two drafts are not contradictory once **A** (accounting semantics and I/O-free posting shape, Session 2) and **B** (mapping to journal operations, event types, identifiers and persistence behavior) are separated. The package §8 sentence concerns A. IX-OI-05 concerns the journal requirement and B. The original texts of the package and the integration review were **not edited**; this section is the dated clarification. **Residual OPEN point:** who performs the journal mapping (R1-D6b part 3) and when, which the four assignments do not state. **[Update: answered for Session 2's outputs in §2C.]**

**IX-OI-05 stays OPEN.** The ownership question is answered by R1-D1, but IX-OI-05 also covers the cross-session interface definition (operations, identifiers, atomic groups, shared types), which does not exist yet.

## 2C. R1-D1 clarification: mapping ownership (APPROVED for recording; additional to §2A)

**Provenance.** The Project Owner's explicit approval in the working session of 30 November 2026 (this conversation). No transcript, signature, timestamp or external artifact is established or invented. Assistant-maintained record (R1-D7c). Documentation only.

**Approved clarification.** The separate persistence session owns mapping Session 2's accounting outputs to the finalized journal interface. This is an **addition** to the four assignments in §2A, which are unchanged and are not replaced. The complete responsibility split is:

| Responsibility | Owner |
|---|---|
| Accounting semantics and posting shape | Session 2 |
| Broker-independent journal interface definition | Session 1 |
| Mapping Session 2 accounting outputs to journal operations | Separate persistence session |
| SQLite-backed persistence adapter | Separate persistence session |
| Integration and recovery orchestration | Session 4 |

The persistence session occurs after Session 3 and before Session 4. Session 2 may define domain-level accounting semantics independently. It must not finalize journal mapping or depend on persistence implementation before the Session 1 interface is finalized. The persistence session must consume the finalized Session 1 interface and Session 2's approved domain-level output contract.

**Effect on the open points above.** The OPEN clarification in §2A and §2B (who performs the journal mapping, R1-D6b part 3, for Session 2's outputs) is now **answered for Session 2's accounting outputs: the persistence session.** Those two passages are kept as history. Mapping of outputs from other sessions (for example Session 3's audit flag, Session 4's intent and result records) is **not** decided by this clarification.

**Reading of §2A item 4 (not a rewrite).** Item 4 names Session 4 as the earliest session permitted to depend on the finalized interface for journal-dependent risk, liquidation and recovery integration. The persistence session, ordered before Session 4, necessarily consumes the interface to do its work. This record reads item 4 as limiting the risk, liquidation and recovery sessions, and does not treat the persistence session as barred.

**What this does not decide or create.** No interface method, field, event ID, idempotency rule, schema, accounting-to-journal field mapping, dispatch or receipt contract, or storage behavior is defined. **Session 2's "approved domain-level output contract" does not yet exist** (`S2-OI-05`, `S2-OI-06` and `OI-07` are open), so the persistence session cannot start its mapping until it does. The Runbook has a minimal dated ownership and ordering note only (§2, after the R1-D2 note); its graph, §3 entries and §4 table are not amended, and the structural amendment is prepared but unapplied (remaining-decisions file §1.10). The detailed persistence-session scope, functions, tests and estimate are pending separate specification.

**Issue reassessment.** `IX-OI-05` stays OPEN: its full condition (a defined cross-session journal interface, identifier rules and atomicity, with an owner for each) is not met by documents, only the ownership is. `S4-OI-05` stays OPEN (no interface, no persistence session scope, no estimate in the Runbook, and the issue's scope includes them). `OI-07` stays OPEN (this clarification does not say which session defines `RiskSnapshot` and `AccountingEntry`). `S2-OI-05`, `S2-OI-06`, `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `IX-OI-06`, `AMB-10` are not decided. Counts: open 104, resolved 4, reopened 0.

## 3. Decisions that remain OPEN (not approved, not inferred)

**[Update: R1-D1 was approved for recording after this table was written; see §2A. Its row is kept as history. R1-D3a, R1-D3b and R1-D8 / A16 remain open.]**

| Decision | Status | What is preserved |
|---|---|---|
| **R1-D1** Journal interface and persistence session ownership | **OPEN at the time of writing; now APPROVED, see §2A** | Journal ownership must be resolved before final downstream session ownership is established. No persistence ownership is assigned to any session, and no new session is created |
| **R1-D3a** Adverse bar evaluator ownership | **OPEN** | The conflict is preserved: baseline line 482 (proposed Session 3 scope) against the draft Runbook, RTM and Contracts (Session 2). Neither is owner-approved. D14 addendum A5 is not evidence of session ownership; it defines the Adverse Equity formula and valuation basis only **[Update, 30 November 2026: R1-D3a was later approved as A-1 (Session 2 owns the evaluator); see `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md` and the Decision Register. This row is kept as history.]** |
| **R1-D3b** `TC-ADV-003` session assignment | **OPEN** | Current assignment preserved (Session 2). Counts stay Session 2 = 32, Session 4 = 30. No test is moved, split or created |
| **R1-D8 / A16** Exact wording and application | **Pending owner review** | Option S remains the recommendation. A16 is not applied. No approval line exists. Baseline lines 364, 381, 386 and 449 are unchanged. Line 386 stays outside A16 as a separate audit-field question |
| Any other unresolved issue not listed in section 2 | OPEN | Unchanged |

## 4. Documents updated to reflect these decisions

| Document | Change |
|---|---|
| `docs/PHASE4_DECISION_REGISTER.md` | New Round 1 rows in §2 and a §10 revision note |
| `docs/PHASE4_IMPLEMENTATION_SESSION_RUNBOOK.md` | R1-D2 note after the dependency-graph notes; R1-D4 change to §3.4 planned modules; R1-D6a note in §3.1 |
| `docs/PHASE4_FORMAL_DOMAIN_AND_INTERFACE_CONTRACTS.md` | R1-D6a note at the top; R1-D5 note at §3.7 (no field removed); R1-D6b note at §3.8 C |
| `docs/PHASE4_READINESS_TRACKER_AND_CRITICAL_PATH.md` | Round 1 paragraph recording R1-D7a and R1-D2 (gate table untouched) |
| `docs/PHASE4_OPEN_ISSUE_RECONCILIATION_REGISTER.md` | Cross-reference section 8 (no status or count changed) |
| `docs/PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` | Owner-decision fields updated to separate approved decisions from recommendations and OPEN questions |
| `docs/PHASE4_SESSION4_EXECUTION_BLUEPRINT_DRAFT.md`, `docs/PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` | Supersession notes for the `liquidation.py` descriptions (original text kept) |
| `docs/PHASE4_DECISION_REGISTER.md`, `docs/PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md` | Dated current-status clarifications beside stale "owner has not accepted the 30 November Phase 3B run" statements |
| `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md` (new) | Independent decision packages for R1-D1, R1-D3a, R1-D3b and R1-D8 / A16 |

## 5. Issue statuses: unchanged

These issues relate to the decisions above. **Their statuses in the issue register are unchanged.** Recording a decision does not close them. Any closure would go through the register's own process after verification.

| Issue | Related decision | Status |
|---|---|---|
| `S3-OI-19` Session 2 and Session 3 ordering | R1-D2 | OPEN |
| `S4-OI-01` Liquidation module location | R1-D4 | OPEN |
| `IX-OI-17` Margin fields scope | R1-D5 | OPEN |
| `OI-07` Session assignment for `RiskSnapshot` and `AccountingEntry` | R1-D6b, R1-D1 | OPEN |
| `S4-OI-05`, `IX-OI-05` Journal interface and persistence | R1-D1 | OPEN |
| `S3-OI-01` Adverse bar evaluator | R1-D3a | OPEN |
| `S2-OI-03` `TC-ADV-003` owner | R1-D3b | OPEN |
| `AMB-15` Extended dependency graph authority | R1-D2 | OPEN |

**Counts: open 104, fixed/resolved 4, reopened 0.**

**R1-D1 addition (§2A).** The R1-D1 approval closes no issue. `S4-OI-05`, `IX-OI-05` and `OI-07` stay OPEN: ownership is answered, but the interface, the identifiers, the mapping and the governed Runbook amendment do not exist yet, so their full conditions are not met. `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `IX-OI-06` and `AMB-10` are not decided by it. Counts after R1-D1: open 104, resolved 4, reopened 0.

## 6. Known stale references left in place

**Superseded descriptions (marked, not erased).** `docs/PHASE4_SESSION4_EXECUTION_BLUEPRINT_DRAFT.md` and `docs/PHASE4_CROSS_SESSION_INTEGRATION_REVIEW_DRAFT.md` describe the `liquidation.py` conflict as open. Both now carry a note, added in the Round 1 reconciliation, that those descriptions are superseded by R1-D4 on the module location. Their original text is kept as dated history.

**Stale statement that cannot be corrected here.** `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_D14_ADDENDUM.md` §4 ("A1 and the later full run") still says the owner has not yet accepted the 30 November Phase 3B run. The addendum is a protected artifact and was not edited. G3 is MET on the owner's recorded acceptance (Readiness Tracker G3 row; Decision Register §2). Read that sentence as dated history.

## 7. Citation verification (Round 1 reconciliation, 30 November 2026)

The following were checked against the actual source text, not only line numbers.

| Claim in this record | Source text checked | Result |
|---|---|---|
| Baseline line 482 is Session 3 "proposed scope" including the adverse bar evaluator | Baseline line 482: "Proposed Scope: Implements fixed $100 risk sizing function … same-bar stop-first resolver, and adverse bar extreme evaluator." | Accurate |
| Baseline 484 to 487: Session 4 names `risk.py` only | Line 485: "Proposed Deliverables: `src/goldquant/core/risk.py`."; line 487 scope includes the ADR-001 forced liquidation engine | Accurate; wording in R1-D4 made more exact |
| Architecture line 58 | "risk evaluation and enforcement (`core.risk`)"; it does not name liquidation separately | Accurate after the R1-D4 wording fix |
| Traceability Matrix REQ-021 | Places forced liquidation in `goldquant.core.risk` | Accurate |
| DEC-4-06 needs typed owner approval | Baseline line 502: "Explicit owner sign-off typed in ChatGPT authorizing Phase 4 implementation" | Accurate |
| G4 criteria and option 2 | Readiness Tracker: G4 row (line 15), §2 condition (line 100), option 2 wording (line 47); §2 introduced as "proposals and not yet your decision" (line 93) | Accurate. Line numbers shifted by two after the Round 1 paragraph was inserted |
| AccountingEntry semantics | Contracts §3.8 C: only `TRADE_NET` posting, commission and swap as components, provisional amounts post no cash, independent fee debits need separate authorization | Accurate |
| `S3-OI-19` effect of R1-D2 | Issue asks the order and whether Session 3 may import Session 2 | Corrected: R1-D2 addresses only the ordering part |
| Provenance statement | Decision Register §0 convention for conversation-approved decisions | Accurate |
