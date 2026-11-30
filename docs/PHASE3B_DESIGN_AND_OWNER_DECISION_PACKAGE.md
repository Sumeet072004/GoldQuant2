# GoldQuant v2.0 — Phase 3B Design and Owner Decision Package
## Sub-Phase 3B: Offline Real-Data Audit & Historical Ingestion Engine

- **Document Identifier:** `docs/PHASE3B_DESIGN_AND_OWNER_DECISION_PACKAGE.md`
- **Current Status:** **CONDITIONALLY APPROVED AT DESIGN LEVEL — NOT APPROVED FOR IMPLEMENTATION**
- **Date:** 2026-11-26
- **Target System:** `C:\GoldQuant2` (Windows 11 / CPython 3.12.3)
- **Author:** Antigravity Engineering Agent

---

## Important Notice & Governance Boundaries

> [!CAUTION]
> **GOVERNANCE STATUS: CONDITIONAL DESIGN APPROVAL ONLY — ZERO CODE IMPLEMENTATION AUTHORIZED**
>
> 1. **Phase 1, Phase 2, and Phase 3A remain FROZEN and IMMUTABLE:**
>    - `phase-1-frozen` $\rightarrow$ `483add6db36b4ccd2325cadc1ac386b26944f7f9`
>    - `phase-2-frozen` $\rightarrow$ `28a6161cd291044abb08a689aaa14042a8e5c60f`
>    - `phase-3a-frozen` $\rightarrow$ `bd8945f740e871e34f1ac8e79da526e0ad12dce8`
> 2. **This conditional design approval pertains strictly to architectural specifications.** It does **NOT** authorize Phase 3B implementation.
> 3. **Sub-Phase 3B Live Ingestion / Broker Bridge is STRICTLY PROHIBITED.**
> 4. **MetaTrader 5 (MT5) IPC/terminal connections and external network downloads are STRICTLY PROHIBITED** (governed by `SECURITY.md` §4 and `DATA_GOVERNANCE.md` §3.1; MT5 terminal connection is prohibited until Phase 12).
> 5. **Phase 4+ (Strategy, Accounting, Execution) is STRICTLY PROHIBITED.**
> 6. **Zero live capital, real credentials, broker accounts, or external network calls.**

---

## 1. Document Purpose & Revisions Summary

### 1.1 Document Purpose
This document provides a comprehensive, rigorous architectural design and owner decision package for **Sub-Phase 3B (Offline Real-Data Audit & Historical Ingestion Engine)**. It establishes:
- The strict division of authority across approved mandates, conditionally approved technical directions, and open research questions.
- A robust, source-specific timezone profile model and compiler compatible with the frozen Phase 3A `DSTProfile` interface.
- Exact data-quality semantics and invariant boundaries for tick and bar records.
- A multi-layered data integrity and raw manifest trust architecture with complete lifecycle definitions.
- A complete risk register, dependency register, owner decision register, and measurable acceptance test criteria with explicit evidence gating.

### 1.2 Comprehensive Revisions Summary (Addressing AUD-3B-01 through AUD-3B-10 & Owner Decision)
This document incorporates all technical audit corrections and records the Project Owner's conditional design approval:
1. **DST Compiler & Adapter (AUD-3B-01):** Designed a dedicated adapter component that compiles declarative `SourceDSTProfile` specifications into the exact frozen `Transition` tuples and `DSTProfile` dataclass in `src/goldquant/data/dst.py` without modifying or monkeypatching Phase 3A code.
2. **Tick Chronology and Synthetic Ordering (AUD-3B-03):** Clarified that original source timestamps and sequence counters must be preserved; synthetic sub-indices provide deterministic storage order only and never imply physical event timing; ambiguous timestamps without sequence evidence trigger immediate fail-closed quarantine.
3. **Duplicate Detection Semantics (AUD-3B-02):** Differentiated exact byte-identical rows from legitimate repeated market quotes; prohibited discarding records based solely on matching market fields; required source sequence evidence for deduplication.
4. **Evidence-Gated Acceptance Criteria (AUD-3B-05):** Classified all 14 acceptance criteria into synthetic testable criteria vs evidence-gated criteria requiring real broker samples; clarified that CRIT-3B-14 reflects the frozen Phase 3A baseline and not a new execution.
5. **Complete Deferred Decisions Mapping (D-05 to D-12):** Mapped every deferred decision individually, explicitly recording D-11 as an unresolved governance discrepancy rather than an approved action.
6. **Cryptographic Scope & Standard Library Baseline (AUD-3B-06):** Locked manifest authentication strictly to **HMAC-SHA256** using Python's standard-library `hmac` and `hashlib` with constant-time comparison (`hmac.compare_digest`). Removed all claims that Ed25519/RSA are standard-library supported. Retained asymmetric signatures strictly as an unapproved future option requiring an external dependency decision.
7. **Secret Storage & Key Lifecycle (AUD-3B-07):** Strictly prohibited storing HMAC secrets within the workspace, repository, manifests, or logs. Mandated runtime injection via `GOLDQUANT_RAW_AUTH_SECRET` (or an external key file outside `C:\GoldQuant2`). Differentiated symmetric secrets from public trust metadata (`.keys/trusted_keys.json` located outside workspace). Defined explicit `ACTIVE`, `RETIRED`, and `REVOKED` key states.
8. **Phase 3B Exception Namespace & Frozen Boundaries (AUD-3B-08):** Clarified that the frozen Phase 3A registry spans `GQE-000` through `GQE-060` (where `MalformedManifestError` is `GQE-034`). Proposed new Phase 3B exceptions (`RawFileChecksumMismatchError`, `ManifestAuthenticationError`, `OwnerAuthorizationError`, `AmbiguousTickOrderingError`) are assigned to a distinct proposed namespace `goldquant.data.ingest.exceptions` with codes reserved in `GQE-100` through `GQE-199`, inheriting from Phase 3A `GoldQuantDataError` (`GQE-000`).
9. **Forensic Recovery Protocols (AUD-3B-09):** Replaced unsafe automatic recovery suggestions. Enforced fail-closed evidence quarantine, raw file preservation, and mandatory out-of-band owner verification before any re-admission or signing. Re-signing without independent origin verification is strictly prohibited.
10. **DST Wall-Clock Transition Conventions (AUD-3B-10):** Addressed local transition time ambiguity. Documented that transition calculations must explicitly identify whether vendor rules declare times using pre-transition, post-transition, or standard offsets. Added synthetic examples for spring-forward, fall-back (first occurrence under pre-transition offset), alternative offsets, and ambiguous vendor rules.
11. **Project Owner Conditional Design Approval:** Formally integrated the Project Owner's conditional design approval into Section 11 and Section 12, classifying decisions into Approved (7), Conditionally Approved (4), and Deferred/Not Approved (1: DEC-3B-08).

---

## 2. Authority and Requirements Classification

To eliminate ambiguity and prevent premature scope expansion, all design aspects are strictly categorized into three tiers of authority:

```mermaid
flowchart TD
    subgraph Tier A [Approved Governing Mandates]
        A1[100% Offline Batch Ingestion]
        A2[Zero Network / Zero MT5 IPC in Ph 1-11]
        A3[F04-Lite Alt 2 Publication Engine]
        A4[Fail-Closed on Invariant Violations]
        A5[Canonical Decimal Arithmetic]
    end

    subgraph Tier B [Design-Approved Architecture & Technical Standards]
        B1[DEC-3B-01: Offline Scope Approved]
        B2[DEC-3B-05: Hierarchical Manifest Approved]
        B3[DEC-3B-06: SourceDSTCompiler Approved]
        B4[DEC-3B-07: Fail-Closed M3 Policy Approved]
        B5[DEC-3B-09: Sequence Deduplication Approved]
        B6[DEC-3B-10: HMAC-SHA256 Model Approved]
        B7[DEC-3B-12: Dual-Layer Raw Protection Approved]
    end

    subgraph Tier C [Conditionally Approved Directions & Open Evidence Dependencies]
        C1[DEC-3B-02: Symbol Whitelist - Conditionally Approved]
        C2[DEC-3B-03: Exness CSV Adapter - Conditionally Approved]
        C3[DEC-3B-04: Dukascopy CSV Adapter - Conditionally Approved]
        C4[DEC-3B-11: Tick Volume Mapping - Conditionally Approved]
        C5[DEC-3B-08: Numerical Spread Caps - DEFERRED / NOT APPROVED]
        C6[EVID-3B-01 through 05: Unresolved Evidence Dependencies]
    end

    Tier A --> Architecture[Phase 3B Architecture Design]
    Tier B --> Architecture
    Tier C -.->|Requires Genuine Samples & Specs| Architecture
```

