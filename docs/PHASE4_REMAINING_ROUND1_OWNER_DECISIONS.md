# GoldQuant v2.0: Phase 4 Remaining Round 1 Owner Decisions

**Date:** 30 November 2026.
**Document status:** OWNER DECISION PACKAGE, PREPARATION ONLY, except that §1.9 records the owner's approved R1-D1 ownership decision. **Nothing else here is an approval or a decision** (R1-D3a, R1-D3b and R1-D8 / A16 are open). It changes no frozen artifact, no gate and no issue status. It is not DEC-4-06 and not implementation authorization.

**Update (R1-D1 approved, 30 November 2026).** The Project Owner approved all four recommended R1-D1 ownership answers. The approval is recorded in `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` §2A and in section 1.9 below, with the later mapping-ownership clarification and the Runbook amendment status in section 1.10. **R1-D3a, R1-D3b and R1-D8 / A16 remain open.** The text of sections 1.1 to 1.8 is the pre-decision package, kept as history, and where it says R1-D1 is OPEN it is superseded by §1.9.

**Scope.** Four Round 1 matters remained open after `docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md`: **R1-D1**, **R1-D3a**, **R1-D3b** and **R1-D8 / A16**. They are **independent**: each can be decided on its own, in any order, and no one approval covers more than one of them. Interactions are noted inside each section.

**Gate and issue status (unchanged):** G1 MET, G2 NOT MET (A16 deferred), G3 MET, **G4 NOT MET**, G5 NOT SATISFIED. **DEC-4-06 NOT AUTHORIZED.** Open issues 104, resolved 4, reopened 0.

**Identifiers.** `R1-` prefixes avoid the register's D1 to D15. Evidence IDs are qualified (`Checklist E-nn`, `Closure Register E-nn`).

**How each section is organised.** Source facts, options, consequences and dependencies, a recommendation (an engineering view, never a decision), what stays unresolved, and the exact owner response that would resolve it. Quoted owner responses below are **templates that have not been given**.

**Line numbers.** Lines are quoted for the frozen baseline, ADR-001, the Test Catalog, the Traceability Matrix, the Math Specification and `ARCHITECTURE.md`. They were checked against the current files on 30 November 2026 (documentation verification pass) and were found correct. For documents edited on 30 November (Runbook, Contracts, Tracker, Decision Register) the section is named, and the quoted text is authoritative. In section 1, "Quote" marks exact source wording and "Paraphrase" marks a summary.

---

## 1. R1-D1 — Journal Interface and Persistence Ownership

**Status: APPROVED for recording (see §1.9). Sections 1.1 to 1.8 are the pre-decision package and are kept as history; their "OPEN" and "not decided" statements are superseded by §1.9.** Original status line: "OPEN. Not decided, not approved." Section 1.6 is an engineering recommendation, not a decision. Section 1.7 is a response template that has **not** been given. Choosing an owner for the interface does **not** choose the owner of the persistence implementation: they are separate questions with separate answers. Nothing here authorizes any session, module, file or test, creates a session, or closes an issue.

**Labels.** Option names A to D in this section follow the 30 November 2026 owner-preparation request and **replace** the differently lettered option set used in the earlier version of this section, and differ from the option set in `docs/PHASE4_ROUND1_OWNER_DECISION_PACKAGE.md` (its D1 section lists A, B and C with other meanings). The earlier version's "Option C" (interface early, persistence in a separate session) is the same idea as Option A below, except that it also allowed "a design step before Session 2", which no source document proposes and which is not offered here.

### 1.1 What is being decided

Four questions, each with its own answer (section 1.7):
1. Who **defines** the journal interface (the broker-independent contract in `goldquant.core`).
2. Who **implements** the persistence adapter (`goldquant.persistence`, SQLite).
3. Which session owns **integration and recovery orchestration**.
4. The **earliest session** allowed to depend on the finalized interface.

### 1.2 Source facts

**Architecture and contracts (current text)**
- Quote, `docs/ARCHITECTURE.md` line 64 (module table, `goldquant.persistence`): "SQLite financial-event journal: append-only history, unique event IDs and idempotency, atomic commits, deterministic replay and recovery, corruption detection; implements the journal interface defined in `core`". Permitted imports: "`core`, Standard Library (including `sqlite3`)". Prohibited: "`engine`, `strategies`, `execution`, `paper`, `dashboard`".
- Quote, `docs/ARCHITECTURE.md` line 58 (`goldquant.core`): permitted "Standard Library only", prohibited "Any `goldquant.*` module".
- Paraphrase, Contracts §1.2 (lines 26 to 28 and 29 to 31): `goldquant.core` imports only the Python Standard Library, no third-party package and no sibling `goldquant.*` package, and holds no event queue, replay loop or order-matching loop. So the SQLite implementation cannot live in `core`. Only an I/O-free interface can.
- Paraphrase, `docs/ARCHITECTURE.md` line 205 (§7): the daily-reset rule requires "account and journal state" to be consistent before entry eligibility is restored.

