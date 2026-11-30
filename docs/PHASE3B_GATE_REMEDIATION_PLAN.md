# GoldQuant v2.0 — Phase 3B Test Gate Remediation Plan

**Document status:** PLAN, with a narrowed diagnostic result in §5A (added 30 November 2026). When first written, no test had been run for this plan. The §4 command (all four files) was **not** the command executed: the owner narrowed it to three node IDs. The diagnostic ran in a tool-hosted shell whose sandbox status was not independently verified, so "normal user context" in §4 is not fully established, and the stored log `docs/evidence/PHASE3B_DIAGNOSTIC_20261130.txt` has SHA-256 `4b05f761e4e0d502e75deddfa25dca2554575008874b8e130e916047a3b7d811` (computed 2026-11-30 from the file on disk). **The Phase 3B test gate has not passed.** Prepared 30 November 2026.
**Scope limit:** this plan edits no frozen Phase 1, 2, 3A or 3B file. Running the tests below needs your explicit authorization (P-15). **DEC-4-06 remains NOT AUTHORIZED.**

## 1. What the evidence log shows

Source: `docs/evidence/PHASE3B_TEST_EXECUTION_20261127.txt` (read-only). Result line: **2 failed, 66 passed, 1 skipped** (69 tests, four files `tests/unit/test_phase3b_session1.py` to `session4.py`).

**The two failing tests (exact):**
1. `tests/unit/test_phase3b_session1.py::test_admit_actual_production_staged_evidence`
2. `tests/unit/test_phase3b_session4.py::test_end_to_end_pipeline_with_production_evidence`

**Both fail the same way.** `open()` at `src/goldquant/data/raw_manifest.py:278` (`load_and_verify_external_secret`) raises `PermissionError: [Errno 13] Permission denied` on `C:\Users\sumee\.goldquant_secrets\trusted_keys.json`. The code wraps it as `ManifestAuthenticationError [GQE-107] Malformed trust registry`. The error text says "Malformed", but the underlying fault is an access denial, not a malformed file.

## 2. What is established and what is not

**Established (read-only checks on 30 November 2026, no file content read):**
- The directory `%USERPROFILE%\.goldquant_secrets` exists and contains `raw_manifest.key` and `trusted_keys.json` (86 bytes), both last written 26 November 2026, before the test run.
- The access list on `trusted_keys.json` grants the current user (`SUMEET\sumee`, also the owner) `FullControl`.
- Test session 1 skips only if the file does not exist (line 158 to 159). It did not skip, so the file existed at run time, yet `open()` was denied.

**Not established:** why the denial occurred. The file's access list permits the current interactive user, which points to the **process context of the original run** (for example a restricted or sandboxed runner token), but that is a hypothesis. The test's own comment says the external secret directory may be "outside sandbox not directly accessible in this test runner mode". The context that ran the log is not recorded.

## 3. The skipped test

The log does not name it. **Inference from run order, not established:** the log's progress line shows `s` as the 16th result. Counting `def test_` entries in `test_phase3b_session1.py` in file order puts `test_symlink_raw_file_rejected` (line 330) 16th, and it contains `pytest.skip("Symlinks not supported on this host without elevated privileges")` at line 340. The counts per file (27 + 20 + 13 + 9) also add up to 69. This is a strong lead only. It needs `-rs` output to confirm. Other `pytest.skip` calls exist in `test_data_safe_io.py` (not one of the four files) and at session 1 line 159 (not triggered, per section 2). The original record's name `test_session3_symlink_input_rejection` does not exist in the repository.

## 4. Proposed diagnostic run (needs your authorization, P-15)

**Run in your normal, unsandboxed user context.** One command, no edits to any file, nothing created inside the repository except pytest's own output, which should go to a log you name:

`python -m pytest -p no:cacheprovider -q --tb=short -rs tests/unit/test_phase3b_session1.py tests/unit/test_phase3b_session2.py tests/unit/test_phase3b_session3.py tests/unit/test_phase3b_session4.py`

Record before the run: `whoami`, the Python executable path, `python --version`, and whether the shell is elevated or sandboxed. Store the log with its SHA-256 as new evidence. **Do not overwrite the 2026-11-27 log.**

**Possible outcomes and what each means:**
| Outcome | Meaning | Next step |
|---|---|---|
| Both tests pass in your normal context | Root cause was the original runner's process context, not the code or the file | Record the context difference. The gate would still need a clean documented full pass, and the skip identified from `-rs`. You decide whether that satisfies the gate. |
| Both tests still fail with `PermissionError` | A real access problem in the normal context | Diagnose access to the secret path (see section 5). |
| Different failure | New defect | Stop and report. |

## 5. If the denial persists

- Check which account owns the shell and whether the file is open or locked by another process.
- Do **not** loosen the file's permissions broadly, do not copy the secret into the repository and do not print its content.
- A test that depends on a live secret in the user profile is environment-dependent. Changing frozen tests needs a separate governed route. The plan does not propose it.

## 5A. Diagnostic result (executed 30 November 2026, owner-authorized, narrowed)

