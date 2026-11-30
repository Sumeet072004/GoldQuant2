# GoldQuant v2.0 — Revision 22 Independent Audit Extraction

- **Revision 21 SHA-256:** `a5b297d20d25997e85a11d44e787a7abae235cacbaebd3d638042d255fea4f60` (`201311` bytes)
- **Revision 22 SHA-256:** `0505f1c3ce03735cb310ae0c78b2258b1e1e83c21c87920b544f62333aabfdf5` (`203134` bytes)

## Compact Validation Table

| Audit item | Revision 21 | Revision 22 | Result |
| :--- | :--- | :--- | :--- |
| Reader verified-prefix disclosure | §13.6 (line ~789) | §13.6 (line 782) | **Unchanged** (already present in Rev21) |
| Consumer atomicity / D-02 | §13.6, §25 D-02 | §13.6 (line 30), §25 D-02 (line 1999) | **Unchanged** (already present in Rev21) |
| Windows TOCTOU disclosure | §26 item 5 | §26 item 5 (line 2040) | **Unchanged** (already present in Rev21) |
| Threat boundary | §26 | §26 (line 2020) | **Unchanged** (already present in Rev21) |
| Tracemalloc limit | §19.2 `<= 8 MiB` target | §19.2 (line 31) | **Corrected** (marked provisional, unmeasured, unenforced) |
| RSS limit | §19.3 `<= 64 MiB` provisional | §19.3 (line 1248) | **Unchanged** (already marked provisional in Rev21) |
| 337 historical references | `337` removed in Rev21 | §22.1/§21.3: 0 occurrences of `337` in Rev22 | **Unchanged** (0 occurrences in Rev21 & Rev22) |
| 343 proposed tests | §21.3 `343`, §27 `343`, §29.3 `343` | §21.3 (line 1864), §27 (line 2050), §29.3 (line 2095) | **Unchanged** (verified 343 unique IDs) |
| R19-O status | §22 `NOT VERIFIED`, §30 `14 areas + 1 NOT VERIFIED` | §22.2 (line 1917), §30 (line 2116) | **Corrected** (explicitly states `14` reconstructed + `1 NOT VERIFIED`) |
| D-17 status | §18.6 stated `uses project-relative`, §25 D-17 open | §18.6 (line 1181), §25 D-17 (line 2014) | **Corrected** (explicitly marked proposed / pending `D-17`) |

## Exact Counts Evidence

- **§20 Proposed Test IDs:** `343` total, `343` unique.
- **§21.1 Requirements:** `61` unique `REQ-*` entries.
- **§17.2 Exception Registry:** `61` unique `GQE-*` entries.

## Occurrences of `337` and `343` in Revision 22

- Line 30: `| **21** | Fixed the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); added `SYNTHETIC_FIXTURE` provenance (§12.2); added closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defined `AtomicDatasetSink` and refined §13.6/§13.4; clarified Windows open-handle `PermissionError` (§15.9); formalized §16.1 precedence; hardened Windows path/ADS/8.3 policy (§26); defined `report.json` 14-field schema (§18.6); added `errno`/`datetime` allowlist scoping and DI seams (§5); added §6.4 Step 9; added 6 proposed tests (total 343 proposed tests, 0 executed). |`
- Line 79: `| Hashes before writing Rev20 (SHA-256) | Rev19: `C523103393B943E390999C50027AD61565CEB3363A3987BD723CC09F32AFF0D6`; `docs/ARCHITECTURE.md`: `BD63BBE396CDA75C551270238D7B4CABF3C86186351F3C45F207CF933100C03A`; `docs/PROJECT_STATE.md`: `552D04500399392BB8554C73724695F76F87706776111A824EDE4A30E1C6BE71`; `requirements.txt`: `9739E469C7E8DE7831C0D9A311213432EE57D786D294B807821DC9F30B637B8E` |`
- Line 129: `4. **Integer time.** Timestamps are Python `int` in `[1, 9223372036854775807]` nanoseconds. Floats and zero are rejected.`
- Line 323: `- A timestamp is an exact `int` count of nanoseconds since `1970-01-01T00:00:00Z`, in `[1, 9223372036854775807]`. Wrong type (including `bool`) → `FieldTypeError`. Out of range, zero or negative → `InvalidTimestampError`.`
- Line 324: `- `INT64_MAX = 9223372036854775807` ns = `2262-04-11T23:47:16.854775807Z` (verified by calculation: `9223372036` s).`
- Line 357: `| `2262-04-11T23:47:16.854775807` | `9223372036854775807` |`
- Line 359: `| `2262-04-12T00:00:00` | `TimestampOverflowError` (sec `9223372800`) |`
- Line 392: `3. `1 <= coverage_start_ns < coverage_end_ns <= 9223372036854775807`. Coverage is the half-open interval `[coverage_start_ns, coverage_end_ns)`.`
- Line 896: `Overflow rule: `start_epoch_ns + bar_count × 60_000_000_000 <= 9223372036854775807` else `InvalidGeneratorConfigError`. `bar_count = 0` is valid (header-only file).`
- Line 1035: `| `GQE-004` | `TimestampOverflowError` | `GoldQuantDataError` | Year outside `1970..2262`, seconds `> 9223372036`, derived timestamp `> INT64_MAX` | D,R | FAIL+Q | Reject |`
- Line 1312: `| `TSP-02` | REQ-TSP-02 | B | INT64_MAX | P0 | `(2262,4,11,23,47,16,854775807)` | `9223372036854775807` | F3 | — |`
- Line 1320: `| `TSP-10` | REQ-TSP-02 | B | Seconds bound | P0 | `civil_to_epoch_sec` of `2262-04-11T23:47:16` and `2262-04-12T00:00:00` | `9223372036`; overflow | F1 F2 F3 | `TimestampOverflowError` |`
- Line 1321: `| `TSP-11` | REQ-TSP-03 | B | Derived end overflow | P0 | bar start `9223372020000000000` (aligned) | end would exceed INT64_MAX → rejected; start `9223371960000000000` accepted | F1 F2 F3 | `TimestampOverflowError` |`
- Line 1399: `| `CSV-14` | REQ-CSV-02 | N | Domain failures | P1 | timestamp `9223372036854775808`; volume `18446744073709551616`; tick count `4294967296` | timestamp `InvalidTimestampError`; others `FieldValueError` | F1 F2 | `InvalidTimestampError`, `FieldValueError` |`
- Line 1539: `| `SYN-22` | REQ-GEN-03 | B | Start overflow | P0 | `start 9223371960000000000` with `bar_count 1`; `start 9223372020000000000` with `bar_count 1` | first accepted (end `9223372020000000000`); second rejected | F1 F2 F3 | `InvalidGeneratorConfigError` |`
- Line 1864: `| **Total** | | **22+12+26+22+25+27+29+10+16+25+17+64+20+12+6+7+3 = 343** |`
- Line 1866: `All 343 IDs are unique. No test is counted in two categories; each ID belongs to exactly one prefix. Requirements: 61, each with at least one test. Each test names exactly one requirement. This arithmetic was recomputed by a document scan during this revision (§29.3).`
- Line 1889: `| R19-N | Test coverage and traceability | §22–§23 | "Req ID" column held finding IDs; no requirement register; no per-test failure condition | §20, §21 | all 337 | RESOLVED-IN-DESIGN | Proposed only; none executed |`
- Line 2050: `4. All 343 proposed tests (or an owner-approved revised set) are implemented and pass, with no test counted twice and executed counts reported separately from proposed counts.`
- Line 2095: `| Unique test IDs / category sum | 343 / 343 (17 categories, §21.3) |`

## Exact Diff: Revision 21 vs Revision 22

```diff
--- REVISION21.md
+++ REVISION22.md
@@ -1,2 +1,2 @@
-# GoldQuant v2.0 — Phase 3 Data Engine Design Specification (Revision 21)
+# GoldQuant v2.0 — Phase 3 Data Engine Design Specification (Revision 22)
 
@@ -12,6 +12,6 @@
 | :--- | :--- |
-| Document ID | `GQ-PHASE3-SPEC-REV21` |
-| File | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md` |
+| Document ID | `GQ-PHASE3-SPEC-REV22` |
+| File | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION22.md` |
 | Workspace | `C:\GoldQuant2` |
-| Supersedes | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION20.md` (untracked; left untouched) |
+| Supersedes | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md` (untracked; left untouched) |
 | Nature | Read-only design specification. No code, tests, fixtures, dependencies, data files or manifests were created. |
@@ -29,3 +29,4 @@
 | **20** | Replaced the two-pass reader with a verify-then-read design using per-chunk digests (§13–§14). Split the Decimal contract into five layers (§7). Rebuilt the exception registry from an audit (§17). Replaced delete-on-failure quarantine with a copy-only, never-unlink state machine (§18). Replaced the simplified manifest canonicalization with RFC 8785 profile P1 and complete golden vectors (§12). |
-| **21** | **This document.** Fixes the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); adds `SYNTHETIC_FIXTURE` tick/bar fixture provenance (§12.2) and fixes `§15.2` → `§15.4`; adds closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defines `AtomicDatasetSink` and refines the §13.6 invariant and chunk-straddle rule (§13.4); clarifies Windows open-handle `PermissionError` handling (§15.9); formalizes §16.1 aggregation error precedence; hardens Windows path/ADS/8.3 security policy (§26); defines `report.json` 14-field schema with project-relative paths and `followlinks=False` quota scanning (§18.4, §18.6); adds `errno`/`datetime` allowlist scoping and internal dependency-injection seams (§5 Items 6 & 9); adds §6.4 Step 9 cross-field completeness rules; and adds 6 new proposed tests (total 343 proposed tests, 0 executed). |
+| **21** | Fixed the `2000-02-29T12:00:00Z` leap-day vector (`951825600` s in §8.4 and `TSP-05`); added `SYNTHETIC_FIXTURE` provenance (§12.2); added closed CPython 3.12.3 runtime exception mapping (§12.3, §17.1); defined `AtomicDatasetSink` and refined §13.6/§13.4; clarified Windows open-handle `PermissionError` (§15.9); formalized §16.1 precedence; hardened Windows path/ADS/8.3 policy (§26); defined `report.json` 14-field schema (§18.6); added `errno`/`datetime` allowlist scoping and DI seams (§5); added §6.4 Step 9; added 6 proposed tests (total 343 proposed tests, 0 executed). |
+| **22** | **This document.** Applies independent audit clarity corrections without altering technical behavior: clarifies 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) + 1 `NOT VERIFIED` (`R19-O`); records baseline governance document SHA-256 hashes and review depth; clarifies `phase-2-frozen` / `HEAD` (`28a6161...`) vs. non-clean working tree and stale `PROJECT_STATE.md` (`D-11`); marks `8 MiB` `tracemalloc` and `64 MiB` RSS as provisional, unmeasured, and unenforced (`D-03`); keeps `report.json` relative paths pending `D-17`; explicitly states 3A acceptance criteria remain unmet and Sub-Phase 3B is not authorized. |
 
@@ -97,3 +98,4 @@
 
-- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag exists. Frozen governance files must not be changed by this task (decision D-11).
+- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag and `HEAD` both identify commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. The working tree is non-clean (`M docs/ARCHITECTURE.md` + untracked Phase 3 docs), and `PROJECT_STATE.md` is stale, but these workspace discrepancies do not alter the frozen commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. Frozen governance files must not be changed by this task (decision D-11).
+- Baseline governance document SHA-256 hashes (verified): `PROJECT_CHARTER.md` (`136c4993ae2f83738eeb1444d9d74ec911a60d6ad8cf4f16ddc77a3e707e478f`), `ARCHITECTURE.md` (`bd63bbe396cda75c551270238d7b4cabf3c86186351f3c45f207cf933100c03a`), `PERMISSIONS.md` (`544202cbaca8510bdc7bdbfe3a4881939dd4a186a79d2aacbe382a618b22f753`), `SECURITY.md` (`6c0eb5313d4f00069990d0ba989ba29d6f7b369e711c874650c8539db70f1522`), `THREAT_MODEL.md` (`c319b68808ec355ddeb5d6b0d51606b14707d0152e65ed1fe98fdde1a1bea504`), `TEST_GATE_STANDARD.md` (`664c858814b6efe7954ae288e30a87bf4f5b0e70eb7bd225d5b2361bc4f2f0ac`). Note: `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `SECURITY.md`, `THREAT_MODEL.md`, and `TEST_GATE_STANDARD.md` were read in full during prior Phase 3 sessions; `PERMISSIONS.md` was checked by targeted keyword search (`L-12`).
 - `DATA_GOVERNANCE.md` §3.2 describes a `data/raw/manifest.json` checksum registry. Phase 3 per-dataset manifests (§12) are a different artifact. Their relationship for real data is deferred to Sub-Phase 3B (decision D-12).
@@ -1178,3 +1180,3 @@
 
-`report.json` uses project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed. `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.
+`report.json` is proposed to use project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed; this policy remains open pending owner confirmation under `D-17` (not owner-approved). `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.
 
@@ -1233,3 +1235,3 @@
 
-Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**. Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).
+Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**, which is a **provisional, unmeasured, and unenforced** target (`D-03`, `L-02`). Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).
 
@@ -1914,3 +1916,3 @@
 
-Revision 19 findings reviewed: **15** (14 reconstructed + 1 NOT VERIFIED). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.
+Revision 19 findings reviewed: **15** (14 reconstructed findings `R19-A`–`R19-N` + 1 `NOT VERIFIED` `R19-O`; not independently verified against an external review log). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.
 
@@ -2113,4 +2115,4 @@
 
-**REVISION 21 — READY FOR INDEPENDENT DESIGN REVIEW**
-
-This declaration means only that Rev21 is complete enough to be reviewed: the 15 Rev19 findings (14 reconstructed areas plus 1 NOT VERIFIED) are addressed, one is NOT VERIFIED, two are PARTIALLY RESOLVED (E, L), nothing is UNRESOLVED, and every limitation and open decision is disclosed in §25 and §29. It is not an approval, and it does not authorize Sub-Phase 3A or 3B. The author did not run any test; none exists.
+**REVISION 22 — READY FOR INDEPENDENT DESIGN REVIEW**
+
+This declaration means only that Rev22 is complete enough to be reviewed: 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) are addressed, 1 (`R19-O`) is `NOT VERIFIED`, 2 (`R19-E`, `R19-L`) are `PARTIALLY RESOLVED`, 0 are `UNRESOLVED`, and every limitation and open decision is disclosed in §25 and §29. It is **DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED**. **Sub-Phase 3B is NOT AUTHORIZED.** All 9 Sub-Phase 3A acceptance criteria (§27) remain **unmet**. The author did not run any test; none exists.
```

## Exact Source Sections from Revision 22 (§1, §3.4, §13–§14, §18–§22, §25–§30)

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

### 3.4 Governance observations that Rev20 cannot fix

- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag and `HEAD` both identify commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. The working tree is non-clean (`M docs/ARCHITECTURE.md` + untracked Phase 3 docs), and `PROJECT_STATE.md` is stale, but these workspace discrepancies do not alter the frozen commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. Frozen governance files must not be changed by this task (decision D-11).
- Baseline governance document SHA-256 hashes (verified): `PROJECT_CHARTER.md` (`136c4993ae2f83738eeb1444d9d74ec911a60d6ad8cf4f16ddc77a3e707e478f`), `ARCHITECTURE.md` (`bd63bbe396cda75c551270238d7b4cabf3c86186351f3c45f207cf933100c03a`), `PERMISSIONS.md` (`544202cbaca8510bdc7bdbfe3a4881939dd4a186a79d2aacbe382a618b22f753`), `SECURITY.md` (`6c0eb5313d4f00069990d0ba989ba29d6f7b369e711c874650c8539db70f1522`), `THREAT_MODEL.md` (`c319b68808ec355ddeb5d6b0d51606b14707d0152e65ed1fe98fdde1a1bea504`), `TEST_GATE_STANDARD.md` (`664c858814b6efe7954ae288e30a87bf4f5b0e70eb7bd225d5b2361bc4f2f0ac`). Note: `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `SECURITY.md`, `THREAT_MODEL.md`, and `TEST_GATE_STANDARD.md` were read in full during prior Phase 3 sessions; `PERMISSIONS.md` was checked by targeted keyword search (`L-12`).
- `DATA_GOVERNANCE.md` §3.2 describes a `data/raw/manifest.json` checksum registry. Phase 3 per-dataset manifests (§12) are a different artifact. Their relationship for real data is deferred to Sub-Phase 3B (decision D-12).

---

## 13. Streaming Reader and Atomic Publication (resolves R19-A, R18-RV-01, R18-RV-02)

### 13.1 The defect in the Rev19 design

Rev19 verified the file in Pass 1, then in Pass 2 yielded records while hashing again, comparing the Pass 2 digest only at EOF. The final digest is known only after the last record has been yielded. If it mismatched, earlier records had already reached consumers, and those side effects cannot be retracted. Metadata checks do not prove immutability either. Rev20 does not repeat that design.

### 13.2 Options considered

| Option | Verified object | Why accepted / rejected |
| :--- | :--- | :--- |
| A. Immutable snapshot copy | A private copy of the file, made then verified | Needs up to 430 MB of temp disk. On Windows with only the standard library, the copy cannot be made OS-immutable (no share-mode control without `ctypes`/ACL work), so a same-user process could still alter it after verification; the copy would need the same re-verification anyway. **Rejected.** |
| B. Private staging store | Decoded records written to a private store | Same disk cost, a second serialization format, and the same post-verification tampering window. **Rejected.** |
| **C. Verify-then-read with chunk digests (selected)** | The *byte sequence read*, identified by SHA-256 of the whole file plus a digest of every 64 KiB chunk | Needs no temp disk. The guarantee depends on content equality, not on the file staying unchanged, and works the same on any filesystem. |

