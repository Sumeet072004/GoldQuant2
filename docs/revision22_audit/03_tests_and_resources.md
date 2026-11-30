# 03 — Tests, Counts & Resource Limits (Rev 21 vs Rev 22)

## 1. Counts Evidence (Rev22)
- **§20 Proposed Test IDs:** `343` total, `343` unique (0 executed).
- **§21.1 Requirements:** `61` unique `REQ-*`.
- **§17.2 Exception Registry:** `61` unique `GQE-*` (`GQE-000`..`GQE-060`).

## 2. Occurrences of `337` and `343` in Rev22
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

## 3. §19.2 & §19.3 `tracemalloc` and RSS Limits (Rev22 lines 1234–1252)
```markdown
1234: ### 19.2 Working-memory estimate (theoretical)
1235: 
1236: Reader working set at the maximum tick file: chunk buffer `65,536` B + chunk table `209,984` B + tick group buffer (1,000 × 65-byte `bytes` objects plus set table of about 32 KiB, roughly 100 KB; budget 256 KiB) + one model (`<= 2 KiB`) + record carry. Estimated total **below 1 MiB**; working-memory acceptance target (Python-allocated objects) **`<= 8 MiB`**, which is a **provisional, unmeasured, and unenforced** target (`D-03`, `L-02`). Rev19's "32 KB group buffer" figure was wrong (32 B × 1,000 ignores Python object overhead) and is corrected here. Only the chunk table grows with the file (`O(E/64 KiB)`, at most 210 KB); everything else is `O(1)` in `N`. These are theoretical figures; **no measured value exists** (L-02).
1237: 
1238: ### 19.3 What the "64 MiB RSS" figure means
1239: 
1240: | Tier | Definition | How it would be measured |
1241: | :--- | :--- | :--- |
1242: | Application working memory | Python heap objects allocated by engine code | `tracemalloc` peak in a resource test (target `<= 8 MiB`) |
1243: | Python runtime baseline | Interpreter plus imported stdlib modules, idle | Process working set after importing the engine, before reading (`RES-05`) |
1244: | Native allocations | `hashlib`/OpenSSL contexts, I/O buffers, C-level data | Not visible to `tracemalloc`; visible only in the working set |
1245: | File buffers | OS page cache | Not part of the process working set because no memory mapping is used |
1246: | Process "RSS" | Windows `PeakWorkingSetSize` of the Python process running the full verify-and-deliver cycle of the maximum dataset | Resource-test harness only, using `ctypes` to call `GetProcessMemoryInfo` (`psapi`) |
1247: 
1248: - **Provisional acceptance target, not a guarantee:** peak working set `<= 64 MiB`. Rev19's runtime baseline of "about 20–30 MB" is an unverified estimate; the real baseline on the target machine must be measured first (decision D-03).
1249: - **Enforcement:** the engine enforces *structural* bounds (counts, buffer sizes, limits above), which prevent growth. It does **not** enforce a process-wide memory cap; CPython has no portable hard memory limit, and Windows Job Objects (via `ctypes`) are out of scope. The 64 MiB figure is therefore checked by the Test Gate, not enforced at run time.
1250: - **Measurement points:** (1) idle interpreter, (2) after importing the engine, (3) peak during `VERIFYING`, (4) peak during `DELIVERING`, (5) after `close()`.
1251: - **If measurement is unavailable** (for example `ctypes` or `psapi` cannot be used): the resource tests report **NOT VERIFIED**, and the Test Gate result is REVIEW, never PASS (TEST_GATE_STANDARD: incomplete evidence → REVIEW). Engine behavior does not change.
1252: 
```

## 4. §21.3 Test Arithmetic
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
