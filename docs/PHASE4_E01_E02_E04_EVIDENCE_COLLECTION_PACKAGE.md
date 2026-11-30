# Phase 4 evidence collection package: E-01, E-02, E-04
Prepared 1 December 2026. **Nothing here has been collected, sent or run.** No MT5 access and no contact with Exness was made in preparing it. This is a how-to for the Project Owner, not evidence, and not a G4 acceptance. G4 NOT MET. DEC-4-06 NOT AUTHORIZED. Sources: `docs/PHASE4_CLOSURE_SPRINT_RECORD.md` section 8.3, `docs/PHASE4_EVIDENCE_ACQUISITION_CHECKLIST.md`, Decision Register G4-D1 (List A).

## 1. What is needed and why
| ID | What | Why it matters |
|---|---|---|
| E-01 | Written confirmation of tick size, tick value and the volume the tick value is quoted for, for `XAUUSDm` | Settles `AMB-12`, sizing (`TC-SIZ-004`) and the tick-value bound for precision |
| E-02 | A fresh read-only property dump from the target account | Gives Point, Digits, contract size, volume min/max/step, stops and freeze levels. Volume max and contract size also replace two assumptions in the R-1 and precision analysis |
| E-04 | The complete swap schedule for the Standard Demo account | Settles `AMB-07`, part of `AMB-06`, and the Friday-versus-`TC-FEE-008` disagreement |

Currently none of the three is satisfied. The values the owner already supplied (tick size 0.001, tick value 0.10 USD, contract size 100, swap -437.8 / 0.0 points, Wednesday x3) are "received but not verified": no stored file, no independent confirmation.

## 2. Ground rules (existing standard storage rule)
1. Keep the raw artifact exactly as received. Never edit it. Transcribe only from the stored file.
2. For each file record: SHA-256, retrieval date and time (with time zone), who retrieved it, and where it was retrieved from.
3. Redact account numbers, logins, passwords and any personal data before the file is stored or shared. Never paste credentials into any message.
4. Store under the evidence location you approve. One folder per item (`E-01`, `E-02`, `E-04`), plus a one-line `MANIFEST` entry per file.
5. Receiving a file does not mark G4 MET. The artifact must meet the acceptance criteria below, and you must say so.

Computing the hash on Windows (PowerShell, run by you, one file at a time): `Get-FileHash -Algorithm SHA256 "<path to file>"`.

## 3. E-02: property dump from the target MT5 account (you run it, in your own terminal)
No script is supplied here, because writing one is code and needs its own approval. Two ways to capture the same fields:
- **Manual (no script):** in MT5, open Market Watch, right-click `XAUUSDm`, choose Specification. Take a full-window screenshot and also copy the text. Add a second screenshot of Tools > Options > Server tab (for the server name) and the account currency from the Trade tab header. Redact the login number.
- **Script (optional):** if you want exact API values (`SYMBOL_*` constants), ask for a read-only script to be drafted and reviewed first. It must only read symbol properties, place no orders, and write to a local file.

Fields to capture (checklist, tick each):
- [ ] Symbol exactly as shown (case matters: `XAUUSDm`)
- [ ] Server name and account type (Standard Demo), account currency
- [ ] Point (`SYMBOL_POINT`) and Digits (`SYMBOL_DIGITS`)
- [ ] Tick size, tick value, tick value profit, tick value loss
- [ ] Contract size
- [ ] Volume min, max and step
- [ ] Stops level and freeze level
- [ ] Swap long, swap short, swap mode, three-day swap rollover day
- [ ] Date and time of capture, with time zone

Acceptance: every field above is present, raw and unedited, with hash and time. A missing field stays a recorded gap, not a guess.

## 4. E-01: written confirmation from Exness
Send through the support channel you normally use, from your own account. Keep the full reply (headers, date, sender name). Draft message for you to adjust and send yourself:

> Subject: Contract specification for XAUUSDm on a Standard demo account
>
> Hi team,
>
> I'm setting up a trading simulation and need a few exact figures for XAUUSDm on a Standard account (demo server Exness-MT5Trial6). Could you confirm in writing:
>
> 1. The tick size and tick value for XAUUSDm, and which lot size the tick value is quoted for (for example, per 1.00 lot).
> 2. Whether the tick value changes during the day or stays fixed.
> 3. The contract size and the number of price digits for this symbol.
> 4. The minimum, maximum and step for trade volume.
>
> A link to the official contract specification page for this symbol would also be fine if it lists these figures.
>
> Thanks,
> [your name]

Acceptance: states tick size, tick value, and volume basis for the exact symbol and account type, with sender and date. A general or conditional answer (like the earlier "may be" reply) does not satisfy E-01.

## 5. E-04: swap schedule
Ask in writing, and attach the MT5 specification screenshot you already hold (hash it first). Draft message:

> Subject: Swap schedule for XAUUSDm, Standard account
>
> Hi team,
>
> Could you send the full swap schedule for XAUUSDm on a Standard account, as of today's date? Specifically:
>
> 1. Swap long and short, in points, and the effective dates.
> 2. The multiplier for each weekday, including Friday, and which day carries the triple charge.
> 3. The rollover time, and how it changes with daylight saving (with the dates of the changes).
> 4. How weekends and holidays are handled.
>
> Please also tell us whether the figures can change without notice, and where we can see updates.
>
> Thanks,
> [your name]

Acceptance: names the symbol, account type and date; covers every weekday multiplier (Friday in particular), rollover time, daylight-saving rule with dates, weekend and holiday handling, long and short points, and effective dates. Even once received, a schedule entry is only activated with your approval (D11, OD-7).

## 6. After collection (what to tell the assistant)
Give the stored file paths and hashes. The next step is a read-back check of each artifact against its acceptance criteria, recorded as findings; it will not change any status on its own. Declaring G4 MET stays your explicit decision.

## 7. What this package does not do
It does not contact Exness, run MT5, create scripts, store any value as evidence, change any issue or gate, or authorize DEC-4-06.