### 13.3 Definitions

- **Chunk:** a fixed 64 KiB (`65_536`-byte) window of the file at offset `i × 65_536`; the last chunk is shorter.
- **Verified Byte Sequence (VBS):** the byte string `S` of length `E` whose SHA-256 equals `manifest.file_sha256`, together with the chunk table `T`, where `T[i] = SHA-256(S[i×65536 : (i+1)×65536])`. `T` is held in memory as one `bytearray` of `32 × ceil(E/65536)` bytes.
- **Externally visible:** any model object, field value, or record-derived data handed to code outside the reader, written to disk, a log or an exception message. Exception messages may carry the record index, byte offset and field name only — never field values.
- **Publication boundary:** the state change `VERIFYING → ADMITTED`. No model object exists outside the reader's private decoder before it.

### 13.4 Algorithm

**Verification pass (state `VERIFYING`) — zero publication.** Open data file `rb`, hold the handle. Open and verify the manifest (§12). Then for each chunk:
1. Read exactly `min(65536, remaining)` bytes. A short read → `TruncatedDatasetError`; an `OSError` → `StreamIOError`.
2. Update the whole-file SHA-256; append the chunk's SHA-256 to `T`.
3. Feed the bytes to the private decoder: header (§10), every record's type/domain/sequence checks (§6), tick group buffer (§6.6). For CSV also re-serialize each row to canonical wire bytes and update the wire-stream SHA-256 (§11.1). Decoded objects are validated and **discarded**.

After the last chunk: probe `read(1)` for extra bytes (`TrailingBytesError`); compare file SHA-256 to `file_sha256` (`DatasetCorruptionError`); run the §12.5 checks. Only if every check passed does the reader create the snapshot token `(dataset_id, E, N, T)` and move to `ADMITTED`. Any failure moves to `FAILED` and starts quarantine (§18).

**Delivery pass (states `ADMITTED → DELIVERING`).** Seek the same handle to offset 0. For each chunk `i`:
1. Read the chunk; compute `SHA-256(chunk)` over the in-memory bytes.
2. If the length differs from the verified length → `TruncatedDatasetError`; if the digest differs from `T[i]` → `SourceMutatedError`; read error → `StreamIOError`. State → `FAILED`; quarantine starts; **no record from this chunk is delivered**.
3. Only now append the bytes to the decoder. The decoder yields each record whose bytes lie entirely within already-verified chunks. Both binary records and CSV rows straddling chunks `i` and `i+1` are held in the fixed carry buffer (§19.1) and decoded **only after both chunk `i` and chunk `i+1` pass digest verification**; if chunk `i+1` fails verification (`SourceMutatedError` / `TruncatedDatasetError`), the straddling record/row is never decoded or yielded. Records are decoded **from the same in-memory bytes that were just hashed**, so no gap exists between "checked" and "used".
4. Each yielded model is re-validated; because the bytes are identical to verified bytes, a failure here indicates an implementation defect and raises `DatasetCorruptionError` (state `FAILED`).

`finalize()` (called by the consumer after the iterator is exhausted): re-checks the delivered record count equals `N` and chunks verified equals `len(T)`, re-probes EOF, and returns `CompletionReceipt(dataset_id, record_count, byte_count)`; state → `COMPLETED`. Failures: `IncompleteConsumptionError` (fewer than `N` records delivered), `TrailingBytesError` (bytes appended after admission), `SourceMutatedError`.

### 13.5 State machine

| State | Event | Next state |
| :--- | :--- | :--- |
| `NEW` | `verify()` | `VERIFYING` |
| `VERIFYING` | all checks pass | `ADMITTED` |
| `VERIFYING` | any exception | `FAILED` |
| `ADMITTED` | `records()` (once) | `DELIVERING` |
| `DELIVERING` | iterator exhausted, then `finalize()` succeeds | `COMPLETED` |
| `DELIVERING` | any exception | `FAILED` |
| `DELIVERING` | consumer abandons iteration, or `close()` | `CLOSED` (incomplete; `finalize()` raises `IncompleteConsumptionError`; not an integrity failure, no quarantine) |
| `ADMITTED`, `COMPLETED` | `close()` | `CLOSED` |
| `FAILED` | any call except `close()` | `StreamPermanentlyFailedError` (`close()` releases the handle) |
| any state | out-of-order call (e.g. `records()` in `NEW`, second `records()`) | `StreamStateError`; state unchanged |

The reader accepts no caller-supplied offsets or progress counters. At most **2** readers may be open per process (`ResourceLimitExceededError`).

### 13.6 The invariant, and exactly what is guaranteed

**Invariant.** *No record is yielded to any caller prior to complete whole-file verification (`VERIFYING → ADMITTED`), and every yielded record is decoded exclusively from in-memory bytes whose SHA-256 digest matched the verified chunk table `T`.*

