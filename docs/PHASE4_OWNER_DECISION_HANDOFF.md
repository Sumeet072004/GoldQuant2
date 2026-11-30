# Phase 4 Owner Decision Handoff

**Date:** 30 November 2026. **DOCUMENTATION RECORD. NOT AN OWNER DECISION. NOT IMPLEMENTATION AUTHORIZATION. NO RECOMMENDATION BELOW IS APPROVED.**
G1 MET, G2 NOT MET (A16 deferred), G3 MET, G4 NOT MET, G5 NOT SATISFIED. **DEC-4-06 NOT AUTHORIZED.** No issue status was changed. Counts: **104 open, 4 resolved, 0 reopened.**

**Where recommendations come from.** Only from the verified Session 2 material: owner package (`PHASE4_SESSION2_OWNER_DECISION_PACKAGE.md`, "package"), technical review ("review") and evidence addendum ("addendum", the later view). Where the sources differ, both views are shown. **Where no source contains a recommendation, this document says "none in existing material" and does not draft one.** The owner either states the answer or asks for options to be drafted. "Closure" always means closable only after the register's own verification and a recorded documentation step; approval alone closes nothing.

## 1. Section A: verification result (summary; details in the final report)
- All 54 owner-decision IDs were found at their source definitions (Ambiguity Notes, Session 1 to 5 blueprints, integration review) and each asks for an owner definition or choice, matching the register.
- Four conflict records were checked against source passages. Two were imprecise in the earlier record and were corrected (S4-OI-01, AMB-06 wording; IX-OI-11 sharpened).
- The earlier record had errors; they are fixed in `PHASE4_CLOSURE_FIRST_PASS_RECORD.md` and listed in the final report.
- **Candidates for re-verification (no status changed):** `IX-OI-17` (R1-D5 already defers margin to Phase 11/12 with stated limits). Also `S3-OI-19` and `AMB-15` are partly answered by R1-D2, and `S4-OI-01` by R1-D4. The register kept them OPEN with reasons; the owner or reviewer may ask for a re-check.

## 2. The 54 decisions in 19 groups

| Type | Groups | Of the 54 |
|---|---:|---:|
| 1. Independent (approvable alone, no frozen amendment) | 10 | 36 issues |
| 2. Dependent on another decision | 6 | 16 issues |
| 3. Independent, but needs an amendment or supplement to approved/frozen material | 3 (one is Q9a, whose issue S3-OI-01 is a conflict issue, outside the 54) | 2 issues |
| 4. Cannot be decided until external evidence arrives | 0 | 0 |

36 + 16 + 2 = 54. **Independent decisions: 13** (10 type 1 plus 3 type 3). **Dependent decisions: 6.** Total decision groups: 19.
Type 4 is empty for the 54: every one can be decided without new evidence. Evidence gates other work (section 6).

---

## 3. Type 1: independent decisions (10 groups, 36 issues)

### I-1 Decimal context and numeric policy (package Q4)
**[30 November 2026: the numeric policy (items 1 to 6 and 8) is RECORDED as the proposed I-1 decision; the PRECISION VALUE IS NOT DECIDED. All five issues stay OPEN. See `docs/PHASE4_I1_DECIMAL_CONTEXT_DECISION_RECORD.md`. Item 4 (no global trap of Inexact or Rounded) differs from the package recommendation below. The text below is the earlier presentation.]**
- **Issues (5):** OI-05, OI-06, S2-OI-08, S3-OI-09, S4-OI-10.
- **Question:** (a) Which Decimal context do accounting and risk use (precision, traps, local or caller context)? (b) How is a floor applied to an inexact quotient and how are boundaries compared (divide or cross-multiply)? (c) Does core re-implement the canonical decimal grammar or leave parsing to the adapter?
- **Recommended:** Q4 option (a): explicit local context, owner-chosen precision, rounding and inexact conditions trapped. **The precision value is the owner's; none exists in the material.** Package gives inputs only (price at most 100000, scale at most 5; volume at most 200.00 in 0.01 steps; contract size a profile input). For (b) and (c): none in existing material.
- **Alternatives:** (b) local context, no trapping; (c) caller's context; (d) defer. Package: (c) makes results caller-dependent and breaks replay determinism; (b) allows silent rounding.
- **Affects:** all `goldquant.core` sessions; a shared helper (owner unspecified); determinism tests (proposals, not in catalog); `TC-DEC-010` depends on it.
- **Closure:** package says `OI-06` and `S2-OI-08` become closable. `S3-OI-09`, `S4-OI-10` and `OI-05` close only if the owner answers (b) and (c) explicitly. `S2-OI-09` (TC-DEC-010 inputs) stays open.
- **Amendment:** none (no protected file). **Depends on:** nothing. Groups D-1 and D-2 depend on it.