**Approved decisions that bear on this**
- Quote, Decision Register §2, D7: "SQLite financial-event journal in a dedicated persistence/infrastructure layer outside accounting and risk logic, accessed through a defined journal interface. Append-only history, unique event IDs and idempotency, atomic commits for related financial updates, deterministic replay and recovery, safe detection of corrupt or incomplete records."
- Quote, Register §2, OD-9: "An identical duplicate event ID and payload is an idempotent no-op. The same ID with a different payload is an integrity failure and fails closed. Sequence gaps and journal corruption fail closed. No financial action that requires a durable journal commit proceeds when durability cannot be guaranteed."
- Paraphrase, Register §2, OD-9 durability addendum and P-08: a durably committed `LIQUIDATION_INTENT` must precede dispatch. If it cannot be committed, the position stays `PENDING_EXECUTION` with reason `JOURNAL_UNAVAILABLE`. A confirmed execution that cannot be durably recorded is not marked closed and is never redispatched automatically (`EXECUTION_UNCERTAIN`). In Phase 4 the authoritative evidence is the journal-committed record matched to its intent ID.
- Quote, Register §2, P-09 (subject to the D5 route): "persistence in a new goldquant.persistence module, the data boundary in a new goldquant.adapters module, and the tzdata prerequisite in a new Phase 4 environment document, subject to the D5 amendment route." The register records that the `ARCHITECTURE.md` module-table rows were applied (B1.1) and that no module was created. Checked read-only on 30 November 2026: `src/goldquant/` contains no `persistence` directory and `src/goldquant/core/` is empty.
- Paraphrase, Register §4A ("Can be prepared without new architectural approval"), D7 bullets: the interface elements are append with idempotency key, ordered read, atomic multi-event commit, recovery read and integrity verify; the event model is id, type, version, UTC nanosecond timestamp, sequence and Decimal-as-string payload; the atomic groups are net settlement, forced-closure fill with audit record, `FAILED_RUIN_FLOOR` transition, swap accrual per position and instant, D3 reset and clearance, and the tzdata version; plus recovery order and detection of sequence gaps, incomplete transactions and integrity failures. This list is engineering detail, not an approved interface.
- Approved, R1-D6b (`docs/PHASE4_ROUND1_OWNER_DECISION_RECORD.md` §2): `AccountingEntry` has four separate parts: domain semantics; journal interface; mapping onto journal events; persistence implementation and session ownership. Part 4 depends on R1-D1.
- Approved, R1-D2 (same record, §2, "Limits"). Quote: "It does not resolve R1-D1. Journal and persistence ownership is unresolved. Persistence implementation is **not** assigned to Session 4, and no new session is created." The record's §3 row for R1-D1 reads (paraphrase): journal ownership must be resolved before final downstream session ownership is established, no persistence ownership is assigned to any session, and no new session is created.
- **Interpretation point for the owner.** The R1-D2 limit can be read two ways: (i) as a statement about what R1-D2 itself does not do, or (ii) as a standing exclusion of Session 4 as the persistence owner. The §3 row ("assigned to any session") fits reading (i). This package does not choose. Option C below is affected by the answer, so the owner may wish to say which reading applies.

**Session and design documents**
- Paraphrase, Runbook §3.1 to §3.4 and the frozen baseline §10 (lines 469 to 487): no session's scope list names a journal interface or persistence. The Runbook mentions the journal only in the R1-D2 note (§2). Both documents are silent, not exclusionary. Runbook §3.4 does name `reconstruct_account_state()` as a Session 4 function and lists a durable `LIQUIDATION_INTENT` before dispatch among Session 4's invariants.
- Paraphrase, Session 1 blueprint (lines 62 and 184 to 186): the journal and SQLite persistence are not Session 1 scope; Session 1 models must not contradict the journal rules. Session 2 blueprint (lines 76, 160, 184, 264): posting to a journal is outside core; core produces data. Session 3 blueprint (lines 87 and 147): journal and persistence out of scope. Session 4 blueprint (§2.5, R10 at §4, row S4-OI-05): the SQLite journal implementation is out of scope, and the journal interface is "not a Session 4 deliverable by any document", yet Session 4 cannot work without it. These blueprints are drafts, not owner-approved.
- Paraphrase, integration review §8 item 1: candidate owners are "Session 1 (shared types, exceptions, field set) or a new session ahead of Session 4 (journal interface, IDs)". §8 item 4: treat the journal "as a prerequisite of Session 4 tests (`TC-REC`, `TC-DUR`, `TC-LIQ-009`, `TC-LIQ-010`), not as an assumption inside it". These are recommendations, not decisions.
- Paraphrase, Session 5 blueprint §8 item 2: if the owner wants another session, the candidate is one for the unassigned persistence, journal-interface and ID rules, placed before Session 4 in order even if numbered later. The Runbook defines no Session 5 (S5-OI-01).
- Paraphrase, D14 addendum A3 and A12 (protected, not edited): they name the pending reason `JOURNAL_UNAVAILABLE` and state that a reset, its clearance and the eligibility change "are journaled". No addendum row assigns ownership of the interface or of persistence.
- Paraphrase, issue register §4 (all OPEN): `S4-OI-05` "Session or component that defines the journal and persistence"; `IX-OI-05` "Owner of journal interface across sessions"; `IX-OI-06` "Owner of event ID, sequence and run ID rules"; `OI-07` "Session assignment for RiskSnapshot and AccountingEntry"; `S4-OI-06` "Dispatch and confirmed-execution interface and evidence record shape"; `S4-OI-12` "Owner of live account state and concurrency rule"; `S4-OI-16` "Run ID in core models".
- A conflict between two draft documents on how far the requirement reaches. The Round 1 package §8 says Session 2's I/O-free posting shape (`S2-OI-05`) "depends on the model, not on D1". The integration review (IX-OI-05) says the journal requirement also touches Session 2 (the rule that "balance changes only through finally posted settlements" needs a durable posting), Session 3 (the stop-first audit-flag carrier) and Session 1. Both are preserved. The R1-D6b mapping step (part 3) is what links Session 2's output to journal events.

### 1.3 The four ownership options

| Option | Interface defined by | Persistence implemented by | Needs a new session? |
|---|---|---|---|
| **A** | Session 1 | A separate dedicated session, to be named and ordered later | Yes (the persistence session) |
| **B** | A new dedicated session | The same new dedicated session | Yes (one session for both) |
| **C** | Session 4 | Session 4 | No |
| **D** | None found in the sources (section 1.3.4) | None found | n/a |

**1.3.1 Option A: Session 1 defines the interface; a later dedicated session implements persistence**
- *Session 1 would define only:* the broker-independent journal contract, its required operations (the five listed at register §4A), the event model fields at register §4A, and the domain-facing boundary. It stays I/O free and Standard Library only, with no `sqlite3`, file path or SQLite type in `core`. It does not define the SQLite schema, the file location or any adapter.
- *A separate authorized session would implement* `goldquant.persistence` against that contract (append-only SQLite history, idempotency, atomic commits, replay, corruption detection).
- *What must be decided before Session 4 can rely on it.* Session 4 can design against the interface, but it cannot **finalize** `process_ruin_liquidation`, `reconstruct_account_state` or the `TC-REC`, `TC-DUR`, `TC-LIQ-009` and `TC-LIQ-010` fixtures until these are settled:
  1. The exact operations, argument and result types, and the exceptions for integrity failure (the hierarchy is open, AMB-10).
  2. The event ID and idempotency-key format and who generates them (`IX-OI-06`, `S4-OI-16`), and where the run ID comes from.
  3. Who numbers the sequence, and what a gap means to a reader (OD-9 fixes the failure behaviour, not the numbering).
  4. The atomic groups and what "committed" returns (the register §4A groups are a starting list, not approved).
  5. The shape of the committed execution record that P-08 treats as Phase 4 evidence (`S4-OI-06`).
  6. What `reconstruct_account_state` reads on recovery (`S4-OI-02`).
  7. Decimal serialization precision (`AMB-09`).
  8. The concurrency rule for live account state (`S4-OI-12`).
  9. The mapping of `AccountingEntry` records onto journal events (R1-D6b part 3) and who owns `RiskSnapshot` and `AccountingEntry` (`OI-07`).
  10. The governed Runbook change that names the persistence session, its order, its acceptance tests and its estimate, because a "later session" that is not placed before Session 4's journal-dependent tests leaves those tests without a real adapter.