Why it holds under the stated assumptions:
1. Every record is created only after `VERIFYING → ADMITTED`, which requires the whole-file digest, record-level checks, sequence checks and manifest bindings to have passed over the **entire** file.
2. Every delivered record is decoded from bytes whose chunk digest was re-computed in memory and matched to the digest recorded during step 1. The decoded bytes therefore equal the verified bytes (assuming SHA-256 collision resistance and no write access to the reader's process memory).

What is **not** guaranteed, stated plainly:
- If the source changes after admission, the consumer receives a **prefix** of the verified dataset followed by an exception. Every delivered record is still a member of the verified dataset, byte-identical, in order. The consumer has not been given a corrupt record, but it has not been given the whole dataset.
- A consumer that persists records as they arrive therefore may persist a prefix. **Consumer protocol (normative):** any component that makes results durable or visible must use `AtomicDatasetSink(target_path, manifest_path, fs_ops)` (the engine-provided atomic persistence primitive used by generator §15.9 and aggregator §16.3). `AtomicDatasetSink` writes to `.partial` files with `'xb'`, requires a `CompletionReceipt` from `reader.finalize()` in `commit(receipt)` before `flush`/`os.fsync` and `os.replace` (data first, manifest second), and automatically deletes its own `.partial` files on any exception or uncommitted exit. Owner decision D-02 records that atomic persistence is the consumer's responsibility and that a streaming all-or-nothing API is not offered (it would need `O(N)` memory: about 800 MB of model objects for 1,000,000 bars).

### 13.7 Failure behavior

| Event | Behavior |
| :--- | :--- |
| Process crash during `VERIFYING` | Nothing was delivered; no staging data exists. The next run starts from `NEW`. |
| Process crash during `DELIVERING` | The consumer holds, at most, a prefix of verified records and (per protocol) an uncommitted private temporary output. The engine holds no persistent reader state. |
| Source modified during `VERIFYING` | The whole-file digest covers the bytes actually read. Altered bytes fail the digest (`DatasetCorruptionError`); a modification that leaves the digest equal to the manifest means the bytes read equal the verified dataset, which is the object that is then admitted. |
| Source modified, truncated or extended after admission | Detected at the first affected chunk (`SourceMutatedError` / `TruncatedDatasetError`) or at `finalize()` (`TrailingBytesError`). |
| Source replaced (new file at the same path) | The reader keeps reading its already-open handle. On Windows, replacing an open file usually fails for the writer; on POSIX the old inode stays readable. The design does **not rely** on either (characterization test `RDR-26`). Any bytes delivered still come from the handle and match `T`. |
| I/O error at any point | `StreamIOError`, `FAILED`. |
| Destination changes | The reader has no destination. Quarantine destinations are covered by §18; generator outputs by §15.9. |
| Incomplete staging data | The reader creates no staging data. Quarantine and generator partial files are handled in §18.5 and §15.9. |

### 13.8 Platform fit (Windows, CPython 3.12.3, standard library only)

The design uses sequential `read`, `seek` on one handle, in-memory `hashlib`, and no file locking, share-mode control, memory mapping or `ctypes`. Its guarantee does not depend on NTFS semantics. Cost: the file is read and hashed twice.

Proposed tests: `RDR-01..RDR-28`, `TCK-01..TCK-10`, `BAR-01..BAR-15`.

---

## 14. File Integrity and Mutation Protection (resolves R19-A, X-13)

| Threat | Treatment |
| :--- | :--- |
| In-place edit during or after verification | Whole-file digest during `VERIFYING`; per-chunk digest before every chunk is decoded during delivery (§13.4). |
| Truncation | Short read → `TruncatedDatasetError`; also `stat` size versus `byte_count` as a fast pre-check, never as proof. |
| Extension / trailing garbage | EOF probe at verification and at `finalize()` → `TrailingBytesError`. |
| Replacement or rename of the path | Reader keeps its open handle; behavior not relied upon (§13.7). Path is resolved with `os.path.realpath` once, before opening, and must lie under an allowed root (§26). |
| Symlink / junction substitution | The resolved real path is what gets checked; a link leading outside allowed roots or into `data/real` or a `holdout` path → `ForbiddenPathError`. |
| Metadata (`st_size`, `st_mtime_ns`, inode) | Hints for early failure only. They are never evidence of immutability. |
| Advisory locking | **Removed as a requirement.** Rev19's claim of a shared advisory lock was inaccurate: `msvcrt.locking` is a mandatory byte-range lock with no shared mode, and `fcntl` does not exist on the target. Integrity does not depend on locks. |
| I/O failure | `OSError` is wrapped as `StreamIOError` (original chained). State `FAILED`. |
| Consumer side effects | §13.6 consumer protocol. |
| Memory tampering inside the process, SHA-256 collisions | Out of scope; stated assumptions. |

---

## 18. Quarantine State Machine and Recovery (resolves R19-D, X-05, R18-RV-15)

### 18.1 Policy (supersedes Rev19 §21)

1. **The engine never moves, renames, truncates or deletes a source file.** Rev19 §21.4 unlinked the source after a failed copy; that could destroy the only evidence and conflicts with DATA_GOVERNANCE §3.2.
2. Quarantine **copies** the evidence set: the data file and, if present, the manifest.
3. The reader is `FAILED` **before** quarantine starts. Nothing in quarantine can change that, and no code path leads from quarantine to `ADMITTED`. Re-reading the same bad bytes fails verification again, so removing the source is not needed to prevent re-admission.
4. The engine never deletes any file under `data/quarantine/`. Owner decision D-01 records this copy-only policy.

### 18.2 Layout and naming

Work area `data/quarantine/incoming/<id>/`; published area `data/quarantine/<id>/`. `<id>` is 32 lowercase hex characters from `os.urandom(16)` (no clock, per G9). Contents: `evidence/data.bin`, `evidence/manifest.json` (if present), `report.json`. Directory mode `0o700` is requested; Windows ignores POSIX mode bits and inherits the parent ACL (L-11).

### 18.3 States

| State | Meaning | Source file |
| :--- | :--- | :--- |
| `Q0 SOURCE_INTACT` | Reader `FAILED`; quarantine not yet started | intact |
| `Q1 TRANSFER_STARTED` | `incoming/<id>/` created | intact |
| `Q2 DEST_PARTIAL` | A `.partial` evidence file is being written | intact |
| `Q3 DEST_WRITTEN` | All bytes written, flushed and `os.fsync`ed | intact |
| `Q4 DEST_VERIFIED` | Copy re-read; size and SHA-256 equal what was written | intact |
| `Q5 DEST_PUBLISHED` | `incoming/<id>` atomically renamed to `quarantine/<id>` | intact |
| `QOK QUARANTINED` | Report written and published (terminal success) | intact |
| `QOK2 QUARANTINED_NO_REPORT` | Evidence published, report write failed (terminal) | intact |
| `QS SKIPPED` | Oversize evidence or policy refusal; metadata report only (terminal) | intact |
| `QF QUARANTINE_FAILED` | A step failed (terminal); anything written stays in place | intact |
| `QR RECOVERY_REQUIRED` | A startup scan found leftovers under `incoming/` | intact (or externally removed) |

### 18.4 Procedure and failure handling

1. **Admission to quarantine:** compute the evidence size. If it exceeds the file limits of §19 → `QS`. Sum existing regular-file sizes across both published `data/quarantine/<id>/` and `data/quarantine/incoming/<id>/` using `os.walk(..., followlinks=False)` (any unexpected symlink/junction inside `data/quarantine/` is rejected with `QuarantineFileSystemError` `GQE-057`, and any `OSError` is wrapped in `QuarantineFileSystemError` `GQE-057`); if existing usage plus the new need exceeds 5 GiB (`5_368_709_120`) → `QF` with `QuarantineStorageExhaustedError` (`GQE-058`).
2. **Create work directory:** `os.mkdir(incoming/<id>)` (fails if it exists). `FileExistsError` → new id, up to 8 attempts, then `QF` with `QuarantineFileSystemError`. Permission or other `OSError` → `QF` with `QuarantineFileSystemError`.
3. **Copy:** open the source with a *separate* read handle, open `<name>.partial` with `'xb'`, copy in 64 KiB blocks, hashing the bytes written. `ENOSPC` → `QuarantineStorageExhaustedError`; any other `OSError`, or a source that vanishes or shrinks mid-copy → `QuarantineFileSystemError`.
4. **Flush and `os.fsync`.**
5. **Verify:** reopen the partial copy, hash it, compare size and digest with those written → mismatch is `QuarantineVerificationError`. (The copy digest is **not** required to equal any digest of the source, because the source may be corrupt or changing. The report records both.)
6. **Name the evidence file:** `os.replace(<name>.partial, <name>)` inside the work directory.
7. **Report:** write `report.json.partial`, `fsync`, `os.replace`. Failure here → continue and end in `QOK2`.
8. **Publish:** `os.replace(incoming/<id>, quarantine/<id>)`. The destination did not exist, so nothing is overwritten. Failure → `QF` with `QuarantineFileSystemError`; the complete evidence remains under `incoming/<id>`.
9. The outcome is stored on the reader (`quarantine_outcome`) and attached to the primary exception with `add_note()`. **The primary integrity exception is always the one raised.** The quarantine exceptions are raised to the caller only by the quarantine API itself.

| Scenario | State reached | What remains | Source | Reader | Recovery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Partial copy (write error mid-file) | `QF` | `<name>.partial` kept | intact | `FAILED` | Owner inspects `incoming/<id>`; engine deletes nothing |
| Disk exhaustion (`ENOSPC`) | `QF`, `QuarantineStorageExhaustedError` | partial kept | intact | `FAILED` | Owner frees space; evidence is still the source |
| Permission denied (create or write) | `QF`, `QuarantineFileSystemError` | whatever was created | intact | `FAILED` | Owner fixes permissions |
| Rename failure (step 6 or 8) | `QF`, `QuarantineFileSystemError` | verified evidence in `incoming/<id>` | intact | `FAILED` | Owner moves the directory by hand |
| Destination collision | retry with a new id, then `QF` after 8 | nothing overwritten | intact | `FAILED` | Investigate `data/quarantine/` |
| Copy hash mismatch | `QF`, `QuarantineVerificationError` | partial kept, not published | intact | `FAILED` | Owner re-runs after fixing storage |
| Report write failure | `QOK2` | published evidence, no report | intact | `FAILED` | Owner writes the report by hand if desired |
| Crash interruption | next startup scan: `QR` | `incoming/<id>` contents | intact | n/a (process gone; any new reader starts at `NEW`) | §18.5 |
| Source and destination both fail (source unreadable *and* copy fails) | `QF` | whatever exists | **not modified by the engine** | `FAILED` | Owner restores from backup; engine never admits |
| Oversize evidence | `QS` | metadata-only report if writable | intact | `FAILED` | Owner handles manually |

In every row the reader remains `FAILED` and no record was delivered.

### 18.5 Recovery

`scan_quarantine_incoming()` is a read-only function. It lists entries under `data/quarantine/incoming/` and classifies each as: (a) only `.partial` files (incomplete copy), (b) complete evidence files but not published, or (c) otherwise. It returns a report and raises nothing. **It never deletes, renames or promotes anything.** Leftovers do not block other datasets from being read. Auto-deletion is prohibited because, if the source was removed externally while a copy was only partial, that partial may be the sole remaining evidence. The owner decides to delete or promote.

### 18.6 `report.json`

`report.json` is proposed to use project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed; this policy remains open pending owner confirmation under `D-17` (not owner-approved). `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.

| # | Field | Type | Rule / Content |
| :--- | :--- | :--- | :--- |
| 1 | `schema_version` | `int` | Exactly `1` |
| 2 | `engine_version` | `str` | Engine version identifier |
| 3 | `outcome` | `str` | Terminal quarantine state (`QOK`, `QOK2`, `QS`, `QF`) |
| 4 | `primary_error_code` | `str` | Registered code `GQE-nnn` |
| 5 | `primary_error_class` | `str` | Registered exception class name |
| 6 | `record_index` | `int \| None` | 0-based record index if known, else `null` |
| 7 | `byte_offset` | `int \| None` | Byte offset in file if known, else `null` |
| 8 | `field_name` | `str \| None` | Failing field name if known, else `null` |
| 9 | `source_relpath` | `str` | Project-relative POSIX path of source data file |
| 10 | `manifest_relpath` | `str \| None` | Project-relative POSIX path of manifest if present, else `null` |
| 11 | `source_computed_sha256` | `str \| None` | Partial or full source SHA-256 computed before failure, else `null` |
| 12 | `evidence` | `list[dict]` | List of `{role, size, copy_sha256}` objects for copied evidence files |
| 13 | `reader_state_history` | `list[str]` | Ordered list of reader states traversed |
| 14 | `wall_clock_utc` | `str` | ISO-8601 UTC timestamp from `clock_fn` (informational only) |

### 18.7 Windows notes

`os.replace` is atomic for same-volume renames on NTFS. If `data/quarantine` were a junction to another volume, `os.replace` fails and the outcome is `QF`; Rev19's copy-then-unlink cross-device fallback is deleted, because no source rename is ever needed. Directory `fsync` is unavailable, so after power loss the rename may or may not be durable; the entry is then found either under `incoming/` (scanned) or under the published area.

Proposed tests: `QUA-01..QUA-19`.

---

## 19. Resource Limits and Memory Accounting (resolves R19-L, R19-M, X-07, X-14, X-16)

### 19.1 Limits

| Resource | Limit | Derivation | Enforcement | On excess |
| :--- | :--- | :--- | :--- | :--- |
| Bar records per file | 1,000,000 | design cap | header check before any allocation | `ResourceLimitExceededError` |
| Tick records per file | 10,000,000 | design cap | header check | same |
| Max valid binary file | bars `104_000_038` B; ticks `430_000_034` B | `22+16+1e6×104`; `18+16+1e7×43` | `stat` and length formula | `TruncatedDatasetError` / `TrailingBytesError` |
| Binary sanity cap | `524_288_000` B | 500 MiB, never binding | `stat` before reading | `ResourceLimitExceededError` |
| CSV file | `209_715_200` B (valid max `205_000_210`) | §11.4 | `stat` and read count | same |
| CSV row | 256 B incl. terminator (valid max 205) | §11.4 | line buffer capped at 257 B | same |
| Manifest | 65,536 B (generated manifests are about 0.6–0.7 KB) | design cap | read at most 65,537 B | `ResourceLimitExceededError` |
| Reader chunk | 65,536 B | design | fixed buffer | — |
| Chunk-digest table | `32 × ceil(E/65536)` B: bars `50,784`, ticks `209,984`, CSV `100,128` (max valid files) | §13.3 | sized from `E` after the length check | — |
| Record carry buffer | `<= 103` B (bar), `<= 42` B (tick), `<= 257` B (CSV line) | partial record at a chunk edge | structural | — |
| Tick group buffer | 1,000 signatures of 32 B | §6.6 | set size check | `FeedFloodingError` |
| Aggregation working set | 3 bars | §16 | structural | — |
| Concurrent readers | 2 | design | counter | `ResourceLimitExceededError` |
| Quarantine area | 5 GiB | design | sum of sizes before copy | `QuarantineStorageExhaustedError` |
| Quarantine need per incident | evidence size (`<= 500 MiB + 64 KiB`) | copy of data and manifest | pre-check | as above |
| Staging area | **none** (Rev19's 1 GB staging quota is removed; the reader needs no staging) | §13 | — | — |
| Generator scratch | one `.partial` equal to the output size (`<= 104_000_038` B for bars) | §15.9 | structural | `OutputExistsError` / OS error |

Chunk-table sizes use `ceil(104_000_038/65_536) = 1,587`, `ceil(430_000_034/65_536) = 6,562`, `ceil(205_000_210/65_536) = 3,129` chunks times 32 B.

### 19.2 Working-memory estimate (theoretical)

Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**, which is a **provisional, unmeasured, and unenforced** target (`D-03`, `L-02`). Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).

### 19.3 What the "64 MiB RSS" figure means

| Tier | Definition | How it would be measured |
| :--- | :--- | :--- |
| Application working memory | Python heap objects allocated by engine code | `tracemalloc` peak in a resource test (target `<= 8 MiB`) |
| Python runtime baseline | Interpreter plus imported stdlib modules, idle | Process working set after importing the engine, before reading (`RES-05`) |
| Native allocations | `hashlib`/OpenSSL contexts, I/O buffers, C-level data | Not visible to `tracemalloc`; visible only in the working set |
| File buffers | OS page cache | Not part of the process working set because no memory mapping is used |
| Process "RSS" | Windows `PeakWorkingSetSize` of the Python process running the full verify-and-deliver cycle of the maximum dataset | Resource-test harness only, using `ctypes` to call `GetProcessMemoryInfo` (`psapi`) |

- **Provisional acceptance target, not a guarantee:** peak working set `<= 64 MiB`. Rev19's runtime baseline of "about 20–30 MB" is an unverified estimate; the real baseline on the target machine must be measured first (decision D-03).
- **Enforcement:** the engine enforces *structural* bounds (counts, buffer sizes, limits above), which prevent growth. It does **not** enforce a process-wide memory cap; CPython has no portable hard memory limit, and Windows Job Objects (via `ctypes`) are out of scope. The 64 MiB figure is therefore checked by the Test Gate, not enforced at run time.
- **Measurement points:** (1) idle interpreter, (2) after importing the engine, (3) peak during `VERIFYING`, (4) peak during `DELIVERING`, (5) after `close()`.
- **If measurement is unavailable** (for example `ctypes` or `psapi` cannot be used): the resource tests report **NOT VERIFIED**, and the Test Gate result is REVIEW, never PASS (TEST_GATE_STANDARD: incomplete evidence → REVIEW). Engine behavior does not change.

Proposed tests: `RES-01..RES-12`.

---

## 20. Complete Proposed Test Matrix

**Every test in this section is PROPOSED. None has been written, run or passed. Executed tests: 0.** (The 41 Phase 1–2 tests in `PHASE2_TEST_GATE.md` are unrelated to this specification.)

### 20.1 Legend (applies to every row)

| Code | Meaning |
| :--- | :--- |
| **Kind** | `G` golden vector · `B` boundary · `N` negative · `P` property (fixed deterministic sample, stated) · `I` integration · `R` resource · `F` fault injection |
| **P0** | Fresh interpreter; default `Decimal` context (`prec 28`); no files |
| **P1** | Temporary directory holding a verified dataset and its manifest (golden or generated) |
| **P2** | P1 plus an injection hook (I/O error, byte mutation between chunks) |
| **P3** | Temporary quarantine area plus injection hooks for each quarantine step |
| **P4** | Reference profile `US_EASTERN_2026_TEST` (§9.5) |
| **F1** | Fails if no exception is raised where one is expected |
| **F2** | Fails if a different exception class is raised |
| **F3** | Fails if a returned value or byte string differs from Expected |
| **F4** | Fails if observable state or side effects differ (reader state, consumer delivery log, files on disk) |
| **F5** | Fails if the property is violated for any case in the stated sample |
| **Exc / State** | The registered exception (§17) or state transition the test asserts; `—` means none |

Column order in every table: ID · Req · Kind · Purpose · Pre · Input · Expected assertion · Fails if · Exc / State. The component is the table heading. Requirement IDs are defined in §21.1.

### 20.2 Decimal (`DEC`, 22)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEC-01` | REQ-DEC-01 | G | Accept canonical text | P0 | `parse_price_text("2045.12345")` | `Decimal("2045.12345")`; `str()` equals input | F3 | — |
| `DEC-02` | REQ-DEC-01 | N | Trailing fractional zero | P0 | `"2045.10"`, `"100000.00000"`, `"1.0"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-03` | REQ-DEC-01 | N | Scale 6 text | P0 | `"2045.123456"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-04` | REQ-DEC-01 | N | Sign forms | P0 | `"-0"`, `"-0.0"`, `"-1"`, `"+1"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-05` | REQ-DEC-01 | N | Exponent notation | P0 | `"1e5"`, `"1E+3"`, `"2E-3"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-06` | REQ-DEC-01 | N | Non-finite text | P0 | `"NaN"`, `"sNaN"`, `"Infinity"`, `"-Infinity"`, `"inf"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-07` | REQ-DEC-01 | N | Malformed shapes | P0 | `""`, `" 1"`, `"1 "`, `"01"`, `"00.5"`, `".5"`, `"5."`, `"1,5"`, Arabic-Indic digits | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-08` | REQ-DEC-01 | N | Integer part over 6 digits | P0 | `"1000000"`, `"1234567.1"` | rejected | F1 F2 | `DecimalGrammarError` |
| `DEC-09` | REQ-DEC-03 | B | Grammatical edges versus domain | P0 | `"0"`, `"0.00001"`, `"100000"`, `"100000.00001"` | all parse at L1; `check_price_domain` rejects `"0"` and `"100000.00001"`, accepts the others | F1 F2 F3 | `InvalidPriceBoundsError` |
| `DEC-10` | REQ-DEC-02 | N | Trailing zero in object | P0 | `Decimal("2045.10")`, `Decimal("0.00")` | rejected | F1 F2 | `DecimalNonCanonicalError` |
| `DEC-11` | REQ-DEC-02 | N | Positive exponent object | P0 | `Decimal("1E+3")`, `Decimal("5E+1")` | rejected | F1 F2 | `DecimalNonCanonicalError` |
| `DEC-12` | REQ-DEC-02 | N | Negative zero object | P0 | `Decimal("-0")`, `Decimal("-0.00000")` | rejected | F1 F2 | `DecimalNonCanonicalError` |
| `DEC-13` | REQ-DEC-02 | N | Scale above 5 object | P0 | `Decimal("1.000001")`, `Decimal("2045.123456")` | rejected, never rounded | F1 F2 | `DecimalPrecisionLossError` |
| `DEC-14` | REQ-DEC-02 | N | Non-finite objects | P0 | `Decimal("NaN")`, `Decimal("sNaN")`, `Decimal("Infinity")`, `Decimal("-Infinity")` | rejected | F1 F2 | `NonFinitePriceError` |
| `DEC-15` | REQ-DEC-02 | N | Wrong types | P0 | `True`, `False`, `1`, `1.5`, `"2000"`, `None`, a `Decimal` subclass instance | rejected; also an instance of built-in `TypeError` | F1 F2 | `FieldTypeError` |
| `DEC-16` | REQ-DEC-03 | B | Price domain | P0 | `Decimal("0")`, `Decimal("-1")`, `Decimal("100000.00001")`, `Decimal("1000000")` rejected; `Decimal("100000")`, `Decimal("0.00001")` accepted | as stated | F1 F2 F3 | `InvalidPriceBoundsError` |
| `DEC-17` | REQ-DEC-04 | G | `price_to_wire` values | P0 | `Decimal("2000.12345")`, `Decimal("100000")`, `Decimal("0.00001")`, `Decimal("2045")` | `200012345`, `10000000000`, `1`, `204500000` | F3 | — |
| `DEC-18` | REQ-DEC-04 | N | No domain bypass in `price_to_wire` | P0 | `Decimal("0")`, `Decimal("-1")`, `Decimal("100000.00001")`, `Decimal("1E+3")`, `Decimal("2045.10")`, `True` | each rejected with the class of its failing layer | F1 F2 | `InvalidPriceBoundsError`, `DecimalNonCanonicalError`, `FieldTypeError` |
| `DEC-19` | REQ-DEC-04 | G | `wire_to_price` canonical output | P0 | `200012345`, `100`, `100000000`, `1`, `10000000000` | `Decimal("2000.12345")`; `str` `"0.001"`; `str` `"1000"` (not `1E+3`); `"0.00001"`; `"100000"` | F3 | — |
| `DEC-20` | REQ-DEC-04 | N | `wire_to_price` invalid input | P0 | `0`, `-1`, `10_000_000_001`, `2**63`; `True`, `1.0`, `"5"`, `None` | first group `InvalidPriceBoundsError`; second group `FieldTypeError` | F1 F2 | `InvalidPriceBoundsError`, `FieldTypeError` |
| `DEC-21` | REQ-DEC-04 | P | Round trip | P0 | Boundary wires `1, 2, 99999, 100000, 100001, 9999999999, 10000000000` plus 9,993 values from a fixed LCG sequence in `[1, 10^10]` | `price_to_wire(wire_to_price(w)) == w` and the text matches §7.2 | F5 | — |
| `DEC-22` | REQ-DEC-05 | I | Same result on every path | P0 | The 12 invalid inputs of `DEC-02..DEC-14` fed through model constructor, CSV field, binary decode, generator `initial_mid` and aggregation input | same class per input on every path (CSV: `MalformedCSVError` with the Decimal error as `__cause__`) | F2 | all of §7 |

### 20.3 Timestamps and civil time (`TSP`, 12)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TSP-01` | REQ-TSP-02 | G | Reference epoch | P0 | `civil_to_epoch_ns(2026,3,8,7,0,0,0)` | `1772953200000000000` | F3 | — |
| `TSP-02` | REQ-TSP-02 | B | INT64_MAX | P0 | `(2262,4,11,23,47,16,854775807)` | `9223372036854775807` | F3 | — |
| `TSP-03` | REQ-TSP-02 | B | Just beyond range | P0 | `(…,854775808)`, `(2262,4,12,0,0,0,0)`, `(2263,1,1,0,0,0,0)`, `(1969,12,31,23,59,59,0)` | rejected | F1 F2 | `TimestampOverflowError` |
| `TSP-04` | REQ-TSP-01 | B | Zero and minimum | P0 | `(1970,1,1,0,0,0,0)` and `(1970,1,1,0,0,0,1)` | first rejected; second returns `1` | F1 F2 F3 | `InvalidTimestampError` |
| `TSP-05` | REQ-TSP-02 | G | Leap days | P0 | `2024-02-29T12:00:00`, `2000-02-29T12:00:00` via `civil_to_epoch_sec` | `1709208000`, `951825600` | F3 | — |
| `TSP-06` | REQ-TSP-02 | N | Impossible dates | P0 | `2100-02-29`, `2023-02-29`, `2026-04-31`, month 0, month 13, day 0 | rejected | F1 F2 | `InvalidCalendarDateError` |
| `TSP-07` | REQ-TSP-02 | N | Component ranges | P0 | hour 24, minute 60, second 60, nano `10**9`, nano -1 | rejected | F1 F2 | `InvalidCalendarDateError` |
| `TSP-08` | REQ-TSP-02 | N | Component types | P0 | `True`, `1.0`, `"2026"` for each component | rejected | F1 F2 | `FieldTypeError` |
| `TSP-09` | REQ-TSP-01 | N | Timestamp validator | P0 | `True`; `0`, `-1`, `INT64_MAX+1`; `1`, `INT64_MAX` | first `FieldTypeError`; next three `InvalidTimestampError`; last two accepted | F1 F2 F3 | `FieldTypeError`, `InvalidTimestampError` |
| `TSP-10` | REQ-TSP-02 | B | Seconds bound | P0 | `civil_to_epoch_sec` of `2262-04-11T23:47:16` and `2262-04-12T00:00:00` | `9223372036`; overflow | F1 F2 F3 | `TimestampOverflowError` |
| `TSP-11` | REQ-TSP-03 | B | Derived end overflow | P0 | bar start `9223372020000000000` (aligned) | end would exceed INT64_MAX → rejected; start `9223371960000000000` accepted | F1 F2 F3 | `TimestampOverflowError` |
| `TSP-12` | REQ-TSP-02 | P | Round trip against inverse | P0 | 1,000 civil values from a fixed LCG sequence; test-only `civil_from_days` inverse | forward then inverse returns the input | F5 | — |

### 20.4 DST (`DST`, 26)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DST-01` | REQ-DST-01 | G | Reference profile valid | P4 | build `US_EASTERN_2026_TEST` | accepted | F1 | — |
| `DST-02` | REQ-DST-01 | N | Types | P0 | `bool` coverage start, `float` offset, `str` transition second, `list` transitions | rejected | F1 F2 | `FieldTypeError` |
| `DST-03` | REQ-DST-01 | B | Offset range and granularity | P0 | accept `-43200`, `50400`; reject `-43260`, `50460`, `3601`, `1` | as stated | F1 F2 F3 | `InvalidDSTProfileError` |
| `DST-04` | REQ-DST-01 | N | Coverage bounds | P0 | start `0`; start `==` end; start `>` end; end `> INT64_MAX` | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-05` | REQ-DST-01 | B | Transition at or beyond edges | P0 | transition exactly at coverage start; exactly at coverage end; before start; after end | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-06` | REQ-DST-01 | N | Duplicate transitions | P0 | two transitions with equal second | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-07` | REQ-DST-01 | N | Out-of-order transitions | P0 | `T2` listed before `T1` | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-08` | REQ-DST-01 | N | Discontinuity | P0 | first `prev != initial`; `T1.new != T2.prev` | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-09` | REQ-DST-01 | N | No-op transition | P0 | `prev == new` | rejected | F1 F2 | `InvalidDSTProfileError` |
| `DST-10` | REQ-DST-01 | B | Transition count cap | P0 | 4,096 alternating valid transitions; 4,097 | first accepted; second rejected | F1 F2 F3 | `InvalidDSTProfileError` |
| `DST-11` | REQ-DST-02 | B | Zero-transition profile | P0 | initial `-18000`, no transitions | offset `-18000` at start, middle and `end-1`; local time resolves uniquely for either fold | F3 | — |
| `DST-12` | REQ-DST-02 | B | Coverage edges | P4 | `coverage_start_ns - 1`, `coverage_start_ns`, `coverage_end_ns - 1`, `coverage_end_ns` | outside; `-18000`; `-18000`; outside | F1 F2 F3 | `OutsideProfileCoverageError` |
| `DST-13` | REQ-DST-02 | G | Spring transition instant | P4 | `T1·10⁹ - 1`, `T1·10⁹`, `T1·10⁹ + 1` | `-18000`, `-14400`, `-14400` | F3 | — |
| `DST-14` | REQ-DST-02 | G | Autumn transition instant | P4 | `T2·10⁹ - 1`, `T2·10⁹` | `-14400`, `-18000` | F3 | — |
| `DST-15` | REQ-DST-03 | G | Just before the gap | P4 | local `2026-03-08 01:59:59` | `1772953199000000000` | F3 | — |
| `DST-16` | REQ-DST-03 | N | Inside the gap | P4 | local `02:00:00` and `02:59:59.999999999`, both folds | rejected | F1 F2 | `NonexistentTimeError` |
| `DST-17` | REQ-DST-03 | G | After the gap | P4 | local `2026-03-08 03:00:00` | `1772953200000000000` | F3 | — |
| `DST-18` | REQ-DST-03 | G | Ambiguous middle | P4 | local `2026-11-01 01:30:00`, fold 0 and 1 | `1793511000000000000`, `1793514600000000000` | F3 | — |
| `DST-19` | REQ-DST-03 | B | Ambiguous edges | P4 | local `01:00:00` and `01:59:59.999999999`, fold 0 and 1 | `1793509200000000000`/`1793512800000000000`; `1793512799999999999`/`1793516399999999999` | F3 | — |
| `DST-20` | REQ-DST-03 | G | First unambiguous time after the fold | P4 | local `2026-11-01 02:00:00`, fold 0 and 1 | `1793516400000000000` for both | F3 | — |
| `DST-21` | REQ-DST-03 | P | Fold ignored when unique | P4 | local `2026-06-01 12:00:00` and 100 fixed-sample non-boundary times | fold 0 result equals fold 1 result | F5 | — |
| `DST-22` | REQ-DST-04 | N | Fold type and value | P4 | `True`, `False`, `1.0`, `"0"`, `None`; then `2`, `-1` | first group `FieldTypeError`; second group `InvalidFoldError` | F1 F2 | `FieldTypeError`, `InvalidFoldError` |
| `DST-23` | REQ-DST-03 | N | Outside coverage is not a gap | P4 | local `2025-12-31 18:59:59` and `2026-12-31 19:00:00` | rejected | F1 F2 | `OutsideProfileCoverageError` |
| `DST-24` | REQ-DST-03 | B | Candidate overflow | P0 | zero-transition profile (offset `-18000`, coverage to `INT64_MAX`), local `2262-04-11T23:47:16.854775807` | candidate exceeds INT64_MAX, is skipped without wrapping; rejected | F1 F2 | `OutsideProfileCoverageError` |
| `DST-25` | REQ-DST-03 | B | Three candidates | P0 | `TRIPLE_FOLD_TEST` profile, local seconds `1_000_004_000` | rejected | F1 F2 | `AmbiguousTimeError` |
| `DST-26` | REQ-DST-02 | N | `get_active_offset` input checks | P4 | `True`, `1.0`; `0`, `-1`, `INT64_MAX+1` | first group `FieldTypeError`; second group `InvalidTimestampError` | F1 F2 | `FieldTypeError`, `InvalidTimestampError` |

### 20.5 Binary formats (`BIN`, 22)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BIN-01` | REQ-BIN-01 | B | Header length formula | P0 | symbol length 1, 7, 16 | bars `23, 29, 38`; ticks `19, 25, 34` | F3 | — |
| `BIN-02` | REQ-BIN-01 | G | Decode empty-bar header | P0 | hex of §12.6 empty dataset (29 B) | symbol `XAUUSDm`, timeframe `M1`, `N = 0` | F3 | — |
| `BIN-03` | REQ-BIN-01 | N | Wrong magic | P0 | `BADMAGIC`; tick magic in a bar reader and the reverse | rejected | F1 F2 | `HeaderValidationError` |
| `BIN-04` | REQ-BIN-01 | N | Symbol field | P0 | `symbol_len` 0 and 17; bytes `XAU-USD` | first two `HeaderValidationError`; third `InvalidSymbolError` | F1 F2 | `HeaderValidationError`, `InvalidSymbolError` |
| `BIN-05` | REQ-BIN-01 | N | Timeframe field | P0 | `timeframe_len` 1 and 3; values `M2`, `m1` | lengths `HeaderValidationError`; values `InvalidTimeframeError` | F1 F2 | `HeaderValidationError`, `InvalidTimeframeError` |
| `BIN-06` | REQ-BIN-03 | B | Record count caps | P0 | `N = 1_000_001` (bars), `10_000_001` (ticks) | rejected before any record-sized allocation | F1 F2 F4 | `ResourceLimitExceededError` |
| `BIN-07` | REQ-BIN-03 | N | Shorter than header | P1 | file of 28 bytes for a 29-byte header | rejected | F1 F2 | `TruncatedDatasetError` |
| `BIN-08` | REQ-BIN-03 | N | Partial record | P1 | `N = 1` with 103 record bytes; `N = 2` with 1.5 records | rejected | F1 F2 | `TruncatedDatasetError` |
| `BIN-09` | REQ-BIN-03 | N | Trailing bytes | P1 | one extra byte; one extra record-sized block | rejected | F1 F2 | `TrailingBytesError` |
| `BIN-10` | REQ-BIN-02 | G | Decode golden bar record | P0 | 104 bytes of §12.6 | every field equals the §12.6 table | F3 | — |
| `BIN-11` | REQ-BIN-02 | N | Enum bytes | P0 | `gap_prior = 2`; fidelity `0`, `5`; structural `0`, `5`; source `4` | rejected | F1 F2 | `InvalidEnumValueError` |
| `BIN-12` | REQ-BIN-02 | N | Domain failures in a record | P0 | start `0` and negative; a price wire of `0`, `-1`, `10_000_000_001` | timestamps `InvalidTimestampError`; prices `InvalidPriceBoundsError` | F1 F2 | `InvalidTimestampError`, `InvalidPriceBoundsError` |
| `BIN-13` | REQ-BIN-02 | G | Decode golden tick record | P0 | 43 bytes of §10.5 | fields equal the §10.5 description | F3 | — |
| `BIN-14` | REQ-BIN-02 | N | Tick flags | P0 | `0`, `4`, `0x8000`, `0xFFFF` rejected; `1`, `2`, `3` accepted | as stated | F1 F2 F3 | `InvalidTickFlagsError` |
| `BIN-15` | REQ-BIN-02 | B | Tick volumes and spread | P0 | volumes `0` and `UINT64_MAX`; `ask == bid` | volumes accepted; spread rejected | F1 F2 F3 | `InvalidPriceBoundsError` |
| `BIN-16` | REQ-BIN-05 | P | Bar round trip | P0 | 1,000 generated bars: encode, decode, encode | byte-identical | F5 | — |
| `BIN-17` | REQ-BIN-05 | P | Tick round trip | P0 | 1,000 ticks from a fixed LCG sequence | byte-identical | F5 | — |
| `BIN-18` | REQ-BIN-04 | G | Empty datasets | P1 | bar `N = 0` (29 B, SHA-256 `6813f573…47d8`) and tick `N = 0` | admitted with 0 records; id matches | F3 F4 | state `ADMITTED` |
| `BIN-19` | REQ-BIN-04 | N | Empty header plus a byte | P1 | `N = 0` and one extra byte | rejected | F1 F2 | `TrailingBytesError` |
| `BIN-20` | REQ-BIN-05 | I | Model completeness | P0 | introspect `CanonicalBar` and `CanonicalTick` | 20 and 9 fields; each in exactly one of record (17 / 7), header (2 / 1), bound (1 / 1) | F3 | — |
| `BIN-21` | REQ-BIN-03 | R | No `N`-proportional allocation | P1 | header claims `N = 1_000_000`, file is 200 bytes | `TruncatedDatasetError`; `tracemalloc` peak `<= 1 MiB` | F2 F4 | `TruncatedDatasetError` |
| `BIN-22` | REQ-BIN-03 | B | Maximum file arithmetic | P0 | `22+16+1e6×104`; `18+16+1e7×43` | `104000038`; `430000034`; both `< 524288000` | F3 | — |

### 20.6 CSV (`CSV`, 25)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CSV-01` | REQ-CSV-01 | G | Exact header | P1 | header-only file with LF, CRLF and no terminator | each valid; header is 17 fields and 208 bytes before the terminator | F3 F4 | — |
| `CSV-02` | REQ-CSV-01 | N | Header variants | P1 | reordered; 16 and 18 columns; upper-case name; trailing comma; trailing space | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-03` | REQ-CSV-06 | G | Golden row | P1 | row of §11.5 | fields equal the §12.6 table; re-serialized bytes equal the input | F3 | — |
| `CSV-04` | REQ-CSV-02 | G | CRLF equals LF | P1 | same data with LF and with CRLF | identical records and wire `dataset_id`; different `file_sha256` | F3 | — |
| `CSV-05` | REQ-CSV-02 | N | Bare CR | P1 | CR mid-line; CR at end of file; `\r\r\n` | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-06` | REQ-CSV-02 | N | BOM | P1 | `EF BB BF`, `FF FE`, `FE FF` at offset 0 | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-07` | REQ-CSV-02 | N | Forbidden bytes | P1 | `0x80`, `0xFF`, NUL, `0x01`, TAB inside a row | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-08` | REQ-CSV-02 | N | Quotes | P1 | `"` and `'` in any field | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-09` | REQ-CSV-02 | N | Spaces | P1 | `" 1"`, `"1 "`, `"1, 2"`, trailing space | rejected, never stripped | F1 F2 | `MalformedCSVError` |
| `CSV-10` | REQ-CSV-02 | N | Field counts | P1 | empty field; leading and trailing comma; 16 and 18 fields | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-11` | REQ-CSV-02 | N | Blank lines | P1 | blank line in the middle; `\n\n` at the end; blank first line | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-12` | REQ-CSV-02 | B | Final terminator optional | P1 | same data with and without the final `LF` | both accepted; same records | F3 | — |
| `CSV-13` | REQ-CSV-02 | N | Integer lexical rules | P1 | `01`, `+1`, `-1`, `1.0`, `1e3`, `0x10` as timestamp; `0` as timestamp; `00` as volume; fidelity `0` and `5`; source `4`; gap `2` | rejected | F1 F2 | `MalformedCSVError` |
| `CSV-14` | REQ-CSV-02 | N | Domain failures | P1 | timestamp `9223372036854775808`; volume `18446744073709551616`; tick count `4294967296` | timestamp `InvalidTimestampError`; others `FieldValueError` | F1 F2 | `InvalidTimestampError`, `FieldValueError` |
| `CSV-15` | REQ-CSV-02 | N | Price columns | P1 | `2045.10`, `1.000001`, `1000000`, `-1`, `1e3`; then `0` and `100000.00001` | first group `MalformedCSVError` (cause `DecimalGrammarError`); second group `InvalidPriceBoundsError` | F1 F2 | `MalformedCSVError`, `InvalidPriceBoundsError` |
| `CSV-16` | REQ-CSV-03 | B | Longest valid-shape row | P1 | 205-byte row: three 19-digit timestamps, eight 12-character prices, 20-digit volume, 10-digit tick count, four 1-character fields, `CRLF` | length is exactly 205; no limit error (a domain error may follow) | F2 F3 | — |
| `CSV-17` | REQ-CSV-03 | B | Row limit | P1 | a line of 257 bytes; a line of 256 bytes | 257 rejected with the buffer never above 257 B; 256 passes the length check | F1 F2 F4 | `ResourceLimitExceededError` |
| `CSV-18` | REQ-CSV-04 | N | Empty file | P1 | zero bytes | rejected | F1 F2 | `EmptyFileError` |
| `CSV-19` | REQ-CSV-04 | G | Header-only binding | P1 | header-only CSV; manifest `record_count` 0, then 1 | 0 records admitted; then rejected | F3 F1 F2 | `ManifestBindingError` |
| `CSV-20` | REQ-CSV-03 | B | File size limit | P1 | injected `stat` size `209_715_201`; valid maximum `205_000_210` | first rejected; second passes the size check | F1 F2 F3 | `ResourceLimitExceededError` |
| `CSV-21` | REQ-CSV-05 | N | Altered CSV | P1 | change one digit in a row; manifest unchanged | rejected; zero records delivered | F1 F2 F4 | `DatasetCorruptionError` |
| `CSV-22` | REQ-CSV-05 | N | Mispairing | P1 | CSV A with manifest B; manifest with matching `file_sha256` but another `dataset_id`; manifest whose `symbol` differs from the one used to derive the wire | first `DatasetCorruptionError`; others `ManifestBindingError` | F1 F2 | `DatasetCorruptionError`, `ManifestBindingError` |
| `CSV-23` | REQ-CSV-02 | I | Column-to-field mapping | P0 | table-driven check of §11.2 | 17 columns map in order to the 17 serialized fields | F3 | — |
| `CSV-24` | REQ-CSV-06 | G | CSV equals binary | P1 | golden CSV (353 B) | wire stream equals the 133-byte golden; `dataset_id` `a16240c2…`; CSV SHA-256 `e2d93ce4…` | F3 | — |
| `CSV-25` | REQ-CSV-05 | N | Row count mismatch | P1 | 2-row CSV paired with manifest claiming `record_count = 1` and matching `file_sha256` | rejected; zero records delivered | F1 F2 F4 | `ManifestBindingError` |

### 20.7 Manifest and identity (`MAN`, 27)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MAN-01` | REQ-MAN-05 | G | Canonical body and digest | P0 | body of §12.6 | 506 canonical bytes as listed; preimage starts `001c`; digest `9c8e06c4…fa9b` | F3 | — |
| `MAN-02` | REQ-MAN-05 | G | Golden manifest verifies | P1 | the 591-byte manifest file | parses; digest recomputes equal | F3 | — |
| `MAN-03` | REQ-MAN-02 | G | Key ordering | P0 | same data built in reverse key order | identical canonical bytes | F3 | — |
| `MAN-04` | REQ-MAN-02 | N | Non-canonical formatting | P1 | extra spaces; trailing newline; reordered keys; `A` escapes | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-05` | REQ-MAN-02 | N | BOM | P1 | `EF BB BF` prefix | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-06` | REQ-MAN-02 | N | Non-ASCII and controls | P1 | `é` in symbol or config; `\u0001` | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-07` | REQ-MAN-02 | N | Duplicate keys | P1 | duplicate at top level and inside `generator_config` | rejected | F1 F2 | `DuplicateKeyManifestError` |
| `MAN-08` | REQ-MAN-01 | N | Unknown fields | P1 | extra key at top level and inside `provenance` | rejected | F1 F2 | `UnknownFieldManifestError` |
| `MAN-09` | REQ-MAN-01 | N | Missing fields | P1 | each of the 11 top-level fields removed in turn | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-10` | REQ-MAN-01 | N | Value types | P1 | `1.0`, `1e2`, `true`, `null`, `"133"`, `2**53`, `01`, `-1` for integer fields | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-11` | REQ-MAN-01 | B | Ranges | P1 | `byte_count` 0 and `524288001`; `record_count` `1000001` (bars) and `10000001` (ticks); fidelity 0 and 5; schema version 2 | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-12` | REQ-MAN-01 | B | Manifest size | P1 | 65,537-byte file; 65,536-byte file | first rejected; second passes the size check | F1 F2 F3 | `ResourceLimitExceededError` |
| `MAN-13` | REQ-MAN-03 | N | Tamper detection | P1 | flip one hex digit in a body field; flip the digest itself | rejected | F1 F2 | `ManifestDigestMismatchError` |
| `MAN-14` | REQ-MAN-03 | N | Domain separation | P1 | digest computed over the bare body; digest computed with another tag | rejected | F1 F2 | `ManifestDigestMismatchError` |
| `MAN-15` | REQ-MAN-04 | N | Header bindings | P1 | manifest `symbol`, `timeframe`, `format`, `record_count` each differ from the file | each rejected | F1 F2 | `ManifestBindingError` |
| `MAN-16` | REQ-MAN-04 | N | Wrong `dataset_id` | P1 | manifest `dataset_id` altered and digest recomputed to stay consistent | rejected; zero records delivered | F1 F2 F4 | `DatasetCorruptionError` |
| `MAN-17` | REQ-MAN-04 | N | Wire format identity | P1 | `GQDATA01` manifest with `file_sha256 != dataset_id` | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-18` | REQ-MAN-01 | N | Timeframe presence | P1 | `timeframe` on a tick manifest; missing on a bar manifest and on a CSV manifest | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-19` | REQ-MAN-06 | N | Provenance variants | P1 | synthetic without config or with an extra key; derived with 0 or 2 source ids, wrong derivation string, unknown kind | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-20` | REQ-MAN-06 | G | Derived manifest | P1 | M3 manifest of §12.6; negative variant with `dataset_id` equal to the source id | digest `3a1f1070…efde29`; ids differ; negative variant `ManifestBindingError` | F3 F1 F2 | `ManifestBindingError` |
| `MAN-21` | REQ-MAN-04 | G | Empty dataset manifest | P1 | `record_count 0`, `byte_count 29` | admitted with zero records | F3 F4 | state `ADMITTED` |
| `MAN-22` | REQ-MAN-02 | G | Profile P1 serialization | P0 | strings containing `"` and `\`; a string containing `/`; integers `0`, `7`, `9007199254740991` | `\"`, `\\`, unescaped `/`, shortest decimal digits | F3 | — |
| `MAN-23` | REQ-MAN-02 | N | Invalid UTF-8 | P1 | bytes `\xff`; overlong `\xc0\xaf` | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-24` | REQ-MAN-01 | N | Hex fields | P1 | upper-case hex; 63 and 65 characters; non-hex characters | rejected | F1 F2 | `MalformedManifestError` |
| `MAN-25` | REQ-MAN-05 | I | Independent reproduction | P0 | recompute every vector of §11.5, §12.6, §15.6 with a second, separately written routine | bit-identical to this document | F3 | — |
| `MAN-26` | REQ-MAN-02 | N | Parser resource & recursion safety | P1 | manifest with 5,000-digit integer; manifest with 2,000 nested `[` arrays | rejected; reader `FAILED` | F1 F2 F4 | `MalformedManifestError` |
| `MAN-27` | REQ-MAN-04 | N | Tick symbol mismatch | P1 | `GQTICK01` file (`XAUUSDm`) paired with manifest claiming `symbol = "EURUSD"` | rejected; zero records delivered | F1 F2 F4 | `ManifestBindingError` |

### 20.8 Reader and publication (`RDR`, 29)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RDR-01` | REQ-RDR-03 | N | Illegal call order | P1 | `records()` in `NEW`; `finalize()` before delivery; second `records()`; second `verify()` | rejected; state unchanged | F1 F2 F4 | `StreamStateError` |
| `RDR-02` | REQ-RDR-01 | I | Nothing before admission | P1 | valid dataset with an instrumented consumer | consumer log empty until state is `ADMITTED`; delivered count equals `N`; receipt matches | F4 | `NEW → … → COMPLETED` |
| `RDR-03` | REQ-RDR-01 | F | Bad last record | P1 | 1,000-bar dataset whose last bar breaks OHLC | consumer log empty; `FAILED`; evidence copy made | F1 F2 F4 | `InvalidOHLCError`, `FAILED` |
| `RDR-04` | REQ-RDR-01 | F | Bad record at first, middle, last | P1 | tick file with a duplicate, a disorder or a bad spread at each position | zero records delivered in each case | F4 | `DuplicateTickError`, `TimestampDisorderError`, `InvalidPriceBoundsError` |
| `RDR-05` | REQ-RDR-01 | F | Digest mismatch | P1 | last byte altered, manifest unchanged | zero records delivered | F1 F2 F4 | `DatasetCorruptionError` |
| `RDR-06` | REQ-RDR-01 | F | Truncation before admission | P1 | cut 1 byte; cut 1 record | zero records delivered | F1 F2 F4 | `TruncatedDatasetError` |
| `RDR-07` | REQ-RDR-01 | F | Trailing byte before admission | P1 | one appended byte | zero records delivered | F1 F2 F4 | `TrailingBytesError` |
| `RDR-08` | REQ-RDR-02 | F | Mutation after admission, middle chunk | P2 | dataset of at least 5 chunks; flip one byte in chunk 2 after `ADMITTED` | records of chunks 0–1 equal the reference; none from chunk 2 | F1 F2 F4 | `SourceMutatedError`, `FAILED` |
| `RDR-09` | REQ-RDR-02 | F | Truncation after admission | P2 | shorten the file by one record after `ADMITTED` | delivered prefix equals the reference; error at the affected chunk | F1 F2 F4 | `TruncatedDatasetError` |
| `RDR-10` | REQ-RDR-02 | F | Extension after admission | P2 | append one byte after `ADMITTED`, consume all records | all records delivered; `finalize()` raises; no receipt | F1 F2 F4 | `TrailingBytesError` |
| `RDR-11` | REQ-RDR-02 | F | Replacement after admission | P2 | replace the path with different content after `ADMITTED` | replacement bytes never delivered; whatever is delivered equals a reference prefix | F4 | registered errors only |
| `RDR-12` | REQ-RDR-02 | F | Mutation during verification | P2 | flip a byte in an unread chunk between chunks; flip a byte in an already-read chunk | first `DatasetCorruptionError`, zero delivered; second admitted, then `SourceMutatedError` at that chunk | F1 F2 F4 | `DatasetCorruptionError`, `SourceMutatedError` |
| `RDR-13` | REQ-RDR-04 | F | I/O error during verification | P2 | `OSError` at chunk `k` | zero delivered | F1 F2 F4 | `StreamIOError` |
| `RDR-14` | REQ-RDR-04 | F | I/O error during delivery | P2 | `OSError` at chunk `k` | prefix equals the reference; `FAILED` | F1 F2 F4 | `StreamIOError` |
| `RDR-15` | REQ-RDR-02 | G | Chunk table values | P1 | 133-byte golden; a 65,537-byte file | one chunk with `T[0] = a16240c2…`; two chunks, the second of 1 byte; table `32 × chunks` bytes | F3 | — |
| `RDR-16` | REQ-RDR-02 | B | Record across a chunk edge | P2 | record straddling chunks `i` and `i+1` | both digests verified before the record is decoded; record equals the reference | F4 | — |
| `RDR-17` | REQ-RDR-05 | I | Consumer commit protocol | P2 | consumer uses `AtomicDatasetSink`, publishes only after `commit(receipt)`; run with and without a mid-delivery mutation | with mutation the final path does not exist and `.partial` is cleaned up; without it the final file is correct | F4 | `SourceMutatedError` |
| `RDR-18` | REQ-RDR-05 | N | Early `finalize()` | P1 | call before all records are delivered | rejected; state unchanged | F1 F2 F4 | `IncompleteConsumptionError` |
| `RDR-19` | REQ-RDR-03 | F | Abandoned iteration | P1 | consumer stops after 10 records | state `CLOSED`; no quarantine started; `finalize()` raises | F4 | `IncompleteConsumptionError`, `CLOSED` |
| `RDR-20` | REQ-RDR-03 | N | Use after failure | P1 | any call on a `FAILED` reader except `close()` | rejected; `close()` releases the handle | F1 F2 F4 | `StreamPermanentlyFailedError` |
| `RDR-21` | REQ-RDR-03 | I | Context manager | P1 | normal exit; exit by exception | normal exit closes; exception is not suppressed, carries the quarantine note | F4 | — |
| `RDR-22` | REQ-RDR-03 | I | No caller-supplied progress | P0 | inspect signatures of `verify`, `records`, `finalize`, `close`; call with an extra argument | no offset or progress parameter exists; extra argument rejected by the Python call signature | F3 | — |
| `RDR-23` | REQ-RDR-03 | B | Open-reader limit | P1 | open three readers; close one; open again | third rejected; fourth succeeds | F1 F2 | `ResourceLimitExceededError` |
| `RDR-24` | REQ-RDR-01 | F | Decode divergence | P2 | decoder patched to fail only during delivery | failure treated as fatal | F1 F2 F4 | `DatasetCorruptionError` |
| `RDR-25` | REQ-RDR-01 | I | Binding of delivered models | P1 | iterate a verified dataset | every model has the manifest `dataset_id`, header symbol and header timeframe; none has `None` | F3 | — |
| `RDR-26` | REQ-RDR-02 | I | Windows handle characterization | P2 | another process tries to replace or delete the source while the reader holds its handle | outcome recorded; pass if no replacement bytes are delivered and only registered errors occur | F4 | — |
| `RDR-27` | REQ-RDR-02 | F | CSV mutation after admission | P2 | mutate a CSV chunk after `ADMITTED` | none from that chunk | F1 F2 F4 | `SourceMutatedError` |
| `RDR-28` | REQ-RDR-01 | F | Message hygiene | P2 | every failing case above with a distinctive injected field value | `str(exc)` never contains the value, only index, offset and field name | F4 | — |
| `RDR-29` | REQ-RDR-02 | F | Straddling record/row mutation | P2 | binary record and CSV row straddling chunks `0` and `1` with chunk `1` mutated after `ADMITTED` | chunk `0` records delivered; straddling record/row never yielded; `FAILED` | F1 F2 F4 | `SourceMutatedError` |

### 20.9 Tick validation (`TCK`, 10)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `TCK-01` | REQ-SEQ-01 | G | Non-decreasing time | P1 | timestamps `T, T, T+1` with distinct signatures | admitted | F1 | — |
| `TCK-02` | REQ-SEQ-01 | N | Decreasing time | P1 | `T+1` then `T` | rejected | F1 F2 | `TimestampDisorderError` |
| `TCK-03` | REQ-SEQ-01 | N | Adjacent duplicate | P1 | same signature twice at `T` | rejected | F1 F2 | `DuplicateTickError` |
| `TCK-04` | REQ-SEQ-01 | N | Non-adjacent duplicate | P1 | A, B, A at `T` | rejected | F1 F2 | `DuplicateTickError` |
| `TCK-05` | REQ-SEQ-01 | N | Differs only in flags | P1 | same signature, flags `1` then `3` | rejected | F1 F2 | `DuplicateTickError` |
| `TCK-06` | REQ-SEQ-01 | B | Group cap | P1 | 1,000 distinct signatures at `T`; then 1,001 | first admitted; second rejected | F1 F2 F3 | `FeedFloodingError` |
| `TCK-07` | REQ-SEQ-01 | B | Group reset | P1 | same signature at `T` and at `T+1` | admitted; buffer empty after the advance | F1 F4 | — |
| `TCK-08` | REQ-SEQ-01 | N | Bad spread | P1 | `bid == ask`; `bid > ask` | rejected | F1 F2 | `InvalidPriceBoundsError` |
| `TCK-09` | REQ-SEQ-01 | N | Fidelity mismatch | P1 | tick fidelity differs from manifest | rejected | F1 F2 | `FidelityMismatchError` |
| `TCK-10` | REQ-RES-01 | R | Group buffer memory | P1 | 1,000 signatures at one timestamp | `tracemalloc` growth `<= 256 KiB` | F5 | — |

### 20.10 Bar validation (`BAR`, 16)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BAR-01` | REQ-SEQ-02 | B | M1 alignment | P0 | start multiple of `60e9`; start `+1 ns` | first accepted; second rejected | F1 F2 F3 | `BarAlignmentError` |
| `BAR-02` | REQ-SEQ-02 | B | M3 alignment | P0 | start multiple of `180e9`; start `60e9` | first accepted; second rejected | F1 F2 F3 | `BarAlignmentError` |
| `BAR-03` | REQ-SEQ-02 | N | Duration | P0 | `end = start + 60e9 - 1`; `+ 1`; M3 with `60e9` | rejected | F1 F2 | `BarDurationError` |
| `BAR-04` | REQ-SEQ-02 | B | Availability | P0 | `availability = end - 1`; `= end`; `> end` | first rejected; others accepted | F1 F2 F3 | `LookaheadAvailabilityError` |
| `BAR-05` | REQ-SEQ-03 | B | Overlap and contiguity | P1 | `start_i < end_{i-1}`; equal; greater with correct flag | first rejected; others accepted | F1 F2 F3 | `TimestampDisorderError` |
| `BAR-06` | REQ-SEQ-02 | N | OHLC violations | P0 | for bid and for ask: low above open, low above close, high below open, high below close | all 8 cases rejected | F1 F2 | `InvalidOHLCError` |
| `BAR-07` | REQ-SEQ-02 | N | Spread violations | P0 | `ask_x <= bid_x` for open, high, low, close | all 4 cases rejected | F1 F2 | `InvalidPriceBoundsError` |
| `BAR-08` | REQ-SEQ-02 | N | Price range | P0 | each of the 8 prices set to `0` and to `100000.00001` | all 16 cases rejected | F1 F2 | `InvalidPriceBoundsError` |
| `BAR-09` | REQ-SEQ-02 | N | Field types | P0 | `gap_prior = 1` (int); enum fields as raw `int` | rejected | F1 F2 | `FieldTypeError` |
| `BAR-10` | REQ-SEQ-02 | B | Integer ranges | P0 | volume `-1`, `2**64`; tick count `-1`, `2**32`; `True`; accept `0`, `UINT64_MAX`, `UINT32_MAX` | ranges `FieldValueError`; `True` `FieldTypeError`; boundaries accepted | F1 F2 F3 | `FieldValueError`, `FieldTypeError` |
| `BAR-11` | REQ-SEQ-02 | N | Symbol grammar | P0 | accept `XAUUSDm`, `A`, 16×`A`; reject `""`, 17×`A`, `XAU-USD`, `"XAUUSD "`, a Cyrillic look-alike | as stated | F1 F2 F3 | `InvalidSymbolError` |
| `BAR-12` | REQ-SEQ-02 | N | Timeframe | P0 | `"M5"`, `"m1"`, `"M2"`, `""` | rejected | F1 F2 | `InvalidTimeframeError` |
| `BAR-13` | REQ-SEQ-02 | N | `dataset_id` form | P0 | `None` and 64 lower-case hex accepted; upper-case, 63, 65 characters, non-hex rejected | as stated | F1 F2 F3 | `FieldValueError` |
| `BAR-14` | REQ-SEQ-03 | N | Gap flag consistency | P1 | contiguous bar with `gap_prior` true; gapped bar with `gap_prior` false; bar 0 with either value | first two rejected; bar 0 accepted | F1 F2 F3 | `GapFlagInconsistencyError` |
| `BAR-15` | REQ-SEQ-03 | N | Bar fidelity | P1 | record fidelity differs from manifest | rejected | F1 F2 | `FidelityMismatchError` |
| `BAR-16` | REQ-SEQ-02 | N | Cross-field completeness | P0 | `GAP_FILLED` with `KNOWN` or `gap_prior=False`; `PARTIAL` with `KNOWN` | rejected | F1 F2 | `FieldValueError` |

### 20.11 PRNG and generator (`SYN`, 25)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SYN-01` | REQ-GEN-01 | N | Invalid seeds | P0 | `-1`, `2**32`, `True`, `False`, `1.0`, `"42"`, `None` | rejected | F1 F2 | `InvalidSeedError` |
| `SYN-02` | REQ-GEN-01 | G | Valid seeds and initial state | P0 | seeds `0`, `42`, `4294967295` | states `0x5deece66d`, `0x5deece647`, `0x521131992` | F3 | — |
| `SYN-03` | REQ-GEN-01 | G | Step and extraction | P0 | seed 42, three steps | `u32` `0x1538a0d8`, `0x2a303f38`, `0xba4dd63b`; states per §15.3 | F3 | — |
| `SYN-04` | REQ-GEN-01 | G | First output of other seeds | P0 | seeds `0`, `1`, `4294967295` | `0x3162df92`, `0xd910eb64`, `0xe8c29a2d` | F3 | — |
| `SYN-05` | REQ-GEN-02 | G | Bounded values, seed 42 | P0 | the ten draws of §15.3 | `[-24,5,2,47,135,9,12,17,47,474]` | F3 | — |
| `SYN-06` | REQ-GEN-02 | B | Range length 1 | P0 | seed 42, `draw_bounded(7, 7)` | `7`; state after equals `0x1538a0d8c89c34ca` | F3 | — |
| `SYN-07` | REQ-GEN-02 | B | Full range | P0 | seed 42, `draw_bounded(0, 4294967295)` | `356032728` | F3 | — |
| `SYN-08` | REQ-GEN-02 | B | Negative range | P0 | seed 42, `draw_bounded(-5, -1)` | `-2` | F3 | — |
| `SYN-09` | REQ-GEN-02 | N | Invalid ranges | P0 | `(5,4)`, `(0, 2**32)`; `(True,5)`, `(0,1.0)` | first two `InvalidPRNGRangeError`; last two `FieldTypeError` | F1 F2 | `InvalidPRNGRangeError`, `FieldTypeError` |
| `SYN-10` | REQ-GEN-02 | G | Rejection vector | P0 | seed 1, `draw_bounded(0, 2999999999)` | first `u32` rejected, second accepted; result `1073827490`; two steps consumed | F3 F4 | — |
| `SYN-11` | REQ-GEN-02 | B | Rejection cap | P0 | injected source returning `>= T` 100 times; another returning `>= T` 99 times then a valid value | first `PRNGExhaustionError` after exactly 100 draws; second returns a value | F1 F2 F3 | `PRNGExhaustionError` |
| `SYN-12` | REQ-GEN-03 | N | Config validation | P0 | each key missing or extra; `bar_count` `-1`, `1000001`, `True`, `1.5`; `initial_mid` `"2000.0"`, `"2000.1234"`, `"0"`, `"100000.001"`; bad seeds; `start_epoch_ns` off-grid, below `60e9`, given as integer; bad symbol; `timeframe` `"M3"`; end overflow | all rejected | F1 F2 | `InvalidGeneratorConfigError` |
| `SYN-13` | REQ-GEN-04 | G | One-bar golden | P0 | config `C1` | 133 bytes equal to §12.6 hex; SHA-256 `a16240c2…dd125` | F3 | — |
| `SYN-14` | REQ-GEN-04 | G | Three-bar golden | P0 | `C1` with `bar_count 3` | table of §15.6; `dataset_id` `fe6e797a…c72c` | F3 | — |
| `SYN-15` | REQ-GEN-05 | P | Determinism | P0 | run `C1` twice; run with the config keys supplied in another order | identical bytes | F5 | — |
| `SYN-16` | REQ-GEN-05 | B | Different seed, different output | P0 | seeds 42 and 43 | different `dataset_id` (single pair; no statistical claim) | F3 | — |
| `SYN-17` | REQ-GEN-04 | P | Spread identity | P0 | 100,000 bars each for seeds `42`, `0`, `4294967295` | `ask - bid` equals `K × Q` in wire units for all four pairs | F5 | — |
| `SYN-18` | REQ-GEN-04 | P | Bar invariants | P0 | same sample | OHLC rules and `ask > bid` hold for all bars | F5 | — |
| `SYN-19` | REQ-GEN-04 | N | Out-of-range prices | P0 | `initial_mid "0.001"`; `initial_mid "100000"` | both abort on the first bar; no output | F1 F2 F4 | `SyntheticPriceOutOfBoundsError` |
| `SYN-20` | REQ-GEN-04 | P | Fixed fields | P0 | 10,000 bars | volume in `[100,500]`; `tick_count == volume`; `gap_prior` false; fidelity 4; structural 1; source 0; availability equals end | F5 | — |
| `SYN-21` | REQ-GEN-03 | B | `bar_count` bounds | P0 | `0`, `1000000`, `1000001` | `0` gives the 29-byte file (`6813f573…`); `1000000` accepted; `1000001` rejected | F1 F2 F3 | `InvalidGeneratorConfigError` |
| `SYN-22` | REQ-GEN-03 | B | Start overflow | P0 | `start 9223371960000000000` with `bar_count 1`; `start 9223372020000000000` with `bar_count 1` | first accepted (end `9223372020000000000`); second rejected | F1 F2 F3 | `InvalidGeneratorConfigError` |
| `SYN-23` | REQ-GEN-03 | G | Canonical config bytes | P0 | `C1` supplied in shuffled key order | exact bytes of §12.6 | F3 | — |
| `SYN-24` | REQ-GEN-05 | P | `Decimal` context independence | P0 | run under `prec 5 ROUND_DOWN` and `prec 50 ROUND_UP` with traps cleared | identical bytes | F5 | — |
| `SYN-25` | REQ-GEN-06 | F | Publication | P1 | failure injected after 50% of records; existing target; existing `.partial`; success | no final files and no `.partial` after failure; the two exist-cases rejected before any write; success leaves data and manifest and no `.partial` | F1 F2 F4 | `OutputExistsError` |

### 20.12 Aggregation boundaries (`AGB`, 17)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `AGB-01` | REQ-AGG-02 | G | Golden M3 | P0 | the three bars of §15.6 | values of §16.5 | F3 | — |
| `AGB-02` | REQ-AGG-03 | B | Tick count at the limit | P0 | `(1431655765, 1431655765, 1431655765)` | `tick_count 4294967295` accepted | F3 | — |
| `AGB-03` | REQ-AGG-03 | B | Tick count one over | P0 | `(1431655765, 1431655765, 1431655766)` | rejected | F1 F2 | `TickCountOverflowError` |
| `AGB-04` | REQ-AGG-03 | B | Tick count extremes | P0 | `(4294967295,0,0)` accepted; `(4294967295,1,0)`; `(0,0,4294967295)` with another `1`; three at maximum | accepted, then rejected | F1 F2 F3 | `TickCountOverflowError` |
| `AGB-05` | REQ-AGG-03 | B | Volume at the limit | P0 | `(6148914691236517205 ×3)` | `volume 18446744073709551615` accepted | F3 | — |
| `AGB-06` | REQ-AGG-03 | B | Volume overflow | P0 | `(UINT64_MAX,0,0)` accepted; `(UINT64_MAX,1,0)`; `(6148914691236517205, 6148914691236517205, 6148914691236517206)` | accepted, then rejected | F1 F2 F3 | `VolumeOverflowError` |
| `AGB-07` | REQ-AGG-03 | F | No wrap, truncate or saturate | P1 | any overflow case run at dataset level | no output bar, no dataset file, no `.partial` | F4 | — |
| `AGB-08` | REQ-AGG-02 | B | Availability maximum | P0 | `M1.availability = M2.end + 5 s` | output availability equals that value | F3 | — |
| `AGB-09` | REQ-AGG-01 | N | Gap flags | P0 | `(F,F,F)`; `(T,F,F)`; `(F,T,F)`; `(F,F,T)`; `(F,T,T)` | first accepted; second gives `gap_prior` true; last three rejected | F1 F2 F3 | `ContradictoryGapFlagError` |
| `AGB-10` | REQ-AGG-01 | N | Consistency preconditions | P0 | differing symbol; differing `dataset_id`; differing fidelity; an M3 input; structural `INTERPOLATED` | first three `AggregationConsistencyError`; M3 `InvalidTimeframeError`; last `IncompleteBucketInputError` | F1 F2 | `AggregationConsistencyError`, `InvalidTimeframeError`, `IncompleteBucketInputError` |
| `AGB-11` | REQ-AGG-01 | N | Alignment and contiguity | P0 | `M0.start` off the 180 s grid; `M1.start != M0.start + 60e9` | `BarAlignmentError`; `IncompleteBucketInputError` | F1 F2 | `BarAlignmentError`, `IncompleteBucketInputError` |
| `AGB-12` | REQ-AGG-04 | N | Partial buckets | P1 | datasets of 2, 4 and 5 bars | rejected; no output files | F1 F2 F4 | `IncompleteBucketInputError` |
| `AGB-13` | REQ-AGG-04 | G | Derived identity | P1 | M1 dataset of §12.6 | M3 `dataset_id` differs from M1; provenance lists the M1 id | F3 | — |
| `AGB-14` | REQ-AGG-04 | G | M3 file | P1 | M3 file of §12.6 | 133 bytes; SHA-256 `c3c7c3bf…d282` | F3 | — |
| `AGB-15` | REQ-AGG-02 | P | Output validity | P0 | 10,000 triples from generator seeds `42`, `0`, `4294967295` | every M3 bar passes §6.4 | F5 | — |
| `AGB-16` | REQ-AGG-04 | B | Empty input | P1 | M1 dataset with `N = 0` | empty M3 dataset (29-byte header, `M3`) | F3 | — |
| `AGB-17` | REQ-AGG-02 | F | Defensive end check | P0 | test-only bars that bypass validation with `start + 180e9 > INT64_MAX` | rejected | F1 F2 | `TimestampOverflowError` |

### 20.13 Source-completeness matrix (`AGG-001..AGG-064`, 64)

Common to all 64 tests: Req `REQ-AGG-05` · Kind `B` · Pre `P0` plus three valid M1 bars, `COMPLETE`, same symbol/dataset/fidelity, aligned, contiguous, `gap_prior` false, differing only in `source_completeness` · Fails if `F1` (error missing), `F2` (wrong class) or `F3` (wrong output) · Exc / State: only the error rows raise `AggregationConsistencyError`. Index `nnn = 1 + 16·r0 + 4·r1 + r2`, ranks `K=0, U=1, S=2, G=3`. `K` = `KNOWN`, `U` = `UNKNOWN`, `S` = `SUSPECT`, `G` = `PROVEN_GAP`.

| ID | M0 | M1 | M2 | Expected |
| :--- | :--- | :--- | :--- | :--- |
| `AGG-001` | K | K | K | KNOWN |
| `AGG-002` | K | K | U | UNKNOWN |
| `AGG-003` | K | K | S | SUSPECT |
| `AGG-004` | K | K | G | AggregationConsistencyError |
| `AGG-005` | K | U | K | UNKNOWN |
| `AGG-006` | K | U | U | UNKNOWN |
| `AGG-007` | K | U | S | SUSPECT |
| `AGG-008` | K | U | G | AggregationConsistencyError |
| `AGG-009` | K | S | K | SUSPECT |
| `AGG-010` | K | S | U | SUSPECT |
| `AGG-011` | K | S | S | SUSPECT |
| `AGG-012` | K | S | G | AggregationConsistencyError |
| `AGG-013` | K | G | K | AggregationConsistencyError |
| `AGG-014` | K | G | U | AggregationConsistencyError |
| `AGG-015` | K | G | S | AggregationConsistencyError |
| `AGG-016` | K | G | G | AggregationConsistencyError |
| `AGG-017` | U | K | K | UNKNOWN |
| `AGG-018` | U | K | U | UNKNOWN |
| `AGG-019` | U | K | S | SUSPECT |
| `AGG-020` | U | K | G | AggregationConsistencyError |
| `AGG-021` | U | U | K | UNKNOWN |
| `AGG-022` | U | U | U | UNKNOWN |
| `AGG-023` | U | U | S | SUSPECT |
| `AGG-024` | U | U | G | AggregationConsistencyError |
| `AGG-025` | U | S | K | SUSPECT |
| `AGG-026` | U | S | U | SUSPECT |
| `AGG-027` | U | S | S | SUSPECT |
| `AGG-028` | U | S | G | AggregationConsistencyError |
| `AGG-029` | U | G | K | AggregationConsistencyError |
| `AGG-030` | U | G | U | AggregationConsistencyError |
| `AGG-031` | U | G | S | AggregationConsistencyError |
| `AGG-032` | U | G | G | AggregationConsistencyError |
| `AGG-033` | S | K | K | SUSPECT |
| `AGG-034` | S | K | U | SUSPECT |
| `AGG-035` | S | K | S | SUSPECT |
| `AGG-036` | S | K | G | AggregationConsistencyError |
| `AGG-037` | S | U | K | SUSPECT |
| `AGG-038` | S | U | U | SUSPECT |
| `AGG-039` | S | U | S | SUSPECT |
| `AGG-040` | S | U | G | AggregationConsistencyError |
| `AGG-041` | S | S | K | SUSPECT |
| `AGG-042` | S | S | U | SUSPECT |
| `AGG-043` | S | S | S | SUSPECT |
| `AGG-044` | S | S | G | AggregationConsistencyError |
| `AGG-045` | S | G | K | AggregationConsistencyError |
| `AGG-046` | S | G | U | AggregationConsistencyError |
| `AGG-047` | S | G | S | AggregationConsistencyError |
| `AGG-048` | S | G | G | AggregationConsistencyError |
| `AGG-049` | G | K | K | AggregationConsistencyError |
| `AGG-050` | G | K | U | AggregationConsistencyError |
| `AGG-051` | G | K | S | AggregationConsistencyError |
| `AGG-052` | G | K | G | AggregationConsistencyError |
| `AGG-053` | G | U | K | AggregationConsistencyError |
| `AGG-054` | G | U | U | AggregationConsistencyError |
| `AGG-055` | G | U | S | AggregationConsistencyError |
| `AGG-056` | G | U | G | AggregationConsistencyError |
| `AGG-057` | G | S | K | AggregationConsistencyError |
| `AGG-058` | G | S | U | AggregationConsistencyError |
| `AGG-059` | G | S | S | AggregationConsistencyError |
| `AGG-060` | G | S | G | AggregationConsistencyError |
| `AGG-061` | G | G | K | AggregationConsistencyError |
| `AGG-062` | G | G | U | AggregationConsistencyError |
| `AGG-063` | G | G | S | AggregationConsistencyError |
| `AGG-064` | G | G | G | AggregationConsistencyError |

Result counts: 37 error rows, 19 `SUSPECT`, 7 `UNKNOWN`, 1 `KNOWN`.

### 20.14 Quarantine (`QUA`, 20)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `QUA-01` | REQ-QUA-01 | I | Normal quarantine | P3 | corrupted data file | evidence copy bytes equal the source; source bytes, size and mtime unchanged; report exists | F3 F4 | `QOK` |
| `QUA-02` | REQ-QUA-01 | P | Source never touched | P3 | failure injected at each step: `mkdir`, open, write, `fsync`, verify, three `os.replace` calls, report | source exists with identical SHA-256 in every case | F5 | `QF`, `QOK2` |
| `QUA-03` | REQ-QUA-02 | F | Partial copy | P3 | write fails at 50% | `.partial` retained; source intact; reader `FAILED` | F1 F2 F4 | `QuarantineFileSystemError`, `QF` |
| `QUA-04` | REQ-QUA-02 | F | Disk full | P3 | `ENOSPC` on write | partial retained; source intact | F1 F2 F4 | `QuarantineStorageExhaustedError` |
| `QUA-05` | REQ-QUA-02 | F | Permission denied on `mkdir` | P3 | injected `PermissionError` | no partial; source intact | F1 F2 F4 | `QuarantineFileSystemError` |
| `QUA-06` | REQ-QUA-02 | F | Rename failure | P3 | `os.replace` fails at the name step; at the publish step | verified evidence stays under `incoming/<id>`; source intact | F1 F2 F4 | `QuarantineFileSystemError` |
| `QUA-07` | REQ-QUA-02 | F | Collision | P3 | `<id>` exists once; exists on 8 attempts | one retry succeeds; eight attempts fail; nothing overwritten | F1 F2 F4 | `QuarantineFileSystemError` |
| `QUA-08` | REQ-QUA-02 | F | Copy corruption | P3 | bit flipped while writing | not published; source intact | F1 F2 F4 | `QuarantineVerificationError` |
| `QUA-09` | REQ-QUA-03 | F | Crash after partial write | P3 | process ends mid-copy; new process scans | classified as incomplete copy; nothing deleted; other datasets still readable | F4 | `QR` |
| `QUA-10` | REQ-QUA-03 | F | Crash before publish | P3 | process ends after verify, before publish | classified as complete but unpublished; nothing promoted | F4 | `QR` |
| `QUA-11` | REQ-QUA-02 | F | Source and destination both fail | P3 | source unreadable and copy fails | reader `FAILED`; source untouched by the engine; no admission | F1 F4 | `QF` |
| `QUA-12` | REQ-QUA-04 | P | Failure never admits | P3 | every class with `FAIL+Q`, with every quarantine step forced to fail | reader `FAILED`; delivery log empty; the primary exception is the one raised | F5 | `FAILED` |
| `QUA-13` | REQ-QUA-02 | F | Report write failure | P3 | report write fails | evidence published; outcome `QOK2` | F4 | `QOK2` |
| `QUA-14` | REQ-QUA-02 | B | Quota | P3 | existing usage `5 GiB - 1 B`, need `2 B` | rejected | F1 F2 | `QuarantineStorageExhaustedError` |
| `QUA-15` | REQ-QUA-02 | B | Oversize evidence | P3 | size above the limit | no copy; metadata-only report if writable | F4 | `QS`, `ResourceLimitExceededError` |
| `QUA-16` | REQ-QUA-02 | I | Manifest defect | P3 | corrupt manifest | data file and manifest both copied; roles recorded | F3 F4 | `QOK` |
| `QUA-17` | REQ-SEC-02 | N | Path escape | P3 | target containing `..`; link to outside the project | rejected; nothing written outside allowed roots | F1 F2 F4 | `ForbiddenPathError` |
| `QUA-18` | REQ-QUA-02 | F | Source vanishes mid-copy | P3 | source deleted externally during the copy | partial retained; never auto-deleted | F4 | `QF` |
| `QUA-19` | REQ-QUA-04 | I | Report content | P3 | any quarantine | contains all 14 schema fields, project-relative POSIX paths (`source_relpath`, `manifest_relpath`), copy SHA-256, outcome; no host prefixes, record values, or environment values; `wall_clock_utc` present and in no digest | F3 F4 | `QOK` |
| `QUA-20` | REQ-QUA-02 | B | Dual-area quota & symlink guard | P3 | quota summed across `data/quarantine/<id>/` and `data/quarantine/incoming/<id>/` totaling `5 GiB - 1 B` (need `2 B`); unexpected symlink inside `data/quarantine/` | first `QuarantineStorageExhaustedError`; second `QuarantineFileSystemError` | F1 F2 | `QuarantineStorageExhaustedError`, `QuarantineFileSystemError` |

### 20.15 Resources (`RES`, 12)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RES-01` | REQ-RES-01 | I | Constants | P0 | compare engine constants with §19.1 | equal | F3 | — |
| `RES-02` | REQ-RES-01 | R | Maximum bar file | P1 | 1,000,000-bar file, verify and deliver | `tracemalloc` peak `<= 8 MiB`; chunk table 50,784 B | F3 F5 | — |
| `RES-03` | REQ-RES-01 | R | Maximum tick file (opt-in) | P1 | 10,000,000-tick file | peak `<= 8 MiB`; chunk table 209,984 B | F3 F5 | — |
| `RES-04` | REQ-RES-02 | R | Process peak working set | P1 | harness measurement during `RES-02` and `RES-03` | value recorded; provisional acceptance `<= 64 MiB` | F5 | — |
| `RES-05` | REQ-RES-02 | R | Baseline | P0 | idle interpreter; after importing the engine | both values recorded | F3 | — |
| `RES-06` | REQ-RES-01 | B | Size pre-check | P1 | `stat` size above the cap | rejected with zero bytes read | F1 F2 F4 | `ResourceLimitExceededError` |
| `RES-07` | REQ-RES-01 | B | Manifest read cap | P1 | 65,537-byte manifest | rejected after reading at most 65,537 bytes | F1 F2 F4 | `ResourceLimitExceededError` |
| `RES-08` | REQ-RES-01 | B | Chunk-table sizes | P0 | `E = 29, 65536, 65537, 104000038, 430000034, 205000210` | `1, 1, 2, 1587, 6562, 3129` chunks | F3 | — |
| `RES-09` | REQ-RES-01 | R | Generator memory | P1 | generate 1,000,000 bars | `tracemalloc` peak `<= 8 MiB`; output 104,000,038 B | F3 F5 | — |
| `RES-10` | REQ-RES-01 | I | No staging | P1 | directory listing before and after a read | identical outside quarantine | F4 | — |
| `RES-11` | REQ-RES-02 | I | Measurement protocol | P0 | harness self-test of the five measurement points | five ordered values recorded | F3 | — |
| `RES-12` | REQ-RES-03 | F | Measurement unavailable | P0 | simulate failure of `ctypes` or `psapi` | result `NOT VERIFIED`; aggregate gate REVIEW, never PASS | F4 | — |

### 20.16 Exception registry (`EXC`, 6)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `EXC-01` | REQ-EXC-01 | I | Static audit | P0 | scan engine, tests and this specification | 61 classes, 61 codes, 0 unregistered, 0 unused, 0 duplicates, 0 inheritance mismatches | F3 | — |
| `EXC-02` | REQ-EXC-01 | I | Classes match registry | P0 | import every class | exists; parent equals the registry; depth 1; `FieldTypeError` is also a `TypeError` | F3 | — |
| `EXC-03` | REQ-EXC-01 | I | Every code is exercised | P0 | map each of codes `GQE-001..060` to at least one test of §20 | no code without a test | F3 | — |
| `EXC-04` | REQ-EXC-01 | I | Stable codes | P0 | compare against a stored code snapshot | unchanged, `GQE-nnn` format, unique | F3 | — |
| `EXC-05` | REQ-EXC-01 | I | No other classes | P0 | scan `raise` statements in the engine | only registered classes | F3 | — |
| `EXC-06` | REQ-EXC-01 | I | Message hygiene | P0 | scan `raise` formatting | only index, offset and field name placeholders | F3 | — |

### 20.17 Security and determinism (`SEC` 7, `DET` 3)

| ID | Req | Kind | Purpose | Pre | Input | Expected | Fails if | Exc / State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SEC-01` | REQ-SEC-01 | I | No network modules | P0 | static scan of the engine | none of `socket`, `urllib`, `http`, `ftplib`, `smtplib`, `requests`, `httpx`, `websocket`, `aiohttp` | F3 | — |
| `SEC-02` | REQ-SEC-02 | N | Forbidden paths | P1 | `data/real/x.bin`, `DATA\REAL\x.bin`, `HoldOut\x.bin`, `HOLDOU~1\x.bin`, ADS `data\synth\a.bin:ads`, `\\?\C:\...`, UNC `\\server\share\x.bin`, `..` escape, or link to those | rejected before any open call (open counter 0) | F1 F2 F4 | `ForbiddenPathError` |
| `SEC-03` | REQ-SEC-03 | I | Read-only sources | P1 | instrument file and `os` calls during a full read and a failed read | sources opened `rb` only; no write, rename or unlink on a source path | F4 | — |
| `SEC-04` | REQ-SEC-01 | I | No new dependency | P0 | scan imports; hash `requirements.txt` and `DEPENDENCIES.md` | imports within §5 item 6; hashes unchanged | F3 | — |
| `SEC-05` | REQ-SEC-03 | I | No real-data code | P0 | scan for broker and platform identifiers | no Exness, Dukascopy, MT5 or MetaTrader identifiers in the engine | F3 | — |
| `SEC-06` | REQ-SEC-04 | I | No secrets in outputs | P1 | scan reports and exception text | no environment-variable values or credential patterns | F3 | — |
| `SEC-07` | REQ-SEC-04 | I | No ambient inputs | P0 | scan deterministic modules | no `time`, `datetime`, `random`, `locale`, `uuid`, `os.environ`, `socket` (the quarantine report writer alone may read the wall clock) | F3 | — |
| `DET-01` | REQ-DET-01 | G | Vectors reproduce on target | P0 | run all golden vectors on Windows, CPython 3.12.3 | all bit-identical | F3 | — |
| `DET-02` | REQ-DET-01 | P | Hash-order independence | P0 | run resolver, manifest and generator under `PYTHONHASHSEED` 0, 1, 12345 | identical outputs | F5 | — |
| `DET-03` | REQ-DET-01 | B | Platform scope | P0 | record the platform string | results labelled target-only; other platforms reported NOT VERIFIED | F4 | — |

---

## 21. Requirement-to-Test Traceability

### 21.1 Requirement register (61 requirements)

| Req | Requirement | Spec |
| :--- | :--- | :--- |
| REQ-DEC-01 | Price text follows the bounded unsigned grammar; all other text is rejected | §7.2 |
| REQ-DEC-02 | A `Decimal` object must be exact type, finite, canonical, scale ≤ 5, ≤ 11 digits | §7.3 |
| REQ-DEC-03 | Price domain is `0 < p <= 100000` | §7.4 |
| REQ-DEC-04 | Wire conversion runs every layer and uses integer arithmetic | §7.5 |
| REQ-DEC-05 | Every path uses the same validators | §7, §6.4 |
| REQ-TSP-01 | Timestamps are exact `int` in `[1, INT64_MAX]` | §8.1 |
| REQ-TSP-02 | Civil conversion, calendar and range rules | §8.2–8.4 |
| REQ-TSP-03 | Derived timestamps are overflow-checked | §8.5 |
| REQ-DST-01 | Profile validation (types, ranges, order, continuity, count) | §9.2 |
| REQ-DST-02 | Active-offset lookup and coverage edges | §9.3 |
| REQ-DST-03 | Resolver: unique, gap, ambiguous, outside, overflow | §9.4–9.5 |
| REQ-DST-04 | Fold type and value checks | §9.4 |
| REQ-BIN-01 | Header layouts and checks | §10.1–10.2 |
| REQ-BIN-02 | Record layouts, enums, flags, domains | §10.1, §10.3 |
| REQ-BIN-03 | Length formula, truncation, trailing bytes, limits, no `N`-proportional allocation | §10.4 |
| REQ-BIN-04 | Empty datasets | §10.4 |
| REQ-BIN-05 | Model completeness and round trip | §6.2–6.3, §10 |
| REQ-CSV-01 | Exact 17-field header | §11.2 |
| REQ-CSV-02 | Lexical rules (encoding, BOM, endings, quotes, spaces, fields, blank lines) | §11.3 |
| REQ-CSV-03 | Row and file limits, with the worst-case proof | §11.3–11.4 |
| REQ-CSV-04 | Empty and header-only files | §11.3 |
| REQ-CSV-05 | Companion binding and mispairing detection | §11.1 |
| REQ-CSV-06 | CSV and binary describe the same data | §11.5 |
| REQ-MAN-01 | Manifest schema and ranges | §12.2 |
| REQ-MAN-02 | Canonical JSON profile P1 | §12.3 |
| REQ-MAN-03 | Domain-separated manifest digest | §12.4 |
| REQ-MAN-04 | Binding checks | §12.5 |
| REQ-MAN-05 | Complete reproducible golden vectors | §12.6 |
| REQ-MAN-06 | Provenance variants and derived identity | §12.2, §16.3 |
| REQ-RDR-01 | No record is visible before complete verification | §13.4, §13.6 |
| REQ-RDR-02 | Every delivered chunk is re-verified; mutation handling | §13.4, §14 |
| REQ-RDR-03 | State machine and API rules | §13.5 |
| REQ-RDR-04 | I/O failure handling | §13.7 |
| REQ-RDR-05 | Consumer commit protocol | §13.6 |
| REQ-SEQ-01 | Tick sequence and duplicate rules | §6.6 |
| REQ-SEQ-02 | Single-bar validation | §6.4 |
| REQ-SEQ-03 | Bar sequence, gap flag and fidelity rules | §6.5 |
| REQ-GEN-01 | Seed validation, initial state, step and output | §15.1 |
| REQ-GEN-02 | Bounded mapping, rejection and state advance | §15.2 |
| REQ-GEN-03 | Configuration validation and serialization | §15.4 |
| REQ-GEN-04 | Generation algorithm, fixed fields, vectors | §15.5–15.6 |
| REQ-GEN-05 | Determinism | §15.7 |
| REQ-GEN-06 | Atomic output publication | §15.9 |
| REQ-AGG-01 | Aggregation preconditions | §16.1 |
| REQ-AGG-02 | Output field derivation | §16.2 |
| REQ-AGG-03 | Overflow behavior for `volume` and `tick_count` | §16.2 |
| REQ-AGG-04 | Dataset-level aggregation and derived identity | §16.3 |
| REQ-AGG-05 | 64-combination source-completeness matrix | §16.4 |
| REQ-EXC-01 | One reconciled exception registry | §17 |
| REQ-QUA-01 | The source is never modified, moved or deleted | §18.1 |
| REQ-QUA-02 | State machine and failure handling | §18.3–18.4 |
| REQ-QUA-03 | Recovery scan without deletion | §18.5 |
| REQ-QUA-04 | Quarantine failure never admits data; report content | §18.1, §18.6 |
| REQ-RES-01 | Resource limits and enforcement | §19.1 |
| REQ-RES-02 | Memory accounting and measurement | §19.2–19.3 |
| REQ-RES-03 | Behavior when a limit cannot be measured | §19.3 |
| REQ-SEC-01 | No network modules and no new dependencies | §4 G1, G10 |
| REQ-SEC-02 | Forbidden paths and holdout protection | §26 |
| REQ-SEC-03 | Read-only sources; no real-data code | §4 G3, §26 |
| REQ-SEC-04 | No secrets in outputs; no ambient inputs | §4 G9, §18.6 |
| REQ-DET-01 | Determinism scope and hash-order independence | §15.7, §29 |

### 21.2 Requirement → tests (generated from the §20 tables; every requirement has at least one test)

| Req | Tests |
| :--- | :--- |
| REQ-DEC-01 | `DEC-01`–`DEC-08` |
| REQ-DEC-02 | `DEC-10`–`DEC-15` |
| REQ-DEC-03 | `DEC-09`, `DEC-16` |
| REQ-DEC-04 | `DEC-17`–`DEC-21` |
| REQ-DEC-05 | `DEC-22` |
| REQ-TSP-01 | `TSP-04`, `TSP-09` |
| REQ-TSP-02 | `TSP-01`–`TSP-03`, `TSP-05`–`TSP-08`, `TSP-10`, `TSP-12` |
| REQ-TSP-03 | `TSP-11` |
| REQ-DST-01 | `DST-01`–`DST-10` |
| REQ-DST-02 | `DST-11`–`DST-14`, `DST-26` |
| REQ-DST-03 | `DST-15`–`DST-21`, `DST-23`–`DST-25` |
| REQ-DST-04 | `DST-22` |
| REQ-BIN-01 | `BIN-01`–`BIN-05` |
| REQ-BIN-02 | `BIN-10`–`BIN-15` |
| REQ-BIN-03 | `BIN-06`–`BIN-09`, `BIN-21`, `BIN-22` |
| REQ-BIN-04 | `BIN-18`, `BIN-19` |
| REQ-BIN-05 | `BIN-16`, `BIN-17`, `BIN-20` |
| REQ-CSV-01 | `CSV-01`, `CSV-02` |
| REQ-CSV-02 | `CSV-04`–`CSV-15`, `CSV-23` |
| REQ-CSV-03 | `CSV-16`, `CSV-17`, `CSV-20` |
| REQ-CSV-04 | `CSV-18`, `CSV-19` |
| REQ-CSV-05 | `CSV-21`, `CSV-22`, `CSV-25` |
| REQ-CSV-06 | `CSV-03`, `CSV-24` |
| REQ-MAN-01 | `MAN-08`–`MAN-12`, `MAN-18`, `MAN-24` |
| REQ-MAN-02 | `MAN-03`–`MAN-07`, `MAN-22`, `MAN-23`, `MAN-26` |
| REQ-MAN-03 | `MAN-13`, `MAN-14` |
| REQ-MAN-04 | `MAN-15`–`MAN-17`, `MAN-21`, `MAN-27` |
| REQ-MAN-05 | `MAN-01`, `MAN-02`, `MAN-25` |
| REQ-MAN-06 | `MAN-19`, `MAN-20` |
| REQ-RDR-01 | `RDR-02`–`RDR-07`, `RDR-24`, `RDR-25`, `RDR-28` |
| REQ-RDR-02 | `RDR-08`–`RDR-12`, `RDR-15`, `RDR-16`, `RDR-26`, `RDR-27`, `RDR-29` |
| REQ-RDR-03 | `RDR-01`, `RDR-19`–`RDR-23` |
| REQ-RDR-04 | `RDR-13`, `RDR-14` |
| REQ-RDR-05 | `RDR-17`, `RDR-18` |
| REQ-SEQ-01 | `TCK-01`–`TCK-09` |
| REQ-SEQ-02 | `BAR-01`–`BAR-04`, `BAR-06`–`BAR-13`, `BAR-16` |
| REQ-SEQ-03 | `BAR-05`, `BAR-14`, `BAR-15` |
| REQ-GEN-01 | `SYN-01`–`SYN-04` |
| REQ-GEN-02 | `SYN-05`–`SYN-11` |
| REQ-GEN-03 | `SYN-12`, `SYN-21`–`SYN-23` |
| REQ-GEN-04 | `SYN-13`, `SYN-14`, `SYN-17`–`SYN-20` |
| REQ-GEN-05 | `SYN-15`, `SYN-16`, `SYN-24` |
| REQ-GEN-06 | `SYN-25` |
| REQ-AGG-01 | `AGB-09`–`AGB-11` |
| REQ-AGG-02 | `AGB-01`, `AGB-08`, `AGB-15`, `AGB-17` |
| REQ-AGG-03 | `AGB-02`–`AGB-07` |
| REQ-AGG-04 | `AGB-12`–`AGB-14`, `AGB-16` |
| REQ-AGG-05 | `AGG-001`–`AGG-064` |
| REQ-EXC-01 | `EXC-01`–`EXC-06` |
| REQ-QUA-01 | `QUA-01`, `QUA-02` |
| REQ-QUA-02 | `QUA-03`–`QUA-08`, `QUA-11`, `QUA-13`–`QUA-16`, `QUA-18`, `QUA-20` |
| REQ-QUA-03 | `QUA-09`, `QUA-10` |
| REQ-QUA-04 | `QUA-12`, `QUA-19` |
| REQ-RES-01 | `RES-01`–`RES-03`, `RES-06`–`RES-10`, `TCK-10` |
| REQ-RES-02 | `RES-04`, `RES-05`, `RES-11` |
| REQ-RES-03 | `RES-12` |
| REQ-SEC-01 | `SEC-01`, `SEC-04` |
| REQ-SEC-02 | `QUA-17`, `SEC-02` |
| REQ-SEC-03 | `SEC-03`, `SEC-05` |
| REQ-SEC-04 | `SEC-06`, `SEC-07` |
| REQ-DET-01 | `DET-01`–`DET-03` |

### 21.3 Test arithmetic (proposed tests only; executed tests: 0)

| Category | Prefix | Count |
| :--- | :--- | :--- |
| Decimal | `DEC` | 22 |
| Timestamps / civil time | `TSP` | 12 |
| DST | `DST` | 26 |
| Binary | `BIN` | 22 |
| CSV | `CSV` | 25 |
| Manifest / identity | `MAN` | 27 |
| Reader / publication | `RDR` | 29 |
| Tick validation | `TCK` | 10 |
| Bar validation | `BAR` | 16 |
| PRNG / generator | `SYN` | 25 |
| Aggregation boundaries | `AGB` | 17 |
| Source-completeness matrix | `AGG` | 64 |
| Quarantine | `QUA` | 20 |
| Resources | `RES` | 12 |
| Exception registry | `EXC` | 6 |
| Security | `SEC` | 7 |
| Determinism | `DET` | 3 |
| **Total** | | **22+12+26+22+25+27+29+10+16+25+17+64+20+12+6+7+3 = 343** |

All 343 IDs are unique. No test is counted in two categories; each ID belongs to exactly one prefix. Requirements: 61, each with at least one test. Each test names exactly one requirement. This arithmetic was recomputed by a document scan during this revision (§29.3).

---

## 22. Revision 19 Findings Resolution Matrix

The Rev19 review record (finding IDs and titles as written by the reviewer) is **not in the repository**. Per the task, Rev20 reconstructs the ledger from the task's problem areas A–N and the Rev19 text. Labels `R19-A`…`R19-N` are Rev20's labels for those areas; **the original reviewer IDs are NOT VERIFIED**. The task states 15 findings but lists 14 areas, and notes that the tick-count overflow was described twice in overlapping terms. The fifteenth cannot be reconstructed and is recorded as `R19-O`, NOT VERIFIED, not invented.

| ID | Area (as given in the task) | Rev19 § | Defect / evidence (re-verified) | Rev20 § | Tests | Status | Remaining limitation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R19-A | Reader admission and integrity | §10, §11 | Pass 2 yielded records before its final digest compare; later failure could not retract delivered records; metadata checks are not proof; "same handle" does not stop in-place edits | §13, §14 | `RDR-01`–`RDR-28` | RESOLVED-IN-DESIGN | After post-admission source mutation a consumer receives a verified **prefix** then an error; persistence atomicity is the consumer's duty (D-02, L-05) |
| R19-B | Decimal contract | §5 | `validate_canonical_decimal` accepted `2045.10` while `DEC-02` required rejection; `wire_to_decimal` returned `1E+3`; "18 digits" unreachable; `decimal_to_wire` used `is_price=False` (bypass); `DEC-08` used a non-canonical text | §7 | `DEC-01`–`DEC-22` | RESOLVED-IN-DESIGN | None beyond §29 |
| R19-C | Exception registry | §19 | Registry lists 32; document references 10 more (`r19.ConcurrentFileMutationError`, `r19.DecimalOverflowError`, `r19.InvalidOHLCError`, `r19.LookaheadAvailabilityError`, `r19.MisalignedBarError`, `r19.QuarantineFileSystemError`, `r19.QuarantineSecurityViolation`, `r19.QuarantineStorageExhaustedError`, `r19.ReservedBitSetError`, `r19.UnknownFieldManifestError`) and registers `r19.FileMutatedDuringVerificationError` that nothing else uses | §17 | `EXC-01`–`EXC-06` | RESOLVED-IN-DESIGN | Audit counts hold for this document; implementation conformance is shown only by `EXC` tests |
| R19-D | Quarantine failure safety | §21 | §21.4 unlinked the source when the copy failed; no state machine; no crash recovery | §18 | `QUA-01`–`QUA-19` | RESOLVED-IN-DESIGN | Windows ACL inheritance and missing directory `fsync` (L-10, L-11) |
| R19-E | Manifest canonicalization | §14 | RFC 8785 claimed but only key sorting stated; tag length stated 27 (actual 26); `config_json` nested as an escaped string; golden `dataset_id` not reproducible; no complete bytes | §12 | `MAN-01`–`MAN-25` | PARTIALLY RESOLVED | Profile P1 only, not full RFC 8785 (D-04); vectors were computed by the author and await independent reproduction (L-01) |
| R19-F | Aggregation integer bounds | §17.2 | `tick_count` summed with no uint32 check (3 × `UINT32_MAX` = 12,884,901,885) | §16 | `AGB-02`–`AGB-07`, `AGG-001`–`AGG-064` | RESOLVED-IN-DESIGN | None |
| R19-G | CSV / model / binary / identity consistency | §8, §9, §13 | The 17-column header is complete (verified 17 fields, 208 bytes), but symbol, timeframe and identity had no binding to the CSV bytes; empty-file semantics were split across sections | §6, §10–§12 | `CSV-01`–`CSV-24`, `BIN-20`, `MAN-15`–`MAN-17` | RESOLVED-IN-DESIGN | No tick CSV in 3A (D-06) |
| R19-H | DST profile validation | §7.1 | No exact types, no offset range, no transition count bound, booleans not excluded | §9.2 | `DST-01`–`DST-10` | RESOLVED-IN-DESIGN | Offsets limited to whole minutes in `[-43200, 50400]` (L-13) |
| R19-I | DST conversion algorithms | §6.2, §7.2 | `civil_to_epoch_sec` and `get_active_offset` referenced, never defined; out-of-coverage reported as a gap; 3 candidates reported as "malformed" | §8, §9 | `DST-11`–`DST-26`, `TSP-01`–`TSP-12` | RESOLVED-IN-DESIGN | Unsupported triple-fold fails closed |
| R19-J | PRNG bounded mapping | §12.2 | `draw_bounded` never defined; range length, negatives, state advance on rejection unstated | §15.1–15.3 | `SYN-01`–`SYN-11` | RESOLVED-IN-DESIGN | No statistical claim (by design) |
| R19-K | Synthetic generator | §12.3–12.5 | No start timestamp, `tick_count`, fidelity or config schema; golden config used a non-canonical text | §15.4–15.9 | `SYN-12`–`SYN-25` | RESOLVED-IN-DESIGN | Synthetic parameters are test conveniences (D-14); determinism verified on target only (L-07) |
| R19-L | Memory and resource ceiling | §20.2 | "< 64 MB RSS" with no measurement method; baseline "20–30 MB" unverified; 32 KB group buffer wrong; 1 GB staging with no design | §19 | `RES-01`–`RES-12`, `TCK-10` | PARTIALLY RESOLVED | The 64 MiB figure is a **provisional acceptance target, not enforced and not measured** (L-02, D-03) |
| R19-M | CSV line-length limit | §9.2 | 256 B limit with "32-byte decimals" would permit 365-byte rows; no worst-case calculation | §11.4 | `CSV-16`, `CSV-17`, `CSV-20` | RESOLVED-IN-DESIGN | None |
| R19-N | Test coverage and traceability | §22–§23 | "Req ID" column held finding IDs; no requirement register; no per-test failure condition | §20, §21 | all 337 | RESOLVED-IN-DESIGN | Proposed only; none executed |
| R19-O | Fifteenth finding | — | The task states 15 findings but identifies 14 areas; no source record is available | — | — | NOT VERIFIED | Cannot be reconstructed; the tick-count duplication noted in the task may account for it |

### 22.1 Additional defects found during the Rev20 review

| ID | Defect (Rev19 evidence) | Rev20 § | Tests | Status |
| :--- | :--- | :--- | :--- | :--- |
| X-01 | Golden manifest not reproducible; tag length misstated (27 vs 26) | §12.6 | `MAN-01`, `MAN-25` | RESOLVED-IN-DESIGN |
| X-02 | Decimal validator and tests contradict each other; exponent output from `wire_to_decimal` | §7 | `DEC-10`–`DEC-19` | RESOLVED-IN-DESIGN |
| X-03 | Rev19 `DEC-08` and the golden config use `100000.00000` / `2000.00000`, which violate its own grammar | §7.2, §12.6 | `DEC-02` | RESOLVED-IN-DESIGN |
| X-04 | Registry audit: 10 unregistered references and 1 unused entry | §17 | `EXC-01` | RESOLVED-IN-DESIGN |
| X-05 | Quarantine unlink conflicts with DATA_GOVERNANCE §3.2 | §18.1 | `QUA-02` | RESOLVED-IN-DESIGN |
| X-06 | Resolver misclassifies out-of-coverage times and valid 3-candidate cases | §9.4 | `DST-23`, `DST-25` | RESOLVED-IN-DESIGN |
| X-07 | Group buffer memory understated (32 B × 1,000 ignores object overhead) | §19.2 | `TCK-10` | RESOLVED-IN-DESIGN |
| X-08 | Duplicate rule and "conflicting flags" rule have the same signature and the same outcome | §6.6 | `TCK-03`–`TCK-05` | RESOLVED-IN-DESIGN |
| X-09 | Test "Req ID" values are finding IDs; no requirement register | §21 | all | RESOLVED-IN-DESIGN |
| X-10 | Generator inputs undefined (start time, tick count) | §15 | `SYN-12`–`SYN-23` | RESOLVED-IN-DESIGN |
| X-11 | Source of the "expected `dataset_id`" in the reader was never specified | §12.5, §13.4 | `MAN-15`, `MAN-16` | RESOLVED-IN-DESIGN |
| X-12 | `STR-05` (same `fileno`) and `STR-16` (lock held) assert mechanisms, not outcomes | §13.7, §14 | `RDR-08`–`RDR-12` | RESOLVED-IN-DESIGN |
| X-13 | Advisory-lock claim inaccurate (`msvcrt.locking` is mandatory and byte-range; `fcntl` absent on target) | §14 | `RDR-26` | RESOLVED-IN-DESIGN |
| X-14 | Python baseline RSS "20–30 MB" unverified | §19.3 | `RES-05` | PARTIALLY RESOLVED (measure first) |
| X-15 | `DST-04` conflates "nanosecond 0" with timestamp zero; `DST-16` expected result vague | §8, §9 | `TSP-04`, `DST-24` | RESOLVED-IN-DESIGN |
| X-16 | 1 GB staging quota with no staging design | §19.1 | `RES-10` | RESOLVED-IN-DESIGN |
| X-17 | Grammar allowed unbounded digits while limits assumed 32 bytes | §7.1, §11.4 | `DEC-08`, `CSV-16` | RESOLVED-IN-DESIGN |
| X-18 | `timeframe_len` allowed 1–3 while only 2-character values exist | §10.1 | `BIN-05` | RESOLVED-IN-DESIGN |

### 22.2 Counts

Revision 19 findings reviewed: **15** (14 reconstructed findings `R19-A`–`R19-N` + 1 `NOT VERIFIED` `R19-O`; not independently verified against an external review log). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.

---

## 25. Unresolved Decisions and Assumptions

None of these is an owner decision. Recommendations are labelled and **await owner approval**.

| ID | Subject | Why it matters | Options and risks | Owner input needed | Blocks 3A design approval | Affects 3B |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| D-01 | Quarantine policy: copy-only (recommended) or move | Governance says raw files are never modified; moving risks the only evidence | Copy-only: needs disk space, manual cleanup. Move: breaks immutability and risks loss | Confirm copy-only; set retention/cleanup responsibility | **Yes** (confirm) | Yes |
| D-02 | Atomic persistence: consumer protocol (recommended) or an all-or-nothing engine API | Decides who guards against a delivered prefix | Consumer protocol: relies on discipline, small memory. All-or-nothing API: needs `O(N)` memory (about 800 MB for 1,000,000 bars) or a second disk copy | Confirm the consumer protocol | **Yes** (confirm) | Yes |
| D-03 | Memory ceiling value and enforcement | Rev19 asserted 64 MB without measurement | Keep 64 MiB as provisional target; raise after baseline measurement; or drop the RSS claim and keep only `tracemalloc` bounds. Hard enforcement needs Job Objects via `ctypes` | Approve measurement-first approach and the acceptance number | **Yes** (acceptance criterion) | Yes (real data is larger) |
| D-04 | Canonical JSON: restricted profile P1 (recommended) or full RFC 8785 | Full RFC 8785 needs floats and Unicode rules not needed here | P1: simple and exact, narrower. Full: more code, more risk | Accept P1 | No | Maybe |
| D-05 | Symbol character set | Broker symbols may contain `.`, `#` or `_` | `[A-Za-z0-9]{1,16}` (recommended for 3A) or a wider set | Confirm for 3A; revisit for 3B | No | Yes |
| D-06 | Tick CSV format | Exness-style exports are CSV | Define later in 3B, or define a tick CSV now | Decide in 3B | No | Yes |
| D-07 | Partial-bucket policy for real, gap-laden M1 data | Weekend and holiday gaps create partial buckets | Fail closed (3A), or emit `PARTIAL` bars with metadata | Decide in 3B | No | Yes |
| D-08 | Timeframes beyond M1/M3 | ROADMAP lists M3, M5, M15, H1, H4, D1 | Add later phases; 3A supports M1/M3 | Confirm the 3A subset | No | Yes |
| D-09 | Server-time and DST convention for real data | Needed for correct bar alignment | Define from broker documentation in 3B | Provide convention | No | Yes |
| D-10 | Integrity versus authenticity | SHA-256 manifests cannot stop a writer who rewrites both files | Accept for synthetic data; add a keyed MAC or signature for real data | Decide for 3B | No | Yes |
| D-11 | Stale `PROJECT_STATE.md` (Phase 2 still "pending") and the uncommitted `docs/ARCHITECTURE.md` blank line | Frozen governance files cannot be edited here | Owner updates and commits, or discards | Owner housekeeping | No | No |
| D-12 | Relationship to `data/raw/manifest.json` (DATA_GOVERNANCE §3.2) | Per-dataset manifests (§12) differ from the governance registry | Registry references the sidecars, or replaces them | Decide in 3B | No | Yes |
| D-13 | Cross-platform determinism | Only Windows/CPython 3.12.3 is targeted | Add a second platform later | Accept target-only claim | No | Later |
| D-14 | Synthetic parameters (steps, spread, volume) | Arbitrary test conveniences | Keep; or tie to a market model later | Acknowledge | No | No |
| D-15 | Wall-clock time inside quarantine reports | ARCHITECTURE §6 forbids ambient clock use in engine execution | Keep informational timestamp outside all digests (recommended), or remove it | Confirm | No | No |
| D-16 | `SYNTHETIC_FIXTURE` provenance variant | Needed for 3A tick fixtures and edge-case bar fixtures | Restrict to 3A test fixtures only (recommended); forbid for real market data | Confirm | No | Yes |
| D-17 | Project-relative paths in `report.json` | Avoids leaking host usernames (`C:\Users\...`) in quarantine reports | Store project-relative POSIX paths (recommended) | Confirm | No | No |

Assumptions (not decisions): Python 3.12.3 on Windows; SHA-256 collision resistance; no hostile write access to the reader's process memory; a single writer per output path.

---

## 26. Security and Threat Analysis

| Threat | Mitigation | Test |
| :--- | :--- | :--- |
| Corrupt or malicious data file (THREAT_MODEL TH-S04) | Whole-file digest, per-record checks, bounded parsing, fixed limits | `RDR-03`–`RDR-07`, `BIN-*`, `CSV-*` |
| Source changed after verification | Per-chunk re-verification | `RDR-08`–`RDR-12`, `RDR-27` |
| Parser resource exhaustion | Header count caps, 256-byte rows, group cap, 64 KiB manifest | `BIN-06`, `CSV-17`, `TCK-06`, `MAN-12` |
| Manifest forgery by someone who can write both files | Out of scope; checksum only (D-10) | — |
| Path tricks: `..`, links, junctions, `data/real`, `holdout` (TH-Q03) | `realpath` once; allowed-root check; forbidden-component check before any open | `SEC-02`, `QUA-17` |
| Evidence loss during quarantine | Copy-only; never delete or move | `QUA-01`, `QUA-02` |
| Network exposure | No networking modules; static scan | `SEC-01` |
| Secret or personal data in outputs | Reports hold codes, sizes, hashes and paths only | `SEC-06`, `QUA-19` |
| Supply chain | Zero dependencies | `SEC-04` |
| Real data or holdout in 3A | No parsers; forbidden paths | `SEC-02`, `SEC-05` |

**Path policy (5-step hardened rule):**
1. Lexically reject empty paths, NUL bytes, `\\?\`, `\\.\`, UNC `\\`, and `:` after index 1 (NTFS Alternate Data Streams) with `ForbiddenPathError` before any filesystem call.
2. Normalize with `os.path.normcase(os.path.realpath(path))`.
3. Verify `os.path.commonpath` containment under `project_root` and an explicit caller-supplied allowed root.
4. Case-folded rejection of the `data/real` subtree and any path component matching `"holdout"` or starting with `"holdou~"` (Windows 8.3 short-name alias guard).
5. *Disclosure:* Because Python's standard library on Windows does not expose `CreateFileW` reparse-point flags (`FILE_FLAG_OPEN_REPARSE_POINT`), a race between `realpath` and `open` remains an explicit stdlib TOCTOU boundary.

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

## 29. Limitations and Items Not Verified

### 29.1 Limitations

| ID | Limitation |
| :--- | :--- |
| L-01 | All vectors were computed by a throwaway inline reference calculation by the author of this revision. They have not been independently reproduced. |
| L-02 | No memory or run-time measurement exists. All memory figures are theoretical; the 64 MiB figure is a provisional, unenforced target. |
| L-03 | Windows file-handle behavior (replace or delete while a handle is open) is characterized by `RDR-26`, not assumed and not tested. |
| L-04 | No implementation or test exists; every "RESOLVED-IN-DESIGN" status means design-complete only. |
| L-05 | Integrity is a checksum, not authenticity (D-10). After post-admission mutation a consumer can hold a verified prefix (D-02). |
| L-06 | The reader reads and hashes each file twice. No run-time cost has been measured. |
| L-07 | Determinism is analysed for Windows 64-bit and CPython 3.12.3 only. Other platforms and Python versions are not claimed. |
| L-08 | The state of the real remote repository was not checked (no network access). |
| L-09 | `os.replace` overwrites on Windows; the generator assumes a single writer per target. |
| L-10 | Directory `fsync` is unavailable on Windows; rename durability across power loss is not guaranteed. |
| L-11 | POSIX mode bits are ignored on Windows; quarantine directories inherit the parent ACL. |
| L-12 | `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `PERMISSIONS.md`, `SECURITY.md`, `THREAT_MODEL.md` and `TEST_GATE_STANDARD.md` were searched for relevant rules but not read end to end. |
| L-13 | The DST offset range covers whole-minute offsets in `[-43200, 50400]` seconds; historical sub-minute offsets are unsupported. |
| L-14 | Original review records for Revisions 1–19 are not in the repository (§22–§24). |
| L-15 | The document was audited by scripted scans, not by a separate complete re-read. |

### 29.2 Claims removed from Rev19

Advisory-lock protection; the "27-byte" tag length; the "32 KB" group buffer; "18-digit precision"; the 1 GB staging quota; the golden Rev19 manifest; the claim that the registry was complete.

### 29.3 Document-wide audits performed on this specification (by a read-only scan)

| Audit | Result |
| :--- | :--- |
| Unique test IDs / category sum | 343 / 343 (17 categories, §21.3) |
| Requirements without a test; tests without a requirement | 0; 0 |
| Registry rows / unique classes / unique codes | 61 / 61 / 61 |
| Live exception names not in the registry (excluding built-ins `TypeError`, `OSError`, `PermissionError`, `FileExistsError`) | 0 |
| Registry entries absent from §20 | 0 |
| Historical names written without the `r19.` prefix | 0 |
| CSV header fields; maximum row; maximum file | 17; 205 B; 205,000,210 B |
| Binary sizes (header bars / ticks at `XAUUSDm`, record bars / ticks) | 29 / 25 B, 104 / 43 B |
| Chunk-table sizes | 50,784 / 209,984 / 100,128 B |
| Source-completeness counts | 37 / 19 / 7 / 1 = 64 |

Section references and the `D-`, `L-`, `X-`, `REQ-` and test IDs were checked by a scripted scan of this file (every reference resolves; the only section numbers that do not exist here, `2.3` and `21.4`, point into other documents). Golden-vector hashes were recomputed from the text exactly as written in this file and matched. A separate end-to-end human-style re-read was **not** performed as its own pass (L-15).

---

## 30. Final Design-Review Readiness Declaration

**DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED.**

**Sub-Phase 3A implementation requires a subsequent independent design review and explicit owner approval typed in ChatGPT.**

**REVISION 22 — READY FOR INDEPENDENT DESIGN REVIEW**

This declaration means only that Rev22 is complete enough to be reviewed: 14 reconstructed Rev19 findings (`R19-A`–`R19-N`) are addressed, 1 (`R19-O`) is `NOT VERIFIED`, 2 (`R19-E`, `R19-L`) are `PARTIALLY RESOLVED`, 0 are `UNRESOLVED`, and every limitation and open decision is disclosed in §25 and §29. It is **DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED**. **Sub-Phase 3B is NOT AUTHORIZED.** All 9 Sub-Phase 3A acceptance criteria (§27) remain **unmet**. The author did not run any test; none exists.

