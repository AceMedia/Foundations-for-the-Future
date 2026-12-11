# Ten-Year Budget, 2027/28 to 2036/37

*Built 11 December 2026 from the [cost register](./cost-register.md) and two rerunnable models in
[`models/`](../models/README.md). Nominal £bn a year. Indicative: every estimate is marked in the model
code. Positive is money available, negative is cost.*

> **Summary for the reader**
> - **On the planned path** (the Essentials Guarantee reaching all households by 2035/36), the programme
>   is in deficit from 2028/29 and about **£13–23bn a year short by 2036/37**, or £3–15bn short if the
>   efficiency target is delivered.
> - **On the gated path** (decision C53: roll out only as far as the budget allows), the guarantee reaches
>   only about **27–29% of households by the mid-2030s**, because the NHS additions, childcare and AI
>   education also grow over the decade.
> - **Care stays roughly self-funding** through its 1% contribution, with a growing small gap late in the
>   decade in the pessimistic case.
> - **The choice this exposes:** to reach everyone with the guarantee, something else has to give, or the
>   efficiency target has to deliver much more than 1% a year.

## Planned path

| Year | Firm lines, low | Firm lines, high | Efficiency target (if audited) | With efficiency, low | With efficiency, high | Guarantee coverage |
|---|---:|---:|---:|---:|---:|---:|
| 2027/28 | +0.0 | +0.0 | 1.0–1.5 | +1.0 | +1.5 | 0% |
| 2028/29 | -2.4 | -0.4 | 2.0–3.0 | -0.4 | +2.6 | 5% |
| 2029/30 | -4.8 | -1.2 | 3.0–4.5 | -1.8 | +3.3 | 15% |
| 2030/31 | -7.9 | -2.5 | 4.0–6.0 | -3.9 | +3.5 | 30% |
| 2031/32 | -11.5 | -5.0 | 4.0–6.0 | -7.5 | +1.0 | 50% |
| 2032/33 | -14.4 | -7.0 | 5.0–7.2 | -9.4 | +0.2 | 65% |
| 2033/34 | -17.5 | -9.2 | 6.0–8.4 | -11.5 | -0.8 | 80% |
| 2034/35 | -20.0 | -10.8 | 7.0–9.6 | -13.0 | -1.2 | 90% |
| 2035/36 | -22.6 | -12.6 | 8.0–10.0 | -14.6 | -2.6 | 100% |
| 2036/37 | -23.1 | -12.8 | 8.0–10.0 | -15.1 | -2.8 | 100% |

## Line by line


2031/32
  Cashable savings (S01, S06, S09): +1.80 to +3.35
  Housing Benefit saving, private renters (S02): +0.00 to +0.00
  Immigration, net (S10): +0.50 to +1.50
  Care block, England (surplus ring-fenced): -0.28 to +0.00
  Essentials Guarantee (planned rollout share 50%): -6.08 to -5.40
  Disability and carer protection outside rolled-out areas (C52): -0.34 to -0.17
  Wealth tax less matching cuts to income tax and NI: +0.00 to +0.00
  Housing to end temporary accommodation (C05): -1.89 to -1.89
  NHS front line and capital additions (C11 to C16), gated: -3.25 to -1.65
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
  NHS front line and capital additions (C11 to C16), gated: -6.50 to -3.30
  AI in education (C18): -0.50 to -0.20
  Childcare choice (C19): -1.50 to -0.50


## Gated path: how far the guarantee can go

Coverage rises each year only if the central case, with audited efficiency, stays at or above zero.

| Year | Affordable guarantee coverage | Central balance with efficiency |
|---|---:|---:|
| 2027/28 | 0% | +1.2 |
| 2028/29 | 5% | +1.1 |
| 2029/30 | 15% | +0.7 |
| 2030/31 | 27% | +0.1 |
| 2031/32 | 27% | -0.7 |
| 2032/33 | 27% | -0.4 |
| 2033/34 | 27% | -0.0 |
| 2034/35 | 29% | +0.1 |
| 2035/36 | 29% | +0.0 |
| 2036/37 | 29% | -0.1 |

