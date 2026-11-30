# GoldQuant v2.0 — Phase 4: Accounting Mathematical Specification

- **Document Path**: `docs/PHASE4_ACCOUNTING_MATHEMATICAL_SPECIFICATION.md`
- **Creation Date**: 2026-11-27
- **Document Status**: `DRAFT — ENGINEERING PREPARATION — NOT OWNER APPROVED — ZERO IMPLEMENTATION AUTHORIZED`
- **Target Subsystem**: `goldquant.core.accounting` (Adverse Fills, Gross/Net P&L, Fees, Swaps, Balance & Equity)
- **Author**: Antigravity Engineering Agent (Phase 4 Preparation Sprint)
- **Correction Notice (Batch 2 documentation alignment)**: This draft was aligned with `docs/PHASE4_DECISION_REGISTER.md` (the policy source). Corrected passages are marked **[CORRECTED]**. Requirements that depend on an unresolved decision are marked **OPEN** and cite the register entry. This revision selects no owner decision, adds no broker value and invents no field name, interface, commission amount or freshness threshold. The document remains a DRAFT and authorizes no implementation. DEC-4-06 remains NOT AUTHORIZED. Corrections to the frozen design baseline require the separately governed D14 addendum and are not made here.

---

## 1. Mathematical Notation & Precision Domains

All calculations in this specification are exact symbolic representations implemented using Python `decimal.Decimal`.