The owner authorized a diagnostic limited to the two failing tests plus skip-reason reporting, and forbade the full suite. The command therefore differs from section 4: it ran **three node IDs only** (the two failing tests and the skip candidate). Exact command, environment and output: `docs/evidence/PHASE3B_DIAGNOSTIC_20261130.txt`.

| Test | Result |
|---|---|
| `test_phase3b_session1.py::test_admit_actual_production_staged_evidence` | **PASSED** |
| `test_phase3b_session4.py::test_end_to_end_pipeline_with_production_evidence` | **PASSED** |
| `test_phase3b_session1.py::test_symlink_raw_file_rejected` | **SKIPPED**, "Symlinks not supported on this host without elevated privileges" (line 340) |

Summary: 2 passed, 1 skipped, exit code 0. Context: user `sumeet\sumee`, not elevated, Python 3.12.3, pytest 8.3.3, no secret content read.

**What follows and what does not.** In this context the file opens and both tests pass, which is consistent with the 2026-11-27 denial having come from the original runner's process context. The original context was not recorded, so the root cause is **still not proven**. This was not the full suite. **The Phase 3B gate has not been shown to pass.** The skip of this test in this context confirms the skip reason, but that the 2026-11-27 skip was this same test remains an inference from run order. Closing the gate would need a documented full 69-test run, which was not authorized here.

## 5A-2. Assessment of the existing diagnostic (review batch, 2026-11-30; not re-run)

**What the evidence supports.** (1) Both previously failing tests passed in the 30 November diagnostic. (2) The skipped candidate `test_symlink_raw_file_rejected` skips with the stated reason in the same context. (3) The 27 November failures were `PermissionError` on opening the secret-file path, wrapped as `ManifestAuthenticationError [GQE-107]` (read from `docs/evidence/PHASE3B_TEST_EXECUTION_20261127.txt` lines 17–44). (4) The secret file's access list grants the current user full control and an open-for-read probe succeeded in the diagnostic shell, with no content read.
**What it does not support.** That the 27 November denial was caused by a restricted or sandboxed runner context (a hypothesis only, because that context was never recorded). That the 27 November skip was this same test (inference from run order). That the Phase 3B gate passes (the other 66 tests were not re-run).
**Sufficient for owner acceptance?** **No, not for closing the gate.** It is useful evidence for a documented probable cause and for the skip reason, but the gate needs a full 69-test run under a separate authorization (Command B in §5B) or your written acceptance of the failed gate. It is for you to decide whether to accept the diagnostic as sufficient explanation of the failures while still requiring that full run.

## 5B. Prepared commands and evidence-capture plan for any further run (NOT AUTHORIZED, NOT EXECUTED)

**Status on 30 November 2026.** The narrowed diagnostic in §5A was already executed once under the owner's earlier authorization. **It is not executed again in the current batch.** Any additional run, and especially the full 69-test run needed to close the gate, needs a **separate explicit owner authorization**. Nothing below is run until then. No step reads, copies, prints or modifies the contents of `trusted_keys.json` or `raw_manifest.key`.

**Before any run (read-only capture):**
1. `whoami`, elevation status, shell name and version, and whether the shell reports a sandbox. If the sandbox status cannot be determined, record "undetermined".
2. `Get-Command python` path, `python --version`, `python -m pytest --version`.
3. Existence, size and last-write time of the secret directory entries, and whether the current user can open `trusted_keys.json` for read (an open-and-close probe that does not read content).

**Command A (the already-run narrowed diagnostic, repeatable):**
`python -m pytest -p no:cacheprovider -q --tb=short -rs "tests/unit/test_phase3b_session1.py::test_admit_actual_production_staged_evidence" "tests/unit/test_phase3b_session4.py::test_end_to_end_pipeline_with_production_evidence" "tests/unit/test_phase3b_session1.py::test_symlink_raw_file_rejected"`

**Command B (full Phase 3B gate run, for G3, needs its own authorization):**
`python -m pytest -p no:cacheprovider -q --tb=short -rs tests/unit/test_phase3b_session1.py tests/unit/test_phase3b_session2.py tests/unit/test_phase3b_session3.py tests/unit/test_phase3b_session4.py`

Both use `PYTHONDONTWRITEBYTECODE=1`, so no bytecode files are written into the frozen packages.

**After a run:**
1. Save the complete console output and the exact command to a **new** evidence file under `docs/evidence/` with a new date in its name. Never overwrite an existing log.
2. Record the SHA-256 of that file and the run time.
3. Record counts (passed, failed, skipped), every `SKIPPED` line with its reason from `-rs`, and any failure traceback.
4. Check for stray artifacts (bytecode, caches) and report them.
5. Do not mark the gate passed on a partial run. Command B must complete with 69 tests accounted for, and any failure or skip must be explained.

**Interpretation table:** if Command B passes with no failures, the gate result is a documented pass for the owner to accept. The 2026-11-27 failures would remain explained only as a probable process-context difference, because the original context was not recorded. If anything fails, stop and report. The plan changes no frozen file.

## 6. What this plan does not do

It does not mark the gate passed, change any test, move any tag, or authorize any Git operation. After the run, the readiness records (`PROJECT_STATE.md` through the D5 route, and the Phase 3B supplement through a new supplement) would be updated only with your approval.
