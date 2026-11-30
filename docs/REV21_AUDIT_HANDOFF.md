# GoldQuant v2.0 — Phase 3 Revision 21 Independent Audit Handoff

## 1. Document Identity
- **Document ID:** `GQ-PHASE3-SPEC-REV21`
- **Revision:** 21
- **Path:** `C:\GoldQuant2\docs\PHASE3_DATA_ENGINE_DESIGN_REVISION21.md`
- **File Size:** `201,311` bytes (`2,116` lines)
- **SHA-256:** `a5b297d20d25997e85a11d44e787a7abae235cacbaebd3d638042d255fea4f60`

---

## 2. Section-by-Section Summary (Sections 1–30)

1. **§1 Document Control & Revision History:** Identifies `GQ-PHASE3-SPEC-REV21` as a read-only design specification superseding Revision 20, with no owner approval or implementation authorization. Summarizes the progression from Revisions 1–20 and the 13 updates introduced in Revision 21.
2. **§2 Executive Status & Scope:** Notes that Revision 19 was not approved and lists the verified defects fixed in Revisions 20–21. Defines Sub-Phase 3A scope (synthetic-only data engine) and excludes real market data, broker/MT5 parsers, network access, and holdout data.
3. **§3 Inspection Record:** Records read-only Git state (`main`, HEAD `28a6161...`, `phase-1-frozen` at `483add6...`, `phase-2-frozen` at `28a6161...`, unstaged blank line in `docs/ARCHITECTURE.md`) and pre-write file hashes. Notes that `PROJECT_STATE.md` still says Phase 2 is pending approval despite the `phase-2-frozen` tag.
4. **§4 Phase 2 Governance Alignment:** Maps 12 governance rules (`G1`–`G12`) from `SECURITY.md`, `DATA_GOVERNANCE.md`, `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `DEPENDENCIES.md`, and `TEST_GATE_STANDARD.md` to Revision 21 controls.
5. **§5 Locked Architectural Decisions:** Locks 9 core principles: integer reproducibility, verify-then-read with per-chunk digests, identity separate from wire, integer nanosecond time, copy-only quarantine, stdlib allowlist (`errno` in core; `datetime` in `quarantine_report` only; `tracemalloc`/`ctypes` in test harness), Windows CPython 3.12.3 target, `M1`/`M3` 3A scope, and internal DI seams (`fs_ops`, `entropy_fn`, `clock_fn`, `u32_source`).
6. **§6 Canonical Data Models:** Defines `FidelityGrade`, `StructuralCompleteness`, and `SourceCompleteness` `IntEnum`s, `CanonicalBar` (20 fields), and `CanonicalTick` (9 fields). Specifies single-bar validation (including Step 9 cross-field completeness), bar sequence rules, and tick sequence rules.
7. **§7 Decimal Contract:** Defines a 5-layer validation contract (`L1` ABNF text, `L2` canonical `Decimal` object, `L3` unused, `L4` price domain `(0, 100000]`, `L5` model fields) with scale $\le 5$, wire multiplier $10^5$, max 11 significant digits, and integer-only `price_to_wire`/`wire_to_price`.
8. **§8 Timestamp & Civil-Time Contract:** Restricts timestamps to positive `int` in `[1, 9223372036854775807]` ns, rejecting `bool` and `0`. Defines pure-integer Hinnant `civil_to_epoch_sec`/`civil_to_epoch_ns` and corrects `2000-02-29T12:00:00Z` to `951825600` s.
9. **§9 DST Profile & Resolver:** Clarifies in §9.0 that the DST subsystem is built in 3A as a standalone library for 3B (`D-09`). Defines `DSTProfile` with `initial_utc_offset_sec`, half-open coverage, whole-minute offsets in `[-43200, +50400]`, `bisect_right` lookup, and `resolve_local_to_utc` with strict `type(fold) is int` validation.
10. **§10 Binary Wire Formats:** Specifies big-endian `GQDATA01` (header `22 + L` bytes, 104-byte bar record) and `GQTICK01` (header `18 + L` bytes, 43-byte tick record). Enforces pre-allocation record caps, truncation/trailing checks, and preserves the verified 68-byte tick vector SHA-256 (`7296d318...`).
11. **§11 CSV Contract:** Defines the 17-column bar-only CSV format (`GQCSVBAR1`) with companion manifest binding, strict ASCII, BOM/quote/space/bare-CR rejection, and a worst-case 205-byte row proof under the 256-byte row limit.
12. **§12 Manifest Schema & Dataset Identity:** Defines schema v1, RFC 8785 profile P1 canonical JSON, parser safety wrapping (`MalformedManifestError`), domain-separated `manifest_digest` (`GOLDQUANT_MANIFEST_DIGEST_V1`), three provenance variants (`SYNTHETIC_GENERATOR`, `DERIVED_AGGREGATION`, `SYNTHETIC_FIXTURE`), and golden vectors.
13. **§13 Streaming Reader & Atomic Publication:** Replaces two-pass publication with verify-then-read using a 64 KiB chunk-digest table `T`, persistent file handle, carry-buffer straddle protection, `AtomicDatasetSink`, and explicit consumer protocol.
14. **§14 File Integrity & Mutation Protection:** Summarizes defenses against in-place edits, truncation, extension, path replacement, and symlinks, removing Rev19's inaccurate advisory-lock claim.
15. **§15 Synthetic Generator & PRNG:** Specifies Knuth 64-bit LCG, bounded mapping `draw_bounded` (100-rejection cap, no uniformity claim), `G1` integer-only bar generation, Seed 42 golden vectors, and `AtomicDatasetSink` publication with Windows `PermissionError` handling.
16. **§16 Aggregation & Source Completeness:** Defines M1-to-M3 aggregation with an explicit 7-step precedence table, `volume`/`tick_count` overflow checks, derived dataset identity, and the 64-combination source-completeness partition (`37` error, `19` `SUSPECT`, `7` `UNKNOWN`, `1` `KNOWN`).
17. **§17 Exception Hierarchy & Authoritative Registry:** Defines 61 unique classes (`GQE-000`..`GQE-060`) under `GoldQuantDataError` (`FieldTypeError` also inherits `TypeError`), a closed runtime exception boundary, and Rev19 name mappings.
18. **§18 Quarantine State Machine & Recovery:** Enforces copy-only, never-unlink quarantine (`Q0`–`QOK`/`QOK2`/`QS`/`QF`/`QR`), dual-area `followlinks=False` quota scanning, read-only `scan_quarantine_incoming()`, and a 14-field `report.json` schema using project-relative POSIX paths.
19. **§19 Resource Limits & Memory Accounting:** Lists enforceable structural limits (e.g., 1M bars, 10M ticks, 64 KiB chunks, 5 GiB quarantine, 0 staging) and separates `<= 8 MiB` `tracemalloc` working memory from the provisional, unmeasured `<= 64 MiB` process RSS target.
20. **§20 Complete Proposed Test Matrix:** Specifies 343 proposed tests across 17 categories (`DEC`, `TSP`, `DST`, `BIN`, `CSV`, `MAN`, `RDR`, `TCK`, `BAR`, `SYN`, `AGB`, `AGG`, `QUA`, `RES`, `EXC`, `SEC`, `DET`); 0 tests are written or executed.
21. **§21 Requirement-to-Test Traceability:** Maps 61 requirements (`REQ-*`) to the 343 proposed tests and verifies category arithmetic (`22+12+26+22+25+27+29+10+16+25+17+64+20+12+6+7+3 = 343`).
22. **§22 Revision 19 Findings Resolution Matrix:** Tracks 15 Rev19 findings (`R19-A`–`R19-O`: 12 `RESOLVED-IN-DESIGN`, 2 `PARTIALLY RESOLVED`, 1 `NOT VERIFIED`) and 18 additional defects (`X-01`–`X-18`: 17 `RESOLVED-IN-DESIGN`, 1 `PARTIALLY RESOLVED`).
23. **§23 Revision 18 Historical Regression:** Re-checks `R18-RV-01`..`R18-RV-15` (13 `RESOLVED-IN-DESIGN`, 2 `PARTIALLY RESOLVED`), noting titles are quoted from Rev19 because original review text is absent.
24. **§24 Revision 16 & Earlier Historical Regression:** Re-checks `R16-01`..`R16-14` (11 `RESOLVED-IN-DESIGN`, 3 `PARTIALLY RESOLVED`) and 11 earlier findings (`10` `RESOLVED-IN-DESIGN`, `1` `PARTIALLY RESOLVED`), marking missing review records `NOT VERIFIED`.
25. **§25 Unresolved Decisions & Assumptions:** Lists 17 open decisions (`D-01`–`D-17`), identifying `D-01`, `D-02`, and `D-03` as blocking 3A design approval.
26. **§26 Security & Threat Analysis:** Maps 10 threats to mitigations and defines the 5-step hardened Windows path/ADS/8.3 policy, disclosing the stdlib `realpath`-to-`open` TOCTOU boundary.
27. **§27 Sub-Phase 3A Acceptance Criteria:** Lists 9 exit criteria for 3A sign-off, noting none is currently met.
28. **§28 Sub-Phase 3B Separation & Approval Gate:** Keeps Sub-Phase 3B unauthorized and unimplemented, gated behind 3A sign-off, separate owner approval, and 3B decisions.
29. **§29 Limitations & Items Not Verified:** Discloses 15 limitations (`L-01`–`L-15`), removed Rev19 claims, and document-wide scripted scan counts.
30. **§30 Final Design-Review Readiness Declaration:** Declares `REVISION 21 — READY FOR INDEPENDENT DESIGN REVIEW` and `DESIGN REVIEW ONLY — IMPLEMENTATION NOT APPROVED`.

---

## 3. Unresolved Decisions (§25)

| ID | Description | Blocking 3A Design Approval | Affects 3B |
| :--- | :--- | :---: | :---: |
| `D-01` | Quarantine policy: copy-only (recommended) vs. move; retention/cleanup ownership | **Yes** | Yes |
| `D-02` | Atomic persistence: consumer protocol via `AtomicDatasetSink` (recommended) vs. `O(N)` all-or-nothing API | **Yes** | Yes |
| `D-03` | Memory ceiling (`64 MiB` provisional RSS target) and measurement-first enforcement approach | **Yes** | Yes |
| `D-04` | Canonical JSON: restricted profile P1 (recommended) vs. full RFC 8785 | No | Maybe |
| `D-05` | Symbol character set (`[A-Za-z0-9]{1,16}` in 3A vs. wider broker symbols) | No | Yes |
| `D-06` | Tick CSV format (deferred to 3B vs. defined now) | No | Yes |
| `D-07` | Partial-bucket policy for real, gap-laden M1 data | No | Yes |
| `D-08` | Timeframes beyond `M1`/`M3` (`M5`, `M15`, `H1`, `H4`, `D1`) | No | Yes |
| `D-09` | Server-time and DST convention for real data | No | Yes |
| `D-10` | Integrity vs. authenticity (SHA-256 checksum vs. keyed MAC/signature) | No | Yes |
| `D-11` | Stale `PROJECT_STATE.md` and uncommitted `docs/ARCHITECTURE.md` blank line | No | No |
| `D-12` | Relationship between per-dataset manifests (§12) and `data/raw/manifest.json` | No | Yes |
| `D-13` | Cross-platform determinism beyond Windows/CPython 3.12.3 | No | Later |
| `D-14` | Synthetic generator parameters as arbitrary test conveniences | No | No |
| `D-15` | Informational `wall_clock_utc` inside quarantine `report.json` | No | No |
| `D-16` | `SYNTHETIC_FIXTURE` provenance variant restricted to 3A test fixtures | No | Yes |
| `D-17` | Project-relative POSIX paths in `report.json` | No | No |

---

## 4. Partially Resolved, Unresolved, and Unverified Findings

- **Unresolved:** `0` across Revisions 16, 18, and 19.
- **Partially Resolved:**
  - `R19-E` / `R18-RV-05` (Manifest canonicalization): Profile P1 only (`D-04`); golden vectors author-computed (`L-01`).
  - `R19-L` / `R18-RV-10` / `X-14` / `R16-12` (Memory & RSS ceiling): `64 MiB` RSS is a provisional, unmeasured, unenforced target (`D-03`, `L-02`).
  - `R16-03` / `R11-01` (Provenance manifest): Unkeyed SHA-256 checksum, not an authenticator (`D-10`).
  - `R16-14` (Cross-platform determinism): Analysed for Windows 64-bit / CPython 3.12.3 only (`L-07`).
- **Not Verified:**
  - `R19-O` (15th Rev19 finding): Task stated 15 findings but listed 14 areas; original review record absent.
  - Original review records for Revisions 1–19 (`L-14`).

---

## 5. Identified Technical Contradictions, Ambiguities, and Security Risks

1. **Unverified Document Audit Counts (§29.3):** §29.3 claims `343 / 343` unique test IDs and `61 / 61 / 61` exception registry rows, but §29.3 was not re-run after Revision 21 edits in an independent pass (`L-15`).
2. **Windows Path TOCTOU Boundary (§26):** Python's standard library on Windows lacks `FILE_FLAG_OPEN_REPARSE_POINT`, leaving a race window between `os.path.realpath` and `open` if a local attacker swaps a junction.
3. **Unauthenticated Manifests (§12.4, `D-10`):** Anyone with write access to both data and manifest can forge a consistent pair.
4. **Consumer Prefix Persistence (§13.6, `D-02`):** If a source file is mutated after admission, a consumer not using `AtomicDatasetSink` could persist a partial verified prefix before `SourceMutatedError`.
5. **Windows Durability & Locking (§15.9, §18.7):** Directory `fsync` is unavailable on Windows (`L-10`), and `os.replace` fails with `PermissionError` if a target is held open without `FILE_SHARE_DELETE`.

---

## 6. Requirements and Test Traceability Counts

- **Requirements (§21.1):** `61` (`REQ-DEC-01`..`REQ-DET-01`), 100% mapped in §21.2.
- **Proposed Tests (§20, §21.3):** `343` total (`DEC`: 22, `TSP`: 12, `DST`: 26, `BIN`: 22, `CSV`: 25, `MAN`: 27, `RDR`: 29, `TCK`: 10, `BAR`: 16, `SYN`: 25, `AGB`: 17, `AGG`: 64, `QUA`: 20, `RES`: 12, `EXC`: 6, `SEC`: 7, `DET`: 3).
- **Executed Tests:** `0`.

---

## 7. Phase 1 and Phase 2 Dependencies and Freeze Status

- **Verified Evidence (from §3.1):**
  - `phase-1-frozen` → commit `483add6db36b4ccd2325cadc1ac386b26944f7f9`.
  - `phase-2-frozen` → commit `28a6161cd291044abb08a689aaa14042a8e5c60f` (`HEAD` on `main`).
  - `docs/ARCHITECTURE.md` has 1 uncommitted blank line appended after §8.1.
  - `PROJECT_STATE.md` still reads `PENDING OWNER TEST GATE APPROVAL` for Phase 2 despite the `phase-2-frozen` tag (`D-11`).
- **Declarations Only (not independently verified):**
  - Real `origin/main` remote state (no network access, `L-08`).
  - End-to-end reading of `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `PERMISSIONS.md`, `SECURITY.md`, `THREAT_MODEL.md`, and `TEST_GATE_STANDARD.md` (searched by keyword only, `L-12`).

