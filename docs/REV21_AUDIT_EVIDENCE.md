# GoldQuant v2.0 — Revision 21 Audit Evidence Package

- **Source Document:** docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md
- **Source Size:** 201311 bytes (2116 lines)
- **Source SHA-256:** a5b297d20d25997e85a11d44e787a7abae235cacbaebd3d638042d255fea4f60
- **Sections Verified:** 1 through 30 (30 sections)

---

## Phase 1 & Phase 2 Git Evidence and PROJECT_STATE.md

- **Branch:** main
- **HEAD:** 28a6161cd291044abb08a689aaa14042a8e5c60f
- **phase-1-frozen commit:** 483add6db36b4ccd2325cadc1ac386b26944f7f9
- **phase-2-frozen commit:** 28a6161cd291044abb08a689aaa14042a8e5c60f
- **Working Tree (git status --short):**
`	ext
M docs/ARCHITECTURE.md
?? docs/PHASE3_DATA_ENGINE_DESIGN_REVISION19.md
?? docs/PHASE3_DATA_ENGINE_DESIGN_REVISION20.md
?? docs/PHASE3_DATA_ENGINE_DESIGN_REVISION21.md
?? docs/REV21_AUDIT_HANDOFF.md
?? revision20_parts/
?? revision20_parts_50/
`

- **Relevant docs/PROJECT_STATE.md Statements:**
`markdown
# GoldQuant v2.0 — Current Project State

**Last Updated**: 2026-11-24\
**Project Location**: `C:\GoldQuant2`\
**Current Active Phase**: Phase 2 — System Architecture, Governance & Threat Modeling\
**Overall Project Status**: PENDING OWNER TEST GATE APPROVAL\

---

## 1. System & Environment Baseline

...
**Current Active Phase**: Phase 2 — System Architecture, Governance & Threat Modeling\
**Overall Project Status**: PENDING OWNER TEST GATE APPROVAL\
| **Git Repository** | Initialized on `main` branch | Clean working tree (pre-Phase 2) |
| **Phase 2** | Charter, architecture, permissions and governance | Corrected Deliverables | **PENDING OWNER APPROVAL** |
| **Phase 3** | Data engine: synthetic-data testing and real-data audit | Not Started | PENDING Phase 2 Gate |
| **Phase 4** | Accounting, position sizing and risk controls | Not Started | PENDING Phase 3 Gate |
| **Phase 5** | Deterministic backtest engine | Not Started | PENDING Phase 4 Gate |
| **Phase 6** | Statistical validation and Test Gates | Not Started | PENDING Phase 5 Gate |
| **Phase 7** | Read-only dashboard | Not Started | PENDING Phase 6 Gate |
| **Phase 8** | First strategy P01 | Not Started | PENDING Phase 7 Gate |
| **Phase 9** | Additional strategies, one at a time | Not Started | PENDING Phase 8 Gate |
| **Phase 10** | Strategy selection and protected holdout validation | Not Started | PENDING Phase 9 Gate |
| **Phase 11** | Python paper trading | Not Started | PENDING Phase 10 Gate |
| **Phase 12** | Separate Exness MT5 demo integration | Not Started | PENDING Phase 11 Gate |
| **Phase 13** | Portfolio simulation | Not Started | PENDING Phase 12 Gate |
| **Phase 14** | Operations, backup restoration, failure drills, security review and VPS readiness | Not Started | PENDING Phase 13 Gate |
## 4. Phase 2 Deliverables Inventory
Additionally, the Phase 2 test suite was refactored across `tests/`:
1. Review revised Phase 2 Test Gate report and hash manifest.
`

---

# Verbatim Extracted Sections (§§3, 4, 12, 13, 18, 21–30)

## 3. Inspection Record

All inspection used read-only commands. No fetch, pull, push or network access occurred.

### 3.1 Git state (verified at the start of this task)

