# Phase 4 Environment Document (DRAFT, Batch F)

**Date:** 30 November 2026. **Status:** DRAFT FOR OWNER REVIEW. **No interpreter is selected in this draft.** Nothing was installed, no environment setting was changed and no check below was run in this batch. `requirements.txt` is unchanged and still states "No application dependencies approved or installed yet." Documentation preparation is not owner acceptance and does not authorize implementation. **DEC-4-06 remains NOT AUTHORIZED.**

**Authority:** the register approves D10 (timezone resets use `zoneinfo`; Windows tzdata is pinned as a prerequisite and not added to requirements; the tzdata version is recorded) and P-09 (the tzdata prerequisite goes in a new Phase 4 environment document, subject to the D5 route). This draft is the proposed text of that document. Whether this draft is itself the approved document is an owner decision.

## 1. Facts on record (from `docs/evidence/E07_ENVIRONMENT_20261130.txt`, SHA-256 `fa433ea1f6296f1b363d157010992f23e22db8352ae96469dcfe9a8c89f85b25`, and `.venv/pyvenv.cfg`)

| Item | System Python | Project `.venv` |
|---|---|---|
| Path | `C:\Users\sumee\AppData\Local\Programs\Python\Python312\python.exe` | `C:\GoldQuant2\.venv\Scripts\python.exe` |
| Version | 3.12.3 | 3.12.3 (created from the system Python; `include-system-site-packages = false`) |
| tzdata | 2026.2 installed | not installed |
| pytest | 8.3.3 | not installed |
| pytest-asyncio | 0.24.0 | not installed |
| `ZoneInfo('UTC')` | OK | **fails** (`ZoneInfoNotFoundError: 'No time zone found with key UTC'`) |
| `ZoneInfo('Europe/London')` | OK | not recorded (the check stopped at the UTC failure) |
| `zoneinfo` TZPATH | empty tuple | not recorded |
| Recorded as used by | the 30 November 2026 diagnostic and full-gate runs (both logs record this executable path and Python 3.12.3) | no recorded run names it as the interpreter. For the 27 November run the log does not record the executable, so whether `.venv` was used is not established. |

- The `.venv` contains only pip 24.0 (per the evidence package list).
- The system interpreter also carries a long list of unrelated installed packages, so it is not an isolated environment.
- The evidence itself notes: "Presence of a tzdata package or a system zone database does not by itself establish that the configured IANA zone data are the intended version."
- The interpreter of the 27 November 2026 run is **not established**. Its log (`docs/evidence/PHASE3B_TEST_EXECUTION_20261127.txt`) records the command `python -m pytest -p no:cacheprovider -q --tb=short tests/ ...` and a warning that cites `C:\Users\sumee\AppData\Local\Programs\Python\Python312\Lib\site-packages\pytest_asyncio\plugin.py`, but it records no `python --version`, executable path or `where python` result. This draft does not infer the interpreter from that warning.
- The register contains no stored package policy beyond D10. Please state if you hold one.

## 2. Requirements common to both alternatives

1. **Python version:** 3.12.3, as in `requirements.txt`.
2. **tzdata (D10):** must be importable in the chosen interpreter, installed as an environment prerequisite and not added to `requirements.txt`. With an empty TZPATH on Windows, `zoneinfo` has no other zone source.
3. **Zone resolution check (to be run by an authorized run, not run here).** In the chosen interpreter, confirm that `zoneinfo.ZoneInfo` resolves `UTC` and every zone the run configures (at least `Europe/London` as in the E-07 evidence). A failure to resolve any configured zone must stop the run and must not silently fall back to another zone or to a fixed offset (fail closed).
4. **Version recording (D10):** each run records, with its time, the interpreter path, the Python version, the tzdata distribution version, and the pytest and pytest-asyncio versions when tests are run. A tzdata change between runs is recorded.
5. **Test tools:** pytest and pytest-asyncio are needed only to run tests. Whether they belong in `requirements.txt`, in a separate development list, or stay environment prerequisites is an owner decision.
6. **Behaviour until tzdata is verified:** timezone-dependent behaviour, including UTC through `zoneinfo`, fails closed (tracker, features that stay blocked).
7. **No secret** is stored in the recorded environment evidence.

## 3. Alternative A: project `.venv` (isolated)

- **What it would take (all need explicit owner authorization; none is done):** install tzdata and, for testing, pytest and pytest-asyncio into `C:\GoldQuant2\.venv`. The versions proven in the 30 November 2026 runs are tzdata 2026.2, pytest 8.3.3 and pytest-asyncio 0.24.0. Pinning to those versions is a recommendation of the earlier owner package, not a decision.
- **For:** isolated, reproducible, matches the repository layout, avoids dependence on the unrelated global package set.
- **Against:** it requires installing packages, which is not authorized. It has no test or zone-resolution record yet. The two 30 November 2026 logs, including the full run that satisfied G3, record the system interpreter path. The 27 November log does not record its interpreter (see section 1), so it is not established which interpreter produced the 27 November result. No test was recorded as run in `.venv`.
- **Open:** whether the frozen Phase 1–3B tests behave the same in `.venv` is unknown and is not asserted. Verifying it needs a separate test authorization.

## 4. Alternative B: system Python

- **What it would take:** nothing to install. The needed packages are present, and zone resolution works.
- **For:** already evidenced by E-07; the accepted 30 November 2026 Phase 3B run recorded this interpreter.
- **Against:** not isolated; the full package list is unrelated to the project; reproducibility depends on the machine; a global package change could alter results. The project `.venv` would stay unused and broken for tzdata.
- **Open:** whether depending on a global interpreter is acceptable for Phase 4.

## 5. Open decisions (not taken here)

1. Select A or B (or another interpreter).
2. If A, authorize the exact installation list.
3. Whether this draft becomes the approved Phase 4 environment document, and its path.
4. Whether `requirements.txt` changes (D10 says tzdata is not added there).
5. Whether to record the interpreter used for earlier runs retroactively (the 27 November interpreter is unknown and cannot be established from existing records).

## 6. What this draft does not do

It does not install packages, change `requirements.txt` or `.venv`, run a zone check, select an interpreter, or satisfy any gate. It does not change E-07, which stays VERIFIED as an evidence record of the facts in section 1.
