# 01 — Critical Security & Integrity Audit (Rev 21 vs Rev 22)

## 1. §13.6 Reader Integrity & Verified-Prefix Disclosure (Rev22 lines 773–787)
Unchanged from Rev21. Exact Rev22 excerpt:
```markdown
773: ### 13.6 The invariant, and exactly what is guaranteed
774: 
775: **Invariant.** *No record is yielded to any caller prior to complete whole-file verification (`VERIFYING → ADMITTED`), and every yielded record is decoded exclusively from in-memory bytes whose SHA-256 digest matched the verified chunk table `T`.*
776: 
777: Why it holds under the stated assumptions:
778: 1. Every record is created only after `VERIFYING → ADMITTED`, which requires the whole-file digest, record-level checks, sequence checks and manifest bindings to have passed over the **entire** file.
779: 2. Every delivered record is decoded from bytes whose chunk digest was re-computed in memory and matched to the digest recorded during step 1. The decoded bytes therefore equal the verified bytes (assuming SHA-256 collision resistance and no write access to the reader's process memory).
780: 
781: What is **not** guaranteed, stated plainly:
782: - If the source changes after admission, the consumer receives a **prefix** of the verified dataset followed by an exception. Every delivered record is still a member of the verified dataset, byte-identical, in order. The consumer has not been given a corrupt record, but it has not been given the whole dataset.
783: - A consumer that persists records as they arrive therefore may persist a prefix. **Consumer protocol (normative):** any component that makes results durable or visible must use `AtomicDatasetSink(target_path, manifest_path, fs_ops)` (the engine-provided atomic persistence primitive used by generator §15.9 and aggregator §16.3). `AtomicDatasetSink` writes to `.partial` files with `'xb'`, requires a `CompletionReceipt` from `reader.finalize()` in `commit(receipt)` before `flush`/`os.fsync` and `os.replace` (data first, manifest second), and automatically deletes its own `.partial` files on any exception or uncommitted exit. Owner decision D-02 records that atomic persistence is the consumer's responsibility and that a streaming all-or-nothing API is not offered (it would need `O(N)` memory: about 800 MB of model objects for 1,000,000 bars).
784: 
785: ### 13.7 Failure behavior
786: 
787: | Event | Behavior |
```

## 2. §26 Windows TOCTOU & Threat Boundary (Rev22 lines 2020–2042)
Unchanged from Rev21. Exact Rev22 excerpt:
```markdown
2020: ## 26. Security and Threat Analysis
2021: 
2022: | Threat | Mitigation | Test |
2023: | :--- | :--- | :--- |
2024: | Corrupt or malicious data file (THREAT_MODEL TH-S04) | Whole-file digest, per-record checks, bounded parsing, fixed limits | `RDR-03`–`RDR-07`, `BIN-*`, `CSV-*` |
2025: | Source changed after verification | Per-chunk re-verification | `RDR-08`–`RDR-12`, `RDR-27` |
2026: | Parser resource exhaustion | Header count caps, 256-byte rows, group cap, 64 KiB manifest | `BIN-06`, `CSV-17`, `TCK-06`, `MAN-12` |
2027: | Manifest forgery by someone who can write both files | Out of scope; checksum only (D-10) | — |
2028: | Path tricks: `..`, links, junctions, `data/real`, `holdout` (TH-Q03) | `realpath` once; allowed-root check; forbidden-component check before any open | `SEC-02`, `QUA-17` |
2029: | Evidence loss during quarantine | Copy-only; never delete or move | `QUA-01`, `QUA-02` |
2030: | Network exposure | No networking modules; static scan | `SEC-01` |
2031: | Secret or personal data in outputs | Reports hold codes, sizes, hashes and paths only | `SEC-06`, `QUA-19` |
2032: | Supply chain | Zero dependencies | `SEC-04` |
2033: | Real data or holdout in 3A | No parsers; forbidden paths | `SEC-02`, `SEC-05` |
2034: 
2035: **Path policy (5-step hardened rule):**
2036: 1. Lexically reject empty paths, NUL bytes, `\\?\`, `\\.\`, UNC `\\`, and `:` after index 1 (NTFS Alternate Data Streams) with `ForbiddenPathError` before any filesystem call.
2037: 2. Normalize with `os.path.normcase(os.path.realpath(path))`.
2038: 3. Verify `os.path.commonpath` containment under `project_root` and an explicit caller-supplied allowed root.
2039: 4. Case-folded rejection of the `data/real` subtree and any path component matching `"holdout"` or starting with `"holdou~"` (Windows 8.3 short-name alias guard).
2040: 5. *Disclosure:* Because Python's standard library on Windows does not expose `CreateFileW` reparse-point flags (`FILE_FLAG_OPEN_REPARSE_POINT`), a race between `realpath` and `open` remains an explicit stdlib TOCTOU boundary.
2041: 
2042: ---
```

## 3. §18.6 D-17 Report Path Privacy (Changed)
- **Rev21 (line 1179):**
``report.json` uses project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed. `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.`
- **Rev22 (line 1181):**
``report.json` is proposed to use project-relative POSIX paths (`Path(resolved_path).relative_to(resolved_project_root).as_posix()`) so host-specific prefixes such as `C:\Users\<username>\...` are never exposed; this policy remains open pending owner confirmation under `D-17` (not owner-approved). `wall_clock_utc` is informational and excluded from all digests and deterministic outputs. The report never contains record field values, environment variables, credentials, or personal data.`
