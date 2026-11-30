# Phase 4 Outstanding Items: Owner Package (Batch E)

**Date:** 30 November 2026. **Status:** PROPOSALS AND EVIDENCE INVENTORY FOR THE OWNER. Nothing in this file is an approved decision. It changes no frozen artifact, no approved decision and no baseline document. **DEC-4-06 remains NOT AUTHORIZED.**

**Current gates:** G1 MET. G2 NOT MET (A16 deferred). G3 MET (owner acceptance, 30 November 2026). G4 NOT MET (E-01 to E-06 outstanding; E-07 verified). G5 NOT SATISFIED (an earlier limited documentation check is historical; a final recheck remains, after G2).

## 1. A16: proposed replacement lines (NOT APPLIED, NOT APPROVED)

A16 is the D14 addendum row that moves the ruin-floor trigger from "equity" to Adverse Equity. The three passages are in `docs/PHASE4_ACCOUNTING_AND_RISK_DESIGN.md` (the Phase 4 design baseline, which stays unedited; the addendum supersedes by kind 3). Governing decisions: U-15 (P-02, Adverse Equity basis, approved) and the OD-9 addendum. The review row is in `docs/PHASE4_P11_P13_OWNER_REVIEW.md`, Part A, row A16. `docs/ARCHITECTURE.md` rule 11 already uses Adverse Equity for the same floor.