### 2.1 Category A: Approved Governing Mandates (Immutable Constraints)
These requirements are established by existing approved documents (`PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `DATA_GOVERNANCE.md`, `SECURITY.md`, `PHASE3_DATA_ENGINE_DESIGN_REVISION23.md`, `F04_LITE_ADDENDUM_ALT2.md`):
1. **100% Offline Execution:** Historical market data is transferred out-of-band by the Project Owner into `data/raw/`. No automated external downloads, scraping, or web connections are permitted (`DATA_GOVERNANCE.md` §3.1, `SECURITY.md` §4.1).
2. **Zero Broker / MT5 Connections:** Connecting to MetaTrader 5 via IPC, pipes, sockets, or native wrappers is strictly forbidden prior to Phase 12 (`SECURITY.md` §2.2, §4.1).
3. **Fail-Closed Execution:** Any corrupted byte, manifest mismatch, invariant breach, or unverified path halts processing immediately with an explicit audit log (`ARCHITECTURE.md` §1.5, `DATA_GOVERNANCE.md` §6.3).
4. **Frozen Phase 3A Safe Publication:** All admitted datasets must be published into `data/published/<dataset_id>/` via the frozen `goldquant.data.safe_io.publish_staged_dataset()` single-rename protocol (`F04_LITE_ADDENDUM_ALT2.md` §1.2).
5. **Exact Decimal Representation:** Prices must adhere to the frozen `goldquant.data.decimal_contract` rules (rejecting floating-point inaccuracies, non-canonical exponents, and non-canonical trailing zeros).
6. **Non-Destructive Raw Data Isolation:** The ingestion engine must never modify, overwrite, or delete raw input files in `data/raw/` (`DATA_GOVERNANCE.md` §3.2, `THREAT_MODEL.md` TH-Q01).
7. **Explicit DST and Pinned TZif Rules:** UTC conversions must execute via integer nanosecond arithmetic using the frozen `goldquant.data.dst` module and pinned `tzdata` (`F04_LITE_ADDENDUM_ALT2.md` §1.8).

### 2.2 Category B: Approved Design Decisions (Project Owner Decision 2026-11-26)
These mechanisms have received formal Project Owner approval at the design level (recorded in §11):
1. **DEC-3B-01 (Offline Ingestion Scope):** 100% offline batch ingestion from `data/raw/`.
2. **DEC-3B-05 (Hierarchical Manifest Architecture):** Root catalog `data/raw/manifest.json` paired with per-dataset published manifests (`<dataset_id>.manifest.json`).
3. **DEC-3B-06 (SourceDSTCompiler Architecture):** Declarative calendar rule compilation into frozen `DSTProfile` instances (actual broker transition rules remain evidence-gated).
4. **DEC-3B-07 (Fail-Closed Partial M3 Bar Policy):** Incomplete partial buckets at session boundaries are discarded with gap metadata logged.
5. **DEC-3B-09 (Conservative Duplicate Detection):** Retaining identical price prints; deduplicating only with explicit source sequence identity evidence.
6. **DEC-3B-10 (Standard-Library HMAC-SHA256 Manifest Trust):** Cryptographic authentication using standard library `hmac` and runtime-injected secret.
7. **DEC-3B-12 (Dual-Layer Raw File Protection):** Combining OS read-only attributes with strict read-only binary opens (`"rb"`).

### 2.3 Category C: Conditionally Approved Decisions & Open Evidence Dependencies
These parameters are approved as architectural directions only; operational details remain unresolved pending genuine samples:
1. **DEC-3B-02 (Symbol Whitelist):** `XAUUSDm` and `XAUUSD` whitelist approved as direction; to be confirmed against genuine owner-provided exports.
2. **DEC-3B-03 (Exness MT5 CSV Adapter):** Streaming CSV adapter approved as direction; concrete schema, column order, and delimiters must be validated against genuine owner-provided samples.
3. **DEC-3B-04 (Dukascopy CSV Adapter):** Secondary cross-validation adapter approved as direction; schema must be validated against genuine owner-provided samples.
4. **DEC-3B-11 (Volume Field Semantics):** Storing `<TICKVOL>` in canonical integer volume approved as direction; source semantics must be confirmed against real exports.
5. **DEC-3B-08 (Numerical Spread Thresholds):** **NOT APPROVED / DEFERRED.** The proposed \$1.00 standard and \$5.00 rollover caps are unapproved and must not be enforced as limits.
6. **Open Evidence Requirements:** Genuine Exness M1 samples (`EVID-3B-01`), Exness tick samples (`EVID-3B-02`), official Exness server time specifications (`EVID-3B-03`), Dukascopy samples (`EVID-3B-04`), and verified contract specifications (`EVID-3B-05`).

### 2.4 Reconciliation with Revision 23
- **Section 28 (Sub-Phase 3B Separation and Approval Gate):** Rev23 explicitly states that Phase 3B requires: (1) owner sign-off of 3A; (2) separate explicit owner authorization typed in ChatGPT; (3) an isolated, read-only staging boundary under `data/raw/`; (4) resolution of deferred decisions D-05–D-10 and D-12; and (5) verification that no broker credentials or MT5 bridge exist. This design directly satisfies requirement (3), records conditional owner approval for requirement (4) in §11, and enforces requirements (1), (2), and (5) as absolute prerequisites.
- **Section 29 (Implementation Restrictions):** Confirms that Phase 3A acceptance tests and Phase 3B design approval do not imply authorization of Phase 3B implementation. Phase 3B remains in design status.
- **Individual Mapping of Deferred Decisions D-05 through D-12:**
  - `D-05` (Symbol whitelist `[A-Za-z0-9]{1,16}`): **Conditionally Approved (DEC-3B-02).** Constrained to `XAUUSDm` and `XAUUSD` directionally; pending genuine sample confirmation.
  - `D-06` (Tick CSV definition): **Resolved by Approved Governing Mandate.** Ticks use canonical `GQTICK01` binary wire format; tick CSV interchange is deferred.
  - `D-07` (Partial bucket policy for gap-laden M1 data): **Approved at Design Level (DEC-3B-07).** Fail-closed policy (discard partial buckets at session close).
  - `D-08` (Timeframes beyond M1/M3): **Resolved by Approved Governing Mandate.** M1 and M3 only; higher timeframes deferred to later phases.
  - `D-09` (Server-time and DST conventions): **Approved at Design Level (DEC-3B-06) & Evidence-Gated.** `SourceDSTCompiler` adapter approved; broker transition calendar awaits real broker documentation.
  - `D-10` (Integrity vs Authenticity): **Approved at Design Level (DEC-3B-10).** Standard-library HMAC-SHA256 model separates checksum integrity from source authenticity and owner authorization.
  - `D-11` (Stale `PROJECT_STATE.md` and `ARCHITECTURE.md` newline): **Unresolved Discrepancy (Frozen Baseline Constraint).** Documented as an unresolved baseline discrepancy. Neither Phase 3A nor Phase 3B modifies frozen files; resolution remains an owner housekeeping action outside Phase 3B.
  - `D-12` (Relationship between raw manifest and published manifests): **Approved at Design Level (DEC-3B-05).** Hierarchical model: raw catalog manages ingested source files; dataset manifests manage published canonical outputs.

---

## 3. High-Level Architecture & Lifecycle

```mermaid
flowchart TD
    subgraph Owner Space [Out-of-Band & Air-Gapped]
        OwnerExport[Project Owner Exports CSV from Broker]
        OwnerInspect[Owner Verifies File & Hash]
        OwnerTransfer[Manual Copy to data/raw/]
        OwnerSign[Authorize & Sign in data/raw/manifest.json via HMAC-SHA256]
    end

    subgraph Ingestion Subsystem [goldquant.data.ingest - Proposed]
        AuthCheck[1. Authenticity & Raw Manifest Verification\nVerify Owner HMAC-SHA256 + SHA-256]
        AdapterCheck[2. Vendor Format Adapter\nStream Parse Real CSV Records]
        DSTCompiler[3. SourceDSTCompiler Adapter\nCompile Vendor Rules to Frozen DSTProfile]
        DSTEngine[4. Frozen DST Resolver\nMap Local Time to Integer UTC ns via dst.py]
        QualityAudit[5. Quality & Invariant Auditor\nSpread Check, Monotonicity, Geometry]
        GapEngine[6. Gap Detector & Session Classifier\nWeekend/Holiday vs Unexpected Outage]
    end

    subgraph Quarantine Subsystem [goldquant.data.quarantine - Proposed]
        QuarantineAction[Safe Non-Destructive Copy\n+ Post-Copy Hash Check\n+ quarantine_report.json]
    end

    subgraph Phase 3A Frozen Engine [F04-Lite Alternative 2]
        BarBuilder[BinaryDatasetBuilder\nCanonical GQDATA01 / GQTICK01]
        SafeIOPublish[safe_io.publish_staged_dataset\nSingle os.rename to data/published/]
        RegistryPub[DatasetRegistry Binding]
    end

    OwnerExport --> OwnerInspect --> OwnerTransfer --> AuthCheck
    OwnerSign --> AuthCheck
    
    AuthCheck -->|Failed Auth / Unknown File| QuarantineAction
    AuthCheck -->|Verified| AdapterCheck
    
    AdapterCheck -->|Corrupt CSV / Malformed| QuarantineAction
    AdapterCheck -->|Parsed Tokens| DSTCompiler
    
    DSTCompiler -->|Frozen DSTProfile| DSTEngine
    DSTEngine -->|Ambiguous Local Time / Invalid Date| QuarantineAction
    DSTEngine -->|Integer UTC ns| QualityAudit
    
    QualityAudit -->|Negative Spread / Inverted Bar| QuarantineAction
    QualityAudit -->|Clean Stream| GapEngine
    
    GapEngine -->|Continuous Bars/Ticks| BarBuilder
    BarBuilder --> SafeIOPublish --> RegistryPub
```

---

## 4. Source-Specific Timezone and DST Resolution

### 4.1 The `Etc/GMT-2` Fallacy
In standard IANA and POSIX conventions:
1. `Etc/GMT-2` denotes a **fixed offset of UTC+2** (sign inverted per POSIX convention).
2. It has **zero seasonal daylight saving transitions**.
3. Broker server times (such as Exness or MetaQuotes demo servers) typically operate on **EET (Eastern European Time, UTC+2) in winter and EEST (Eastern European Summer Time, UTC+3) in summer**, shifting offsets according to **US DST rules** (to synchronize 00:00 server time with the 17:00 New York market close) or **European DST rules**.
4. Claiming that `Etc/GMT-2` represents broker server time is technically incorrect and would cause a 1-hour timestamp distortion during summer months.

### 4.2 Declarative `SourceDSTProfile` Schema
Phase 3B defines a declarative schema capturing the vendor timezone specification:

```json
{
  "$schema": "https://goldquant.local/schemas/source_dst_profile_v1.json",
  "profile_id": "EXNESS_MT5_EET_US_DST_2020_2030",
  "provenance": {
    "source_broker": "EXNESS",
    "terminal_type": "MT5",
    "documentation_ref": "Exness Trading Hours Specification 2026",
    "verified_by_owner": false
  },
  "standard_utc_offset_sec": 7200,
  "daylight_utc_offset_sec": 10800,
  "dst_transition_regime": "US_DST_OBSERVED_AT_0200_LOCAL",
  "coverage_start_epoch_ns": 1577836800000000000,
  "coverage_end_epoch_ns": 1893456000000000000,
  "transition_calendar_rules": [
    {
      "season": "SPRING_FORWARD",
      "month": 3,
      "occurrence": "SECOND_SUNDAY",
      "local_time_sec": 7200,
      "local_time_convention": "PRE_TRANSITION_LOCAL_CIVIL",
      "prev_offset_sec": 7200,
      "new_offset_sec": 10800
    },
    {
      "season": "FALL_BACK",
      "month": 11,
      "occurrence": "FIRST_SUNDAY",
      "local_time_sec": 7200,
      "local_time_convention": "PRE_TRANSITION_LOCAL_CIVIL",
      "prev_offset_sec": 10800,
      "new_offset_sec": 7200
    }
  ],
  "fold_resolution_policy": "FAIL_CLOSED_IF_AMBIGUOUS_WITHOUT_SEQUENCE"
}
```

### 4.3 DST Compiler Specification and Wall-Clock Transition Conventions (Resolves AUD-3B-01, AUD-3B-10)

The frozen Phase 3A module `src/goldquant/data/dst.py` exports the exact following types:
- `Transition(transition_epoch_sec: int, prev_utc_offset_sec: int, new_utc_offset_sec: int)`
- `DSTProfile(profile_id: str, coverage_start_ns: int, coverage_end_ns: int, initial_utc_offset_sec: int, transitions: Tuple[Transition, ...])`
- `resolve_local_to_utc(profile: DSTProfile, y: int, mo: int, d: int, h: int, mi: int, s: int, nano: int, fold: int) -> int`

#### A. Disambiguation of Local Transition Times
A vendor recurrence rule stating that a transition occurs at "02:00 local time" is inherently ambiguous unless the convention governing that wall-clock time is explicitly declared:
1. **Pre-Transition Local Civil Time (`PRE_TRANSITION_LOCAL_CIVIL`):**
   - The stated local time is interpreted using the active offset before the shift (`prev_utc_offset_sec`).
   - For **Spring-Forward** (02:00 winter time $\rightarrow$ 03:00 summer time):
     $$\tau_{\text{epoch\_sec}} = \text{local\_civil\_epoch\_sec} - \text{prev\_utc\_offset\_sec}$$
     Example: 2024-03-10 02:00:00 (UTC+2) $\rightarrow$ UTC epoch: $1710036000 - 7200 = 1710028800$ (00:00:00 UTC).
   - For **Fall-Back** (02:00 summer time $\rightarrow$ 01:00 winter time):
     The transition occurs at the **first occurrence** of 02:00 (under UTC+3).
     $$\tau_{\text{epoch\_sec}} = \text{local\_civil\_epoch\_sec} - \text{prev\_utc\_offset\_sec}$$
     Example: 2024-11-03 02:00:00 (UTC+3) $\rightarrow$ UTC epoch: $1730602800 - 10800 = 1730592000$ (23:00:00 UTC previous day).
2. **Explicit UTC Transition Epoch (`EXPLICIT_UTC_EPOCH`):**
   - The vendor documentation or profile specifies the transition directly in UTC epoch seconds or UTC civil time (e.g., 00:00:00 UTC).
   - *Status:* Highly preferred; bypasses local wall-clock ambiguity entirely.
3. **Standard-Time Convention (`STANDARD_CIVIL_TIME`):**
   - The stated transition time is always referenced to the zone's standard offset regardless of season.
   - Formula: $\tau_{\text{epoch\_sec}} = \text{local\_civil\_epoch\_sec} - \text{standard\_utc\_offset\_sec}$.
4. **Missing or Ambiguous Vendor Convention:**
   - If the vendor documentation fails to specify the convention, or if rules conflict, **compilation fails closed immediately** with `InvalidDSTProfileError`. The adapter never assumes a convention.

#### B. Compiler Architecture (`SourceDSTCompiler`)
1. **Rule Compilation:**
   - Evaluates each transition rule across the coverage interval using Hinnant civil arithmetic (`civil_to_epoch_sec`).
   - Computes exact UTC `transition_epoch_sec` according to the verified convention.
2. **Transition Instantiation & Assertion:**
   - Constructs frozen `Transition(transition_epoch_sec, prev_utc_offset_sec, new_utc_offset_sec)`.
   - Asserts:
     - Offsets in domain `[-43200, 50400]` and multiples of 60.
     - `prev_utc_offset_sec != new_utc_offset_sec` (no-op transitions rejected).
     - Consecutive continuity: `t[i].prev_utc_offset_sec == t[i-1].new_utc_offset_sec`.
     - Strict monotonicity: `t[i].transition_epoch_sec > t[i-1].transition_epoch_sec`.
3. **Frozen `DSTProfile` Instantiation:**
   - Bundles transitions into an immutable `Tuple[Transition, ...]`.
   - Instantiates frozen `goldquant.data.dst.DSTProfile`.
4. **Resolution via Frozen Resolver:**
   - Passes the compiled `DSTProfile` directly into `resolve_local_to_utc(compiled_profile, y, mo, d, h, mi, s, nano, fold)`.
   - Nonexistent times (spring-forward gap) raise frozen `NonexistentTimeError`.
   - Ambiguous times (fall-back overlap) require explicit `fold`. If unsequenced, adapter raises proposed `AmbiguousTimeError`.

---

## 5. Market-Data Semantics & Quality Controls

### 5.1 Calibrated Spread Verification (DEC-3B-08 Status: DEFERRED / NOT APPROVED)
- **Units and Multipliers:**
  In financial engineering, gold (`XAUUSDm`) spreads cannot be arbitrarily bounded without formal instrument calibration:
  - Contract size: 100 troy ounces.
  - Quoted currency: USD.
  - Price precision: 3 decimal places (0.001 USD = 1 point; 0.01 USD = 1 pip).
  - Normal market spread: Typically 0.10 to 0.35 USD (10 to 35 pips / 100 to 350 points).
  - Daily rollover / illiquid window (21:00–22:00 UTC): Spreads regularly widen.
- **Provisional Status Note:**
  - **The Project Owner has explicitly NOT APPROVED the provisional numerical thresholds (\$1.00 standard, \$5.00 rollover).**
  - Concrete numerical thresholds remain **deferred** until verified contract specifications and empirical historical spread distributions (`EVID-3B-05`) are provided and reviewed.
  - Ticks with negative or cross spreads (`Ask <= Bid`) are quarantined unconditionally with code `GQE-101-INVERTED-SPREAD`.

### 5.2 Tick Chronology and Synthetic Ordering (Resolves AUD-3B-03, AUD-3B-08)
1. **Preservation of Original Source Evidence:**
   - Raw source timestamps and source row numbers must be preserved byte-for-byte in ingestion audit logs.
2. **Synthetic Sub-Index Storage Semantics:**
   - In datasets where multiple ticks share the same millisecond timestamp, any synthetic sub-index added to `epoch_ns` **strictly represents deterministic storage ordering within the binary container**.
   - A synthetic sub-index **must never be represented as actual physical elapsed time**, nor as proof that consecutive events occurred at different real-world nanoseconds.
3. **Ordering Constraints:**
   - Records may be ordered chronologically **only** when supported by distinct source timestamps or explicit source sequence identifiers (e.g. MT5 transaction sequence counter).
   - If consecutive records have identical source timestamps and lack source sequence evidence, their chronological relationship is formally **ambiguous**.
   - *Policy:* The adapter must flag ambiguous records in the dataset manifest and apply the documented fail-closed policy (`GQE-105-AMBIGUOUS-TICK-ORDERING`, proposed `AmbiguousTickOrderingError` in `goldquant.data.ingest.exceptions`) if strict ordering is required. The engine must never silently invent chronological ordering.

### 5.3 Duplicate Detection vs Legitimate Market Events (Resolves AUD-3B-02)
1. **Distinction Between Identical Market Fields and Duplicate Records:**
   - In liquid gold markets, multiple legitimate market transactions or quote updates frequently occur at identical Bid and Ask prices within the same second or millisecond.
   - **Matching timestamp, bid, ask, volume, and flags alone does not prove that an event is a duplicate.** Discarding such records blindly corrupts traded volume and quote update velocity.
2. **Criteria Required for Deduplication:**
   An ingested tick record may be discarded as a duplicate **only if** the source format provides definitive sequence-level evidence:
   - *Condition 1:* The raw CSV contains byte-identical rows that share an explicit broker transaction identifier (e.g., identical `deal_id` or `ticket_id`).
   - *Condition 2:* The broker export format specification explicitly documents that duplicate identical rows represent network transmission re-tries rather than distinct trade prints.
3. **Byte-Identical Rows Without Sequence Evidence:**
   If byte-identical rows appear without unique transaction identifiers, they must be flagged as `SUSPICIOUS_REPEATED_RECORD` and quarantined or preserved with an explicit exclusion audit log. They must never be silently discarded.

### 5.4 Volume Field Preservation (DEC-3B-11 Status: CONDITIONALLY APPROVED)
MT5 exports provide two distinct volume attributes:
- `<TICKVOL>`: Number of quote updates / trade events within the candle.
- `<VOL>`: Traded contract volume (lot size).
- **Semantics:**
  - Phase 3B must not discard either field.
  - Storing `<TICKVOL>` in canonical binary `BarRecord.volume` is conditionally approved as an architectural direction.
  - Source semantics must be confirmed against real exports (`EVID-3B-01`, `EVID-3B-02`) before finalizing the canonical mapping.

### 5.5 Vendor Formats as Proposed Adapters (DEC-3B-03 & DEC-3B-04: CONDITIONALLY APPROVED)
- **Exness MT5 CSV Adapter:** Approved directionally as primary adapter. Concrete column indexes, quote character escaping, and delimiters remain provisional until the Project Owner provides genuine sample files (`EVID-3B-01`, `EVID-3B-02`).
- **Dukascopy CSV Adapter:** Approved directionally as secondary adapter. Remains provisional pending genuine sample files (`EVID-3B-04`).

---

## 6. Data Integrity, Provenance & Raw Manifest Trust Model

### 6.1 Defense-in-Depth Trust Hierarchy & Lifecycle (Resolves AUD-3B-06, AUD-3B-07, AUD-3B-08, AUD-3B-09)
To resolve the threat of unauthorized or manipulated raw inputs (Decision D-10), Phase 3B establishes four distinct levels of assurance and an explicit cryptographic lifecycle:

```mermaid
flowchart TD
    L1[1. File Integrity\nSHA-256 of Raw File] --> L2[2. Manifest Integrity\nRFC 8785 Canonical JSON Hash]
    L2 --> L3[3. Source Authenticity\nOwner HMAC-SHA256 Signature]
    L3 --> L4[4. Owner Authorization\nExplicit Gate Command in Chat]
    L4 --> Admission[Admit into Phase 3B Engine]
```

#### A. Cryptographic Trust Lifecycle & Standard Library Baseline
1. **Cryptographic Scope (AUD-3B-06):**
   - Locked strictly to **HMAC-SHA256** using Python's standard-library `hmac` and `hashlib` modules.
   - Secret key: Minimum 256-bit high-entropy secret generated out-of-band by the Project Owner.
   - Verification: Uses constant-time digest comparison (`hmac.compare_digest`).
   - *Asymmetric Signatures (Ed25519 / RSA):* Explicitly recognized as **not natively available in Python standard library**. Retained only as a future option requiring an external dependency decision (`cryptography` package) approved by the Project Owner via an ADR.
2. **Secret Storage & Key Isolation (AUD-3B-07):**
   - HMAC secrets must **never** be stored in the workspace, repository, manifests, or logs.
   - **Baseline Injection:** Via environment variable `GOLDQUANT_RAW_AUTH_SECRET`.
   - **Alternative File Injection:** An isolated key file outside the workspace (e.g. `C:\Users\owner\.goldquant_secrets\raw_manifest.key`) with strict OS permissions.
   - `.gitignore` is explicitly recognized as an inadequate security boundary for secrets.
3. **Trust Metadata & Key Rotation:**
   - Stored in an external file outside the workspace (`.keys/trusted_keys.json`):
     ```json
     {
       "OWNER-KEY-2026-V1": {"status": "ACTIVE", "created_utc": 1772409600},
       "OWNER-KEY-2025-V1": {"status": "RETIRED", "retired_utc": 1772410000},
       "OWNER-KEY-2024-V1": {"status": "REVOKED", "revoked_utc": 1772410500}
     }
     ```
   - **ACTIVE:** Permitted for signing new manifests and verifying current admissions.
   - **RETIRED:** Permitted for historical manifest verification; forbidden for new signatures.
   - **REVOKED:** Invalidation due to compromise; any manifest signed with this key fails closed immediately.
   - Missing or unknown keys fail closed immediately.
4. **Exception Namespace and Frozen Boundaries (AUD-3B-08):**
   - The frozen Phase 3A registry in `src/goldquant/data/exceptions.py` contains `GQE-000` through `GQE-060` (61 classes).
   - `MalformedManifestError` (`GQE-034`) is an existing Phase 3A class.
   - All proposed Phase 3B exceptions reside in the proposed module `goldquant.data.ingest.exceptions`, inheriting from Phase 3A `GoldQuantDataError` (`GQE-000`):
     - `RawFileChecksumMismatchError` (`GQE-106`)
     - `ManifestAuthenticationError` (`GQE-107`)
     - `OwnerAuthorizationError` (`GQE-108`)
     - `AmbiguousTickOrderingError` (`GQE-105`)
   - `src/goldquant/data/exceptions.py` remains completely untouched and frozen.
5. **Forensic Recovery Protocols (AUD-3B-09):**
   - In all failure modes, the engine **fails closed, stops ingestion, and preserves original raw evidence**.
   - Automatic re-downloading, automatic re-copying, and automatic re-signing are **strictly prohibited**.
   - **Checksum Mismatch:** Quarantines file slice; operator must verify original source media before any re-admission.
   - **Authentication Failure:** Quarantines manifest; operator must verify key ID and signature out-of-band. Re-signing is permitted only after independent audit establishes content authenticity.
   - **Authorization Failure:** Ingestion halts; requires formal owner scope approval.

#### B. Weakness of Windows Read-Only Attribute
Marking files read-only via `attrib +r` or `os.chmod(p, S_IREAD)` prevents accidental shell overwrites, but provides **zero cryptographic immutability** (any process running under the user's account can remove the attribute). Therefore, the engine treats OS read-only attributes as secondary operational defense-in-depth, never as an authentication gate.

### 6.2 Safe Quarantine Protocol
When a raw file or data record fails integrity or invariant audits:
1. **Preservation of Raw Input:** The original file in `data/raw/` is never modified, renamed, or deleted.
2. **Isolated Staging Copy:** A dedicated directory `data/quarantine/Q_<timestamp>_<uuid>/` is created.
3. **Chunked Copy with Post-Copy Verification:**
   - The offending slice or full file is copied into the quarantine folder.
   - The engine computes the SHA-256 of the copied artifact and asserts it matches the source slice.
4. **Partial-Copy Recovery:**
   If a copy fails halfway (e.g. disk write failure), the quarantine directory is marked `INCOMPLETE` and retained for diagnostic triage; the original raw file remains unaffected.
5. **Storage Exhaustion Protections:**
   To prevent denial-of-service via massive corrupt files, quarantine storage is bounded by a maximum quarantine size limit (e.g. 500 MB per run). If exceeded, quarantine operations halt and fail closed immediately (`GQE-104-QUARANTINE-QUOTA-EXCEEDED`).

---

## 7. Phased Implementation Plan & Acceptance Gates

Phase 3B implementation is divided into four sequentially gated engineering sessions. Each session has strictly defined entry gates, deliverables, and measurable completion criteria:

> [!IMPORTANT]
> **Initial Scope Boundary Note (Reconciled with Section 14):**  
> Per Project Owner Decision in §14, the initial Phase 3B engineering scope is strictly constrained to **Exness MT5 only**, **`XAUUSDm` only**, and the **validated tab-delimited M1 and tick CSV formats** (`EVID-3B-01`, `EVID-3B-02`). Secondary cross-provider adapter development (`Dukascopy` / `EVID-3B-04`) and additional instruments (`XAUUSD`) remain formally deferred and do not form part of the initial implementation deliverables.

```mermaid
flowchart LR
    S1[Session 1:\nManifest Trust &\nAdmission Gate] --> G1{Gate 1}
    G1 -->|Passed| S2[Session 2:\nAdapters &\nDST Resolution]
    S2 --> G2{Gate 2}
    G2 -->|Passed| S3[Session 3:\nQuality Audit &\nQuarantine Engine]
    S3 --> G3{Gate 3}
    G3 -->|Passed| S4[Session 4:\nEnd-to-End Pipeline\n& Safe Publication]
    G4{Gate 4}
    S4 --> G4
```

| Session | Focus Area | Deliverables | Gate & Acceptance Criteria |
| :--- | :--- | :--- | :--- |
| **Session 1** | Raw Admission & Trust | `goldquant.data.raw_manifest` | Rejection of unsigned manifests; SHA-256 verification; path traversal prevention. |
| **Session 2** | Adapters & DST Normalization | `goldquant.data.adapters` (Exness `XAUUSDm` initial scope), `SourceDSTCompiler` | Streaming parse of Exness sample CSVs; compilation to frozen `DSTProfile`; UTC conversion. Dukascopy deferred per §14. |
| **Session 3** | Quality Auditing & Quarantine | `goldquant.data.cleaner`, `quarantine` | Spread invariants; duplicate handling; safe evidence isolation and reporting. |
| **Session 4** | Safe Publication & E2E Tests | `goldquant.data.pipeline`, integration suite | End-to-end atomic publication via frozen `safe_io`; 0 regression on Phase 1–3A. |

---

## 8. Measurable Acceptance Criteria & Evidence Gating (Resolves AUD-3B-05)

Every acceptance criterion is framed as an objective, testable specification, categorized by whether it can be verified via synthetic fixtures or requires genuine broker evidence:

| Criterion ID | Summary & Objective Verification Condition | Evidence Classification | Required Evidence / Prerequisite |
| :--- | :--- | :--- | :--- |
| **CRIT-3B-01** | **Spring-Forward Gap Rejection:** Given a synthetic local civil timestamp falling in the nonexistent gap, engine raises `NonexistentTimeError`. | **Synthetic Testable** | Synthetic transition test fixture. |
| **CRIT-3B-02** | **Fall-Back Overlap Resolution:** Ambiguous repeated local times resolve via monotonic sequence ID using `fold=0` then `fold=1`; fail closed if unsequenced. | **Synthetic Testable** | Synthetic repeated hour fixture. |
| **CRIT-3B-03** | **UTC Round-Trip Verification:** Local civil times across transition weekends match precomputed reference UTC nanoseconds with zero drift. | **Synthetic Testable** | Precomputed Hinnant mathematical vectors. |
| **CRIT-3B-04** | **Identical Price Legitimacy:** Consecutive ticks with identical Bid/Ask but distinct sequence numbers are retained without deletion. | **Synthetic Testable** | Multi-tick quote update fixture. |
| **CRIT-3B-05** | **Sequence-Verified Deduplication:** Ticks with identical timestamps, market fields, and explicit broker sequence identifiers are deduplicated with audit log. | **Evidence-Gated** | **Requires genuine broker sample** (`EVID-3B-02`) establishing export duplicate identifier conventions. |
| **CRIT-3B-06** | **Monotonicity & Time Inversion:** Ingested streams with retrogressive timestamps (`t[i] < t[i-1]`) trigger stream quarantine (`GQE-103`). | **Synthetic Testable** | Synthetic out-of-order tick fixture. |
| **CRIT-3B-07** | **Inverted Spread Rejection:** Any tick or bar where `Ask <= Bid` triggers immediate quarantine (`GQE-101-INVERTED-SPREAD`). | **Synthetic Testable** | Inverted spread test fixture. |
| **CRIT-3B-08** | **Calibrated Spread Cap Enforcement (Excluded from Initial Scope / Not Approved):** Historical criterion for ticks exceeding calibrated session point caps (`GQE-102-EXCESSIVE-SPREAD`). **Excluded from Initial Scope:** Per Owner Decision in §14.1 Item 5, numerical spread caps (\$1.00 / \$5.00) remain unapproved; automated numerical spread enforcement is excluded from initial scope. Inverted spread rejection (`Ask <= Bid`, `CRIT-3B-07`) remains mandatory. | **Unapproved / Excluded** | **Requires verified broker contract specs** (`EVID-3B-05`) and longitudinal spread distribution approval prior to any future activation. |
| **CRIT-3B-09** | **Manifest Trust & Signature Verification:** A manifest with an invalid HMAC signature or unverified key ID fails closed before opening raw files. | **Synthetic Testable** | Synthetic signed manifest fixture. |
| **CRIT-3B-10** | **Quarantine Post-Copy Assertion:** Engine asserts SHA-256 of quarantined copy matches source slice before concluding quarantine report. | **Synthetic Testable** | Fault injection quarantine test. |
| **CRIT-3B-11** | **Raw File Inode Immutability:** Engine asserts source files in `data/raw/` suffer zero modification or deletion after quarantine execution. | **Synthetic Testable** | Stat/inode tracking test fixture. |
| **CRIT-3B-12** | **Zero-Network Air-Gap Assertion:** Automated tests assert network socket initialization (`socket.socket`) is blocked or raises during ingestion. | **Synthetic Testable** | Network mock interception fixture. |
| **CRIT-3B-13** | **Frozen `safe_io` Publication:** Admitted datasets publish via single `os.rename` into `data/published/<dataset_id>/` with valid manifest sidecar. | **Synthetic Testable** | Phase 3A `safe_io` publication test. |
| **CRIT-3B-14** | **Frozen Baseline Regression Safety:** All tests in frozen Phase 1, Phase 2, and Phase 3A suites continue to pass with 0 regressions. | **Baseline Check** | **Historical Baseline:** 67 passed, 2 skipped (Windows privileges / volume count), 0 failed. |

---

## 9. Dependency & Evidence Register

| Dependency / Evidence ID | Description | Source / Requirement | Status |
| :--- | :--- | :--- | :--- |
| **DEP-3B-01** | Python Pinned `tzdata` (2026.2) | Standard library `zoneinfo` + pinned package | **VERIFIED IN PHASE 3A** |
| **DEP-3B-02** | Frozen Phase 3A `safe_io` Engine | Single-rename directory publication | **VERIFIED & FROZEN (`bd8945f`)** |
| **DEP-3B-03** | Frozen Phase 3A `dst` Module | Hinnant civil algorithm & `DSTProfile` | **VERIFIED & FROZEN (`bd8945f`)** |
| **EVID-3B-01** | Real Exness MT5 M1 Export Sample | Project Owner out-of-band export | **AWAITING OWNER SAMPLES** |
| **EVID-3B-02** | Real Exness MT5 Tick Export Sample | Project Owner out-of-band export | **AWAITING OWNER SAMPLES** |
| **EVID-3B-03** | Verified Exness Server Timezone Rules | Official broker documentation | **AWAITING OWNER CONFIRMATION** |
| **EVID-3B-04** | Real Dukascopy Historical Sample | Secondary cross-validation export | **AWAITING OWNER SAMPLES** |
| **EVID-3B-05** | Verified `XAUUSD`/`XAUUSDm` Contract Specs | Official broker contract specification | **AWAITING OWNER CONFIRMATION** |

---

## 10. Risk Register

| Risk ID | Description | Severity | Likelihood | Mitigation Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **RSK-3B-01** | **Broker Server DST Desynchronization**<br>Broker shifts server time on non-standard dates, distorting bar alignment. | HIGH | MEDIUM | Explicit `SourceDSTProfile` compiled to frozen `DSTProfile`; fail-closed on unlisted gap. |
| **RSK-3B-02** | **Accidental Deletion of Raw Market Data**<br>Ingestion bug truncates or deletes non-reproducible raw CSVs. | CRITICAL | LOW | Read-only handle open (`"rb"`); OS read-only attribute; copy-only quarantine protocol. |
| **RSK-3B-03** | **Unauthenticated Manifest Injection**<br>Corrupted or malicious raw data accompanied by matching forged manifest. | HIGH | LOW | Owner pre-shared key / HMAC signature verification over `data/raw/manifest.json`. |
| **RSK-3B-04** | **Sub-Second Tick Jitter & Monotonicity Loss**<br>Broker exports ticks out of order across millisecond boundaries. | MEDIUM | MEDIUM | Source order preservation; monotonic storage sub-index; fail-closed on time inversions. |
| **RSK-3B-05** | **Disk Quota Exhaustion during Quarantine**<br>Massive corrupted raw feed fills drive with quarantine copies. | HIGH | LOW | Bounded quarantine disk quota; stream halt when quota threshold is reached. |

---

## 11. Project Owner Decision Register (Updated with Conditional Approval 2026-11-26)

The following register records the Project Owner's conditional design approval and status for all 12 major design decisions:

| Decision ID | Summary | Proposed Architectural Approach | Owner Decision Status | Authority & Execution Conditions |
| :--- | :--- | :--- | :--- | :--- |
| **DEC-3B-01** | Scope of Ingestion Mode | **100% Offline Batch Ingestion** from `data/raw/`. | **APPROVED AT DESIGN LEVEL** | Offline-only historical ingestion scope approved. |
| **DEC-3B-02** | Target Symbol Scope (D-05) | Strict whitelist: **`XAUUSDm`** and **`XAUUSD`** only. | **CONDITIONALLY APPROVED** | Approved as architectural direction; confirm against genuine owner-provided exports. |
| **DEC-3B-03** | Primary Broker Export Format | **Exness MT5 CSV format** (tab/comma delimited). | **CONDITIONALLY APPROVED** | Approved as architectural direction; validate against genuine owner-provided samples (`EVID-3B-01`, `02`). |
| **DEC-3B-04** | Secondary Cross-Check Source | **Dukascopy Tick/Bar CSV** for independent price audit. | **CONDITIONALLY APPROVED** | Approved as architectural direction; validate against genuine owner-provided samples (`EVID-3B-04`). |
| **DEC-3B-05** | Raw Manifest Binding (D-12) | **Hierarchical binding:** `data/raw/manifest.json` catalogs raw files; Phase 3A dataset manifests catalog published outputs. | **APPROVED AT DESIGN LEVEL** | Hierarchical manifest architecture approved. |
| **DEC-3B-06** | Server-Time DST Convention (D-09) | **`SourceDSTCompiler` Adapter:** Compiles declarative vendor calendar rules into frozen `DSTProfile`. | **APPROVED AT DESIGN LEVEL** | Architecture approved; actual broker transition rules remain evidence-gated (`EVID-3B-03`). |
| **DEC-3B-07** | Partial Bar Ingestion Policy (D-07) | **Fail-closed:** Drop incomplete intra-bucket bars at session boundaries; log gap metadata. | **APPROVED AT DESIGN LEVEL** | Fail-closed partial M3 bar policy approved. |
| **DEC-3B-08** | Max Permissible Spread Calibration | **Calibrated Point Caps** (\$1.00 standard, \$5.00 rollover) based on instrument specs. | **DEFERRED / NOT APPROVED** | **Numerical spread thresholds are NOT APPROVED.** Must remain provisional until supported by verified contract specs (`EVID-3B-05`). |
| **DEC-3B-09** | Duplicate Timestamp Handling | **Preserve identical price ticks**; deduplicate only with source sequence evidence; preserve source order. | **APPROVED AT DESIGN LEVEL** | Conservative duplicate detection requiring source identity evidence approved. |
| **DEC-3B-10** | Manifest Trust Mechanism (D-10) | **Standard-Library HMAC-SHA256:** Key injected via `GOLDQUANT_RAW_AUTH_SECRET`. | **APPROVED AT DESIGN LEVEL** | Standard-library HMAC-SHA256 manifest authentication approved. |
| **DEC-3B-11** | Volume Field Semantics | Store MT5 `<TICKVOL>` in canonical `volume` integer; record `<VOL>` in manifest metadata. | **CONDITIONALLY APPROVED** | Approved as architectural direction; confirm actual source semantics before finalizing canonical mapping. |
| **DEC-3B-12** | Raw File Permission Policy | Combine **OS read-only attributes** with strict read-only binary opens (`"rb"`). | **APPROVED AT DESIGN LEVEL** | Dual-layer raw file protection approved. |

---

## 12. Formal Project Owner Conditional Approval Record

**Record Date:** 2026-11-26  
**Decision Authority:** Project Owner  
**Governance Scope:** Design Architecture Approval Only (Zero Code Implementation Authorized)

### 12.1 Approved Design Elements (7 Decisions)
- `DEC-3B-01`: 100% offline batch ingestion from `data/raw/`.
- `DEC-3B-05`: Hierarchical manifest architecture.
- `DEC-3B-06`: `SourceDSTCompiler` architecture (broker transition rules remain evidence-gated).
- `DEC-3B-07`: Fail-closed partial M3 bar policy.
- `DEC-3B-09`: Conservative duplicate detection requiring source sequence evidence.
- `DEC-3B-10`: Standard-library HMAC-SHA256 manifest authentication.
- `DEC-3B-12`: Dual-layer raw file protection.

### 12.2 Conditionally Approved Architectural Directions (4 Decisions)
- `DEC-3B-02`: `XAUUSDm` and `XAUUSD` symbol whitelist (to be confirmed against genuine exports).
- `DEC-3B-03`: Exness MT5 CSV adapter (to be validated against genuine samples `EVID-3B-01`, `EVID-3B-02`).
- `DEC-3B-04`: Dukascopy CSV adapter (to be validated against genuine samples `EVID-3B-04`).
- `DEC-3B-11`: MT5 tick-volume mapping (source semantics to be confirmed before finalization).

### 12.3 Deferred / Unapproved Decision (1 Decision)
- `DEC-3B-08`: **Numerical spread thresholds are NOT APPROVED.** The proposed \$1.00 standard and \$5.00 rollover values must remain provisional and unapproved until supported by verified contract specifications (`EVID-3B-05`) and historical spread data. Do not implement or enforce these values as approved limits.

### 12.4 Open Evidence Dependencies
The following 5 evidence requirements were recorded in the pre-amendment conditional decision baseline:
1. `EVID-3B-01`: Genuine Exness M1 bar samples. *(Validated per §14.2).*
2. `EVID-3B-02`: Genuine Exness tick CSV samples. *(Validated per §14.2).*
3. `EVID-3B-03`: Official Exness server-time and DST specifications. *(Partially satisfied: GMT+0 confirmed for Nov 24–26 samples; historical DST unresolved per §14.1 Item 4).*
4. `EVID-3B-04`: Genuine Dukascopy historical data samples. *(Status: Formally deferred per §14.1 Item 3; does not block initial Exness `XAUUSDm` implementation).*
5. `EVID-3B-05`: Verified `XAUUSD`/`XAUUSDm` contract specifications and spread behavior. *(Core properties verified for `XAUUSDm`; technical fields unresolved per §14.1 Item 8).*

---

## 13. Safety Declaration

The Antigravity Engineering Agent certifies:
- This document reflects **CONDITIONAL DESIGN APPROVAL ONLY**.
- No Phase 3B implementation code, tests, or adapters have been authored or executed.
- No live broker, MetaTrader 5, or network connections have been made.
- All Phase 1, Phase 2, and Phase 3A frozen baselines remain completely untouched.
- Implementation will strictly await separate, explicit Project Owner authorization.

---

## 14. Phase 3B Initial Scope Amendment — Project Owner Approval

**Amendment Date:** 2026-11-26  
**Decision Authority:** Project Owner  
**Governance Scope:** Design Architecture and Evidence-Gated Scope Amendment Only  
**Implementation Authorization Status:** **NOT AUTHORIZED** (Zero code implementation, tests, or adapters authorized)

Following the empirical audit and cross-validation of official Exness MT5 M1 bars, tick data, customer support server timezone records, and MT5 specification dialog evidence, the Project Owner has enacted the following formal decisions governing the initial Phase 3B design and ingestion scope.

### 14.1 Owner-Approved Scope Decisions

1. **DEC-3B-02 — Target Symbols (Initial Scope Constrained):**
   - **Approved Initial Scope:** Limited strictly to Exness **`XAUUSDm`** only.
   - **Deferred Symbol:** `XAUUSD` remains formally deferred and excluded from the initial ingestion scope pending dedicated broker contract verification.

2. **DEC-3B-03 — Primary Broker Adapter (Approved for Initial Scope):**
   - **Approval:** The validated Exness MT5 tab-delimited M1 and tick CSV formats (as evidenced in `EVID-3B-01` and `EVID-3B-02`) are approved for the initial Phase 3B design scope.

3. **DEC-3B-04 — Secondary Adapter / Dukascopy (Formally Deferred):**
   - **Decision:** The secondary Dukascopy adapter and cross-provider validation are formally **deferred**.
   - **Status:** `EVID-3B-04` remains an open dependency. Cross-provider validation will not block initial Exness `XAUUSDm` ingestion architecture.

4. **DEC-3B-06 — Timezone & DST (Sample-Specific UTC+0 Accepted):**
   - **Accepted Scope:** UTC+0 is accepted strictly for the specific owner-exported samples covering **November 24–26, 2026 only**, based on verified Exness server-synchronization statements.
   - **Strict Restriction:** The engine and design must **not** assume historical year-round UTC+0 or the permanent absence of seasonal DST. Any historical samples outside this specific 3-day window require independent timezone and seasonal DST validation before ingestion.

5. **DEC-3B-08 — Numerical Spread Limits (Not Approved / Excluded from Initial Scope):**
   - **Decision:** The proposed \$1.00 standard and \$5.00 rollover numerical spread thresholds are **NOT APPROVED**.
   - **Enforcement Scope:** Automated numerical spread-threshold enforcement is completely excluded from the initial Phase 3B scope. Numerical spread caps remain unapproved until substantiated by longitudinal broker spread distributions.
   - *(Note: Structural sanity checks such as rejecting crossed markets `Ask <= Bid` remain mandatory under governing mandate).*

6. **One-Sided Tick Handling & Session-Boundary Quote-Cache Policy:**
   - **Raw Data Invariant:** Original raw records must always be preserved immutably. Never fabricate, interpolate, or modify raw source records or source timestamps. This policy applies strictly to the downstream derived quote state, never raw evidence.
   - **Intra-Session Derived Quote State:** For MetaTrader 5 Flag `2` updates (Bid modified, Ask empty string `''`), the downstream derived quote state may carry forward the immediately preceding valid Ask price.
   - **Pre-Quote Stream-Onset Boundary:** If a Flag `2` update occurs without a valid preceding Ask in the stream (e.g. at stream onset), the engine must fail closed and quarantine the affected stream.
   - **Session-Boundary Quote-Cache Reset (Project Owner Decision Approved):**
     - Reset derived Bid/Ask quote state at every scheduled market-session boundary, including daily rollover breaks and weekend closure.
     - Never carry forward an Ask price across a market closure or rollover break.
     - A reopening Flag `2` Bid-only tick following a session closure with no valid post-boundary Ask must fail closed and quarantine the affected stream.
     - Resume derived quote-state processing only after a valid post-boundary Ask quote has been observed.

7. **DEC-3B-11 — Volume Field Semantics (Approved for Exness MT5 Format Only):**
   - **Approval:** The observed mapping of `<TICKVOL>` to tick count/frequency and `<VOL>` to 0 is approved strictly for the validated Exness MT5 OTC format.
   - **Strict Restriction:** This volume interpretation must not be generalized to other brokers or exchange-cleared feeds.

8. **EVID-3B-05 — Broker Contract Specification & Trading Session Schedule Verification:**
   - **Accepted Contract Evidence:** Visible contract properties from the official MT5 Specification screenshots (Contract size `100 XAU`, Digits `3`, Spread `floating`, Execution `Market`, Stops level `0`, Volume limits `0.01`–`200`, Wednesday triple-swap) are accepted as verified.
   - **Historical Trading Session Schedule (Accurately Distinguished):**
     - **Sunday:** `23:01 – 24:00` (Weekly market open at 23:01).
     - **Monday – Wednesday:** `00:00 – 21:58` and `23:00 – 24:00` (62-minute daily rollover maintenance break: 21:58 to 23:00).
     - **Thursday:** `00:00 – 19:30` and `23:01 – 24:00` (Early close at 19:30, reopening at 23:01).
     - **Friday:** `00:00 – 19:45` (Weekend market closure at 19:45).
     - **Saturday:** Market completely closed all day.
     - *(Note: The 21:58–23:00 interval is specific to Monday–Wednesday and must not be described as a universal daily schedule).*
   - **Unresolved Technical Fields:** Broker `Point`, `trade tick size`, and `tick value` were not visible in the dialog and remain technically unresolved. They must not be invented or assumed. Permanent swap-free status and fixed leverage must not be inferred.

---

### 14.2 Updated Evidence Register Status

| Evidence ID | Description | Source / Requirement | Classification & Status |
| :--- | :--- | :--- | :--- |
| **EVID-3B-01** | Real Exness MT5 M1 Export Sample | `XAUUSDm_M1_202611240000_202611260831.csv` | **Collected and Structurally Validated** |
| **EVID-3B-02** | Real Exness MT5 Tick Export Sample | `XAUUSDm_202611241300_202611260832.csv` | **Collected and Structurally Validated** |
| **EVID-3B-03** | Verified Exness Server Timezone Rules | Official Exness Support Chat Record | **Partially Satisfied; Historical DST Unresolved** |
| **EVID-3B-04** | Real Dukascopy Historical Data Sample | Secondary Cross-Validation Source | **Open; Dukascopy Deferred** |
| **EVID-3B-05** | Verified `XAUUSDm` Broker Contract Specs | Official MT5 Specification Dialog Screenshots | **Core Properties Verified; Technical Fields Remain Unresolved** |

---

### 14.3 Formally Approved Decisions (DEC-3B-13, DEC-3B-14, DEC-3B-15)

**Decision Record Date:** 2026-11-26  
**Decision Authority:** Project Owner  
**Governance Scope:** Closed Raw Manifest Schema & Staging Authorization (Implementation Remains Not Authorized)

1. **DEC-3B-13 — Closed Raw Manifest Schema (`data/raw/manifest.json`):**
   - **Top-Level Keys (Closed):** `manifest_schema_version` (integer `1`), `key_id` (string), `files` (array), `hmac_signature` (64 lowercase hex string). Unknown fields at any nesting level raise `UnknownFieldManifestError`.
   - **File-Entry Keys (Closed):** Exactly 8 fields: `filename`, `format`, `symbol`, `sha256`, `byte_count`, `source_timezone`, `timezone_evidence_scope`, `historical_dst_status`.
   - **Path Traversal Defense:** Filenames must strictly match `^[A-Za-z0-9_.-]{1,128}$`, explicitly reject `.` and `..`, forbid path separators (`/`, `\`), and resolve to regular files contained strictly inside `data/raw/` without following symlinks.
   - **Deterministic Ordering:** Elements of `files` are deterministically ordered by ascending ASCII code units of `filename`.
   - **Integer Bounds:** `byte_count` is validated as a strictly positive integer ($1 \le \text{byte\_count} \le 2^{53}-1$) under RFC 8785 Profile P1 without arbitrary 500 MiB limits.

2. **DEC-3B-14 — Approved Exness Raw Vendor Format Identifiers:**
   - Permitted initial format identifiers are strictly constrained to:
     - **`EXNESS_MT5_CSV_M1`** (Exness MT5 tab-delimited 1-minute OHLCV export).
     - **`EXNESS_MT5_CSV_TICK`** (Exness MT5 tab-delimited millisecond tick export).

3. **DEC-3B-15 — Domain-Separated Raw HMAC Authentication:**
   - **Domain Separation Tag:** `GOLDQUANT_RAW_MANIFEST_V1` (exact programmatic length: 25 ASCII bytes, `0x0019` uint16_be). Completely distinct from Revision 23's 28-byte unkeyed tag `GOLDQUANT_MANIFEST_DIGEST_V1`.
   - **Preimage Construction:**
     $$\text{preimage} = \mathtt{uint16\_be}(25) \parallel \text{b"GOLDQUANT\_RAW\_MANIFEST\_V1"} \parallel \mathtt{uint64\_be}(\text{len}(\text{body\_c14n})) \parallel \text{body\_c14n}$$
   - **Signature Exclusion:** `hmac_signature` is strictly excluded from `body` before Profile P1 canonicalization.
   - **Key Lifecycle:** Authenticated using standard-library `hmac.new(secret_bytes, preimage, hashlib.sha256).hexdigest()` under an `ACTIVE` key ID in `trusted_keys.json` with constant-time verification (`hmac.compare_digest`).

---

### 14.4 Implementation Boundary Reaffirmation

The Project Owner and Antigravity Engineering Agent reaffirm:
- **Phase 3B Session 1 & Session 2 Implementation:** Formally authorized by Project Owner on 2026-11-26 and executed within initial approved scope.
- **Subsequent Phases:** Session 3, Session 4, publication, and Phase 4+ remain **NOT AUTHORIZED**.
- All Phase 1, Phase 2, and Phase 3A frozen baselines remain completely immutable.

---

### 14.5 Owner Decision — Phase 3B M1 Data Fidelity (DEC-3B-16)

**Decision Record Date:** 2026-11-26  
**Decision Authority:** Project Owner  
**Governance Scope:** Session 2 M1 Data Fidelity & Two-Sided Bar Source Boundary  

Following the Phase 3B Session 2 Final Data-Contract Review, the Project Owner has enacted the following formal governing decision:

1. **Bid-Only Reference Stream:** Exness MT5 M1 CSV is treated strictly as a **bid-only reference and validation stream**.
2. **Prohibition of Fabricated Ask OHLC:** The M1 adapter must **not** derive or fabricate Ask OHLC using an unverified broker Point value or a single candle-level spread snapshot.
3. **No Two-Sided CanonicalBar from M1:** The M1 adapter must **not** create a two-sided `CanonicalBar` unless the required Ask data is independently and empirically grounded.
4. **Authoritative Tick Reconstruction:** The Exness tick stream is the **authoritative source** for two-sided quote reconstruction.
5. **Canonical Bars from Ticks:** Two-sided canonical bars may be produced from validated tick data through the existing frozen Phase 3A `CandleBuilder`.
6. **Phase 3A Immutability:** Phase 3A models and interfaces (`CanonicalBar`, `CanonicalTick`, `CandleBuilder`, `decimal_contract`) remain strictly immutable.
7. **No Numerical Spread Thresholds:** Numerical spread caps remain completely excluded from the initial scope.
8. **Scope Limitation:** This decision is strictly bounded to data-contract fidelity and does not authorize Session 3, Session 4, publication, or Phase 4+.


