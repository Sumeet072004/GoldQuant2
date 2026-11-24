# GoldQuant v2.0 — Data Governance & Integrity Specification

## 1. Principles of Data Integrity & Provenance

In quantitative trading, empirical validity depends entirely on the veracity, completeness, and temporal integrity of underlying data. GoldQuant v2.0 enforces institutional-grade data governance to prevent common research failure modes:
- **Lookahead Bias**: Accessing data points before their historical availability timestamp.
- **Data Snooping / P-Hacking**: Re-using testing partitions to repeatedly refine parameters.
- **Survivorship Bias**: Conditioning data ingestion on entities or instruments that survived.
- **Silent Corruption**: Undetected modifications, dropped ticks, or altered price bars.

---

## 2. Dataset Classification & Partitioning

To ensure scientific rigor, market data is partitioned into three strictly isolated sets:

```mermaid
flowchart LR
    Raw[Raw Ingested Data\nSHA-256 Verified] --> Validation[Data Cleaning & Validation]
    Validation --> Split{Data Partitioning}

    Split -->|70% Chronological| IS[In-Sample / Training Set\nStrategy Exploration]
    Split -->|15% Chronological| OOS[Out-of-Sample / Validation Set\nParameter Stability Testing]
    Split -->|15% Chronological| Holdout[Holdout / Verification Set\nPhysically Off-PC Until Phase 10]

    Holdout -.->|Requires Owner Transfer & Phase 10 Gate| Audit[Final Pre-Production Audit]
```

### 2.1 In-Sample (IS) — Research & Development
- Purpose: Used for initial exploratory analysis, feature discovery, and initial baseline strategy specification.
- Access: Fully accessible to the research engine.

### 2.2 Out-of-Sample (OOS) — Validation
- Purpose: Used for testing candidate strategy hypotheses without re-estimating parameters.
- Access: Accessible during validation phases; performance drop relative to IS is rigorously measured.

### 2.3 Holdout (H) — Final Protected Verification
- **Mandatory Off-Machine Rule**: Holdout data must remain **physically off the GoldQuant2 PC until Phase 10**.
- **Access Control**: It must not be downloaded, copied, mounted, imported, inspected, or accessed by the engineering agent before the authorized Phase 10 process.
- **Reference Tracking**: A cryptographic hash or metadata reference may be recorded without placing the dataset on this PC, provided it does not expose or leak the underlying data.
- **Phase Boundary**: Strategy development occurs in Phase 8 (P01) and Phase 9 (additional strategies). Protected holdout evaluation occurs exclusively in Phase 10 under owner supervision.

---

## 3. Data Ingestion & Provenance Tracking

### 3.1 Strict Offline Ingestion Procedure
To guarantee complete isolation and reproducibility, the research engine operates **100% offline**:
- **Owner Offline Import**: Historical market data (ticks, M1 bars) is acquired and downloaded out-of-band by the Project Owner on the host machine. The owner manually transfers these files into `data/raw/` via local filesystem copy.
- **Zero Automated External Downloads**: The engineering agent, automated scripts, and test suites are strictly prohibited from establishing outbound connections to download or stream data from external servers, APIs, or broker terminals during Phases 1–11.
- **Zero Premature Broker Connections**: MetaTrader 5 or broker connections are strictly prohibited before Phase 12.

### 3.2 Provenance Record & Manifest
Every dataset admitted into GoldQuant v2.0 must possess an immutable provenance record:

1. **Source Identification**: Name of source, broker terminal, or data provider (e.g., Owner-exported MT5 XAUUSDm ticks from Exness).
2. **Collection Metadata**: Export timestamp, collector script hash, symbol name, server timezone, and daylight saving conventions.
3. **Cryptographic Manifest**: Immediately upon landing in `data/raw/`, a SHA-256 checksum is calculated and written to `data/raw/manifest.json`.
4. **Immutability**: Files in `data/raw/` are set to read-only at the filesystem level. The engine never modifies, overwrites, or appends to raw files in place.

