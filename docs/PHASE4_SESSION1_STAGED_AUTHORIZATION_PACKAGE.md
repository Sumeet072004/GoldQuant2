# Phase 4 Dependency Graph and Session 1 Staged-Authorization Package (Batch F, corrected in Batch G)

**Date:** 30 November 2026. **Status:** PREPARATION ONLY. **This document is not an implementation authorization, not owner acceptance, and not a request that DEC-4-06 be granted now.** No source, test or environment change is made or implied. **DEC-4-06 remains NOT AUTHORIZED.** No gate is changed by this document.

It replaces nothing: the Runbook graph is kept as the original draft, and adopting this graph as authoritative is an owner decision (AMB-15).

## 1. Current gate state (unchanged)

| Gate | Status | Remaining |
|---|---|---|
| G1 (P-01 to P-10 approved) | MET (approvals recorded; see AMB-05 for provenance) | none |
| G2 (governance applied) | NOT MET | A16 (P-11) |
| G3 (Phase 3B gate) | MET (owner acceptance, 30 November 2026) | none |
| G4 (evidence or approved fail-closed scoping) | NOT MET | E-01 to E-06, or owner-approved scoping; the definition is ambiguous (AMB-01) **[1 December 2026: the AMB-01 ambiguity is resolved; the existing G4 criterion is the Tracker Condition (E-01, E-02, E-04 received, or written acceptance of fail-closed schema fields). G4 stays NOT MET.]** |
| G5 (final consistency recheck) | NOT SATISFIED (an earlier limited documentation check is historical; a final recheck of the current document set remains) | after G2 |
| DEC-4-06 | NOT AUTHORIZED | only after G1 to G5 and an explicit owner sentence |

## 2. Dependency graph (extended, not exhaustive)

Legend: **APPROVED** = owner decision recorded in the register (several approvals have no signed artifact, AMB-05). **OPEN** = owner decision or evidence outstanding. **MET / NOT MET / NOT SATISFIED** = gate status as recorded in the tracker. **PREPARED** = a documentation draft exists and is not owner-accepted. Nothing below is implemented.

**Decisions drawn:** DEC-4-07, U-14, U-15, U-05, ADR-001 with D1, D8-B and OD-9, P-16, D10, P-09, P-03, P-04, P-06, P-07, D3, OD-1, OD-2, OD-3, and A16 (open). **Evidence drawn:** E-01 to E-07. **Not drawn** (so the graph is not claimed to be complete): U-01, U-03, U-04 details beyond P-07, U-08 and U-08a to U-08c beyond P-06, U-12, U-13, D2, D5, D7, D11 A1 to A5, D12, D14, D15, OD-4 to OD-11, P-08, P-10 and P-12 to P-15. A dependency that is not drawn is not thereby absent.

