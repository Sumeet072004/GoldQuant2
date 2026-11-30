# 02 — Governance, Decisions & Limitations (Rev 21 vs Rev 22)

## 1. §3.4 Phase 2 Freeze Evidence & Governance Hashes (Rev22 lines 97–102)
- **Rev21 (lines 96–100):**
```markdown
96: ### 3.4 Governance observations that Rev20 cannot fix
97: 
98: - `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag exists. Frozen governance files must not be changed by this task (decision D-11).
99: - `DATA_GOVERNANCE.md` §3.2 describes a `data/raw/manifest.json` checksum registry. Phase 3 per-dataset manifests (§12) are a different artifact. Their relationship for real data is deferred to Sub-Phase 3B (decision D-12).
100: 
```
- **Rev22 (lines 97–102):**
```markdown
97: ### 3.4 Governance observations that Rev20 cannot fix
98: 
99: - `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag and `HEAD` both identify commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. The working tree is non-clean (`M docs/ARCHITECTURE.md` + untracked Phase 3 docs), and `PROJECT_STATE.md` is stale, but these workspace discrepancies do not alter the frozen commit `28a6161cd291044abb08a689aaa14042a8e5c60f`. Frozen governance files must not be changed by this task (decision D-11).
100: - Baseline governance document SHA-256 hashes (verified): `PROJECT_CHARTER.md` (`136c4993ae2f83738eeb1444d9d74ec911a60d6ad8cf4f16ddc77a3e707e478f`), `ARCHITECTURE.md` (`bd63bbe396cda75c551270238d7b4cabf3c86186351f3c45f207cf933100c03a`), `PERMISSIONS.md` (`544202cbaca8510bdc7bdbfe3a4881939dd4a186a79d2aacbe382a618b22f753`), `SECURITY.md` (`6c0eb5313d4f00069990d0ba989ba29d6f7b369e711c874650c8539db70f1522`), `THREAT_MODEL.md` (`c319b68808ec355ddeb5d6b0d51606b14707d0152e65ed1fe98fdde1a1bea504`), `TEST_GATE_STANDARD.md` (`664c858814b6efe7954ae288e30a87bf4f5b0e70eb7bd225d5b2361bc4f2f0ac`). Note: `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `SECURITY.md`, `THREAT_MODEL.md`, and `TEST_GATE_STANDARD.md` were read in full during prior Phase 3 sessions; `PERMISSIONS.md` was checked by targeted keyword search (`L-12`).
101: - `DATA_GOVERNANCE.md` §3.2 describes a `data/raw/manifest.json` checksum registry. Phase 3 per-dataset manifests (§12) are a different artifact. Their relationship for real data is deferred to Sub-Phase 3B (decision D-12).
102: 
```

## 2. Decisions D-01 through D-17 (§25, Rev22)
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

## 3. Limitations L-01 through L-15 (§29.1, Rev22)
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