- *Costs.* It widens Session 1 beyond "domain primitives" (a draft scope) and adds a session. Session 1 acceptance interacts with `IX-OI-16`. Later refinements of the interface would fall under R1-D6a (governed, additive).

**1.3.2 Option B: a new dedicated session defines and implements both**
- *Runbook.* A new §3 session entry (objective, files, acceptance tests, estimate), a revision of the §4 effort table (the 23 to 33 hour total covers four sessions plus the audit and does not include this work, `S5-OI-05`), and a revision of the R1-D2 order ("Session 1, then 2, then 3, then 4"), because R1-D2 states that no new session is created by that decision. Whether the extended dependency graph is authoritative is `AMB-15` (OPEN). The staged Session 1 authorization package assumes four sessions (integration review §9), so it may need revising.
- *Dependency graph.* The new session needs Session 1 (shared types) and must precede Session 4. Its position relative to Sessions 2 and 3 is not decided: before Session 2, it delays Session 2 but lets Session 2 build on a defined contract; between Session 3 and Session 4, Sessions 2 and 3 are built against a contract that does not yet exist; in parallel with Session 2 or 3, it is not authorized (R1-D2: "Parallel implementation is not authorized and not established").
- *Where the interface lives.* Architecture line 64 says the interface is "defined in `core`", so the new session would write both into `goldquant.core` (after Session 1 creates the package) and into `goldquant.persistence`. It would edit a Session 1 package after Session 1 acceptance, which R1-D6a allows only as a governed additive change.
- *Earlier contracts that stay provisional until it is done:* Session 1 `AuditEvent`, `LiquidationEvent`, `AccountingEntry`, `RiskSnapshot` and any event-ID or run-ID field (`OI-07`, `IX-OI-06`, `S4-OI-16`); Session 2's settlement and posting output, the P-03 unresolved-swap marker and the P-04 adjustment record (`S2-OI-05`, `S2-OI-06`); Session 3's audit-flag carrier (`S3-OI-12`); Session 4's `process_ruin_liquidation` and `reconstruct_account_state` (`S4-OI-02`).
- *Strength.* One owner for the contract and its implementation, so the two cannot drift. *Cost.* The contract is defined late unless the session is ordered before Session 2.

**1.3.3 Option C: Session 4 owns both interface and persistence**
- *Coupling.* Session 4 is both the main consumer (liquidation intent and result commits, recovery, idempotency) and the author of what is persisted. `TC-REC-001..004`, `TC-REC-006`, `TC-LIQ-009`, `TC-LIQ-010` and proposed `TC-DUR` would then test the same session's own journal, with no independent check on the contract. The interface would be shaped by the liquidation and recovery flow, and by SQLite behaviour, in the same place.
- *Scope.* Session 4 already carries 30 acceptance tests, 11 proposed tests (`TC-SNP`, `TC-RST`, `TC-DUR`, `TC-SIM`) and 12 requirements with no function, field or test (Session 4 blueprint §2.4), and its 6 to 8 hour estimate "appears to exclude persistence" (blueprint §2.1). The Session 4 blueprint puts the SQLite journal implementation outside Session 4. Adding it also puts a second package (`goldquant.persistence`, `sqlite3` permitted) under one session that otherwise works in `goldquant.core.risk` (R1-D4), with different import rules. No document states a size limit for a session, so "too broad" is an engineering judgement, supported by those counts.
- *Existing boundary.* R1-D2's limit says persistence implementation is "not assigned to Session 4" (see the interpretation point in 1.2). If that is read as a standing exclusion, Option C conflicts with it. Session boundaries in the Runbook are otherwise drafts.
- *Earlier contracts.* Sessions 2 and 3 would be completed before the interface exists, so their posting and flag shapes (`S2-OI-05`, `S2-OI-06`, `S3-OI-12`) would stay provisional until Session 4.

**1.3.4 Option D: another split across existing sessions**
No source document supports a further split, so none is offered. What was checked: the integration review (§8 item 1 names only Session 1 or a new session ahead of Session 4), the Session 5 blueprint (§8 item 2 names a new session placed before Session 4, which is Option A or B under another number), the Session 1 to 4 blueprints (each puts the journal outside its scope), the Runbook, and the frozen baseline §10. No document proposes that Session 2 or Session 3 own the interface. If the owner wants such a split, the exact ownership and dependencies would have to come from the owner. This package does not invent one.

### 1.4 What Option A, B and C each leave undecided
Whichever option is chosen, these stay open until separately resolved: the event ID and idempotency format (register U-11 and OD-9 residuals), the dispatch and receipt interface (`S4-OI-06`), the concurrency rule (`S4-OI-12`), run ID ownership (`S4-OI-16`, `IX-OI-06`), the exception hierarchy (`AMB-10`), and the name, position and estimate of any new session.

### 1.5 Where the options differ against the criteria