---

## 4. Timeframe Construction & Bar Alignment

All bar data must conform to standardized, deterministic aggregation standards:

| Timeframe | Duration | Aggregation Convention | Bar Timestamp Convention |
|---|---|---|---|
| **M3** | 3 Minutes | Closed bar aggregates ticks from $T_{start}$ to $T_{end}$ | **Bar Close Time** (or strict open with close-availability flag) |
| **M5** | 5 Minutes | Closed bar aggregates ticks from $T_{start}$ to $T_{end}$ | Bar Close Time |
| **M15** | 15 Minutes | Closed bar aggregates ticks from $T_{start}$ to $T_{end}$ | Bar Close Time |
| **H1** | 1 Hour | Aligned to top of the hour (00:00) | Bar Close Time |
| **H4** | 4 Hours | Aligned to standard 4-hour broker buckets | Bar Close Time |
| **D1** | 1 Day | Aligned to broker day close (typically 17:00 NY / 00:00 server) | Bar Close Time |

### Future Work Notice (Phase 3)
- **M3 Programmatic Aggregation**: Standard MT5 exports do not provide native M3 bars. M3 bar aggregation from 1-minute (M1) or tick data is future work to be implemented, tested, and validated in Phase 3.
- **Data Source Comparison & Broker Profile Ingestion**: Comparing Exness historical tick feeds against bar history and importing owner-exported broker profiles are future Phase 3 milestones.

### Temporal Integrity Rules
- **No Incomplete Bar Usage**: In historical simulation, strategies only receive completed, finalized bars. Formative/unclosed bars cannot be used for trading signals.
- **Monotonicity**: Bar timestamps must be strictly monotonically increasing. Duplicate timestamps or backwards-stepping time series trigger immediate fail-closed exceptions.
- **Gap Handling**: Missing periods (weekends, holidays, market closures) must be explicitly flagged and handled deterministically; synthetic bars must never be interpolated without metadata tagging.

---

## 5. Bid/Ask Spread & Tick Normalization

Because GoldQuant v2.0 trades `XAUUSDm` where spread and slippage significantly impact edge:
1. **Spread Retention**: Raw data must contain both **Bid** and **Ask** prices, or Bid plus historical recorded spread. Single-price (midpoint only) data is prohibited for trade execution simulation.
2. **Invalid Tick Filtering**: Ticks where `Ask <= Bid`, `Bid <= 0`, or `Spread > MaxPermissibleSpread` are quarantined with audit logs.
3. **Zero Inventions**: Missing spread values cannot be fabricated by guessing; if spread data is unavailable, the dataset cannot be used for trade simulation.

---

## 6. Audit & Hash Verification Workflow

```mermaid
sequenceDiagram
    participant Engine as goldquant.data
    participant Manifest as data/raw/manifest.json
    participant Storage as File Storage (data/raw/)

    Engine->>Storage: Read Data File
    Engine->>Storage: Calculate SHA-256 Checksum
    Engine->>Manifest: Fetch Registered Checksum
    alt Checksums Match
        Engine->>Engine: Proceed with Loading & Normalization
    else Hash Mismatch
        Engine-->>Engine: RAISE DataIntegrityError
        Engine->>Engine: Halt System (FAIL CLOSED)
    end
```

Every execution run begins by recalculating SHA-256 hashes of all input files and verifying them against the registered manifest. Any discrepancy halts execution immediately.

---

## 7. Untrusted Input Specification

All external market data files, broker specification exports, and strategy specification markdown/JSON files are classified as **untrusted inputs**:
1. **Strict Parser Validation**: Ingestion parsers must enforce strict schema types, bounds checking, and non-null constraints before passing objects to domain models.
2. **Cryptographic Integrity Pre-Check**: No file is opened for simulation without verifying its SHA-256 hash against the approved manifest.
3. **Fail-Closed on Corruption**: Any malformed record, unexpected header, or out-of-range value halts ingestion immediately with an explicit audit log.