| # | Location | Original wording | Proposed replacement | Reason | Governing decision |
|---|---|---|---|---|---|
| 1 | line 364 | `If total equity drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`.` | `If Adverse Equity (as defined in the P4 accounting invariant) drops to or below **$8,000.00 USD**, trigger `RUIN_FLOOR_BREACH`. A breach immediately blocks new entries and activates the `FAILED_RUIN_FLOOR` restriction.` | "Total equity" is undefined and does not fix the trigger basis. | U-15 (P-02), OD-9 addendum |
| 2 | line 381 (diagram node) | `Breach["Account Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"]` | `Breach["Adverse Equity <= $8,000.00 USD\n(Ruin Floor Breach Detected)"]` | "Account Equity" is an undefined basis and would conflict with lines 1 and 3. | U-15 (P-02) |
| 3 | line 449 | `Equity drop to $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.` | `Adverse Equity drop to $8,000 triggers immediate terminal `FAILED_RUIN_FLOOR`.` | Same basis as lines 1 and 2, in the fault-injection test description. | U-15 (P-02) |

Note: the "block new entries" sentence in replacement 1 is part of the original A16 row wording. Open point for you: the baseline and the approved ADR-001 and Architecture rule 11 describe liquidation after the breach; the A16 sentence does not contradict them but does not mention them either.

**Approval line (not yet given):** *"I approve the A16 replacements in section 1 of `docs/PHASE4_OUTSTANDING_ITEMS_OWNER_PACKAGE.md` as written, as D14 addendum row A16 (kind 3, Supersedes), and authorize adding A16 to the addendum file."* Only then does G2 close, subject to the P-13 items already recorded.

## 2. G4 evidence inventory (E-01 to E-06)

Search performed in the repository and local environment on 30 November 2026 (read-only): all documents, `data/raw/` (two CSV files and `manifest.json`), `logs/`, `backups/`, `configs/`, `scripts/`, plus a search for property names (`SYMBOL_TRADE_TICK_SIZE`, swap fields) and for image, PDF and MQL5 files. Only planning documents mention these properties. No broker artifact exists in the repository. The MT5 specification screenshot that the checklist says the owner holds is **not** in the repository. No broker or MT5 connection was made.

| ID | Required artifact | Exists in repo? | Location, source, date, SHA-256 | Meets criteria? | Exact missing information |
|---|---|---|---|---|---|
| E-01 | Authoritative tick size, tick value (profit and loss) and volume basis for `XAUUSDm` | No | None | No | Exness written confirmation or published contract specification naming symbol, account type, server, tick size, tick value (profit, loss), the volume the value refers to, whether it varies, with date and sender. |
| E-02 | Target-account MT5 property dump | No | None | No | Raw output and source of an MT5 script run by the owner: `SYMBOL_POINT`, `SYMBOL_DIGITS`, tick size and values, contract size, freeze level, stops level, volume min/max/step, plus account server and currency. |
| E-03 | Exact symbol string and case | Partial, not accepted as evidence | The file names and `data/raw/manifest.json` use `XAUUSDm` (SHA-256 of manifest `dba9bd58…06339`). That shows the export file name only, not the platform string. | No | Platform-sourced `SymbolName` output or symbol-list capture showing the case (`XAUUSDm` versus the displayed `XAUUSDM`). Obtainable in the same E-02 run. |
| E-04 | Dated swap schedule and rollover rules | No | None | No | Written Exness statement covering every weekday, rollover time(s), seasonal and DST rule with transition dates, weekend and holiday handling, swap long and short, effective dates; the owner-held specification screenshot with SHA-256. Resolves Friday (design says 1, `TC-FEE-008` says none). |
| E-05 | Commission schedule and legs | Partial | Only the owner-confirmed observation that Standard Demo commission is zero (a statement, not a stored artifact). | Only for the zero-commission demo case | A written account-type commission statement (zero, stated as such) stored with date; any non-zero schedule must come from the broker. Non-zero input fails closed. |
| E-06 | Freeze level value and enforcement | No | None | No | `SYMBOL_TRADE_FREEZE_LEVEL` for `XAUUSDm` (from the E-02 run) and whether the broker enforces it. |

**E-07 stays VERIFIED:** `docs/evidence/E07_ENVIRONMENT_20261130.txt`, SHA-256 `fa433ea1f6296f1b363d157010992f23e22db8352ae96469dcfe9a8c89f85b25`.

### Consolidated collection instruction (one pass)

1. **MT5 run (covers E-02, E-03, E-06 and the numbers behind E-01).** In your own terminal, with the target account, run one read-only script that prints for `XAUUSDm`: the symbol name exactly as the platform returns it, `SYMBOL_POINT`, `SYMBOL_DIGITS`, `SYMBOL_TRADE_TICK_SIZE`, `SYMBOL_TRADE_TICK_VALUE`, `_PROFIT`, `_LOSS`, `SYMBOL_TRADE_CONTRACT_SIZE`, `SYMBOL_TRADE_FREEZE_LEVEL`, `SYMBOL_TRADE_STOPS_LEVEL`, `SYMBOL_VOLUME_MIN/MAX/STEP`, `SYMBOL_SWAP_LONG`, `SYMBOL_SWAP_SHORT`, `SYMBOL_SWAP_MODE`, `SYMBOL_SWAP_ROLLOVER3DAYS`, plus the account server and currency, and the time. Redact the account number and anything secret. Save the script source and the raw output.
2. **Exness written reply (covers E-01, E-04, E-05, E-06 enforcement).** One support request asking for: tick size and tick value basis and whether tick value varies (E-01); the full swap and rollover schedule with DST rule and dates (E-04); commission per lot per leg for the account type (E-05); whether the freeze level is enforced (E-06). Name the symbol, account type and server.
3. **Screenshot.** The MT5 specification screenshot you already hold (E-04).
4. Give the files to the assistant; it will store each under `docs/evidence/` with SHA-256, retrieval time and source, and transcribe values only from the stored files. Do not edit any stored artifact.

## 3. Phase 4 environment (proposal for owner review; nothing was installed or changed)

**Findings (read from `.venv/pyvenv.cfg`, `requirements.txt` and `E07_ENVIRONMENT_20261130.txt`):**
- `.venv` is based on system Python 3.12.3 (`include-system-site-packages = false`). It has no tzdata and no pytest. `ZoneInfo('UTC')` fails inside it.
- System Python 3.12.3 has tzdata 2026.2, pytest 8.3.3 and pytest-asyncio 0.24.0, and `ZoneInfo('UTC')` and `Europe/London` resolve. All 30 November test runs used the system interpreter.
- `requirements.txt` states that no application dependencies are approved. No approved package policy beyond D10 (tzdata as a pinned environment prerequisite, not in requirements, version recorded) was found in the repository. The register's "package policy" is therefore not established by any stored document; please confirm if you hold one.
- The Phase 4 intended interpreter is not recorded anywhere.

**Recommendation:** use the project `.venv` as the Phase 4 interpreter (isolated, reproducible) after you authorize installing exactly: `tzdata==2026.2`, `pytest==8.3.3`, `pytest-asyncio==0.24.0` (the versions already proven in the 30 November runs). Create a new Phase 4 environment document (already approved in P-09 U-11) that states the interpreter path, Python 3.12.3, the pinned versions, the tzdata-as-prerequisite rule (kept out of `requirements.txt` per D10), a check that `ZoneInfo('UTC')` and the configured zones resolve, and that the tzdata version is recorded in each run. Any change to `requirements.txt` needs separate authorization. Alternative (not recommended): keep the system interpreter, which is not isolated and carries an unrelated package set.

**Approval line (not yet given):** *"I authorize installing tzdata 2026.2, pytest 8.3.3 and pytest-asyncio 0.24.0 into `C:\GoldQuant2\.venv` and nothing else, and creating the Phase 4 environment document."* Until then, the `.venv` cannot run Phase 4 tests or time-zone logic.

## 4. TC-LIQ-007 (stays deferred; no vector created)

The withdrawn expected balance of 7,965.20 USD stays withdrawn. A vector can be built only from stated inputs. Required from the owner or from approved formulas:
1. Starting balance and the period-open equity.
2. Position side, volume and entry price.
3. The price path or the first executable quote after the breach, with bid and ask.
4. Commission per leg (Standard Demo: zero, as confirmed; any other value needs E-05).
5. Swap accrued, if any (needs E-02 and E-04; otherwise state that none accrued).
6. The tick size and tick value used to value the move (E-01 and E-02), or an explicitly stated fail-closed arithmetic basis.
7. The rounding rule for the final settlement (the Banker's rounding to the cent already in the catalog applies).

Audit-field questions: ADR-001 section 3 lists 8 categories including trade ticket references and floating equity at trigger. The example schema omits the trade ticket reference (E-11). Decide whether the audit record carries a ticket reference in a backtest, where no broker ticket exists, and what value or null it holds. Decide which equity value the record stores at trigger (Adverse Equity per U-15, floating equity, or both).

## 5. Next actions required from the owner

1. Approve, amend or reject the A16 lines (section 1).
2. Run the consolidated collection (section 2) and hand over the files, or approve a written fail-closed scoping statement for G4.
3. Decide the environment resolution (section 3).
4. Supply the TC-LIQ-007 inputs and the audit-field answers (section 4), or leave it deferred.
5. DEC-4-06 only after G1 to G5, as a separate final sentence. It is not requested now.
