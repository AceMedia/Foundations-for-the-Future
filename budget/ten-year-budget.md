# Ten-Year Budget, 2027/28 to 2036/37

*Built 11 December 2026 from the [cost register](./cost-register.md) and two rerunnable models in
[`models/`](../models/README.md). Nominal £bn a year. Indicative: every estimate is marked in the model
code. Positive is money available, negative is cost.*

> **Summary for the reader** (central case unless stated; coverage means eligible benefit households)
> - **On the planned path** (the Essentials Guarantee reaching all eligible households by 2035/36), the
>   programme is about **£13.3–26.2bn a year short by 2036/37**, or £3.3–18.2bn short with 1% efficiency.
> - **Guarantee first (C54):** the dental service, hospital backlog and roads (C11 to C13) are funded
>   only after the guarantee. Crisis cover, courts and the Disability Employment Guarantee (C14 to C16)
>   stay protected, as C35 requires.
> - **Efficiency target 1.7% a year (C55 to C57, C60):** with earned settlement now costed (£0.6–1.3bn a
>   year, C21), the guarantee reaches about **93%** of eligible households by 2035/36; the rest join as
>   further audited savings are proven (C53). C11 to C13 are largely deferred; the **2% stretch** covers
>   everyone and funds C11 to C13 at about half.
> - **These are central-case projections, not assured outcomes.** In the pessimistic case every scenario
>   is still £6–8bn a year short by 2036/37, so a contingency reserve and a shortfall rule are needed.
> - **Care is close to self-funding** through its 1% contribution, with a gap of up to about £1.8bn in
>   2031/32 in the pessimistic case.

## Planned path

| Year | Firm lines, low | Firm lines, high | Efficiency target (if audited) | With efficiency, low | With efficiency, high | Guarantee coverage |
|---|---:|---:|---:|---:|---:|---:|
| 2027/28 | +0.0 | +0.0 | 1.0–1.5 | +1.0 | +1.5 | 0% |
| 2028/29 | -5.7 | -1.5 | 2.0–3.0 | -3.7 | +1.5 | 5% |
| 2029/30 | -8.9 | -2.6 | 3.0–4.5 | -5.9 | +1.9 | 15% |
| 2030/31 | -11.9 | -3.8 | 4.0–6.0 | -7.9 | +2.2 | 30% |
| 2031/32 | -15.3 | -6.1 | 4.0–6.0 | -11.3 | -0.1 | 50% |
| 2032/33 | -18.7 | -8.4 | 5.0–7.2 | -13.7 | -1.2 | 65% |
| 2033/34 | -21.2 | -10.2 | 6.0–8.4 | -15.2 | -1.8 | 80% |
| 2034/35 | -23.3 | -11.6 | 7.0–9.6 | -16.3 | -2.0 | 90% |
| 2035/36 | -25.5 | -13.1 | 8.0–10.0 | -17.5 | -3.1 | 100% |
| 2036/37 | -26.2 | -13.3 | 8.0–10.0 | -18.2 | -3.3 | 100% |

## Line by line

```
2031/32
  Cashable savings (S01, S06, S09): +1.80 to +3.35
  Housing Benefit saving, private renters (S02): +0.00 to +0.00
  Immigration, net (S10): +0.50 to +1.50
  Care block, England (surplus ring-fenced): -1.80 to +0.00
  Essentials Guarantee (planned rollout share 50%): -6.08 to -5.40
  Disability and carer protection outside rolled-out areas (C52): -0.34 to -0.17
  Wealth tax less matching cuts to income tax and NI: +0.00 to +0.00
  Housing to end temporary accommodation (C05): -1.89 to -1.89
  Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected: -1.60 to -0.90
  Dental, hospital backlog, roads (C11 to C13), after the guarantee: -2.72 to -1.33
  Earned settlement at five years (C21, C59): -1.20 to -0.59
  AI in education (C18): -0.50 to -0.20
  Childcare choice (C19): -1.50 to -0.50

2036/37
  Cashable savings (S01, S06, S09): +1.80 to +3.35
  Housing Benefit saving, private renters (S02): +0.10 to +0.50
  Immigration, net (S10): +0.50 to +1.50
  Care block, England (surplus ring-fenced): -3.25 to +0.00
  Essentials Guarantee (planned rollout share 100%): -13.75 to -12.21
  Disability and carer protection outside rolled-out areas (C52): -0.00 to -0.00
  Wealth tax less matching cuts to income tax and NI: +0.00 to +0.00
  Housing to end temporary accommodation (C05): -1.89 to -1.89
  Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected: -1.60 to -0.90
  Dental, hospital backlog, roads (C11 to C13), after the guarantee: -4.37 to -2.13
  Earned settlement at five years (C21, C59): -1.69 to -0.84
  AI in education (C18): -0.50 to -0.20
  Childcare choice (C19): -1.50 to -0.50
```