| Item | Result |
| :--- | :--- |
| Current branch | `main` |
| HEAD | `28a6161cd291044abb08a689aaa14042a8e5c60f` ("Complete Phase 2 governance and architecture") |
| Staged changes | None |
| Unstaged changes | ` M docs/ARCHITECTURE.md` — diff is **+1 line**: one empty line appended after the last line of §8.1 (git also warns "LF will be replaced by CRLF"). |
| Untracked files | `docs/PHASE3_DATA_ENGINE_DESIGN_REVISION19.md` (93,322 bytes) |
| `phase-1-frozen` | Annotated tag object `8c6d0cf26836643e521a4bcb5c4293fab1949259` → commit `483add6db36b4ccd2325cadc1ac386b26944f7f9` |
| `phase-2-frozen` | Annotated tag object `34bb26d753cb30d332d01495d3e573bf3edf20f3` → commit `28a6161cd291044abb08a689aaa14042a8e5c60f` |
| `main` vs `origin/main` | Local remote-tracking ref `origin/main` = `28a6161…`; `main...origin/main` = 0 ahead / 0 behind. This compares against the **locally cached** ref only. The real remote state is **NOT VERIFIED** (no network access permitted). |
| Hashes before writing Rev20 (SHA-256) | Rev19: `C523103393B943E390999C50027AD61565CEB3363A3987BD723CC09F32AFF0D6`; `docs/ARCHITECTURE.md`: `BD63BBE396CDA75C551270238D7B4CABF3C86186351F3C45F207CF933100C03A`; `docs/PROJECT_STATE.md`: `552D04500399392BB8554C73724695F76F87706776111A824EDE4A30E1C6BE71`; `requirements.txt`: `9739E469C7E8DE7831C0D9A311213432EE57D786D294B807821DC9F30B637B8E` |
| Rev19 §30–31 Git claims | Re-verified: tag targets match. The "trailing-newline" description is slightly imprecise (it is an added blank line). |

The pre-existing `docs/ARCHITECTURE.md` modification was preserved exactly. Nothing was cleaned, restored, staged or discarded.

### 3.2 Destination check

`docs/PHASE3_DATA_ENGINE_DESIGN_REVISION20.md` did not exist before this task (checked with `Test-Path`, result `False`). Python 3.12.3 is present; `requirements.txt` was not read for content changes and its hash is recorded above.

### 3.3 Documents read