---

## 8. Corrections Required for Revision 22

None identified as mandatory design blockers within Revision 21 itself, provided the owner resolves `D-01`, `D-02`, and `D-03` during design review. Any future Revision 22 would only be needed if the owner rejects a recommended default (`D-01`–`D-03`) or requests changes to `SYNTHETIC_FIXTURE` (`D-16`) or `report.json` path rules (`D-17`).

---

## 9. Items That Cannot Be Independently Verified (and Evidence Needed)

1. **Golden Vectors (`L-01`):** Require independent reproduction by a second routine (`MAN-25`).
2. **Memory & Runtime Ceilings (`L-02`, `L-06`):** `64 MiB` RSS and `<= 8 MiB` `tracemalloc` peak require actual CPython 3.12.3 execution (`RES-02`–`RES-05`).
3. **Windows Handle & ACL Behavior (`L-03`, `L-11`):** Require execution of `RDR-26` and filesystem tests.
4. **Historical Review Records (`L-14`):** Revisions 1–19 review logs are absent from the repository and cannot be verified without external archives.

---

## 10. Final Audit Conclusion

**Revision 21 is READY FOR INDEPENDENT DESIGN REVIEW** for Sub-Phase 3A, subject to explicit Project Owner decisions on `D-01`, `D-02`, and `D-03`. Implementation remains strictly unauthorized.