```mermaid
flowchart TD
    subgraph Gates["Gates"]
        G1["G1 MET: P-01..P-10"]
        G2["G2 NOT MET: needs A16 (P-11)"]
        G3["G3 MET: Phase 3B run accepted 2026-11-30"]
        G4["G4 NOT MET: evidence or approved fail-closed scoping (definition ambiguous, AMB-01)"]
        G5["G5 NOT SATISFIED: final recheck of the current document set, after G2"]
        DEC406["DEC-4-06 NOT AUTHORIZED: explicit owner sentence, only after G1..G5"]
        G1 --> G5
        G2 --> G5
        G3 --> G5
        G4 --> G5
        G5 --> DEC406
    end

    subgraph Decisions["Decisions used by the sessions"]
        DEC407["DEC-4-07 APPROVED: ROUND_HALF_EVEN, one net settlement"]
        U14["U-14 APPROVED: HWM from Economic Equity, drawdown from Adverse Equity"]
        U15["U-15 APPROVED: ruin floor on Adverse Equity"]
        U05["U-05 APPROVED: 60 s snapshot age, explicit config, no default"]
        ADR["ADR-001, D1, D8-B, OD-9 APPROVED"]
        P16["P-16 APPROVED: versioned slippage config, fail closed"]
        D10["D10 APPROVED: zoneinfo and pinned tzdata prerequisite"]
        P09["P-09 APPROVED: core, persistence, adapters layout (B1.1 applied)"]
        P03["P-03 APPROVED: forced-closure swap marker, settlement unposted until A7"]
        P04["P-04 APPROVED: A7 correction posts a visible difference"]
        P06["P-06 APPROVED: LIQUIDATED_SIMULATED counts as closed in backtest"]
        P07["P-07 APPROVED: deterministic IDs, exact remaining volume, partial-close rules"]
        D3["D3 APPROVED: reset and clearing rules"]
        OD1["OD-1 APPROVED: commission accrues at the fill"]
        OD2["OD-2 APPROVED: close-only restriction"]
        OD3["OD-3 APPROVED: period loss = max(0, E_open - Adverse Equity)"]
        A16["A16 OPEN: baseline wording for the ruin trigger"]
        A16 --> G2
    end

    subgraph Evidence["External evidence"]
        E01["E-01 tick size and value: missing"]
        E02["E-02 MT5 dump: missing"]
        E03["E-03 symbol string and case: missing"]
        E04["E-04 swap schedule: missing"]
        E05["E-05 commission legs: only zero-commission demo observation"]
        E06["E-06 freeze level: missing"]
        E07["E-07 environment: VERIFIED"]
        E01 --> G4
        E02 --> G4
        E03 --> G4
        E04 --> G4
        E05 --> G4
        E06 --> G4
        E07 -.->|verified and named in one G4 wording only| G4
    end

    subgraph Env["Environment"]
        ENVDOC["Phase 4 environment document: PREPARED draft, interpreter not selected"]
        INTERP["Interpreter choice: .venv or system Python (OPEN)"]
        D10 --> ENVDOC
        E07 -.->|facts on record| ENVDOC
        ENVDOC --> INTERP
    end

    subgraph Prep["Documentation preparation"]
        SWEEP["Status sweep: PREPARED"]
        AMB["Ambiguity notes: PREPARED"]
        FIX["Fixture sheet: PREPARED"]
        PKG["This package: PREPARED"]
    end

    subgraph Code["Implementation sessions (all blocked by DEC-4-06)"]
        S1["Session 1: models, exceptions, BrokerProfile schema"]
        S2["Session 2: accounting engine"]
        S3["Session 3: sizing and triggers"]
        S4["Session 4: risk, liquidation, journal, recovery"]
        GATE4["Phase 4 test gate review"]
        S1 --> S2
        S1 --> S3
        S2 --> S4
        S3 --> S4
        S4 --> GATE4
    end

    DEC406 --> S1
    P09 --> S1
    P07 --> S1
    INTERP --> S1
    AMB10["Core exception hierarchy: OPEN (AMB-10)"] --> S1
    AMB16["Currency error type: OPEN (AMB-16)"] --> S1
    AMB03["Trade record split: OPEN (AMB-03)"] --> S1
    E01 -.->|schema field only| S1
    E02 -.->|schema field only| S1
    E03 -.->|symbol matching at the adapter boundary| S1

    DEC407 --> S2
    OD1 --> S2
    P07 --> S2
    P04 --> S2
    E02 -.->|Point, digits| S2
    E04 -.->|swap schedule, conditional| S2
    E05 -.->|non-zero commission only| S2
    E01 -.->|price grid, tick valuation| S3
    E06 -.->|freeze-level validation| S4

    U14 --> S4
    U15 --> S4
    U05 --> S4
    ADR --> S4
    P16 --> S4
    P03 --> S4
    P06 --> S4
    D3 --> S4
    OD2 --> S4
    OD3 --> S4
    A16 -.->|baseline wording| S4
    AMB04["State naming: OPEN (AMB-04)"] --> S4
    AMB09["Equity persistence precision: OPEN (AMB-09)"] --> S4
    AMB13["Audit-record fields: OPEN (AMB-13)"] --> S4
    G3 --> GATE4
```

How to read the dotted edges: a dotted edge means the session can be written with that value as a schema input or failing closed, but the feature that uses the value cannot be validated until the evidence exists (tracker, "Features that stay blocked or fail closed"). It is not an approved scoping decision. The G4 scoping sentence is still not given. Edges from the environment nodes to Session 1 reflect that tests cannot run without an interpreter that has tzdata and pytest; they are not a decision about which interpreter.