| Criterion | A | B | C |
|---|---|---|---|
| Separation of concerns (contract apart from SQLite) | Yes, by different owners | Same owner, separable by design | Same owner, same session as the consumer |
| Stable interface before consumers depend on it | Yes, if finalized before Session 2 or 4 | Only if the new session precedes Session 2 | No: defined last, after Sessions 2 and 3 |
| SQLite kept behind a broker-independent abstraction | Yes | Yes | Risk that the abstraction follows the implementation |
| No persistence code in `goldquant.core` | Yes (only the interface in `core`) | Yes | Yes if the owner holds the line, but one session edits both packages |
| Deterministic recovery and atomic requirements fixed in an approved contract first | Yes | Yes | Defined and verified in the same session |
| Independent check of persistence behaviour (`TC-REC-003` tamper, corruption) | Yes, in the persistence session | Within one session | No |
| Change to approved session boundaries | Widens a draft Session 1 scope and adds one session | Adds one session and revises R1-D2 order | None to the count, but conflicts with R1-D2 under reading (ii) |
| Governed changes needed | Runbook (Session 1 scope, new session); Contracts note | Runbook (new session, order, estimate) | Runbook (Session 4 scope and estimate); R1-D2 reading |

### 1.6 Engineering recommendation (not a decision)

**Option A, with the persistence session ordered before Session 4's journal-dependent tests.** The reasons, against the stated criteria:
- **Separation of concerns and a pure `core`.** The contract is a small, I/O-free piece that Architecture line 64 already places in `core`. The SQLite adapter belongs in `goldquant.persistence`. Giving them different owners keeps the abstraction honest and keeps persistence code out of `core`.
- **Stable interface before consumers.** Defining it in Session 1 means Sessions 2 and 4 see a finished contract instead of guessing. Option C leaves the interface until last. Option B only matches A if its new session is ordered before Session 2, and that delays the whole chain.
- **Deterministic recovery and atomic journal requirements.** D7 and OD-9 already say what the journal must guarantee. Fixing those guarantees in the contract first lets an independent session prove them (corruption detection, idempotent duplicates, `TC-REC-003` tamper) rather than having Session 4 grade its own persistence.
- **Fewest changes to approved boundaries.** The approved items are R1-D2 and R1-D4. Option A touches neither except by adding a session to the order through the governed route. Option C is the only one that leaves the session count alone, but it is the one that may contradict the R1-D2 limit and that loads the broadest session further.
- **DEC-4-06 is NOT AUTHORIZED.** The recommendation is about ownership on paper. It authorizes no session, file or test, and it does not by itself create the persistence session. That needs a governed Runbook amendment after the owner decides.
- **Honest cost.** Option A needs two governed changes (a wider Session 1 scope and a new persistence session). Option B needs one, but defines the contract late unless the new session leads the chain. If the owner prefers a single new session over a wider Session 1, Option B ordered before Session 2 is the next best choice.

On the other two questions in section 1.7 (engineering view only): Session 4 owns the recovery **logic** (`reconstruct_account_state` is already named in Runbook §3.4), the persistence session owns replay and integrity behaviour of its adapter, and end-to-end, journal-backed integration scenarios stay with the cross-session scenario work (`IX-OI-14`, `IX-OI-03`) unless the owner names an owner. As for the earliest dependent session: Session 4 is the earliest that **must** depend on the finalized interface. Session 2 may depend on its data types only (no behaviour, no I/O) if the interface is finalized before Session 2 is authorized. The Round 1 package §8 and the integration review disagree on whether Session 2 needs it, so the owner should say.

### 1.7 Owner response needed (historical template; **it was left unsigned and the owner's answer is recorded in §1.9 instead**)

Each line is a separate decision. Selecting one line does not select another. "To be named" means the owner may name it, and any new session still needs a governed Runbook amendment and its own authorization.

```
R1-D1 owner response            STATUS: NOT GIVEN / PENDING

1. Who defines the journal interface (the I/O-free contract in goldquant.core)?
   [ ] Session 1
   [ ] a new dedicated session (name and order to be given): __________
   [ ] Session 4
   [ ] other (state exactly): __________

2. Who implements the persistence adapter (goldquant.persistence, SQLite)?
   [ ] a dedicated persistence session ordered before Session 4 (name and order to be given): __________
   [ ] the same new session as in item 1
   [ ] Session 4
   [ ] not decided now
   [ ] other (state exactly): __________

3. Which session owns integration and recovery orchestration?
   [ ] Session 4 (recovery logic, reconstruct_account_state)
   [ ] the persistence session
   [ ] Phase 5 engine
   [ ] to be decided later
   [ ] other (state exactly): __________

4. What is the earliest session that may depend on the finalized interface?
   [ ] Session 2 (data types only)
   [ ] Session 3
   [ ] Session 4
   [ ] the persistence session
   [ ] other (state exactly): __________

Reading of the R1-D2 limit "Persistence implementation is not assigned to Session 4" (answer only if item 2 or 1 is Session 4):
   [ ] describes what R1-D2 itself decided, so it does not bar Session 4
   [ ] a standing exclusion of Session 4

Owner: ____________________    Date: ______________    (unsigned, no decision recorded)

This decides ownership only. It authorizes no implementation, creates no session by itself, does not authorize DEC-4-06, and closes no issue.
```

**Nothing in this section is a decision or approval.** Recording an owner selection would not close `S4-OI-05`, `IX-OI-05`, `IX-OI-06` or `OI-07`. Each closure would need its own verification under the issue register's method. R1-D6b part 4 depends on this decision, which is OPEN.

### 1.8 Dependency consequences (summary)

"Can be designed before R1-D1" means design text that rests only on approved decisions. "Cannot be finalized" means it needs the answer, or something that depends on it. No issue ID below is new, and none is closed.

