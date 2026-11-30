# 04 — Revision 21 vs Revision 22 Comparison

- **Revision 21 SHA-256:** `a5b297d20d25997e85a11d44e787a7abae235cacbaebd3d638042d255fea4f60` (`201311` bytes)
- **Revision 22 SHA-256:** `0505f1c3ce03735cb310ae0c78b2258b1e1e83c21c87920b544f62333aabfdf5` (`203134` bytes)

## 1. Unified Diff (Every Actual Rev21 -> Rev22 Change)
```diff
--- REVISION21.md
+++ REVISION22.md
@@ -1 +1 @@
-# GoldQuant v2.0 — Phase 3 Data Engine Design Specification (Revision 21)
+# GoldQuant v2.0 — Phase 3 Data Engine Design Specification (Revision 22)
@@ -13,2 +13,2 @@
-| Document ID | `GQ-PHASE3-SPEC-REV21` |
-| File | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md` |
+| Document ID | `GQ-PHASE3-SPEC-REV22` |
+| File | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION22.md` |
@@ -16 +16 @@
-| Supersedes | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION20.md` (untracked; left untouched) |
+| Supersedes | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md` (untracked; left untouched) |
@@ -30 +30,2 @@
-| **21** | **This document.** Fixes the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); adds `SYNTHETIC_FIXTURE` tick/bar fixture provenance (§12.2) and fixes `§15.2` → `§15.4`; adds closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defines `AtomicDatasetSink` and refines the §13.6 invariant and chunk-straddle rule (§13.4); clarifies Windows open-handle `PermissionError` handling (§15.9); formalizes §16.1 aggregation error precedence; hardens Windows path/ADS/8.3 security policy (§26); defines `report.json` 14-field schema with project-relative paths and `followlinks=False` quota scanning (§18.4, §18.6); adds `errno`/`datetime` allowlist scoping and internal dependency-injection seams (§5 Items 6 & 9); adds §6.4 Step 9 cross-field completeness rules; and adds 6 new proposed tests (total 343 proposed tests, 0 executed). |
+| **21** | Fixed the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); added `SYNTHETIC_FIXTURE` provenance (§12.2); added closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defined `AtomicDatasetSink` and refined §13.6/§13.4; clarified Windows open-handle `PermissionError` (§15.9); formalized §16.1 precedence; hardened Windows path/ADS/8.3 policy (§26); defined `report.json` 14-field schema (§18.6); added `errno`/`datetime` allowlist scoping and DI seams (§5); added §6.4 Step 9; added 6 proposed tests (total 343 proposed tests, 0 executed). |
+| **22** | **This document.** Applies independent audit clarity corrections without altering technical behavior: clarifies 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) + 1 `NOT VERIFIED` (`R19-O`); records baseline governance document SHA-256 hashes and review depth; clarifies `phase-2-frozen` / `HEAD` (`28a6161...`) vs. non-clean working tree and stale `PROJECT_STATE.md` (`D-11`); marks `8 MiB` `tracemalloc` and `64 MiB` RSS as provisional, unmeasured, and unenforced (`D-03`); keeps `report.json` relative paths pending `D-17`; explicitly states 3A acceptance criteria remain unmet and Sub-Phase 3B is not authorized. |
@@ -98 +99,2 @@
-- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag exists. Frozen governance files must not be changed by this task (decision D-11).
+- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag and `HEAD` both identify commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. The working tree is non-clean (`M docs/ARCHITECTURE.md` + untracked Phase 3 docs), and `PROJECT_STATE.md` is stale, but these workspace discrepancies do not alter the frozen commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. Frozen governance files must not be changed by this task (decision D-11).
+- Baseline governance document SHA-256 hashes (verified): `PROJECT_CHARTER.md` (`136c4993ae2f83738eeb1444d9d74ec911a60d6ad8cf4f16ddc77a3e707e478f`), `ARCHITECTURE.md` (`bd63bbe396cda75c551270238d7b4cabf3c86186351f3c45f207cf933100c03a`), `PERMISSIONS.md` (`544202cbaca8510bdc7bdbfe3a4881939dd4a186a79d2aacbe382a618b22f753`), `SECURITY.md` (`6c0eb5313d4f00069990d0ba989ba29d6f7b369e711c874650c8539db70f1522`), `THREAT_MODEL.md` (`c319b68808ec355ddeb5d6b0d51606b14707d0152e65ed1fe98fdde1a1bea504`), `TEST_GATE_STANDARD.md` (`664c858814b6efe7954ae288e30a87bf4f5b0e70eb7bd225d5b2361bc4f2f0ac`). Note: `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `SECURITY.md`, `THREAT_MODEL.md`, and `TEST_GATE_STANDARD.md` were read in full during prior Phase 3 sessions; `PERMISSIONS.md` was checked by targeted keyword search (`L-12`).
@@ -1179 +1181 @@
-`report.json` uses project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed. `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.
+`report.json` is proposed to use project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed; this policy remains open pending owner confirmation under `D-17` (not owner-approved). `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.
@@ -1234 +1236 @@
-Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**. Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).
+Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**, which is a **provisional, unmeasured, and unenforced** target (`D-03`, `L-02`). Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).
@@ -1915 +1917 @@
-Revision 19 findings reviewed: **15** (14 reconstructed + 1 NOT VERIFIED). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.
+Revision 19 findings reviewed: **15** (14 reconstructed findings `R19-A`–`R19-N` + 1 `NOT VERIFIED` `R19-O`; not independently verified against an external review log). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.
@@ -2114,3 +2116,3 @@
-**REVISION 21 — READY FOR INDEPENDENT DESIGN REVIEW**
-
-This declaration means only that Rev21 is complete enough to be reviewed: the 15 Rev19 findings (14 reconstructed areas plus 1 NOT VERIFIED) are addressed, one is NOT VERIFIED, two are PARTIALLY RESOLVED (E, L), nothing is UNRESOLVED, and every limitation and open decision is disclosed in §25 and §29. It is not an approval, and it does not authorize Sub-Phase 3A or 3B. The author did not run any test; none exists.
+**REVISION 22 — READY FOR INDEPENDENT DESIGN REVIEW**
+
+This declaration means only that Rev22 is complete enough to be reviewed: 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) are addressed, 1 (`R19-O`) is `NOT VERIFIED`, 2 (`R19-E`, `R19-L`) are `PARTIALLY RESOLVED`, 0 are `UNRESOLVED`, and every limitation and open decision is disclosed in §25 and §29. It is **DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED**. **Sub-Phase 3B is NOT AUTHORIZED.** All 9 Sub-Phase 3A acceptance criteria (§27) remain **unmet**. The author did not run any test; none exists.
```

## 2. §1 Document Control (Rev22)
## 1. Document Control and Revision History

| Item | Value |
| :--- | :--- |
| Document ID | `GQ-PHASE3-SPEC-REV22` |
| File | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION22.md` |
| Workspace | `C:\GoldQuant2` |
| Supersedes | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md` (untracked; left untouched) |
| Nature | Read-only design specification. No code, tests, fixtures, dependencies, data files or manifests were created. |
| Owner approval | **None claimed.** |
| Sub-Phase 3A / 3B | **Neither is authorized by this document.** |
| Design-time calculations | Vectors in this document were computed with throwaway inline CPython 3.12.3 calculations (no file written, no project code). They are reference values for a future independent reviewer and implementer to reproduce. They are **not** executed project tests (see §29, L-01). |

### 1.1 Revision history

| Rev | Summary |
| :--- | :--- |
| 1–16 | Iterative design. Original review records are not in the repository (see §24). |
| 17–18 | Addressed R16-xx and R17-xx findings (per Rev19 §1). |
| 19 | Addressed R18-RV-01..15. Independent review: **NOT APPROVED** (15 findings, see §22). |
| **20** | Replaced the two-pass reader with a verify-then-read design using per-chunk digests (§13–§14). Split the Decimal contract into five layers (§7). Rebuilt the exception registry from an audit (§17). Replaced delete-on-failure quarantine with a copy-only, never-unlink state machine (§18). Replaced the simplified manifest canonicalization with RFC 8785 profile P1 and complete golden vectors (§12). |
| **21** | Fixed the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); added `SYNTHETIC_FIXTURE` provenance (§12.2); added closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defined `AtomicDatasetSink` and refined §13.6/§13.4; clarified Windows open-handle `PermissionError` (§15.9); formalized §16.1 precedence; hardened Windows path/ADS/8.3 policy (§26); defined `report.json` 14-field schema (§18.6); added `errno`/`datetime` allowlist scoping and DI seams (§5); added §6.4 Step 9; added 6 proposed tests (total 343 proposed tests, 0 executed). |
| **22** | **This document.** Applies independent audit clarity corrections without altering technical behavior: clarifies 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) + 1 `NOT VERIFIED` (`R19-O`); records baseline governance document SHA-256 hashes and review depth; clarifies `phase-2-frozen` / `HEAD` (`28a6161...`) vs. non-clean working tree and stale `PROJECT_STATE.md` (`D-11`); marks `8 MiB` `tracemalloc` and `64 MiB` RSS as provisional, unmeasured, and unenforced (`D-03`); keeps `report.json` relative paths pending `D-17`; explicitly states 3A acceptance criteria remain unmet and Sub-Phase 3B is not authorized. |

### 1.2 Status vocabulary used in this document

| Status | Meaning |
| :--- | :--- |
| RESOLVED-IN-DESIGN | The design now contains a complete rule, and proposed tests exist. Nothing is implemented or executed. |
| PARTIALLY RESOLVED | The rule is complete, but a stated limitation remains. |
| UNRESOLVED | Not fixed. |
| SUPERSEDED | The item no longer applies because the design it referred to was replaced. |
| NOT VERIFIED | The original record is missing, or the claim cannot be checked from the evidence available. |

"Proposed test" means a test case described in §20. **No proposed test has been created or executed.**

---

## 3. §22.2, §27, §28, §30 (Rev22)
### 22.2 Counts

Revision 19 findings reviewed: **15** (14 reconstructed findings `R19-A`–`R19-N` + 1 `NOT VERIFIED` `R19-O`; not independently verified against an external review log). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.

---

## 27. Sub-Phase 3A Acceptance Criteria

Sub-Phase 3A may be considered for sign-off only if **all** hold (none is met today):
1. An independent design review has approved a revision of this specification, and the owner has typed explicit approval in ChatGPT.
2. D-01, D-02 and D-03 have an owner answer.
3. Zero third-party dependencies; `requirements.txt` and `DEPENDENCIES.md` unchanged.
4. All 343 proposed tests (or an owner-approved revised set) are implemented and pass, with no test counted twice and executed counts reported separately from proposed counts.
5. Every golden vector of §7–§16 is reproduced by code and by an independently written second routine (`MAN-25`).
6. A 1,000,000-bar round trip is byte-identical (`BIN-16`, `RES-02`).
7. Resource measurements (`RES-02`–`RES-05`) are recorded. A missing measurement yields REVIEW, not PASS.
8. The Phase 1–2 regression suite still passes unchanged.
9. No real data, network access, MT5/broker connection or holdout access has occurred.

---

## 28. Sub-Phase 3B Separation and Approval Gate

Sub-Phase 3B (real-data audit) is **not authorized** and not designed here. Entry requires: owner sign-off of 3A; a separate, explicit owner authorization typed in ChatGPT; an isolated, read-only staging boundary for owner-imported files under `data/raw/`; the 3B decisions D-05–D-10 and D-12; and re-verification that no broker credentials or MT5 bridge exist. Nothing in this document creates an Exness, Dukascopy or MT5 parser or reads any real file.

---

## 30. Final Design-Review Readiness Declaration

**DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED.**

**Sub-Phase 3A implementation requires a subsequent independent design review and explicit owner approval typed in ChatGPT.**

**REVISION 22 — READY FOR INDEPENDENT DESIGN REVIEW**

This declaration means only that Rev22 is complete enough to be reviewed: 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) are addressed, 1 (`R19-O`) is `NOT VERIFIED`, 2 (`R19-E`, `R19-L`) are `PARTIALLY RESOLVED`, 0 are `UNRESOLVED`, and every limitation and open decision is disclosed in §25 and §29. It is **DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED**. **Sub-Phase 3B is NOT AUTHORIZED.** All 9 Sub-Phase 3A acceptance criteria (§27) remain **unmet**. The author did not run any test; none exists.