| Document | Depth |
| :--- | :--- |
| Rev19 (975+ lines) | Read completely. |
| `DATA_GOVERNANCE.md`, `DEPENDENCIES.md`, `PROJECT_STATE.md` | Read completely. |
| `PROJECT_ROADMAP.md` | Phase 3 section and phase graph read. |
| `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `PERMISSIONS.md`, `SECURITY.md`, `THREAT_MODEL.md`, `TEST_GATE_STANDARD.md` | **Targeted keyword search only** (network, holdout, fail-closed, quarantine, memory, data flow), not read end to end. See §29, L-12. |

### 3.4 Governance observations that Rev20 cannot fix

- `PROJECT_STATE.md` still says Phase 2 is "PENDING OWNER TEST GATE APPROVAL" while the `phase-2-frozen` tag exists. Frozen governance files must not be changed by this task (decision D-11).
- `DATA_GOVERNANCE.md` §3.2 describes a `data/raw/manifest.json` checksum registry. Phase 3 per-dataset manifests (§12) are a different artifact. Their relationship for real data is deferred to Sub-Phase 3B (decision D-12).

---

## 4. Phase 2 Governance Alignment

| # | Governance rule (source) | Rev20 treatment | Where |
| :--- | :--- | :--- | :--- |
| G1 | No network access in Phases 1–11 (SECURITY §4, PERMISSIONS §3) | Engine imports only the stdlib modules in §5 item 6. No `socket`, `urllib`, `http`, `ftplib`, `smtplib`, `requests`, `httpx`, `websocket`, `aiohttp`. Static scan proposed. | §26, `SEC-01` |
| G2 | Holdout stays off the PC until Phase 10 (CHARTER, DATA_GOVERNANCE §2.3) | Engine refuses `data/real/`, any `holdout` path component and any path outside the project root in 3A. | §26, `SEC-02`, `QUA-17` |
| G3 | Raw files are read-only; the engine never modifies, overwrites or appends (DATA_GOVERNANCE §3.2) | Reader opens `rb` only. Quarantine **copies** evidence and **never moves, renames or unlinks the source** (supersedes Rev19 §21.4). | §18 |
| G4 | SHA-256 verification before use (DATA_GOVERNANCE §6–7) | Whole-file SHA-256 plus per-chunk digests, verified before any record is delivered. | §13–§14 |
| G5 | Fail closed on corruption (all governance docs) | Terminal `FAILED` reader state; quarantine failure never admits data. | §13, §18 |
| G6 | Monotonic, non-duplicated bar timestamps; gaps explicitly flagged (DATA_GOVERNANCE §4) | Bar start times strictly increase; `gap_prior` must equal the actual gap. | §6.5 |
| G7 | Invalid ticks (`Ask <= Bid`, `Bid <= 0`) quarantined (DATA_GOVERNANCE §5) | `InvalidPriceBoundsError` plus evidence copy. `MaxPermissibleSpread` is undefined in 3A and deferred to 3B. | §6.6 |
| G8 | No interpolation without metadata tags; M3 aggregation is Phase 3 work (DATA_GOVERNANCE §4) | Generator emits only `COMPLETE` bars. Aggregation is defined for 3 complete M1 bars; partial buckets fail closed. | §15–§16 |
| G9 | Zero ambient dependencies: no system clock or environment in engine execution (ARCHITECTURE §6) | Deterministic outputs never use wall-clock, hostname, environment or locale. Quarantine report timestamps are informational and outside every digest. | §18.6, `SEC-07` |
| G10 | Zero approved packages (DEPENDENCIES.md) | Standard library only. `requirements.txt` unchanged. | §5, `SEC-04` |
| G11 | Owner approval is typed in ChatGPT; agent cannot self-approve (PROJECT_STATE §2) | No approval claimed. | §1, §30 |
| G12 | Test Gate categories: unit, golden vector, fault injection, security, regression, resource (TEST_GATE_STANDARD) | Proposed test kinds map to these. All tests are proposed only. | §20 |

---

## 12. Manifest Schema and Dataset Identity (resolves R19-E, X-01)

### 12.1 Files and association

Each dataset file `D` has a companion `D.manifest.json` in the same directory. A reader is given both paths explicitly; **association by file name is never trusted** — it is checked by content binding (§12.5). A missing manifest → `ManifestBindingError`. The data file is published before its manifest, so a crash between the two leaves an orphan data file that no reader will admit.

### 12.2 Schema (version 1; unknown fields rejected at every nesting level)

| Field | Type | Rule |
| :--- | :--- | :--- |
| `manifest_schema_version` | int | exactly `1` |
| `format` | str | `"GQDATA01"`, `"GQTICK01"` or `"GQCSVBAR1"` |
| `symbol` | str | `[A-Za-z0-9]{1,16}`, equals the file's symbol |
| `timeframe` | str | `"M1"`/`"M3"`. **Required** for `GQDATA01` and `GQCSVBAR1`; **forbidden** for `GQTICK01` |
| `dataset_id` | str | 64 lowercase hex; SHA-256 of the canonical `GQDATA01`/`GQTICK01` stream |
| `file_sha256` | str | 64 lowercase hex; SHA-256 of the exact companion file bytes. Must equal `dataset_id` when `format` is a wire format |
| `byte_count` | int | `1..524288000`; the exact length of the companion file |
| `record_count` | int | `0..1000000` (bars, CSV) or `0..10000000` (ticks) |
| `fidelity_grade` | int | `1..4`; every record must carry this value |
| `provenance` | object | one of the two variants below |
| `manifest_digest` | str | 64 lowercase hex; §12.4 |

Provenance variants (all fields required, no others):
- `{"kind":"SYNTHETIC_GENERATOR","generator_version":1,"generator_config":{…}}` where the config object follows §15.4.
- `{"kind":"DERIVED_AGGREGATION","derivation":"M1_TO_M3_V1","source_dataset_ids":[<exactly one 64-hex id>]}`.
- `{"kind":"SYNTHETIC_FIXTURE","fixture_id":<str matching [A-Za-z0-9_-]{1,64}>,"fixture_version":1}` — permitted in Sub-Phase 3A **only** for deterministic, hand-built test fixtures (including `GQTICK01` tick fixtures required by `BIN-13`, `BIN-17`, `TCK-*`, and `RES-03`, and edge-case bar fixtures). Forbidden for real market data.

All integers are in `0..2^53−1`. Values `>= 2^53` are carried as decimal strings (this is why `start_epoch_ns` in the generator config is a string).

### 12.3 Canonical JSON: RFC 8785 restricted profile "P1"

Rev19 claimed RFC 8785 while specifying only key sorting. Rev20 states the exact profile. It is RFC 8785 (JSON Canonicalization Scheme) applied to a document class in which every ambiguous RFC 8785 case is excluded by validation:

1. **Encoding:** input is UTF-8 with no BOM. Bytes that are not valid UTF-8 → `MalformedManifestError`. A BOM → `MalformedManifestError`.
2. **Value types:** object, array, string, non-negative integer. `null`, booleans and floating-point numbers are not used by any field; their presence → `MalformedManifestError`. Integer tokens must have no sign, fraction, exponent, leading zero (other than `0` itself) and be `<= 2^53−1`.
3. **Strings:** every character must be printable ASCII `U+0020..U+007E`; anything else → `MalformedManifestError`. Consequently no Unicode normalization question, no surrogate pairs and no control-character escapes can arise. The only escapes emitted are `\"` and `\\` (RFC 8785 §3.2.2.2); `/` is not escaped.
4. **Duplicate keys:** the parser uses an object-pairs hook; a repeated key at any level → `DuplicateKeyManifestError`.
5. **Key order:** members sorted by the UTF-16 code units of their names, recursively; for ASCII names this equals code-point and byte order.
6. **Whitespace:** none outside strings. **No trailing newline.** Separators `,` and `:` only.
7. **Number output:** ECMAScript `Number.toString` for integers below `2^53`, which is the plain decimal digit string.
8. **Byte-exact canonical file:** the manifest file bytes must equal the canonical serialization of the parsed document exactly. Any other formatting of the same data → `MalformedManifestError`. The canonical form is therefore unique.
9. Maximum manifest size `65_536` bytes → else `ResourceLimitExceededError`.
10. **Parser safety & exception wrapping:** `UnicodeDecodeError`, `json.JSONDecodeError`, `ValueError` (CPython 3.12's 4,300-digit `int_max_str_digits` limit), and `RecursionError` (deeply nested JSON) during manifest parsing are caught and raised as `MalformedManifestError` (`GQE-041`) with `__cause__` chained; `MemoryError` is raised as `ResourceLimitExceededError` (`GQE-037`).

For documents in this profile, the output equals `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")` (standard library). **Conformance to RFC 8785 outside this profile (non-ASCII text, floats, `null`, booleans) is not claimed and not needed** (decision D-04).

### 12.4 Manifest digest (domain-separated)

```
body       = manifest object without "manifest_digest"
body_c14n  = canonical bytes of body (§12.3)
tag        = ASCII "GOLDQUANT_MANIFEST_DIGEST_V1"          (28 bytes)
preimage   = uint16_be(len(tag)) ‖ tag ‖ uint64_be(len(body_c14n)) ‖ body_c14n
manifest_digest = lowercase_hex(SHA-256(preimage))
```

The manifest file is the canonical serialization of `body ∪ {"manifest_digest": …}`. Verification recomputes the digest from the parsed body and compares; mismatch → `ManifestDigestMismatchError`.

**What this does and does not provide:** it detects accidental or unauthorized *edits that do not also recompute the digest*. It is a checksum, **not an authenticator**: anyone who can write both the data and the manifest can produce a consistent pair. There is no keyed MAC (decision D-10). Domain separation applies to the manifest digest only; `dataset_id` is intentionally an untagged file SHA-256 so it matches ordinary file checksums (DATA_GOVERNANCE §6).

### 12.5 Binding checks (run during verification, §13)

| Check | Failure |
| :--- | :--- |
| Manifest schema, canonical bytes, digest | `MalformedManifestError`, `DuplicateKeyManifestError`, `UnknownFieldManifestError`, `ManifestDigestMismatchError` |
| `file_sha256` equals SHA-256 of the file bytes read | `DatasetCorruptionError` |
| `byte_count` equals the file length | `TruncatedDatasetError` / `TrailingBytesError` |
| `format`, `symbol`, `timeframe`, `record_count` equal the file header (binary) or the manifest-supplied values used for re-serialization (CSV) | `ManifestBindingError` |
| `dataset_id` equals SHA-256 of the canonical wire stream (binary: same as `file_sha256`) | `DatasetCorruptionError` (binary) / `ManifestBindingError` (CSV) |
| Every record's `fidelity_grade` equals `manifest.fidelity_grade` | `FidelityMismatchError` |
| For `DERIVED_AGGREGATION`: `dataset_id` differs from `source_dataset_ids[0]` | `ManifestBindingError` |

### 12.6 Golden vectors (calculated; every input is given)

**Generator configuration** `C1` (canonical, §15.2): `{"bar_count":1,"initial_mid":"2000","seed":42,"start_epoch_ns":"1772953200000000000","symbol":"XAUUSDm","timeframe":"M1"}`

**One-bar `GQDATA01` file, 133 bytes** (header 29 + record 104), produced by algorithm §15.5 from `C1`:

- Header (29 bytes): `4751444154413031` `0007` `5841555553446d` `0002` `4d31` `0000000000000001`
- Record (104 bytes), field by field:

| Field | Value | Hex |
| :--- | :--- | :--- |
| `start_epoch_ns` | `1772953200000000000` | `189acb8ab9646000` |
| `end_epoch_ns` | `1772953260000000000` | `189acb98b1abb800` |
| `availability_epoch_ns` | `1772953260000000000` | `189acb98b1abb800` |
| `bid_open` | `1999.977` | `000000000bebb904` |
| `bid_high` | `1999.982` | `000000000bebbaf8` |
| `bid_low` | `1999.951` | `000000000bebaedc` |
| `bid_close` | `1999.953` | `000000000bebafa4` |
| `ask_open` | `2000.024` | `000000000bebcb60` |
| `ask_high` | `2000.029` | `000000000bebcd54` |
| `ask_low` | `1999.998` | `000000000bebc138` |
| `ask_close` | `2000` | `000000000bebc200` |
| `volume` | `135` | `0000000000000087` |
| `tick_count` | `135` | `00000087` |
| `gap_prior`, `fidelity_grade`, `structural_completeness`, `source_completeness` | `0, 4, 1, 0` | `00 04 01 00` |

- Entire file, hex (266 characters): `475144415441303100075841555553446d00024d310000000000000001189acb8ab9646000189acb98b1abb800189acb98b1abb800000000000bebb904000000000bebbaf8000000000bebaedc000000000bebafa4000000000bebcb60000000000bebcd54000000000bebc138000000000bebc20000000000000000870000008700040100`
- `dataset_id` = `file_sha256` = `a16240c2ad23d1631f9dfa6e97903ae315fdd1a003e551b5079ad560ff5dd125`

**Manifest body, canonical bytes (506 bytes)**:

```
{"byte_count":133,"dataset_id":"a16240c2ad23d1631f9dfa6e97903ae315fdd1a003e551b5079ad560ff5dd125","fidelity_grade":4,"file_sha256":"a16240c2ad23d1631f9dfa6e97903ae315fdd1a003e551b5079ad560ff5dd125","format":"GQDATA01","manifest_schema_version":1,"provenance":{"generator_config":{"bar_count":1,"initial_mid":"2000","seed":42,"start_epoch_ns":"1772953200000000000","symbol":"XAUUSDm","timeframe":"M1"},"generator_version":1,"kind":"SYNTHETIC_GENERATOR"},"record_count":1,"symbol":"XAUUSDm","timeframe":"M1"}
```

Preimage = `001c` ‖ `GOLDQUANT_MANIFEST_DIGEST_V1` ‖ `00000000000001fa` ‖ body bytes above (2 + 28 + 8 + 506 = 544 bytes; `0x1fa` = 506).
`manifest_digest` = `9c8e06c4f59e3345ee9ac4c5fa93b1bf8261c3aaed908bbca37d52009e32fa9b`.
The manifest file is the same text with `"manifest_digest":"9c8e06c4…fa9b"` inserted between `"format"` and `"manifest_schema_version"` (sorted position), 591 bytes.

**Empty dataset** (`XAUUSDm`, `M1`, `N = 0`): file = header only, 29 bytes, hex `475144415441303100075841555553446d00024d310000000000000000`, SHA-256 `6813f5734db19dd583b244fe010a2fe55463c063e2fb44f79e9042a5a49d47d8`.

**Three-bar and derived M3 vectors** (inputs: `C1` with `"bar_count":3`; bars per §15.6; aggregation per §16.4):

- M1 file: 29 + 3 × 104 = 341 bytes, `dataset_id` `fe6e797ad06b47cbeb13a3bac595cae6d363b6d720701d549ae78bdcc09ac72c`.
- M3 file (header `M3`, one record): 133 bytes, `dataset_id` `c3c7c3bfb64df60287a724669a06633d0b5de2eb67e5b295dbd4acb93e1bd282`.
- M3 manifest body (canonical): `{"byte_count":133,"dataset_id":"c3c7c3bfb64df60287a724669a06633d0b5de2eb67e5b295dbd4acb93e1bd282","fidelity_grade":4,"file_sha256":"c3c7c3bfb64df60287a724669a06633d0b5de2eb67e5b295dbd4acb93e1bd282","format":"GQDATA01","manifest_schema_version":1,"provenance":{"derivation":"M1_TO_M3_V1","kind":"DERIVED_AGGREGATION","source_dataset_ids":["fe6e797ad06b47cbeb13a3bac595cae6d363b6d720701d549ae78bdcc09ac72c"]},"record_count":1,"symbol":"XAUUSDm","timeframe":"M3"}` → `manifest_digest` `3a1f107088d2031cdbc2bfcba636495998197e5b7d9c1a6dd55e983448efde29`.

These values are design-time calculations by a throwaway reference computation. A reviewer should reproduce them independently from §12.3, §12.4, §15 and §16 before relying on them (L-01). Rev19's golden manifest is not carried forward: its `dataset_id` could not be regenerated from the document, and its config text violated the decimal grammar.

Proposed tests: `MAN-01..MAN-25`.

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

`report.json` uses project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed. `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.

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

Revision 19 findings reviewed: **15** (14 reconstructed + 1 NOT VERIFIED). **RESOLVED-IN-DESIGN: 12** (A, B, C, D, F, G, H, I, J, K, M, N). **PARTIALLY RESOLVED: 2** (E, L). **UNRESOLVED: 0.** **NOT VERIFIED: 1** (O). Additional defects X-01–X-18: 17 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED (X-14). "Resolved" here means design-complete with proposed tests; nothing is implemented or executed.

---

## 23. Revision 18 Historical Regression (R18-RV-01 … R18-RV-15)

Titles are those recorded in Rev19 §26 (the original review text is not in the repository; titles are **as quoted by Rev19**). Rev19 marked all 15 "Resolved". Rev20 re-checked each.

| ID | Title (per Rev19 §26) | Rev19 claim vs finding | Rev20 § | Tests | Status | Remaining limitation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| R18-RV-01 | Premature model yielding during Pass 2 | Claimed resolved; Pass 2 still published before its final digest | §13 | `RDR-02`–`RDR-07`, `RDR-24`, `RDR-25` | RESOLVED-IN-DESIGN | Prefix delivery after later mutation (D-02) |
| R18-RV-02 | File mutation and TOCTOU | Claimed resolved; dual-pass hash detects too late | §13–§14 | `RDR-08`–`RDR-12`, `RDR-26`, `RDR-27` | RESOLVED-IN-DESIGN | Handle semantics characterized, not relied on |
| R18-RV-03 | Test-count arithmetic ($172$ vs $164$) | 196 unique IDs verified; traceability defective | §20–§21 | all | RESOLVED-IN-DESIGN | Proposed only |
| R18-RV-04 | Fragmented Decimal validation contracts | Claimed single contract; contradictions found | §7 | `DEC-01`–`DEC-22` | RESOLVED-IN-DESIGN | — |
| R18-RV-05 | Incomplete manifest schema and ambiguous preimage | Digest recomputes; vector irreproducible | §12 | `MAN-01`–`MAN-25` | PARTIALLY RESOLVED | P1 profile; author-computed vectors (L-01) |
| R18-RV-06 | Missing DST profile initial offset | Initial offset present; types/ranges missing | §9.2 | `DST-01`–`DST-10` | RESOLVED-IN-DESIGN | — |
| R18-RV-07 | Fold type validation accepted booleans | Bool rejected; `fold=2` mis-classed as a type error | §9.4 | `DST-22` | RESOLVED-IN-DESIGN | — |
| R18-RV-08 | DST boundaries and candidate overflow | Partial; helper functions undefined | §8, §9 | `TSP-01`–`TSP-12`, `DST-12`–`DST-26` | RESOLVED-IN-DESIGN | — |
| R18-RV-09 | Missing referenced exceptions in registry | Claimed 32 complete; 10 missing | §17 | `EXC-01`–`EXC-06` | RESOLVED-IN-DESIGN | — |
| R18-RV-10 | Unrealistic memory limits | Baseline unverified; no method | §19 | `RES-01`–`RES-12` | PARTIALLY RESOLVED | Provisional, unmeasured (D-03) |
| R18-RV-11 | Incomplete 17-column CSV contract | Header correct; binding missing | §11 | `CSV-01`–`CSV-24` | RESOLVED-IN-DESIGN | — |
| R18-RV-12 | Incomplete binary wire validation | Sizes verified (29/25/104/43); several rules open | §10 | `BIN-01`–`BIN-22` | RESOLVED-IN-DESIGN | — |
| R18-RV-13 | Ambiguous aggregation output fields | Tick-count overflow missing | §16 | `AGB-01`–`AGB-17`, `AGG-001`–`AGG-064` | RESOLVED-IN-DESIGN | Partial buckets fail closed (D-07) |
| R18-RV-14 | Ambiguous tick duplicate definition | Two rules with identical outcome | §6.6 | `TCK-01`–`TCK-10` | RESOLVED-IN-DESIGN | — |
| R18-RV-15 | Incomplete quarantine failure handling | Delete-on-failure was unsafe | §18 | `QUA-01`–`QUA-19` | RESOLVED-IN-DESIGN | ACL/`fsync` (L-10, L-11) |

**Result:** 15 reviewed; **13 RESOLVED-IN-DESIGN, 2 PARTIALLY RESOLVED** (R18-RV-05, R18-RV-10), 0 unresolved, 0 not verifiable (titles quoted from Rev19).

---

## 24. Revision 16 and Earlier Historical Regression

The original review records for these revisions are **not in the repository**. Titles are as written in Rev19 §24–§25; the underlying reviewer text is **NOT VERIFIED**. Statuses reflect Rev20's own re-check of the technical subject.

### 24.1 R16-01 … R16-14

| ID | Topic (per Rev19 §25) | Rev20 § | Tests | Status | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R16-01 | Dataset identity | §5, §12, §13 | `MAN-15`–`MAN-17`, `RDR-25` | RESOLVED-IN-DESIGN | |
| R16-02 | Streaming reader | §13 | `RDR-01`–`RDR-28` | RESOLVED-IN-DESIGN | Rev19's claim was insufficient |
| R16-03 | Provenance manifest | §12 | `MAN-01`–`MAN-25` | PARTIALLY RESOLVED | Checksum, not authenticator (D-10) |
| R16-04 | Civil-time bounds | §8 | `TSP-01`–`TSP-12` | RESOLVED-IN-DESIGN | |
| R16-05 | DST resolver | §9 | `DST-01`–`DST-26` | RESOLVED-IN-DESIGN | |
| R16-06 | PRNG generator | §15 | `SYN-01`–`SYN-25` | RESOLVED-IN-DESIGN | Rev19 vectors reproduced and retained |
| R16-07 | Decimal validation | §7 | `DEC-01`–`DEC-22` | RESOLVED-IN-DESIGN | |
| R16-08 | Binary validation | §10 | `BIN-01`–`BIN-22` | RESOLVED-IN-DESIGN | 29/25/104/43 recalculated and confirmed |
| R16-09 | CSV grammar | §11 | `CSV-01`–`CSV-24` | RESOLVED-IN-DESIGN | |
| R16-10 | Aggregation | §16 | `AGB-01`–`AGB-17`, `AGG-001`–`AGG-064` | RESOLVED-IN-DESIGN | 37/19/7/1 recomputed |
| R16-11 | Error taxonomy | §17 | `EXC-01`–`EXC-06` | RESOLVED-IN-DESIGN | Rev19's "32" was wrong |
| R16-12 | Resource limits | §19 | `RES-01`–`RES-12` | PARTIALLY RESOLVED | Provisional RSS target |
| R16-13 | Test matrix | §20–§21 | all | RESOLVED-IN-DESIGN | |
| R16-14 | Determinism | §15.7, §29 | `SYN-24`, `DET-01`–`DET-03` | PARTIALLY RESOLVED | Target platform only (L-07) |

**R16 result:** 14 reviewed; 11 RESOLVED-IN-DESIGN, 3 PARTIALLY RESOLVED, 0 unresolved; titles quoted from Rev19, originals NOT VERIFIED.

### 24.2 Earlier findings listed in Rev19 §24 (Revisions 9–15)

| ID | Topic (per Rev19 §24) | Rev20 § | Tests | Status | Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R09-01 | Symbol encoding in wire headers | §6.2, §10 | `BIN-01`, `BIN-04`, `BAR-11` | RESOLVED-IN-DESIGN | |
| R10-01 | Timestamp zero ambiguity | §8.1 | `TSP-04`, `TSP-09` | RESOLVED-IN-DESIGN | |
| R11-01 | Misleading unkeyed manifest signature | §12.4 | `MAN-13`, `MAN-14` | PARTIALLY RESOLVED | Honest naming as a digest; no MAC (D-10) |
| R12-01 | Trailing bytes after EOF | §10.4, §13.4 | `BIN-09`, `BIN-19`, `RDR-07`, `RDR-10` | RESOLVED-IN-DESIGN | |
| R13-01 | Circular dataset hashing | §5, §12 | `BIN-18`, `MAN-16` | RESOLVED-IN-DESIGN | |
| R13-05 | Civil date nanosecond bounds | §8 | `TSP-01`–`TSP-04`, `TSP-10` | RESOLVED-IN-DESIGN | |
| R13-10 | Decimal scale overflow | §7 | `DEC-03`, `DEC-13` | RESOLVED-IN-DESIGN | |
| R15-01 | Premature model binding | §13 | `RDR-02`, `RDR-25` | RESOLVED-IN-DESIGN | |
| R15-05 | Fall-back fold disambiguation | §9.4 | `DST-18`–`DST-22` | RESOLVED-IN-DESIGN | |
| R15-06 | Missing PRNG golden vectors | §15.3 | `SYN-02`–`SYN-10` | RESOLVED-IN-DESIGN | Vectors reproduced |
| R15-11 | Non-adjacent duplicate ticks | §6.6, §19.2 | `TCK-04`, `TCK-06`, `TCK-10` | RESOLVED-IN-DESIGN | |

**Result:** 11 reviewed; 10 RESOLVED-IN-DESIGN, 1 PARTIALLY RESOLVED; originals NOT VERIFIED. Findings of Revisions 1–8, 11 (other than R11-01), 12 (other than R12-01), 14 and 17 are **not listed anywhere in the repository** and cannot be regression-checked: **NOT VERIFIED**.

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

**REVISION 21 — READY FOR INDEPENDENT DESIGN REVIEW**

This declaration means only that Rev21 is complete enough to be reviewed: the 15 Rev19 findings (14 reconstructed areas plus 1 NOT VERIFIED) are addressed, one is NOT VERIFIED, two are PARTIALLY RESOLVED (E, L), nothing is UNRESOLVED, and every limitation and open decision is disclosed in §25 and §29. It is not an approval, and it does not authorize Sub-Phase 3A or 3B. The author did not run any test; none exists.