| Session or area | Affected modules | Issue IDs | Can be designed before R1-D1 is resolved | Cannot be finalized before R1-D1 is resolved |
|---|---|---|---|---|
| Session 1 | `goldquant.core` (`models.py`, `exceptions.py`): `AuditEvent`, `LiquidationEvent`, `AccountingEntry`, `RiskSnapshot`, event-ID and run-ID fields | `OI-07`, `OI-08`, `IX-OI-01`, `IX-OI-02`, `IX-OI-06`, `IX-OI-16`, `AMB-10`, `AMB-13`, `S4-OI-16` | Domain primitives and the profile schema; domain semantics of `AccountingEntry` (R1-D6b part 1) | Whether Session 1 contains the interface; final shapes of the event-bearing models; the exceptions for integrity failures |
| Session 2 | `goldquant.core.accounting` | `S2-OI-05`, `S2-OI-06`, `AMB-09`, `OI-07` | All formulas (P4 equity, DEC-4-07 settlement) and I/O-free calculators | The posting and settlement return shape if it must map onto journal events (R1-D6b part 3); representation of the P-03 marker and the P-04 adjustment. The Round 1 package §8 and the integration review differ on whether it depends on R1-D1 |
| Session 3 | `goldquant.core.sizing`, `goldquant.core.triggers` | `S3-OI-12` | All sizing and trigger logic (the blueprint puts the journal out of scope) | The carrier for the stop-first audit flag, if it is to be journaled |
| Session 4 | `goldquant.core.risk` | `S4-OI-02`, `S4-OI-03`, `S4-OI-05`, `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `S4-OI-19`, `IX-OI-05`, `IX-OI-06` | State machine, thresholds, D1 ordering, P-08 reasons and recovery order as design text (blueprint "Designable now") | `process_ruin_liquidation` and `reconstruct_account_state` signatures; intent and result commit sequence; idempotency; fixtures for `TC-REC-001..006`, `TC-LIQ-009`, `TC-LIQ-010`, proposed `TC-DUR`; test file placement |
| Persistence (no session assigned) | `goldquant.persistence` (listed in the Architecture module table; no directory exists) | `S4-OI-05`, `IX-OI-05`, `IX-OI-06`, `AMB-09` | The requirements already approved (D7, OD-9, register §4A) as design notes | Any session assignment, Runbook entry, estimate, acceptance tests or implementation |
| Integration and Gate 4 | Cross-session scenarios; the audit review | `IX-OI-03`, `IX-OI-14`, `IX-OI-15`, `S5-OI-01`, `S5-OI-05` | Scenario design from approved rules, with stated inputs and no invented expected values | Who owns journal-backed integration scenarios; the total effort estimate; whether any additional session exists |
| Runbook and governance documents | Runbook §2, §3, §4; Contracts §3.8 C | `AMB-15`, `S4-OI-05` | Nothing is changed by this package | The dependency graph and order if a session is added; the §4 effort total; R1-D6b part 4 |

**What this decision does not decide.** The dispatch and receipt interface (`S4-OI-06`), the closure-orchestration owner (`IX-OI-03`), the concurrency rule (`S4-OI-12`), the exception hierarchy (`AMB-10`), the audit field list (`AMB-13`) and any event ID format. Each stays OPEN.

### 1.9 Owner decision recorded: R1-D1 APPROVED (ownership only)

**Provenance.** The Project Owner's explicit instruction in the working session of 30 November 2026, approving all four recommended answers. No transcript, signature, timestamp or external artifact is established or invented. This is an assistant-maintained record (R1-D7c). It matches the recommendation in §1.6 (Option A) but is recorded here as the owner's decision, not as the recommendation.

**Approved assignments**
1. **Journal interface definition: Session 1.** Defines the broker-independent interface, required operations and domain-facing boundary. Must not implement persistence.
2. **Persistence adapter implementation: a separate, explicitly scoped persistence session, after Session 3 and before Session 4.** Implements the SQLite-backed adapter behind the Session 1 interface, outside `goldquant.core`. Not assigned to Session 4.
3. **Integration and recovery orchestration: Session 4**, using the finalized interface and the adapter. Session 4 does not implement the persistence infrastructure.
4. **Earliest session permitted to depend on the finalized interface: Session 4**, for journal-dependent risk, liquidation and recovery integration. Earlier sessions may define domain-level contracts independently and must not depend on the persistence implementation. Session 2's domain-level accounting semantics may be designed independently. Journal mapping and persistence integration wait until the interface is finalized.

**Limits.** Ownership only. It does not authorize implementation, start the persistence session, authorize DEC-4-06, close any issue, or define any field, event ID, idempotency format, sequence rule, storage detail or signature. The persistence session has no name, number, scope list or estimate. No Session 5 scope is invented.

**Session 2 and IX-OI-05 (verified).** The Round 1 package §8 ("Session 2's I/O-free posting shape (S2-OI-05) depends on the model, not on D1") speaks to the domain-level posting shape (A). IX-OI-05 speaks to the journal requirement that Session 2's output feeds (B). The Session 2 blueprint keeps them apart ("posting to a journal is D7 and outside core ... How 'posting' is expressed without I/O ... is not specified"). So the evidence supports the approved boundary: Session 2 defines A without waiting for the interface, and B (mapping to journal operations, event types, identifiers and persistence behavior) waits for the finalized interface. The original package and integration-review texts are unedited, and this section is the dated clarification. See the record §2B.

**OPEN clarification.** The assignments do not say whether Session 2 may perform the journal mapping (R1-D6b part 3) once the interface is finalized, or whether that mapping falls to Session 4's integration (assignment 4 names Session 4 as the earliest session to depend on the interface). **[Update: answered for Session 2's outputs in §1.10: the persistence session performs the mapping.]** The §1.8 Session 2 row ("differ on whether it depends on R1-D1") is resolved only to this extent.

**R1-D2.** Its statement "Persistence implementation is **not** assigned to Session 4" recorded the scope of R1-D2 at that time. It is not a permanent bar on later ownership decisions. The earlier "interpretation point" in §1.2 is answered: reading (i). R1-D2 itself is not rewritten.

**Proposed Runbook amendment (NOT APPLIED; needs its own governed approval).** (a) §2 order and dependency graph: show a persistence session after Session 3 and before Session 4, with Session 1 defining the interface. (b) A §3 entry for the persistence session, with its objective, files, tests and estimate supplied by the owner or a later request. (c) §3.1 to name the journal interface in Session 1 scope, subject to R1-D6a. (d) §3.4 to state Session 4's integration and recovery role and that it does not implement persistence. (e) §4 effort table update. The R1-D2 order note stays as history. Until then the Runbook still shows four sessions.

**Issues.** `S4-OI-05`, `IX-OI-05` and `OI-07` stay OPEN: the interface, identifiers, mapping and Runbook amendment do not exist. `S4-OI-06`, `S4-OI-12`, `S4-OI-16`, `IX-OI-06` and `AMB-10` are not decided. Counts: open 104, resolved 4, reopened 0.

### 1.10 Mapping-ownership clarification (APPROVED, additional to §1.9) and the Runbook amendment

**Provenance.** The Project Owner's explicit approval in the working session of 30 November 2026. No transcript, signature, timestamp or external artifact is established or invented.

**Approved clarification (an addition, not a replacement of §1.9).** The separate persistence session owns mapping Session 2's accounting outputs to the finalized journal interface.

| Responsibility | Owner |
|---|---|
| Accounting semantics and posting shape | Session 2 |
| Broker-independent journal interface definition | Session 1 |
| Mapping Session 2 accounting outputs to journal operations | Separate persistence session |
| SQLite-backed persistence adapter | Separate persistence session |
| Integration and recovery orchestration | Session 4 |

The persistence session is after Session 3 and before Session 4. Session 2 may define domain-level semantics independently and must not finalize journal mapping or depend on persistence implementation before the Session 1 interface is finalized. The persistence session consumes the finalized interface and Session 2's approved domain-level output contract (which does not yet exist: `S2-OI-05`, `S2-OI-06`). This answers the OPEN clarification in §1.9 for Session 2's outputs only. Mapping of other sessions' outputs is not decided. The §1.8 Session 2 and persistence rows are historical.

**Issues.** `IX-OI-05`, `S4-OI-05` and `OI-07` stay OPEN (no interface, identifier or idempotency rule, field mapping, dispatch and receipt contract or persistence-session scope exists). Counts: open 104, resolved 4, reopened 0.

**[I-2 note, 30 November 2026: the persistence session maps approved Session 2 domain outputs (the settlement record and the posting output) and implements persistence; it does not redefine accounting semantics. Its scope, tests and estimate are still unspecified. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`.]**

