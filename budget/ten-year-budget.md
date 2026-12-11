# Ten-Year Budget, 2027/28 to 2036/37

*Built 11 December 2026 from the [cost register](./cost-register.md) and two rerunnable models in
[`models/`](../models/README.md). Nominal £bn a year. Indicative: every estimate is marked in the model
code. Positive is money available, negative is cost.*

> **Summary for the reader** (central case unless stated; coverage means eligible benefit households)
> - **On the planned path** (the Essentials Guarantee reaching all eligible households by 2035/36), the
>   programme is about **£13–23bn a year short by 2036/37**, or £3–15bn short with 1% efficiency.
> - **Guarantee first (C54):** the dental service, hospital backlog and roads (C11 to C13) are funded
>   only after the guarantee. Crisis cover, courts and the Disability Employment Guarantee (C14 to C16)
>   stay protected, as C35 requires.
> - **Efficiency target 1.6% a year (C55, C56):** the guarantee reaches **every eligible household** by
>   2035/36, with C11 to C13 about half funded in 2031/32 and 13% in 2035/36; the **2% stretch** funds
>   them in full.
> - **These are central-case projections, not assured outcomes.** In the pessimistic case every scenario
>   is still £5–7bn a year short by 2036/37, so a contingency reserve and a shortfall rule are needed.
> - **Care stays roughly self-funding** through its 1% contribution.

## Planned path

| Year | Firm lines, low | Firm lines, high | Efficiency target (if audited) | With efficiency, low | With efficiency, high | Guarantee coverage |
|---|---:|---:|---:|---:|---:|---:|
| 2027/28 | +0.0 | +0.0 | 1.0–1.5 | +1.0 | +1.5 | 0% |
| 2028/29 | -3.0 | -0.7 | 2.0–3.0 | -1.0 | +2.3 | 5% |
| 2029/30 | -6.0 | -1.8 | 3.0–4.5 | -3.0 | +2.7 | 15% |
| 2030/31 | -8.9 | -3.1 | 4.0–6.0 | -4.9 | +2.9 | 30% |
| 2031/32 | -12.3 | -5.4 | 4.0–6.0 | -8.3 | +0.6 | 50% |
| 2032/33 | -15.0 | -7.4 | 5.0–7.2 | -10.0 | -0.2 | 65% |
| 2033/34 | -17.9 | -9.4 | 6.0–8.4 | -11.9 | -1.0 | 80% |
| 2034/35 | -20.2 | -10.9 | 7.0–9.6 | -13.2 | -1.3 | 90% |
| 2035/36 | -22.6 | -12.6 | 8.0–10.0 | -14.6 | -2.6 | 100% |
| 2036/37 | -23.1 | -12.8 | 8.0–10.0 | -15.1 | -2.8 | 100% |

## Line by line

```
2031/32
  Cashable savings (S01, S06, S09): +1.80 to +3.35
  Housing Benefit saving, private renters (S02): +0.00 to +0.00
  Immigration, net (S10): +0.50 to +1.50
  Care block, England (surplus ring-fenced): -0.28 to +0.00
  Essentials Guarantee (planned rollout share 50%): -6.08 to -5.40
  Disability and carer protection outside rolled-out areas (C52): -0.34 to -0.17
  Wealth tax less matching cuts to income tax and NI: +0.00 to +0.00
  Housing to end temporary accommodation (C05): -1.89 to -1.89
  Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected: -1.60 to -0.90
  Dental, hospital backlog, roads (C11 to C13), after the guarantee: -2.45 to -1.20
  AI in education (C18): -0.50 to -0.20
  Childcare choice (C19): -1.50 to -0.50

2036/37
  Cashable savings (S01, S06, S09): +1.80 to +3.35
  Housing Benefit saving, private renters (S02): +0.10 to +0.50
  Immigration, net (S10): +0.50 to +1.50
  Care block, England (surplus ring-fenced): -1.38 to +0.00
  Essentials Guarantee (planned rollout share 100%): -13.75 to -12.21
  Disability and carer protection outside rolled-out areas (C52): -0.00 to -0.00
  Wealth tax less matching cuts to income tax and NI: +0.00 to +0.00
  Housing to end temporary accommodation (C05): -1.89 to -1.89
  Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected: -1.60 to -0.90
  Dental, hospital backlog, roads (C11 to C13), after the guarantee: -4.90 to -2.40
  AI in education (C18): -0.50 to -0.20
  Childcare choice (C19): -1.50 to -0.50
```