## Gated path: how far the guarantee can go

Coverage rises each year only if the central case, with audited efficiency, stays at or above zero.

| Year | Affordable guarantee coverage | Central balance with efficiency |
|---|---:|---:|
| 2027/28 | 0% | +1.2 |
| 2028/29 | 0% | -0.6 |
| 2029/30 | 0% | -0.5 |
| 2030/31 | 3% | +0.0 |
| 2031/32 | 3% | -0.6 |
| 2032/33 | 3% | -0.5 |
| 2033/34 | 5% | +0.1 |
| 2034/35 | 12% | +0.0 |
| 2035/36 | 14% | +0.1 |
| 2036/37 | 14% | -0.1 |

## What drives it

- **The Essentials Guarantee** is the largest line: about £12–14bn a year at full coverage by the mid-2030s
  in nominal terms, from a core of about £8.1bn in 2026/27 prices (see the household model below).
- **NHS and capital additions:** the protected lines C14 to C16 (£0.9–1.6bn) start in full by 2029/30;
  dental, hospital backlog and roads (C11 to C13) ramp to £2.4–4.9bn by 2035 on the planned path, but
  under C54 take only what is left after the guarantee.
- **Childcare choice and AI in education** add £0.7–2.0bn from 2028.
- **Care** stays close to balance; its surplus is ring-fenced and cannot fund other lines.
- **The wealth tax** adds nothing net, because it is matched by cuts to income tax and NI (C48).

## The household model

[`models/essentials_household_model.py`](../models/essentials_household_model.py) compares current
Universal Credit with the guarantee for ten household types, four earnings bands and with or without a
disability element, applying the 55% taper to both and protecting disability and carer amounts (C46).

| Household (share EST) | UC allowance | Essentials at shop prices | Left today | Flexible money | Better off by | Average extra cost to state |
|---|---:|---:|---:|---:|---:|---:|
| Single, 25 or over (44.0%) | £425 | £339 | £86 | £200 | £114 | £108 |
| Single, under 25 (6.0%) | £339 | £339 | £-0 | £200 | £200 | £180 |
| Couple, no children (5.0%) | £667 | £545 | £122 | £300 | £178 | £176 |
| Couple under 25, no children (0.9%) | £528 | £545 | £-17 | £300 | £317 | £306 |
| Lone parent, one child (14.0%) | £729 | £501 | £227 | £270 | £42 | £46 |
| Lone parent, two children (12.0%) | £1,033 | £664 | £369 | £424 | £55 | £61 |
| Lone parent, three+ children (6.0%) | £1,337 | £778 | £558 | £622 | £64 | £71 |
| Couple, one child (4.0%) | £971 | £708 | £263 | £350 | £87 | £94 |
| Couple, two children (5.0%) | £1,275 | £822 | £453 | £520 | £67 | £76 |
| Couple, three+ children (3.1%) | £1,579 | £960 | £618 | £695 | £77 | £88 |

Core cost: about **£8.1bn a year** for 6,927,140 households, including taper effects and the disability
and carer protection. With newly entitled households (*est.* £0.2–0.4bn), rent shortfalls (£0.5–1.0bn),
Pension Credit opt-in (£0.4–0.6bn) and running costs (£0.3–0.6bn), the full guarantee is about
**£9.5–10.7bn** in 2026/27 prices.

## Limits of these models

They use estimated household shares, earnings bands, disability shares and basket costs; they are
not a DWP microsimulation. Their value is that every assumption is visible and can be replaced with
Stat-Xplore and Family Resources Survey data, and the totals rerun.

## Guarantee first (decision C54)