## What drives it

- **The Essentials Guarantee** is the largest line: about £12–14bn a year at full coverage by the mid-2030s
  in nominal terms, from a core of about £8.1bn in 2026/27 prices (see the household model below).
- **NHS and capital additions** ramp to their full £3.3–6.5bn by 2035; they are gated too, but in this
  profile they rise on schedule.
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

Shane chose to put the Essentials Guarantee ahead of the NHS front line and capital additions. The model's priority path gives the guarantee its planned rollout first, and funds the NHS additions from whatever is left (central case, audited efficiency counted).

| Year | Guarantee coverage | NHS additions funded | NHS additions, £bn | Central balance |
|---|---:|---:|---:|---:|
| 2027/28 | 0% | 100% | 0.0 | +1.2 |
| 2028/29 | 5% | 100% | 0.6 | +1.1 |
| 2029/30 | 15% | 100% | 1.2 | +0.7 |
| 2030/31 | 30% | 87% | 1.6 | +0.0 |
| 2031/32 | 42% | 3% | 0.1 | +0.0 |
| 2032/33 | 51% | 0% | 0.0 | +0.0 |
| 2033/34 | 58% | 2% | 0.1 | +0.0 |
| 2034/35 | 66% | 0% | 0.0 | +0.0 |
| 2035/36 | 69% | 2% | 0.1 | +0.0 |
| 2036/37 | 69% | 0% | 0.0 | −0.2 |

**What this means, plainly:**
- Coverage rises from 27–29% to about **69%** by the mid-2030s.
- The cost is that the **NHS additions stop almost entirely from 2031/32**. Core NHS budgets are untouched, but the extra front-line staff and capital in C11 to C16 would not happen after the first three years.
- **Even with no NHS additions, the guarantee does not reach every household.** The last 31% needs efficiency above 1% a year, more tax, or lower guarantee costs (for example from pilot evidence on bulk prices).
- 2036/37 shows a small deficit (−£0.2bn) because coverage is never taken away once reached.

This is a sharp trade-off for a chapter that also promises a stronger NHS, so the Green Paper should put it to consultation openly rather than bury it.

## Efficiency above 1% (decision C55)

To cover the last households, Shane chose higher efficiency rather than more tax. The table reruns the guarantee-first path with the audited efficiency path scaled up (each cell: guarantee coverage % / NHS additions funded %).

| Efficiency a year | 2030/31 | 2031/32 | 2033/34 | 2035/36 | 2036/37 | Efficiency in 2036/37, £bn |
|---|---:|---:|---:|---:|---:|---:|
| 1.00% | 30 / 87 | 42 / 3 | 58 / 2 | 69 / 2 | 69 / 0 | 9.0 |
| 1.25% | 30 / 100 | 50 / 18 | 74 / 1 | 88 / 0 | 88 / 0 | 11.2 |
| **1.50% (target)** | 30 / 100 | 50 / 69 | 80 / 31 | **100 / 17** | 100 / 9 | 13.5 |
| 1.75% | 30 / 100 | 50 / 100 | 80 / 80 | 100 / 63 | 100 / 55 | 15.8 |
| **2.00% (stretch)** | 30 / 100 | 50 / 100 | 80 / 100 | **100 / 100** | 100 / 100 | 18.0 |

**Reading it:**
- **1.5% a year** gets the guarantee to every household on its planned timetable (100% by 2035/36). The NHS additions survive only in part (about a sixth by 2035/36).
- **2% a year** funds both the full guarantee and the full NHS additions.
- **Critical-friend warning:** measured public service productivity has grown by well under 1% a year on average over the long run, so 1.5–2% of departmental spending is ambitious. That is why it stays gated: savings count only once audited (C51), and the guarantee expands only as they are proven (C53). If efficiency falls short, coverage falls back towards the 69% path, not into deficit.