## Gated path: how far the guarantee can go

Coverage rises each year only if the central case, with audited efficiency, stays at or above zero.

| Year | Affordable guarantee coverage | Central balance with efficiency |
|---|---:|---:|
| 2027/28 | 0% | +1.2 |
| 2028/29 | 5% | +0.6 |
| 2029/30 | 13% | +0.0 |
| 2030/31 | 20% | +0.1 |
| 2031/32 | 20% | -0.6 |
| 2032/33 | 20% | -0.0 |
| 2033/34 | 24% | +0.0 |
| 2034/35 | 28% | +0.1 |
| 2035/36 | 29% | +0.0 |
| 2036/37 | 29% | -0.1 |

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
| 2028/29 | 5% | 100% | 0.5 | +0.6 |
| 2029/30 | 15% | 78% | 0.7 | +0.0 |
| 2030/31 | 30% | 26% | 0.4 | +0.0 |
| 2031/32 | 31% | 1% | 0.0 | +0.0 |
| 2032/33 | 39% | 4% | 0.1 | +0.0 |
| 2033/34 | 48% | 0% | 0.0 | +0.0 |
| 2034/35 | 55% | 2% | 0.1 | +0.0 |
| 2035/36 | 59% | 1% | 0.0 | +0.0 |
| 2036/37 | 59% | 0% | 0.0 | -0.2 |

- Coverage rises from about 29% (gated path) to about **59%** by the mid-2030s.
- **C11 to C13 almost stop from 2030/31.** Core NHS budgets are untouched, and C14 to C16 continue.
- 2036/37 shows a small deficit because coverage is never withdrawn once reached.

## Efficiency above 1% (decision C55)

To cover the remaining households, Shane chose higher efficiency rather than more tax: first **1.5% a
year** (C55), then **1.6%** once the corrected model showed 1.5% reached only about 96% (C56), with **2%
as a stretch**. The table reruns the priority path with the audited efficiency path scaled
(each cell: guarantee coverage % / C11 to C13 funded %). The last column is the pessimistic case.

| Efficiency a year | 2030/31 | 2031/32 | 2033/34 | 2035/36 | 2036/37 | Efficiency in 2036/37, £bn | Pessimistic balance 2036/37 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.00% | 30 / 26 | 31 / 1 | 48 / 0 | 59 / 1 | 59 / 0 | 9.0 | -4.9 |
| 1.25% | 30 / 100 | 42 / 4 | 63 / 2 | 78 / 0 | 78 / 0 | 11.2 | -5.4 |
| 1.50% | 30 / 100 | 50 / 24 | 79 / 1 | 96 / 2 | 96 / 0 | 13.5 | -5.7 |
| 1.60% | 30 / 100 | 50 / 52 | 80 / 23 | 100 / 13 | 100 / 3 | 14.4 | -5.6 |
| 1.75% | 30 / 100 | 50 / 93 | 80 / 62 | 100 / 50 | 100 / 40 | 15.8 | -6.2 |
| 2.00% | 30 / 100 | 50 / 100 | 80 / 100 | 100 / 100 | 100 / 100 | 18.0 | -7.1 |

**Reading it:**
- **1.6% a year (the target)** reaches every eligible household by 2035/36, with a little margin over
  the threshold of about 1.55%. C11 to C13 are about half funded in 2031/32 and 13% in 2035/36.
- **1.5%** would reach about 96%.
- **2% a year** funds the full guarantee and C11 to C13 in full.
- **Pessimistic case:** every row is still about £5–7bn short in 2036/37. These are central-case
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