#### I-1 preparation for decision (30 November 2026; nothing approved)
**Can a precision value be established from approved bounds? No. No precision value is recommended.** What the sources do establish:
- **Necessary lower bound for exact multiplication, one position, USD account.** Eq. 5, 6 and 7 are products of a price difference, volume and contract size, with X = 1 for USD (Math Spec Eq. 5). Approved bounds: price at most 100000 with scale at most 5 (Contracts section 2 and baseline section 8), so a price or price difference has at most 11 significant digits; volume at most 200.00 in 0.01 steps (5 digits, scale 2); contract size 100 (3 digits, a profile input). The exact product has at most 11 + 5 + 3 = 19 significant digits. A context with precision below 19 could round a single-position P&L; this is a floor under which the arithmetic is unsafe, **not** a safe value. (Python's default context is 28; the owner has not approved any value.)
- **Why a safe value cannot be derived:**
  1. **Unbounded or unknown input scales:** tick value and tick size (E-01, `AMB-12`), swap rate and point (E-02, E-04), slippage scale (a D2 configuration value), commission rate (E-05) and the conversion rate X for any non-USD account (Q7) have no approved scale. Balance and equity have no approved upper bound, and the number of simultaneous positions is not bounded, so sums add digits by an unknown amount.
  2. **Division is inexact at every precision.** Drawdown (Eq. 14, at least 0.150), the sizing quotient (`S3-OI-09`), allocation ratios such as 0.01 of 0.03 lots (`S2-OI-15`) and any boundary comparison (`S4-OI-10`) produce non-terminating results. No precision makes them exact; boundary correctness depends on the comparison method, not on the digit count. Loss thresholds (200.00, 400.00) and the 8,000.00 floor are subtractions and comparisons, which stay exact.
  3. **The rounding policy is itself undecided:** DEC-4-07 approves `ROUND_HALF_EVEN` only for the single final settlement. The rounding mode for intermediate inexact results, and whether inexact or rounded conditions are trapped, are the open question.
- **Information the owner must supply or approve before a value can be recommended:** (a) an approved upper bound for account equity and a bound on simultaneous open positions; (b) the scales of tick value, swap rate and point, slippage and commission rate (evidence E-01, E-02, E-04, E-05, or an owner-stated constraint); (c) a decision on whether inexact results are trapped; (d) the comparison method for boundaries (divide versus cross-multiply, `S4-OI-10`) and the floor rule for inexact quotients (`S3-OI-09`); (e) a decision on whether core re-implements the canonical decimal grammar (`OI-05`).
- **What can be decided now without a precision value:** the structure of the rule (explicit local context, inexact and rounded conditions trapped, no reliance on the caller's context) and (d) and (e). The precision number can then be fixed later, once (a) and (b) exist, with 19 digits as a stated minimum for the known single-position products only.
- **Note for the owner:** all of this concerns arithmetic safety, not DEC-4-07. The final settlement quantization to USD 0.01 is unchanged.

### I-2 Trade split and settlement model (package Q2, Q3)
**[30 November 2026: APPROVED for recording; `AMB-03` RESOLVED; `S2-OI-02` and `S2-OI-05` stay OPEN (partly addressed). Counts now 103 open, 5 resolved, 0 reopened. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md`. The text below is the earlier presentation.]**
**[Clarification, 30 November 2026: the completed-trade settlement record is the settlement posting output; `AccountingEntry` is a separate journal-facing type derived from it; the fill record stays separate. No status changed. See `docs/PHASE4_I2_SETTLEMENT_MODEL_DECISION_RECORD.md` section 1A.]**
- **Issue (1):** AMB-03.
- **Question:** Is `Trade` split into a per-fill record and a completed-trade settlement record, with a dedicated settlement function in Session 2?
- **Recommended (package):** split; settlement function in `goldquant.core.accounting`; a pure balance step separate from the settlement. Names are the owner's.
- **Alternatives:** keep one `Trade` record; defer.
- **Consequences:** split is a governed Session 1 model addition (R1-D6a). One record that carries a per-fill quantized net invites summing rounded amounts, which DEC-4-07 forbids.
- **Affects:** Contracts 3.6 and 4.1, RTM REQ-07 and REQ-027, `TC-PNL-005..008`, proposed `TC-PCL`.
- **Closure:** `AMB-03` closable (package). `S2-OI-05`, `S2-OI-02` (specification gaps) stay open; the decision permits drafting them. **Amendment:** Contracts draft only. **Depends on:** nothing. D-1, D-3, D-5, D-6 depend on it.

### I-3 Assignment of `AccountingEntry` and `RiskSnapshot` (package Q1a/Q1b)
**[30 November 2026: `AccountingEntry` part APPROVED for recording (Session 2 defines; persistence session maps and persists); `RiskSnapshot` part left OPEN pending reconciliation with `RiskAssessment` (S4-OI-02). `OI-07` stays OPEN. See `docs/PHASE4_I3_ACCOUNTING_ENTRY_OWNERSHIP_DECISION_RECORD.md`. The text below is the earlier presentation.]**
- **Issue (1):** OI-07.
- **Question:** Are the Session 2 posting output and `AccountingEntry` separate types, and which session defines each?
- **Recommended, two views that differ:** *Review and addendum (later view):* separate types with a derivation; `AccountingEntry` is a core domain type defined by Session 2; persistence session maps and persists only; `RiskSnapshot` defined by Session 4. *Package:* `AccountingEntry` defined by the persistence session as the journal-side record; `RiskSnapshot` Session 4. The review rejects the package's persistence ownership as unsupported by R1-D6b parts 1 and 3 and R1-D1 section 2C. **The ownership of `AccountingEntry` is an inference from those approved texts, not a stated assignment.** `TC-REC-006` must not be relied on (addendum). `RiskSnapshot` has no approved decision and may duplicate `RiskAssessment` (S4-OI-02).
- **Alternatives:** `AccountingEntry` in Session 1 (host only, not define); defer. The package says the `RiskSnapshot` half can be deferred, but then `OI-07` stays open.
- **Affects:** Runbook 3.1 to 3.4 or Contracts 3.8 (non-frozen drafts, to record the assignment); persistence-session scope; Session 4 `S4-OI-02`. Hosting in Session 1 `models.py` or a producer module is a separate R1-D6a decision.
- **Closure:** `OI-07` closable after both assignments are approved and recorded in a non-frozen document. The Q1 decision defines no field, event ID, idempotency rule or storage detail.
- **Amendment:** none protected. **Depends on:** nothing for the principle; the settlement record shape needs I-2.

### I-4 Currency support and exception hierarchy (package Q7; AMB-10, AMB-16, IX-OI-01)
- **Issues (3):** AMB-10, AMB-16, IX-OI-01.
- **Question:** Which account currencies does Phase 4 support, which exception is raised otherwise, and where are exception types defined across sessions?
- **Recommended:** currency: Q7 option (a), USD only with identity factor, everything else (including `"UNKNOWN"`) fails closed with a named error (package; USD is confirmed for the Standard Demo account only). **Exception hierarchy and ownership: none in existing material.** The owner must supply names and base classes, or ask for a draft.
- **Alternatives (currency):** explicit rate input with source and freshness rule; support non-USD now (needs a rate source, supported list and freshness limit, none of which exist); defer.
- **Affects:** Session 1 `exceptions.py` and profile; Math Spec Eq. 5 to 9 (USD only); tests that non-USD fails closed (proposals).
- **Closure:** package: `S2-OI-12` (a specification gap, outside the 54) closable; **`AMB-10` and `AMB-16` stay open** until the hierarchy is defined. `IX-OI-01` needs the owner's answer on where later-session exceptions live.
- **Amendment:** none protected. **Depends on:** nothing.

### I-5 `TC-ADV-003` (package Q9b, R1-D3b)
- **Issue (1):** S2-OI-03.
- **Question:** What does `TC-ADV-003` assert and which session owns it?
- **Recommended (package):** the intra-bar ruin trigger, assigned to Session 4 (counts become Session 2 = 31, Session 4 = 31). Numeric inputs are still missing either way.
- **Alternatives:** keep in Session 2; split into two new tests (needs separate approval); defer.
- **Closure:** `S2-OI-03` closable (package). `S2-OI-10`, `S2-OI-11` stay open. **Amendment:** Runbook 3.2 and 3.4 and RTM (drafts). **Depends on:** nothing (package: Q9a only if Session 3 were chosen). It affects D-6 counts.

### I-6 Session order and dependency graph
- **Issues (2):** S3-OI-19, AMB-15.
- **Question:** (a) May Session 3 import Session 2 if it is not designed independently? (b) Is the extended dependency graph authoritative?
- **Recommended:** none in existing material. R1-D2 (approved for documentation recording) fixes the order Session 1, 2, 3, 4 and bars an independently designed Session 3 from importing Session 2; it does not answer (a).
- **Closure:** unknown; the register kept both OPEN after R1-D2 with that reason. **Amendment:** Runbook graph (draft). **Depends on:** nothing. Interacts with the IX-OI-11 conflict (section 5).

### I-7 Valuation and sizing inputs
- **Issues (6):** OI-01, S3-OI-04, S3-OI-05, S3-OI-17, S2-OI-13, S3-OI-18.
- **Questions:** OI-01: are volume bounds constants or profile values? S3-OI-04: does `entry_price` for sizing mean the raw quote, the modeled fill with slippage or a strategy price? S3-OI-05: how do the $10,000 reference equity and 1% risk relate to account equity, and who supplies them? S3-OI-17: is the dynamic tick-value requirement in scope? S2-OI-13 and S3-OI-18: what freshness limit and stale, duplicate or out-of-order tick rule applies to valuation and trigger ticks (the 60-second limit covers the period-opening snapshot only)?
- **Recommended:** OI-01: profile values, because Architecture Rule 13 forbids hardcoded lot limits (the issue text itself cites it; the actual values await E-02). Others: **none in existing material.**
- **Alternatives:** OI-01 constants as in the Runbook and catalog. S3-OI-04 as listed above. S3-OI-17: in scope or deferred to paper/live (the register's safe-deferral list is assistant-maintained, not an owner decision).
- **Closure:** each closes on its own explicit answer plus a documentation record; no group-level shortcut. `TC-SIZ-004` stays BLOCKED by E-01.
- **Amendment:** none protected. **Depends on:** nothing.

### I-8 Trigger, evaluation and state semantics
- **Issues (7):** S3-OI-13, S3-OI-14, S3-OI-15, S3-OI-20, IX-OI-07, S4-OI-08, S4-OI-17.
- **Questions:** S3-OI-13: behavior for missing, equal, wrong-side or already-breached levels. S3-OI-14: are stop-limit and pending entry orders in scope? S3-OI-15: execution price for a fired stop or target (gaps, bar-only data; baseline 6.1 and 6.2 answer part). S3-OI-20: may sizing, entries and triggers run under close-only, `FAILED_RUIN_FLOOR` or `PENDING_EXECUTION`? IX-OI-07: which bar rule governs when several apply to one bar? S4-OI-08: evaluation order inside one market event. S4-OI-17: equity basis for a force-closed trade whose settlement is unposted (P-03).
- **Recommended:** none in existing material for any of the seven. Approved principles available to the owner: fail-closed behavior, no silent defaults (R1-D6a), P-03 (no zero or invented swap), baseline 6.2 same-bar rule.
- **Closure:** each on its own answer plus a record. **Amendment:** none protected (S3-OI-15 interacts with baseline 6.1/6.2, which are read-only). **Depends on:** nothing formally; S4-OI-17 should be answered with the Q6 settlement-status representation in mind (D-1 area).

### I-9 Scope boundaries: margin and Session 5
- **Issues (5):** IX-OI-17, S5-OI-01, S5-OI-02, S5-OI-03, S5-OI-04.
- **Questions:** IX-OI-17: are margin fields in Phase 4 scope? S5-OI-01: define or reject "Session 5". S5-OI-02: define the Gate 4 audit. S5-OI-03: its failure path. S5-OI-04: does any Phase 5 item belong to a Phase 4 session?
- **Recommended:** IX-OI-17: **R1-D5 already approved deferral to Phase 11/12** with limits (no margin formula or default invented; fields not removed). The remaining step is for the register owner to decide whether R1-D5 satisfies the issue (re-verification). S5: none in existing material. Note `TC-REG-001..004` are proposed and unapproved.
- **Closure:** IX-OI-17 is a re-verification candidate; S5-OI-05 (not in the 54) depends on S5-OI-01. **Amendment:** a scope amendment through the D5 route for Architecture is a separate request (R1-D5 limits). **Depends on:** nothing.

### I-10 Gate and documentation governance
- **Issues (5):** AMB-01, AMB-02, AMB-04, AMB-05, AMB-14.
- **Questions:** AMB-01: which evidence list defines G4 (the Tracker, the Closure Register and the Acceptance Gate give three). AMB-02: rename one of the two sets of E-xx IDs? AMB-04: final ruin-floor state names and transition wording. AMB-05: is a provenance record wanted for conversation-approved decisions, and in what form? AMB-14: what status do the engineering drafts need before DEC-4-06 can be considered?
- **Recommended:** none in existing material. Caution (addendum): do not read any Session 2 answer as acceptance of the Tracker's G4 fail-closed scoping; R1-D7a left that scoping unaccepted.
- **Closure:** AMB-02 and AMB-04 need the owner's naming; AMB-01 closes only with a chosen list. **Amendment:** documents only (non-frozen). **Depends on:** nothing. AMB-05 bears on how every "conversation-approved" row in the Decision Register is treated.

---

## 4. Type 3: independent, but requiring an explicit amendment or supplement (3 groups)

### A-1 Adverse bar evaluator ownership (package Q9a, R1-D3a)
**[30 November 2026: APPROVED for recording; see `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A1.md`. The text below is the earlier presentation.]**
- **Issues:** `S3-OI-01` (a conflict issue, so not in the 54). Related: S2-OI-03 (I-5) unaffected.
- **Question:** Does Session 2 or Session 3 own `calculate_adverse_bar_pnl`?
- **Recommended (package, review and addendum agree):** Option A, Session 2. Basis: Runbook 3.2/3.3, Contracts 4.1, RTM REQ-011, baseline line 477, R1-D2 ordering (Session 2 precedes Session 3 and owns Eq. 13). **Inference vs approval:** no approved decision assigns it; support is drafts plus approved ordering; baseline lines 482 and 443 say Session 3.
- **Alternatives:** Session 3 (Session 2 would take adverse P&L as a supplied value, splitting Eq. 13; Runbook, Contracts and RTM would change; Session 2 = 26, Session 3 = 30 tests); separate shared component (needs an owner no source defines); defer (the Session 2 contract cannot be final).
- **Required governance (not yet done):** baseline lines 482 **and 443** need a governed record. The addendum's weighting: route **M2**, a supplement row (the route D14 Option A describes); M1 (decision record with a precedence note) only if the owner states baseline section 10 is non-governing. The baseline and D14 addendum stay unedited either way. The Round 1 package named line 482 only; line 443 is the owner's to confirm.
- **Closure:** after approval and the governance record, `S3-OI-01` is closable **for the valuation only**; its "and its tests" part also needs I-5 (or an owner statement that it closes for the valuation only). **Depends on:** nothing.

### A-2 DEC-4-02 scope for Session 2 (package Q11c)
**[30 November 2026: APPROVED for recording as Option B, kind 3; see `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN_M2_SUPPLEMENT_A2.md`. `S2-OI-16` stays OPEN. The text below is the earlier presentation.]**
- **Issue (1):** S2-OI-16.
- **Question:** What does DEC-4-02 block for Session 2? The baseline row (line 498) says "YES (Blocks fee accounting in Session 2)".
- **Recommended, two views that differ:** *Review and addendum:* Option B, a narrow governed clarification that DEC-4-02 blocks only the unresolved fee behavior (non-zero or non-Standard-Demo values, commission-bearing-fill identification, entry/exit legs), status unchanged; or Option D, a recorded owner confirmation of the Standard Demo target (the baseline's own stated alternative). The literal baseline wording stands until a governed route exists. *Package:* option (i), DEC-4-02 treated as satisfied for Session 2; the review objects that this reads as a status change and the package itself calls it a genuine owner call. **Already approved:** P-07 item 4 (non-zero commission fails closed; only the Standard Demo zero observation used until evidence), OD-1, P4, DEC-4-07. **Not approved:** changing the baseline's "blocks" label.
- **Required wording condition (addendum):** the decision must state that it fixes Session 2 fee scope only and is not acceptance of the G4 fail-closed scoping.
- **Alternatives:** A (DEC-4-02 blocks all fee accounting; contradicts P-07 item 4 and over-blocks); C (defer all fee accounting).
- **Amendment:** Option B needs a supplement row for baseline line 498 (kind 2 if stale given P-07 item 4, kind 3 if a substantive narrowing; the owner chooses). Option D alone leaves the cell reading "YES", so the owner must also say whether the blocker flips. A Runbook graph-edge note is also needed (graph already marked incomplete).
- **Closure:** `S2-OI-16` closable after the decision and its record. E-05 stays outstanding. **Depends on:** nothing.

### A-3 A16 ruin-floor wording (AMB-11)
- **Issue (1):** AMB-11.
- **Question:** Approve replacement wording for baseline lines 364, 381 and 449 ("total equity", "Account Equity", "Equity") so they say Adverse Equity.
- **Recommended:** none drafted. D14 addendum section 5 states A16 is deferred by the owner and no replacement text exists. The approved policy is unchanged (P-02, U-15), and the approved Architecture amendment already says Adverse Equity.
- **Consequence:** G2 stays NOT MET until A16 is applied or the owner decides otherwise; approving wording does not apply it.
- **Amendment:** a supplement or addendum row (the D14 addendum is protected). **Depends on:** nothing. Closure only after the row is approved and recorded.

---

## 5. Type 2: dependent decisions (6 groups, 16 issues)

### D-1 Remainder rule for non-terminating allocations (package Q5)
- **Issue:** S2-OI-15. **Depends on I-1 and I-2.**
- **Question:** How are allocations of commission and swap kept equal to the trade totals for ratios such as 0.01 of 0.03 lots?
- **Recommended (package):** compute at the I-1 context and give the residue to the final closing allocation in per-position sequence order. **Alternatives:** exact rationals (conflicts with "Decimal everywhere"); defer allocation until full close (removes `TC-PCL-003`'s reporting). Settlement posts from totals, so allocation affects attribution only.
- **Closure:** `S2-OI-15` closable; `S2-OI-02`, `S2-OI-10` stay open. **Amendment:** none.

### D-2 Persisted and reported equity precision (package Q8)
- **Issue:** AMB-09. **Depends on I-1.**
- **Question:** Is equity quantized for persistence or reporting? Math Spec Eq. 12 says no approval exists.
- **Recommended (package):** full precision in the domain, lossless storage, rounding only for display. **Alternative:** quantize at the persistence boundary (breaks replay determinism and extends DEC-4-07 beyond the net settlement); defer to the persistence session.
- **Closure:** `AMB-09` closable; `TC-REC-005` inputs, `OI-05`, `S4-OI-05` stay open. **Amendment:** none.

### D-3 Session 1 acceptance with deferred fields
- **Issue:** IX-OI-16. **Depends on I-2 and I-3** (hosting of new shared dataclasses under R1-D6a).
- **Question:** May Session 1 be accepted while `Position`, `Trade`, `Account` field needs (remaining volume, provisional realized P&L, accrued swap and commission) are unresolved?
- **Recommended:** none in existing material. R1-D6a (additive, governed, no silent defaults) is the approved frame. **Amendment:** none protected.

### D-4 Journal interface, identifiers and persistence scope
- **Issues (3):** S4-OI-05, IX-OI-05, IX-OI-06. **Depends on I-3, plus the unapplied Runbook structural amendment for the persistence session (remaining-decisions file, lines 231 to 240), which in turn needs a scope specification and approval that do not exist.**
- **Question:** Who defines the journal interface across sessions, and who owns event ID, sequence and run ID rules (P-07, OD-10)?
- **Recommended:** none in existing material beyond approved R1-D1 and R1-D6b (Session 1 owns the interface; persistence session maps and implements, after Session 3 and before Session 4). No interface, identifier rule, mapping, dispatch contract or persistence-session scope exists, so the group cannot close.
- **Closure:** the owner's decision permits drafting only. S4-OI-16 (run ID in core, a specification gap) belongs with it. **Amendment:** Runbook structure (draft, governed).

### D-5 Cross-session component ownership
- **Issues (4):** IX-OI-03 (closure orchestration), S4-OI-12 (live account state and concurrency), IX-OI-12 (shared time and calendar helper), S4-OI-15 (path for U-03 (iv) owner authorization into core). **Depends on I-2 (settlement and balance step shape) and D-4.**
- **Recommended:** none in existing material. Session 4 is named by R1-D1 as owner of integration and recovery orchestration, which bears on IX-OI-03 but does not answer it. **Amendment:** Runbook (draft).

### D-6 Session 2 acceptance list, test inventory and test placement
- **Issues (6):** S2-OI-01, S2-OI-04, IX-OI-15, AMB-08, S4-OI-19, IX-OI-14. **Depends on I-2 (11a needs Q3), A-1, I-5 and A-2** (the final list depends on Q9a and Q9b).
- **Questions:** 11a: assign `TC-DEC-008..010`? 11b: Session 2 covers the modeled execution path only? AMB-08: authoritative test count (119 or 138) and approval of the 19 proposed additions. IX-OI-15: owners for eight tests outside every acceptance list. S4-OI-19: file placement for liquidation and recovery tests. IX-OI-14: who owns cross-session scenario tests.
- **Recommended (package):** 11a assign `TC-DEC-008/009` now, `TC-DEC-010` after its inputs exist (S2-OI-09); 11b modeled path only, U-12 fields later (evidence deferred to Phase 11/12). Session 2 tests stay domain accounting only; journal, recovery, `TC-REG`, `TC-SNP`, `TC-RST` stay out. Others: none in existing material; the `TC-DUR` split between persistence session and Session 4 is undecided (review 5.7).
- **Closure:** `S2-OI-01` (11a) and `S2-OI-04` (if 11b assigns both paths) closable per the package; the rest need their own answers. `S2-OI-09`, `S2-OI-10` stay open. **Amendment:** Runbook acceptance lists and RTM (drafts).

---

## 6. Work gated by external evidence (not in the 54)
No owner decision among the 54 waits for evidence. These do:
- `AMB-07` (E-04), `AMB-12` (E-01, E-02), `S3-OI-16` (E-02, E-06), `IX-OI-13` (E-02): external evidence issues.
- `AMB-06`: the schedule conflict needs E-04 before the owner can choose authoritative values.
- Package Q10 (`accrue_daily_swap` signature and schedule model, `S2-OI-02`): recommended to defer until E-02 and E-04.
- `TC-SIZ-004` (E-01), `TC-FEE-008` (E-04), commission-bearing fills (E-05) stay blocked.
Evidence requests are in `PHASE4_CLOSURE_FIRST_PASS_RECORD.md` section 6; none can be collected without MT5 or broker access.

## 7. Suggested order for the owner
1. **A-1** and **A-2** (either order; each one sentence plus a route choice), and **I-3** and **I-1**. These four unblock the most.
2. **I-2**, then **D-1**, **D-2**, **I-5**.
3. **I-4**, **I-6**, **I-7**, **I-8**, **I-9**, **I-10** (independent; any order).
4. **D-4**, **D-5**, **D-3**, **D-6** after their prerequisites. A-3 (A16) whenever the owner chooses.
Nothing here authorizes implementation; DEC-4-06 stays NOT AUTHORIZED.

## 8. Counts
| Category | Count |
|---|---:|
| Open issues | 104 |
| Resolved issues | 4 |
| Reopened issues | 0 |

## 9. Status after the closure sprint (30 November 2026)
Recorded and closing issues under the standing authorization (see `docs/PHASE4_CLOSURE_SPRINT_RECORD.md`): D-1 (`S2-OI-15`), D-2 (`AMB-09`), D-3 (`IX-OI-16`), I-5 (`S2-OI-03`, with `S3-OI-01`), I-6 (`S3-OI-19`, `AMB-15`), I-9 margin (`IX-OI-17`) and Session 5 (`S5-OI-01`; `S5-OI-02` to `S5-OI-04` stay open), the test-ownership part of D-6 (`S2-OI-01`, `IX-OI-15`), A-2 (`S2-OI-16`), and the part of I-10 already decided by R1-D7b and R1-D7c (`AMB-02`, `AMB-05`). **Still open in their groups:** I-10 (`AMB-01`, `AMB-04`, `AMB-14`), A-3 (`AMB-11`), D-4 (`S4-OI-05`, `IX-OI-05`, `IX-OI-06`), D-5, D-6 (`S2-OI-04`, `AMB-08`, `S4-OI-19`, `IX-OI-14`), I-1, I-3 (`OI-07`), I-4, I-7, I-8, and I-2's specification gaps. Counts: **89 open, 19 resolved, 0 reopened.**

## 10. Update, 1 December 2026
Group I-10 now has `AMB-01`, `AMB-02`, `AMB-05` and `AMB-14` resolved; `AMB-04` remains open. Counts: **87 open, 21 resolved, 0 reopened.**

## 11. Update, 1 December 2026 (validation and numerical bounds)
The four closures (`AMB-15`, `IX-OI-15`, `IX-OI-16`, `S5-OI-01`) were validated and retained. For I-1, the numerical-bounds table is in `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 7.2. The owner decisions that unblock a precision recommendation are the account-equity ceiling, the maximum concurrent positions, and the slippage configuration values; tick value, swap and non-zero commission need E-01, E-02, E-04 and E-05. **[Superseded in part: see section 12. The equity ceiling and position cap are unresolved, and no value is recommended.]** Counts: **87 open, 21 resolved, 0 reopened.**

## 12. Recommendations (1 December 2026; revised)
In `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 8: R-1 (numerical safety ceiling) and R-2 (maximum concurrent positions) are **UNRESOLVED**; the earlier 10^12 and 20 figures were withdrawn and nothing replaces them. R-3 (slippage policy, no numerical maximum or default, D2 and P-16 preserved) is **APPROVED** (Decision Register R3-D1). The 34-digit precision is **not finalized**. The E-01/E-02/E-04 checklist is unchanged. Precision cannot be decided until the input bounds and evidence exist. Counts: **87 open, 21 resolved, 0 reopened.**