**Runbook amendment status.**
- **Applied (ownership and ordering note only):** a dated note in Runbook §2 (after the R1-D2 note) records the responsibility split and the sequence Session 1, Session 2, Session 3, persistence session, Session 4, and says the persistence session's scope, functions, tests and estimate are pending separate specification. This follows the earlier R1-D2 and R1-D4 notes, which were also dated notes and not structural changes.
- **Prepared, NOT applied (needs a governed approval, because it changes the Runbook's structure and estimates):**
  1. §2 graph: add a node "Persistence session (unnamed, unnumbered)" with edges Session 1 to it, Session 2 to it, Session 3 to it, and it to Session 4; keep the original graph as history.
  2. §3: add an entry for the persistence session with objective "map Session 2 accounting outputs to the finalized Session 1 journal interface and implement the SQLite-backed adapter outside `goldquant.core`", and the fields **Planned source modules, Planned test modules, Scope, Acceptance criteria, Estimated effort: PENDING SEPARATE SPECIFICATION**.
  3. §3.1: add "defines the broker-independent journal interface; implements no persistence" to Session 1 scope, subject to R1-D6a.
  4. §3.2: add "posting shape and accounting semantics only; no journal mapping" to Session 2 scope.
  5. §3.4: add "owns risk, liquidation, integration and recovery orchestration using the completed journal boundary; does not implement persistence".
  6. §4: add a persistence-session row with hours and dependencies pending; the 23 to 33 hour total stays marked as excluding it until supplied.
- **Blocker:** items 1 to 6 would add a session and change estimates and acceptance, and no persistence-session scope, tests or estimate exists to enter. A scope specification and its approval are needed first. Nothing here invents them.

---

## 2. R1-D3a: Adverse bar evaluator ownership

**[Update, 30 November 2026: R1-D3a is APPROVED as A-1 for recording (Session 2 owns `calculate_adverse_bar_pnl`), with the M2 supplement `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`. The text below is the earlier preparation and is kept as history. R1-D3b is not decided.]**

### Source facts: the conflict
| Source | Assigns the evaluator to | Status |
|---|---|---|
| Frozen baseline `PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` line 482, under "Proposed Session 3 … (PROPOSED ONLY)": "Proposed Scope: Implements fixed $100 risk sizing function, volume step flooring, min-lot budget rejection, stop/target trigger evaluators, same-bar stop-first resolver, and adverse bar extreme evaluator." | Session 3 | Baseline, labelled proposed only |
| Baseline line 477 (Session 2 scope): "adverse fill pricing, spread accounting, fee/swap deduction, realized/unrealized P&L, balance, and equity tracking" | (names no adverse bar evaluator) | Baseline |
| Runbook §3.2: objective "adverse bar extreme valuation"; scope function `calculate_adverse_bar_pnl()`; acceptance `TC-ADV-001..006` | Session 2 | Draft |
| Traceability Matrix `REQ-011` (line 36): `calculate_adverse_bar_pnl`, tests `TC-ADV-001 .. 006`, "Session 2" | Session 2 | Draft |
| Contracts §4.1 (`goldquant.core.accounting`): `calculate_adverse_bar_pnl(position, bar, profile) -> Decimal` | Session 2 module | Draft |
| Math Specification Equation 6 (lines 94 to 95): defines the formula and says it is for evaluating worst-case intra-bar excursion against circuit breakers | None | Draft |
| D14 addendum A5: the Adverse Equity formula and its valuation basis | **None.** It is not evidence of session ownership | Frozen, approved |

**Neither assignment is owner-approved.** The Runbook, Matrix and Contracts are drafts, and the baseline's session scope is labelled proposed only.

### Options and what each would require
**Option 2: Session 2 owns it**
- Baseline line 482 would need a governed correction (the baseline and the D14 addendum are frozen, so this means a new addendum row or supplement, kind 3 "Supersedes", with owner-approved exact wording).
- The Runbook, RTM and Contracts already say Session 2, so they need no change. `TC-ADV-001..006` stay in Session 2 (32 tests).

**Option 3: Session 3 owns it**
- Baseline line 482 already matches, so the baseline needs no correction.
- The Runbook §3.2 and §3.3, RTM `REQ-011`, and Contracts §4.1 (the function would move out of the accounting interface) would all need amendment.
- Six tests move: if all of `TC-ADV-001..006` follow, Session 2 goes from 32 to 26 and Session 3 from 24 to 30.
- Under R1-D2, an independently designed Session 3 may not import Session 2. The adverse P&L arithmetic would be written in Session 3, separately from Session 2's floating-P&L code. Whether that duplication matters is not established.

### Consequences and dependencies
- R1-D3b depends on this only if Option 3 is chosen (`TC-ADV-003` would then sit among three candidate sessions).
- Neither option decides who aggregates Adverse Equity (see R1-D3b).

### Recommendation (engineering view, not a decision)
**Option 2 (Session 2).** Session 2 already owns adverse fill pricing, floating P&L and the P4 equity formulas, so one session keeps the P&L arithmetic together and avoids a Session 3 that would otherwise need Session 2's formulas. The support is draft documents, not an approved assignment.

### Unresolved
Whether an addendum or supplement is the route for correcting baseline line 482; the aggregation owner for Adverse Equity.

### Owner response needed
(not given) *"R1-D3a: the adverse bar extreme evaluator (`calculate_adverse_bar_pnl`) is owned by Session [2 / 3]. This decides ownership only; it edits no document."* A separate request would then authorize the governed correction for the chosen option.

---

## 3. R1-D3b: `TC-ADV-003`

### The test, exactly
Test Catalog, Category 10, line 164:
> `TC-ADV-003`: Circuit breaker evaluation timing: Ruin floor triggers intra-bar if $Low_{bid}$ causes adverse equity $\le \$8,000$, even if bar closes above $8,000. **[CORRECTED, Batch C: no longer blocked by U-15]** … It still needs numeric inputs that satisfy the P4 formulas.

Its neighbours: `TC-ADV-001` and `TC-ADV-002` test the adverse P&L value at `Low_bid` or `High_ask`; `TC-ADV-004` tests multi-position valuation; `TC-ADV-005` ("Adverse equity strictly ≤ Close equity") and `TC-ADV-006` ("Adverse Equity ≡ Balance" when flat) test the equity aggregate.

### Related source requirements
- `ARCHITECTURE.md` Rule 8 (line 106 to 109): floating equity "evaluated at adverse bar extremes", and "Intra-bar circuit breakers and ruin floor evaluations must never wait for bar close if an adverse extreme breaches a limit."
- `ARCHITECTURE.md` Rule 11 (line 112): Adverse Equity at or below $8,000 permanently marks the run `FAILED_RUIN_FLOOR`.
- Baseline §B (lines 257 to 258): "Intra-bar circuit breakers and ruin floor evaluations must evaluate worst-case equity across the bar".
- RTM `REQ-011` (valuation, Session 2, `TC-ADV-001..006`) and `REQ-014` (ruin floor, Session 4, `TC-RUIN-001..006`); the RTM reverse map also lists `TC-ADV-003` under `REQ-014`.

### Three different things in this test
| Part | What it is | Source for its owner |
|---|---|---|
| 1. Adverse valuation calculation | Worst-case P&L at `Low_bid` / `High_ask` | `calculate_adverse_bar_pnl` (Contracts §4.1, Runbook §3.2, `REQ-011`): Session 2 (see R1-D3a) |
| 2. Adverse Equity aggregation | Balance + provisional realized + adverse unrealized + signed swap − commission (D14 A5) | The Runbook §3.2 says Session 2's "Economic and adverse equity follow the approved P4 formulas", but **no function is named**, and `evaluate_risk_limits` receives `adverse_equity` as an input (Contracts §4.4). Aggregation owner is open (`S2-OI-05`, `S2-OI-11`) |
| 3. Intrabar ruin-trigger evaluation | Detect breach, trigger `RUIN_FLOOR_BREACH`, enter `FAILED_RUIN_FLOOR` | `evaluate_risk_limits` in `risk.py` (Contracts §4.4, `REQ-014`, Runbook §3.4): Session 4 |

### Current assignment and the test-count effect
Currently in Session 2 (Runbook §3.2 acceptance range `TC-ADV-001..006`).

| | Session 2 | Session 4 |
|---|---:|---:|
| Before moving `TC-ADV-003` | 32 | 30 |
| After moving `TC-ADV-003` | 31 | 31 |

Session 2 count: `TC-PRC` 8 + `TC-PNL` 10 + `TC-FEE` 8 (001 to 007 and 009) + `TC-ADV` 6. Session 4 count: `TC-RSK` 8 + `TC-RUIN` 6 + `TC-LIQ` 10 + `TC-REC` 6. Proposed tests are not counted. `TC-FEE-008` is blocked and outside the list. No test has been run.

### Options
- **Keep in Session 2.**
- **Move to Session 4.** Needs a Runbook and RTM amendment. Session 4 follows Session 2 and could use its valuation function.
- **Split** the test into a valuation/aggregation test and a trigger test. This creates new catalog items that are not approved.

### Recommendation
**None can be given unconditionally.** The one-line catalog description does not say which of these it asserts:
- (a) that adverse equity computed at `Low_bid` is at or below $8,000 (parts 1 and 2, Session 2 work);
- (b) that `evaluate_risk_limits` then triggers `RUIN_FLOOR_BREACH` and `FAILED_RUIN_FLOOR` on that input (part 3, Session 4 work);
- (c) both, end to end.

The wording "Circuit breaker evaluation timing … Ruin floor triggers intra-bar" favours (b) or (c). If (b) or (c), moving it to Session 4 is better supported; if (a), it stays in Session 2. The **exact missing clarification** is which of (a), (b) or (c) the test asserts, plus its numeric inputs, and who aggregates Adverse Equity.

### Unresolved
Reading (a), (b) or (c); numeric inputs; aggregation owner; interplay with R1-D3a if Session 3 were chosen there.

### Owner response needed
(not given) *"R1-D3b: `TC-ADV-003` asserts [(a) the adverse-equity value / (b) the intrabar ruin trigger / (c) both], and is assigned to Session [2 / 4]. This changes no catalog text."* Splitting the test would need a separate, explicit approval.

---

## 4. R1-D8 / A16: baseline ruin-floor wording

### Exact baseline text
**Lines 363 to 367** (§6.3, item 4):
```
4. **Ruin Floor Hard Stop ($8,000.00 USD)**:
   - If total equity drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.
   - Permanent transition to terminal state `FAILED_RUIN_FLOOR`.
   - Zero automated recovery, resumption, or counter-reset overrides.
   - Activates ADR-001 Forced Liquidation Policy.
```
**Line 381** (diagram): `Breach["Account Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"] --> StateLock["Set Account Status to FAILED_RUIN_FLOOR\nPermanent Lockout; No Resumption"]`, followed on **line 382** by `StateLock --> Prohibit["Unconditionally Prohibit All New Orders / Entries"]`.
**Line 386**: `ExecuteClose --> AuditSuccess["Generate Immutable Audit Record\nReason: RUIN_FLOOR_BREACH\nRecord Realized Equity (< $8,000)"]`
**Lines 448 to 453** (the test-plan list, item 6, "Risk Limits & ADR-001 Fault-Injection Tests"), line 449: `   - Equity drop to $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.`

### What the approved decisions establish
- **P-02 (Decision Register §2, approved):** *"I approve U-15 Option A: the ruin-floor trigger uses Adverse Equity as defined in the P4 accounting invariant."*
- **P-01 (approved):** the HWM updates from Economic Equity, and current drawdown compares the HWM with Adverse Equity.
- **`ARCHITECTURE.md` Rule 11 (line 112, applied):** "Adverse Equity reaching or falling below $8,000.00 USD permanently marks the run `FAILED_RUIN_FLOOR` and terminates new order generation immediately. Forced liquidation follows ADR-001."
- **D14 addendum §5:** A16 is deferred. "Until it is approved, the baseline lines still read as originally written … The approved policy is unchanged."

### Do the proposed edits change a rule or only align terminology?
**They align terminology.** The rule (the trigger uses Adverse Equity) is already approved (P-02) and applied in `ARCHITECTURE.md`. Replacing "total equity", "Account Equity" and "Equity" with "Adverse Equity" makes the baseline match it. Option S+ adds a clause that restates ADR-001 specification item 2 and baseline line 382; it adds no new rule, but it changes the emphasis of line 364.

### Three things that must not be conflated
| Concept | Source | Note |
|---|---|---|
| Entry blocking | ADR-001 specification item 2 (lines 41 to 42); baseline line 382 | Immediate and unconditional |
| Terminal run / account status `FAILED_RUIN_FLOOR` | Baseline line 365; ADR-001 item 1 (lines 37 to 39) | Permanent; no automatic resumption |
| Actual closure of positions | ADR-001 item 3 and §2.1 (lines 44 to 45, 54 to 73); baseline lines 383 to 391 | Only on confirmed full execution; otherwise `PENDING_EXECUTION` |

`TC-RUIN-003` (Test Catalog line 184) says "terminal state" means the `FAILED_RUIN_FLOOR` restriction is active and entries are blocked, and **not** that positions are closed. Replacement 3 uses "terminal `FAILED_RUIN_FLOOR`" in that same sense. A line 364 that said "activate ADR-001 Forced Liquidation Policy" would repeat line 367 and could be read as closure; Options S and S+ avoid that.

### Options
For **line 364**:
- **Option S (recommendation):** `If Adverse Equity (as defined in the P4 accounting invariant) drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.`
- **Option S+:** `If Adverse Equity (as defined in the P4 accounting invariant) drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH` and immediately block new entries.`
- **Option T (earlier longer text, not recommended):** the replacement in `PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` §1, which adds "A breach immediately blocks new entries and activates the `FAILED_RUIN_FLOOR` restriction." It calls the status a "restriction" while line 365 says "terminal state", and repeats lines 365 to 367.
- **Option U (no amendment):** leave A16 deferred. The D14 addendum §5 already tells readers to read lines 364, 381 and 449 together with the register.

For **lines 381 and 449** (same in S, S+ and T):
- Line 381: `Breach["Adverse Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"]`
- Line 449: `Adverse Equity at or below $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.`

### Line 386: a separate audit-field question, outside A16
Line 386 is on the post-closure audit node, and records "Realized Equity (< $8,000)". It is not the trigger. ADR-001 §3 requires different equity values in the audit record: item 3, "the floating equity at trigger time", and item 7, "Final account cash balance and resulting equity". Baseline §7.2 item 6 (line 400) says terminal equity will settle below $8,000. So three values are in play: Adverse Equity at trigger, floating equity at trigger, and post-liquidation realized equity. `PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` §4 already asks which equity value the record stores at trigger, and "Realized Equity" is not defined in the sources checked. **Changing line 386 is not a terminology alignment**; it needs the audit-field decision first. It is excluded from A16 here.

### Consequences and dependencies
- Applying A16 means a governed amendment (a new addendum row or supplement), because the baseline and the D14 addendum are frozen. That is a separate step after approval.
- The Tracker G2 row says G2 is not met only because A16 is deferred, and that whether G2 counts as met without A16 is the owner's call. Approving A16 does not change a gate by itself.
- This decision is independent of R1-D1, R1-D3a and R1-D3b.

### Recommendation (engineering view, not a decision)
**Option S** for line 364 with the line 381 and 449 replacements above: the smallest edit that aligns terminology without restating consequences that lines 365 to 367 and 382 already carry.

### Unresolved
Whether to name a document in "as defined in the P4 accounting invariant"; the line 386 audit-field question; the amendment route.

### Owner response needed
(not given) *"R1-D8: I approve A16 as [Option S / Option S+] for line 364, with the line 381 and line 449 replacements shown in section 4 of `docs/PHASE4_REMAINING_ROUND1_OWNER_DECISIONS.md`, and I authorize adding it to the addendum route you propose."* A different sentence would be needed to approve Option T, or to choose Option U.

**No A16 text is applied, and no A16 approval is recorded, by this document.**

---

## 5. D5 and `ARCHITECTURE.md` (for information, not an owner decision here)

R1-D5 (approved for recording) defers margin to Phase 11/12 without removing fields. No formal `ARCHITECTURE.md` amendment was made.

`ARCHITECTURE.md` mentions margin only once, at Rule 12 (line 113): "Contract specifications (contract size, tick size, tick value, margin requirement, minimum lot, lot step, swap rates, commission schedule) must originate from an **owner-exported broker profile** from Exness." That is a rule about where profile values come from. It does not require margin to be computed in Phase 4, so it is **not misleading** and no amendment is needed. If the owner nonetheless wants Architecture to say margin is deferred, the minimum governed amendment would be one added sentence to Rule 12, for example: *"Margin calculation is deferred to the broker-integration stage (Phase 11/12) under R1-D5."* This is proposed for review only and is not applied.