**Syntax validation:** no Mermaid renderer is installed on this machine (no `mmdc` and no mermaid package were found), and none was installed. A structural check by script (balanced subgraphs, unique node IDs, every edge endpoint defined, no semicolons, balanced quotes) found no errors in 47 nodes and 55 edges. Four documentation nodes (SWEEP, AMB, FIX, PKG) have no edges by design. This is not a render, so rendering is unverified.

## 3. Dependency classification

| Item | Class |
|---|---|
| Domain model design, exception design, formulas, fixture sheet, environment draft | Ready for independent documentation work (done in this batch where marked) |
| Session 1 code and tests | Blocked by DEC-4-06; also by the interpreter choice for running tests (environment); and by AMB-03 and AMB-10 for exact content |
| Price-grid validation, tick-based valuation | Blocked by E-01 |
| Swap accrual | Blocked by E-02 (Point) and E-04 |
| Non-zero commission | Blocked by E-05 |
| Digits and freeze-level validation | Blocked by E-02 and E-06 |
| Ruin-floor wording in the baseline | Blocked by owner decision A16 |
| Risk tests needing numbers | Blocked by owner-approved numeric inputs |
| `TC-LIQ-007` | Blocked by owner inputs |
| Non-UTC reset behaviour | Blocked by the environment (tzdata in the chosen interpreter) |
| Any session | Blocked by DEC-4-06 |

## 4. What can be prepared now, and what cannot

**Can be prepared without any owner decision (documentation only):** the artifacts of this batch; a reconciliation of the Contracts against the fixture sheet; an exception-hierarchy proposal for owner review.

**Cannot be prepared without an owner decision:** anything that selects an interpreter, an exception hierarchy, a G4 scoping, the A16 text, the state names, the equity persistence precision, the audit-record field list, or that fills a missing numeric input.

**Never prepared before DEC-4-06:** source files, test files, package installs. This package contains no code.

## 5. Session 1 scope on record (from the Runbook, section 3.1; unchanged)

- Planned modules: `src/goldquant/core/__init__.py`, `exceptions.py`, `models.py`. Planned tests: `tests/unit/core/test_models.py`, `test_broker_profile.py`.
- Scope: dataclasses `Tick`, `Bar`, `Order`, `Position`, `Trade`, `Account`, `BrokerProfile`, `ExecutionPrice`, `LiquidationEvent`, `AuditEvent`. Invariants: price bounds (0, 100000], volume bounds [0.01, 200.00], step 0.01, immutability, Standard Library only.
- Tick size, tick value and point are schema-only inputs, never hardcoded (register U-10.9). Acceptance in the Runbook: `TC-MOD-001..010`, `TC-PRF-001..008`, `TC-DEC-001..007` pass 100%, with `TC-PRF-001`, `006`, `007` conditional on evidence.
- The tracker records the option of authorizing Session 1 before Sessions 2 to 4 ("Likely partial-start option for your consideration (not a recommendation to authorize anything now)").

## 6. Preconditions the Runbook and tracker place before any session

1. G1 to G5 as in section 1 (G2, G4 and G5 are not satisfied).
2. An explicit DEC-4-06 sentence from the owner.
3. An interpreter that can run the work (environment draft, open).
4. The module layout approved in P-09 and applied to `ARCHITECTURE.md` (B1.1), with "no module created".
5. Resolution, or an explicit owner-accepted deferral, of AMB-03 and AMB-10, because they change what Session 1 contains. This is a recommendation, not an existing rule.

## 7. Candidate wording for a future owner decision (NOT GIVEN, NOT APPROVED)

The owner may use, amend or ignore these. Nothing here takes effect unless the owner writes it in their own message at a later time. The two forms are alternatives.

- **Per-session form:** *"I authorize Phase 4 Session 1 only (domain models, exceptions and BrokerProfile schema, as in Runbook 3.1), in the interpreter I name, with no broker values hardcoded, no edits to frozen files, and nothing more. DEC-4-06 for Sessions 2 to 4 is not given."*
- **Whole-phase form:** the single "DEC-4-06" sentence the tracker describes as "a separate, final sentence from you after G1 to G5".

Before either could be considered, the gates in section 1 would need to be met or explicitly accepted by the owner. This package records that they are not.

## 8. Not done here

No gate, decision or approval was created or changed. A16 was not applied. No evidence was acquired. The environment was not changed. Nothing was run.