### 1.1 Precision Hierarchy
1. **Price Precision ($D_p$)**: Exact digits specified by broker profile. **[CORRECTED]** $D_p = 3$ (scale $10^{-3}$) is the working value of the owner-supplied profile. `SYMBOL_DIGITS` has not been retrieved from MT5 (**OPEN**, register U-10.9). It is a profile input and not a core constant.
2. **Volume Precision ($D_v$)**: Floored to volume step ($D_v = 2$, step $0.01$ lots) via $\lfloor \cdot \rfloor$.
3. **Calculation Precision ($D_c$)**: Full available Python `Decimal` precision without intermediate rounding. Decimal precision must not be confused with decimal places; calculations retain all significant digits provided by Python `decimal.Decimal` context, and premature quantization is strictly prohibited.
4. **Ledger Settlement Precision ($D_m$)**: USD cents ($0.01$). Owner-approved rounding policy under **DEC-4-07**: `ROUND_HALF_EVEN` (Banker's rounding). Intermediate calculations retain full available Decimal precision; zero intermediate rounding is permitted. Quantization to $0.01\text{ USD}$ occurs strictly at the explicitly defined final USD ledger-posting boundary (`Account.cash_balance` and the closed-trade net settlement `Trade.realized_net_pnl`). **[CORRECTED]** The earlier reference to `Account.realized_equity` is withdrawn: that field is not defined in the Contracts, and no quantized equity value is approved (see Equation 12).

---

## 2. Complete Symbolic Equation Catalog

### Equation 1: Adverse Buy Entry Fill Price ($P_{\text{fill, buy}}$)
$$P_{\text{fill, buy}} = P_{\text{ask}} + S_{\text{slip}}$$

- **Variable Definitions**:
  - $P_{\text{ask}}$: Market ask price at fill execution time $[\text{USD/oz}]$.
  - $S_{\text{slip}}$: Execution slippage distance $[\text{USD/oz}]$, where $S_{\text{slip}} \ge 0$.
- **Result Unit & Currency**: $\text{USD/oz}$ (Instrument quote currency).
- **Dimensional Check**: $[\text{USD/oz}] = [\text{USD/oz}] + [\text{USD/oz}]$.
- **Validity Conditions**: $P_{\text{ask}} > 0$; $S_{\text{slip}} \ge 0$.
- **Examples**:
  - *Standard*: $P_{\text{ask}} = 2650.350$, $S_{\text{slip}} = 0.050 \implies P_{\text{fill, buy}} = 2650.400\text{ USD/oz}$.
  - *Zero Slippage*: $P_{\text{ask}} = 2650.350$, $S_{\text{slip}} = 0.000 \implies P_{\text{fill, buy}} = 2650.350\text{ USD/oz}$.
- **Invalid Input Behavior**: $S_{\text{slip}} < 0 \implies \text{raise InvalidSlippageError}$.
- **[CORRECTED] Scope of this rule (register U-12, D2)**: the non-negativity rule applies to the **modeled adverse slippage path only**. Verified favorable actual executions are accepted and flagged for audit, with expected and actual prices kept separately, under the approved U-12 Option A. They are not rejected by this rule. The format of trusted execution evidence remains OPEN (register §7).

---

### Equation 2: Adverse Sell Entry Fill Price ($P_{\text{fill, sell}}$)
$$P_{\text{fill, sell}} = P_{\text{bid}} - S_{\text{slip}}$$

- **Variable Definitions**:
  - $P_{\text{bid}}$: Market bid price at fill execution time $[\text{USD/oz}]$.
  - $S_{\text{slip}}$: Execution slippage distance $[\text{USD/oz}]$, where $S_{\text{slip}} \ge 0$.
- **Result Unit & Currency**: $\text{USD/oz}$.
- **Dimensional Check**: $[\text{USD/oz}] = [\text{USD/oz}] - [\text{USD/oz}]$.
- **Validity Conditions**: $P_{\text{bid}} > S_{\text{slip}}$; $S_{\text{slip}} \ge 0$.
- **Examples**:
  - *Standard*: $P_{\text{bid}} = 2650.100$, $S_{\text{slip}} = 0.050 \implies P_{\text{fill, sell}} = 2650.050\text{ USD/oz}$.

---

### Equation 3: Long Position Exit Fill Price ($P_{\text{exit, long}}$)
$$P_{\text{exit, long}} = P_{\text{bid}} - S_{\text{slip}}$$
Longs close against the **Bid** quote, incurring adverse downward slippage.

---

### Equation 4: Short Position Exit Fill Price ($P_{\text{exit, short}}$)
$$P_{\text{exit, short}} = P_{\text{ask}} + S_{\text{slip}}$$
Shorts close against the **Ask** quote, incurring adverse upward slippage.

---

### Equation 5: Mark-to-Market Unrealized Floating P&L ($\Pi_{\text{unrealized}}$)
For a Long position:
$$\Pi_{\text{unrealized, long}} = (P_{\text{bid, current}} - P_{\text{entry, long}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

For a Short position:
$$\Pi_{\text{unrealized, short}} = (P_{\text{entry, short}} - P_{\text{ask, current}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

- **Variable Definitions**:
  - $P_{\text{entry}}$: Entry fill price $[\text{USD/oz}]$.
  - $P_{\text{bid, current}}, P_{\text{ask, current}}$: Current market quotes $[\text{USD/oz}]$.
  - $V$: Position volume in standard lots $[\text{lots}]$.
  - $C_{\text{size}}$: Contract size multiplier $[\text{oz/lot}]$ ($100\text{ XAU}$ for `XAUUSDm`).
  - $X_{\text{profit}\to\text{acct}}$: Exchange conversion rate from profit currency (USD) to account deposit currency $[\text{AcctCurrency/USD}]$.
    - *Case 1 (Deposit Currency is USD)*: $X_{\text{profit}\to\text{acct}} \equiv 1.0\text{ [USD/USD]}$.
    - *Case 2 (Deposit Currency is non-USD, e.g. EUR)*: $X_{\text{profit}\to\text{acct}} = P_{\text{EURUSD}}^{-1}$. If conversion quotes are missing, stale, or unavailable, execution and accounting must fail closed.
    - *Case 3 (Deposit Currency is UNKNOWN)*: Account deposit currency is not established by symbol specifications. It remains an **UNRESOLVED ACCOUNT METADATA INPUT (GAP-03)**. Direct accounting strictly assumes USD; if non-USD, conversion quotes are required.
- **Dimensional Check**:
  $$[\text{AcctCurrency}] = [\text{USD/oz}] \times [\text{lots}] \times [\text{oz/lot}] \times \left[\frac{\text{AcctCurrency}}{\text{USD}}\right] = [\text{AcctCurrency}]$$
- **Examples**:
  - *Long Profitable*: Entry = $2650.000$, Bid = $2655.000$, $V = 0.50$ lots, $C_{\text{size}} = 100 \implies (2655 - 2650) \times 0.50 \times 100 = +250.00\text{ USD}$.
  - *Long Losing*: Entry = $2650.000$, Bid = $2640.000$, $V = 0.50$ lots $\implies (2640 - 2650) \times 0.50 \times 100 = -500.00\text{ USD}$.
  - *Short Profitable*: Entry = $2650.000$, Ask = $2640.000$, $V = 0.20$ lots $\implies (2650 - 2640) \times 0.20 \times 100 = +200.00\text{ USD}$.

---

### Equation 6: Intra-Bar Adverse Floating P&L ($\Pi_{\text{adverse}}$)
Used exclusively for evaluating worst-case intra-bar excursion against circuit breakers (`ARCHITECTURE.md` §4.1 Rule 8):
$$\Pi_{\text{adverse, long}} = (P_{\text{low, bid}} - P_{\text{entry, long}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$
$$\Pi_{\text{adverse, short}} = (P_{\text{entry, short}} - P_{\text{high, ask}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

- **Dimensional Check**: Identical to Equation 5 ($[\text{USD}]$).
- **Core Invariant**: $\Pi_{\text{adverse}} \le \Pi_{\text{unrealized}}$ always holds across any bar range.

---

### Equation 7: Gross Realized P&L ($\Pi_{\text{gross, realized}}$)
Upon position closure:
$$\Pi_{\text{gross, long}} = (P_{\text{exit, long}} - P_{\text{entry, long}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$
$$\Pi_{\text{gross, short}} = (P_{\text{entry, short}} - P_{\text{exit, short}}) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

---

### Equation 8: Broker Commission Fee Deduction ($F_{\text{comm}}$)
$$F_{\text{comm}} = V \times F_{\text{rate, round-turn}} \times X_{\text{comm}\to\text{acct}}$$

- **Variable Definitions**:
  - $V$: Volume executed in lots $[\text{lots}]$.
  - $F_{\text{rate, round-turn}}$: Round-turn commission per 1.0 lot $[\text{USD/lot}]$.
  - $X_{\text{comm}\to\text{acct}}$: Currency conversion ($1.0$ for USD accounts).
- **Standard Demo Scope**: $F_{\text{rate}} = 0.00 \implies F_{\text{comm}} = 0.00\text{ USD}$.
- **Ledger Posting Boundary & Anti-Double-Rounding Specification**:
  - **[CORRECTED] Commission accrual timing (register OD-1, P4 accounting invariant)**: commission accrues when each commission-bearing fill actually incurs it. Entry commission accrues at the entry fill, and its allocation to closed volume is attribution only. It creates no second accrual or expense. Exit commission accrues when the exit fill occurs. Accrued commission reduces economic equity exactly once (Equation 12). The transition from accrued commission to the final posted settlement must not deduct it a second time. Commission is a nonnegative expense. **OPEN (register §7, U-04)**: which fills are commission-bearing and the entry-versus-exit commission-leg evidence. The formula below is a full-trade total only and does not define the leg split.
  - *Approved Phase 4 Accounting Model (Single Net Settlement Posting)*: In the approved Phase 4 design, transaction commission and accumulated overnight swap enter trade realization strictly as **algebraic components of a single net settlement posting** at complete trade closure. The swap term is **signed** (negative is a charge, positive is a credit), so `+ Σ F_swap` below already carries the correct sign:
    $$\Pi_{\text{net, raw}} = \Pi_{\text{gross, raw}} - F_{\text{comm, raw}} + \sum F_{\text{swap, raw}}$$
    Quantization via `ROUND_HALF_EVEN` occurs **only once on the final net settlement amount** $\Pi_{\text{net, posted}}$ when posting to `Account.cash_balance` and `Trade.realized_net_pnl`.
  - *No Alternate Posting Model Without Owner Decision*: Independent fee postings are **not** an interchangeable implementation option. If independent discrete fee debits (e.g. posting commission immediately upon fill or debiting daily swap as cash movements) are ever considered necessary, they **require a separate owner decision** before implementation.
  - *Reconciliation & Invariance Guarantee*: Deducting unquantized fees from unquantized gross P&L prior to the single net quantization guarantees that cash balance movements ($\Delta B = \Pi_{\text{net, posted}}$), closed trade realized net P&L, and account equity reconcile exactly with zero double-rounding and zero fee omission.
  - *Scope Isolation*: Under the confirmed Exness Standard Demo profile, $F_{\text{comm}} = 0.00\text{ USD}$ exactly. This zero-commission specification is strictly isolated to this demo profile and must not be generalized to live accounts or other account types.

---

### Equation 9: Overnight Swap Fee Accrual ($F_{\text{swap}}$)
Under Exness MT5 `"In points"` swap mode:
$$F_{\text{swap}} = \text{SwapPoints} \times \text{Point} \times C_{\text{size}} \times V \times M_{\text{day}} \times X_{\text{profit}\to\text{acct}}$$

- **Variable Definitions**:
  - $\text{SwapPoints}$: Daily swap rate in points $[\text{points}]$ (Owner-observed Standard Demo: Long: $-437.8$, Short: $0.0$).
  - $\text{Point}$: Point size in price units $[\text{USD/oz/point}]$. **[CORRECTED]** The value $0.001$ is **not established as broker-verified**. `SYMBOL_POINT` has not been retrieved from MT5 (register U-10.9 evidence record). The earlier claim of Exness Support written confirmation dated 2026-11-27 is not supported by an artifact in the repository (register REG-STALE-01). `Point` is a profile input. Its value is **OPEN (register U-10.9, DEC-4-01)** and must not be hardcoded.
  - $C_{\text{size}}$: Contract size $[\text{oz/lot}]$ ($100$ XAU).
  - $V$: Position volume $[\text{lots}]$.
  - $M_{\text{day}}$: Day multiplier. **[CORRECTED] (register D11, U-10.5)**: weekday multipliers are **schedule/profile data**, not constants of the core engine, and must not be hardcoded. The owner-provided Standard Demo profile information records Wednesday = 3 (screenshot not stored in the repository; no independent broker confirmation located). The Friday value is **OPEN**: the design baseline says 1 while `TC-FEE-008` says no Friday swap. Saturday, Sunday and holiday handling are **OPEN**. The earlier statement of $0$ on Saturday and Sunday was a draft statement, not evidence. Weekday attribution and the rollover boundary rule are **OPEN (register U-10.5 part C, §7)**.
  - $X_{\text{profit}\to\text{acct}}$: Profit currency to account deposit currency exchange rate ($1.0$ for confirmed USD deposit currency).
- **Dimensional Analysis**:
  $$[\text{USD}] = [\text{points}] \times \left[\frac{\text{USD/oz}}{\text{point}}\right] \times \left[\frac{\text{oz}}{\text{lot}}\right] \times [\text{lots}] \times [1] \times [1] = [\text{USD}]$$
- **Accrual vs. Settlement Boundary & Seasonal Rollover Schedule**:
  - *Reported Seasonal Rollover Schedule* **[CORRECTED: this draft called it broker-confirmed; the written confirmation is not in the repository and is **OPEN** under register §7 (D11) and U-10.4]**: the schedule reported for Exness states that server timezone is `GMT+0` / `UTC+0` year-round, with daily rollover occurring at **21:00 GMT+0 in Summer** and **22:00 GMT+0 in Winter**.
  - *Wednesday Triple Swap Timing & Position Eligibility*: Wednesday triple swap ($M_{\text{day}} = 3$) occurs at the **exact same applicable seasonal rollover** as daily swaps; there is no separate fixed triple-swap timestamp. Triple swap applies strictly to positions held open past the designated Wednesday rollover boundary. **[CORRECTED: this is the reported profile behavior, not an established rule. Weekday attribution and the rollover boundary rule are OPEN, register U-10.5 part C.]**
  - *Independence from Trading Session Break*: The reported rollover (21:00 / 22:00 GMT+0, unconfirmed) must **never be assumed to coincide with the trading-session break**. The break times quoted in earlier drafts (21:58–23:01 UTC) are **not evidenced here** (**OPEN**); the register records 21:58 only as a draft swap-boundary statement (U-10.4).
  - *DST Transition Dates & Safe Seasonal Schedule Selection*: Exact seasonal DST calendar transition dates were not supplied by Exness Support and must **not be invented or assumed**. Because no authoritative transition calendar is established, the active rollover schedule must be explicitly supplied as a dated, versioned, owner-approved schedule entry selected by `effective_from_utc` (D11 A1 and A2). The Standard Demo values `21:00` / `22:00 GMT+0` are reported profile data only and are **not** core constants. The single-field name `active_swap_rollover_utc` is a draft placeholder (**OPEN**, register U-07, U-11). If the active rollover schedule is not explicitly established, the system must **fail closed** rather than guessing calendar rules or assuming a fixed season.
  - *Accrual Invariant*: At the explicitly confirmed active seasonal rollover time, daily swap accrues to `Position.accumulated_swap` at **full available Decimal precision**.
  - *Floating Valuation Invariant* **[CORRECTED]**: economic equity includes signed accrued swap (once, without premature quantization) together with the other P4 terms. See Equations 12 and 13. The earlier form $E_{\text{raw}} = B_{\text{raw}} + \Pi_{\text{unrealized, raw}} + \sum F_{\text{swap, accrued}}$ omitted provisional realized P&L and accrued commission and is superseded.
  - *Schedule lifecycle (register D11 Batch A, OD-7)*: schedule entries are dated and versioned, selected by the latest `effective_from_utc` not later than the rollover instant, persisted in the journal, reconstructed after restart and caught up from per-position watermarks only if coverage is complete. Otherwise the system fails closed and does not accrue. Only the points method is implemented. The percentage and currency methods return unsupported. **APPROVED (register U-07, Batch C, P-03 and P-04)**: (A6) a forced liquidation executes without delay. If swap cannot be established from a verified schedule, an explicit unresolved marker is recorded and the trade's final settlement stays **unposted** until resolved under A7, with no zero or invented swap. (Drafting clarification, not part of the approval text: equity must not treat the unresolved swap as zero, consistent with the register rule that missing values are never silently assumed zero.) (A7) A correction recomputes the trade's full-precision net, quantizes it once under DEC-4-07 and posts the **difference** from the previously posted amount as a separate visible adjustment, without rewriting journal records. The original full-precision net is kept in the journal. The unresolved-status representation is an implementation detail.
  - *Posting Boundary*: Accrued swap is **never quantized daily** into the cash balance ledger; it realizes and quantizes strictly upon position closure as part of the approved single net settlement posting $\Pi_{\text{net, posted}}$.
- **[CORRECTED] Conditional Illustrative Worked Example (not a verified result)**: this example is conditional on (a) an assumed $\text{Point} = 0.001$, which is not retrieved from MT5 and is not broker-verified; (b) the owner-observed Standard Demo swap value of $-437.8$ points for longs; (c) the owner-provided Wednesday multiplier of 3 for the Standard Demo profile; and (d) a USD account. It is arithmetic illustration only.
  $$\text{Value of 1 point for 1.0 lot (assuming Point = 0.001)} = 1 \times 0.001 \times 100 \times 1.0 = 0.10\text{ USD}$$
  $$\text{Daily Long Swap for 0.01 lot (assuming Point = 0.001, } M_{\text{day}} = 1) = -437.8 \times 0.001 \times 100 \times 0.01 \times 1 = -0.4378\text{ USD}$$
  $$\text{Triple Long Swap for 0.01 lot (Wednesday, } M_{\text{day}} = 3 \text{ per owner-provided profile)} = -0.4378 \times 3 = -1.3134\text{ USD}$$
  The USD amounts are signed charges and are held at full precision until the single net settlement.
- **[CORRECTED] Broker Evidence Source**: contract size 100 matches the MT5 `SYMBOL_TRADE_CONTRACT_SIZE` reading and the published figure supplied by the owner. The `SYMBOL_POINT` value is not retrieved, and the Support confirmation previously cited is not in the repository. **GAP-01 is not closed** (register REG-STALE-01, U-10.9). Swap accrual depends on `SYMBOL_POINT`.

---

### Equation 10: Net Realized P&L ($\Pi_{\text{net, realized}}$)
$$\Pi_{\text{net, raw}} = \Pi_{\text{gross, realized}} - F_{\text{comm}} + \sum F_{\text{swap}}$$
$$\Pi_{\text{net, posted}} = \text{quantize}\left(\Pi_{\text{net, raw}}, \text{Decimal}('0.01'), \text{rounding}=\text{ROUND\_HALF\_EVEN}\right)$$

**[CORRECTED] Scope**: Equation 10 is the net settlement of a **completely closed trade** (P4 invariant item 10). Provisional partial-close amounts are kept at full Decimal precision, are allocated proportionally across closed and remaining volume (D8), and do **not** independently post cash. Partial-close allocations and the final trade totals reconcile exactly with no duplication or loss. Rounding is applied exactly once, to this final settlement (DEC-4-07, U-04 Option A). Independently rounded partial-close amounts must not be summed and presented as the final net settlement. Illustration: two partial closes each worth a raw +0.005 round to 0.00 each, but a single net of +0.010 rounds to 0.01. Unresolved implementation details (close identifiers, idempotency keys, completely-closed criteria) are **OPEN (register U-04)**.

*Note on Rounding Boundary*: Swap and commission are deducted at full Python `Decimal` precision. The resulting $\Pi_{\text{net, raw}}$ retains full precision during all intermediate calculations. Only when posting to closed trade ledger records is $\Pi_{\text{net, posted}}$ quantized to $0.01\text{ USD}$ using `ROUND_HALF_EVEN` per DEC-4-07.

---

### Equation 11: Account Balance ($B$) **[CORRECTED]**
$$B_{t} = B_{0} + \sum_{k=1}^{N_{\text{closed}}} \Pi_{\text{net, posted}, k}$$

*Corrected semantics (register §1 settlement model, DEC-4-07, P4 invariant item 1)*: `Balance` is cash from **completely closed, finally posted settlements only**. Each completed trade contributes its single posted net settlement $\Pi_{\text{net, posted}, k}$ (Equation 10), which is already quantized once. The cash balance is updated from that posted amount. Balance changes only through authorized, finally posted ledger entries. It excludes provisional realized P&L and every other provisional amount. The earlier form accumulated raw net amounts and quantized the running sum. That contradicted the approved settlement model and is **superseded**.

---

### Equation 12: Economic Equity ($E$) **[CORRECTED — approved P4 accounting invariant, register §2]**
$$E_{t} = B_{t} + \Pi_{\text{prov, realized}, t} + \sum_{j} \Pi_{\text{unrealized}, j} + F_{\text{swap, accrued}, t} - F_{\text{comm, accrued}, t}$$

- $B_t$: Balance (Equation 11): completely closed, finally posted settlements only.
- $\Pi_{\text{prov, realized}}$: provisional realized P&L, the signed gross P&L from partial closes. It enters economic equity immediately at full Decimal precision. It is not a cash posting.
- $\Pi_{\text{unrealized}}$: applies only to **remaining open volume** and decreases as open volume decreases.
- $F_{\text{swap, accrued}}$: signed accrued swap, included once. Missing values are not silently assumed to be zero.
- $F_{\text{comm, accrued}}$: nonnegative accrued commission. It reduces economic equity once, with no second deduction when it moves into the posted settlement.
- **Provisional cash settlement** is a ledger and reporting view. It is **not** an additional economic-equity term. Provisional realized P&L and a duplicate provisional cash amount are never both added.
- All terms keep full Decimal precision. **DEC-4-07 rounding applies only to the single final net settlement per trade.** No approval exists for quantizing equity itself. The earlier $E_{\text{posted}}$ quantization is removed. Any rounding of equity for persistence or reporting is **OPEN** and needs an owner decision. The earlier form $E = B + \sum \Pi_{\text{unrealized}}$ omitted provisional realized P&L, accrued swap and accrued commission and is superseded.
- **APPROVED (register U-15, Batch C, P-02 Option A)**: the $8,000 ruin-floor trigger uses **Adverse Equity** (Equation 13). The earlier statement that risk checks use $E_{\text{raw}}$ is withdrawn.

---

### Equation 13: Adverse Equity ($E_{\text{adverse}}$) **[CORRECTED — approved P4 accounting invariant, register §2]**
$$E_{\text{adverse}, t} = B_{t} + \Pi_{\text{prov, realized}, t} + \sum_{j} \Pi_{\text{adverse}, j} + F_{\text{swap, accrued}, t} - F_{\text{comm, accrued}, t}$$

$\Pi_{\text{adverse}}$ uses the approved adverse valuation rules (Equation 6: Bid Low for longs, Ask High for shorts), applied to remaining open volume only. Every other term is identical to Equation 12. The earlier form omitted provisional realized P&L, accrued swap and accrued commission and is superseded.

---

### Equation 14: Peak-to-Valley Maximum Drawdown ($DD_{\text{max}}$)
**[CORRECTED]** Drawdown is HWM minus current equity. The trigger is 15% of the HWM; $1,500 only illustrates a $10,000 HWM (register U-01).
$$DD_{\text{pct}, t} = \frac{HWM_{t} - E^{*}_{t}}{HWM_{t}}$$
If $DD_{\text{pct}, t} \ge 0.150 \implies \text{Trigger MAX\_DRAWDOWN\_BREACH}$.

- **Approved (register U-13)**: the HWM updates tick by tick when accepted tick data exists. With OHLC-only data, valuation uses the conservative Bid Low for longs and Ask High for shorts, labelled OHLC-derived, with no fabricated intrabar sequence. The highest valid HWM is preserved across bars and restarts and is not reset at daily or weekly boundaries. The earlier proposed rule of updating the peak only on closed ticks, bars or balance is not adopted.
- **APPROVED (register U-14, Batch C, P-01 Option A)**: the HWM is updated from **Economic Equity** $E$ (Equation 12), and current drawdown compares the HWM with **Adverse Equity** $E_{\text{adverse}}$ (Equation 13): $E^{*}_{t} = E_{\text{adverse}, t}$ in the drawdown ratio above, and $HWM_t = \max(HWM_{t-1}, E_t)$. With OHLC-only data, $E$ for the HWM uses the U-13 valuation (Bid Low for longs, Ask High for shorts, labelled OHLC-derived). The earlier draft form is thereby adopted by the owner's decision, and the "open" status in earlier text is superseded.
- **[Batch C update]** The accepted-tick structure is approved (register U-05, P-05): a datum is accepted only if it is from a published Phase 3B dataset that passed admission, is two-sided with Ask ≥ Bid, and carries fidelity grade `GOLD` or `SILVER` and evidence grade A. The 60-second maximum applies to the period-opening snapshot valuation age only (explicit configuration, no code default, fail closed). **No freshness limit for HWM ticks is approved.** **Still open (implementation detail, D7 journal)**: how the HWM is persisted for restarts.

---

### Equation 15: Daily and Weekly Period Loss **[ADDED — register OD-3, P1 period-opening snapshot policy]**
$$\text{Loss} = \max\left(0,\; E_{\text{period open}} - E_{\text{adverse, current}}\right)$$

- $E_{\text{period open}}$ is ordinary **economic equity** (Equation 12) at the scheduled period boundary. $E_{\text{adverse, current}}$ is **adverse equity** (Equation 13). This is a deliberate conservative comparison.
- Snapshots are captured at the scheduled boundary, persisted and recovered. The snapshot represents the scheduled boundary, not the later time at which a deferred reset executes.
- Use the last accepted valuation at or before the boundary only if it meets the accepted-data and freshness criteria, and record its valuation timestamp and age. **APPROVED structure (register U-05, Batch C, P-05)**: a datum is accepted only if it is from a published Phase 3B dataset that passed admission, is two-sided (Ask ≥ Bid) and carries fidelity grade `GOLD` or `SILVER` and evidence grade A. Gaps and incomplete bars are rejected, not interpolated. The maximum valuation age is a **mandatory configuration value with no default**. **Owner-approved value: 60 seconds maximum period-opening snapshot valuation age, configurable, no default (2026-11-30).** The 60 seconds is supplied through configuration. A missing, invalid or unusable configuration value fails closed, and a snapshot whose valuation age exceeds the configured limit is rejected.
- If the snapshot is missing or invalid, record the condition, mark the period `INDETERMINATE` (or an explicitly identified equivalent), block new entries and substitute neither zero, balance nor an older snapshot. Mandatory ruin-floor liquidation is preserved.
- Multiple elapsed boundaries are processed chronologically. When daily and weekly boundaries coincide, one consistent valuation is used. The HWM is not reset.
- **Reset and timezone (D10, OD-6, U-03 iii)**: default calendar timezone UTC, daily reset 00:00, weekly boundary Monday 00:00 in the configured IANA timezone, via `zoneinfo`, with the tzdata version recorded. Reset is deferred during liquidation or recovery and occurs only when account and journal state are consistent. **APPROVED (register P-10)**: the weekly period expires at the next Monday 00:00 in the configured timezone. A skipped boundary uses the first valid instant after the gap, and a repeated boundary uses its first occurrence. Each rule needs a DST test.

### 2.1 Direct Monetary Risk in Forex Calculation Mode (Critical Insight)

In MetaTrader Forex calculation mode, monetary profit/loss is directly governed by price difference and contract size:
$$\Pi = (\Delta P) \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

Consequently, the dollar risk $R_{\text{dollar}}$ for a given stop loss distance $\Delta P_{\text{stop}} = |P_{\text{entry}} - P_{\text{stop}}|$ does **not** fundamentally require `trade_tick_size` or `tick_value` if calculated directly:
$$R_{\text{dollar}} = \Delta P_{\text{stop}} \times V \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}$$

Solving for Volume $V$ under a fixed risk budget $B_{\text{risk}} = \$100.00\text{ USD}$:
$$V_{\text{raw}} = \frac{B_{\text{risk}}}{\Delta P_{\text{stop}} \times C_{\text{size}} \times X_{\text{profit}\to\text{acct}}} = \frac{\$100.00}{|P_{\text{entry}} - P_{\text{stop}}| \times 100 \times 1.0}$$

- **Engineering Significance**:
  1. **Direct Calculation**: With $C_{\text{size}} = 100\text{ XAU}$ and USD deposit currency confirmed, position volume is derived directly from verified contract size without requiring tick value.
  2. **Price Grid Validation** **[CORRECTED]**: the tick size for `XAUUSDm` is **not established**. MT5 reported `SYMBOL_TRADE_TICK_SIZE = 0.001` on `Exness-MT5Trial6`. That is owner-provided platform evidence, not independent Exness confirmation. The earlier claim of Exness Support confirmation of 0.01 has no artifact in the repository, and the published pip size of 0.01 is not necessarily the tick size. Price-grid validation therefore stays **OPEN (register U-10.9, REG-STALE-01)** and no tick size may be hardcoded.
  3. **Dynamic Tick Value Requirement** **[CORRECTED]**: whether tick value varies with position is **not established**. The earlier statement attributed to Exness Support has no artifact in the repository, and a single MT5 reading (0.10 USD) does not show whether it varies. The tick-value volume basis is also unconfirmed. Tick value must not be hardcoded.

---

## 3. Mathematical Dependency Map

The following directed graph maps the sensitivity of accounting formulas to unresolved broker parameters:

```mermaid
flowchart TD
    ContractSize["contract_size (100 oz)"] --> GrossPnL["Gross Realized & Floating PnL"]
    ContractSize --> SwapFormula["Swap Accrual Formula"]

    Point["point (0.001?) [DEC-4-01]"] --> SwapFormula
    Point --> StopDistanceTicks["Stop Distance in Ticks"]

    TradeTickSize["trade_tick_size [DEC-4-01]"] --> StopDistanceTicks
    TickValue["tick_value [DEC-4-01]"] --> RiskPerLot["Monetary Risk Per Lot"]

    StopDistanceTicks --> RiskPerLot
    RiskPerLot --> PositionSizing["Position Sizing (Lots)"]

    SettlementRounding["Settlement Rounding Mode [DEC-4-07]"] --> FinalBalance["Single net settlement posting (cash balance)"]
```

### Analysis of Dependency Impact:
1. **Gross P&L and Floating P&L** depend on `contract_size = 100` (matches the MT5 reading) and the conversion rate, not on `tick_value` or `trade_tick_size` under Forex calculation mode. **[CORRECTED]** Economic and Adverse Equity (Equations 12 and 13) also include signed accrued swap (which depends on `SYMBOL_POINT` and the schedule, both OPEN), accrued commission and provisional realized P&L, so they are not independent of those inputs.
2. **Swap Calculation** depends on `SYMBOL_POINT` (not yet retrieved from MT5, **OPEN**, register U-10.9) and `contract_size = 100`.
3. **Position Sizing** **[CORRECTED]**: direct monetary sizing (Section 2.1) does not depend on `trade_tick_size` or `tick_value`. Only price-grid validation and any tick-based valuation do (both OPEN, register U-10.9).
4. **Ledger Persistence** quantizes the single final net settlement per trade to USD 0.01 via owner-approved `ROUND_HALF_EVEN` (DEC-4-07). Intermediate and provisional accounting retains full available Decimal precision. Zero intermediate rounding.