Shane chose to put the Essentials Guarantee ahead of the NHS front line and capital additions. Applying
C35, which protects crisis cover, courts and the Disability Employment Guarantee (C14 to C16) from
phasing, only the dental service, hospital backlog and roads (C11 to C13) give way. The priority path
gives the guarantee its planned rollout first and funds C11 to C13 from whatever is left (central case,
1% audited efficiency).

| Year | Guarantee coverage | C11 to C13 funded | C11 to C13, £bn | Central balance |
|---|---:|---:|---:|---:|
| 2027/28 | 0% | 100% | 0.0 | +1.2 |
| 2028/29 | 5% | 21% | 0.3 | +0.0 |
| 2029/30 | 11% | 2% | 0.0 | +0.0 |
| 2030/31 | 20% | 2% | 0.0 | +0.0 |
| 2031/32 | 20% | 0% | 0.0 | -0.4 |
| 2032/33 | 22% | 2% | 0.1 | +0.0 |
| 2033/34 | 30% | 2% | 0.1 | +0.0 |
| 2034/35 | 38% | 0% | 0.0 | +0.0 |
| 2035/36 | 41% | 3% | 0.1 | +0.0 |
| 2036/37 | 41% | 0% | 0.0 | -0.2 |

- Coverage rises from about 14% (gated path) to about **41%** by the mid-2030s.
- **C11 to C13 almost stop from 2029/30.** Core NHS budgets are untouched, and C14 to C16 continue.
- 2036/37 shows a small deficit because coverage is never withdrawn once reached.

## Efficiency above 1% (decision C55)

To cover the remaining households, Shane chose higher efficiency rather than more tax: first **1.5% a
year** (C55), then **1.6%** (C56), then **1.7%** once the model was reconciled with the cost register's
tougher care figures (C57), with **2% as a stretch**. The table reruns the priority path with the audited efficiency path scaled
(each cell: guarantee coverage % / C11 to C13 funded %). The last column is the pessimistic case.

| Efficiency a year | 2030/31 | 2031/32 | 2033/34 | 2035/36 | 2036/37 | Efficiency in 2036/37, £bn | Pessimistic balance 2036/37 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.00% | 20 / 2 | 20 / 0 | 30 / 2 | 41 / 3 | 41 / 0 | 9.0 | -6.1 |
| 1.25% | 30 / 12 | 30 / 0 | 46 / 1 | 60 / 1 | 60 / 0 | 11.2 | -6.6 |
| 1.50% | 30 / 80 | 39 / 0 | 61 / 3 | 79 / 0 | 79 / 0 | 13.5 | -7.1 |
| 1.60% | 30 / 100 | 43 / 3 | 68 / 0 | 86 / 1 | 86 / 0 | 14.4 | -7.2 |
| 1.70% | 30 / 100 | 48 / 0 | 74 / 1 | 93 / 3 | 93 / 0 | 15.3 | -7.3 |
| 2.00% | 30 / 100 | 50 / 63 | 80 / 52 | 100 / 60 | 100 / 46 | 18.0 | -7.8 |

**Reading it:**
- **1.7% a year (the target)** reaches about 93% of eligible households by 2035/36 once earned
  settlement is costed in. Shane chose to keep 1.7% rather than raise it again (C60): the last 7% join
  as further audited savings are proven, under the existing gate (C53). C11 to C13 are largely deferred.
- About **1.8%** would reach everyone; **2%** reaches everyone and funds C11 to C13 at about half.
- **Pessimistic case:** every row is still about £6–8bn short in 2036/37. These are central-case
  projections, so the Green Paper proposes a **contingency reserve** and a **shortfall rule**: if audited
  efficiency falls short, new regions stop joining first, then C11 to C13 slow; households already on the
  guarantee are not removed.
- **How ambitious is this?** ONS estimates UK public service productivity grew by about 0.2% a year on
  average from 1997 to 2019, and the Treasury's Government Efficiency Framework distinguishes
  productivity gains from cash-releasing savings. 1.5–2% a year of *cash-releasing*, audited savings
  above existing plans would be well beyond the historical record, which is why savings count only once
  audited (C51) and rollout follows proof (C53).
- **Still to model:** the efficiency path is a scaled estimate, not built up from each department's
  eligible spending base; and recurring staff costs in C11 (dental) cannot really be switched off year by
  year as the model allows, so C11 should start only when it can be sustained.
