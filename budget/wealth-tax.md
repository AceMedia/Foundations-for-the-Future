# Annual Wealth Tax: Revenue Model

*Budget annex to [Tax and fiscal reform](../economy/tax-and-fiscal-reform.md). Proposal (decision C61, 13 December 2026): a sliding
scale on individual net wealth above £10 million: 1% on wealth from £10m to £50m, 1.5% from £50m to
£250m and 2% above £250m. First modelled 11 December 2026 at a flat 1%. Indicative.*

> **C61 (13 December 2026): sliding scale adopted, topping out at 2%.** Prudent score **£7.4bn**
> (worst case), range £7.4–13.1bn; see the sliding-scale section below. Rates above 2% were tested and
> rejected because they raise no more, or less, once people leave. The flat 1% figures below are kept
> as the calibration base.

> **Status (11 December 2026): in use, linked to the Essentials Guarantee.** Its gross receipts (prudent
> £7.4bn under C61) are matched by equal cuts to income tax and NI (decision C48), so its **net** contribution is
> zero: it shifts tax from work to the largest fortunes rather than adding money. The Wealth
> Tax Commission itself preferred reforming existing wealth-related taxes to a permanent annual wealth
> tax; the framework states that honestly and scores only the low end until receipts are known.
>
> **Summary for the reader**
> - **Who pays:** about **22,000 individuals** (Wealth Tax Commission modelling, 2020 base).
> - **What it raises:** about **£7.8–8.8bn/yr** before any migration response, falling to about
>   **£6.2bn/yr** if a further fifth of the base leaves or is sheltered. Base case for this framework:
>   **£6–8bn/yr**, scored at the low end until two years of returns are in.
> - **What it costs to run:** about £0.6bn to set up, then only a few million a year for government;
>   about £0.7bn one-off compliance cost for taxpayers.

## The source

The Wealth Tax Commission (Advani, Hughson and Tarrant, 2020) modelled the rates needed for an annual
tax to raise £10bn at different thresholds.[^wtc] At a **£10m threshold**, a rate of **1.12%** raises
**£9.9bn** with low avoidance or **£8.7bn** with high avoidance, from **22,000 taxpayers**, with a
one-off government cost of £0.6bn and running costs of £0.003bn a year. The Commission's evidence from
countries with annual wealth taxes is that 7–17% of the base is lost to avoidance at a 1% rate.

## Scaling to 1%

| | Low avoidance | High avoidance | High avoidance plus 20% flight |
|---|---:|---:|---:|
| Taxable base above £10m implied by WTC table | £884bn | £777bn | £621bn |
| Revenue at 1% | **£8.8bn** | **£7.8bn** | **£6.2bn** |
| Ongoing admin cost to government | £0.003bn | £0.003bn | £0.003bn |

Method: base = WTC revenue ÷ 1.12%; revenue = base × 1%. The third column is this framework's own
stress test for emigration and restructuring beyond the WTC's avoidance range, prompted by the
departures that followed the 2025 non-dom changes. It is an assumption, not an estimate.

## What the figures do not include

- **Wealth growth since 2020.** The WTC base uses wealth survey data adjusted to the Rich List. Top
  wealth has probably risen in nominal terms since, which would raise the yield; it is not counted.
- **Interaction with other reforms.** Reforming the capital gains base (ending the uplift at death) and the
  proportional property tax both fall partly on the same people. Combined behavioural responses could
  shrink the base further.
- **Concentration risk.** A small number of very large fortunes supply much of the yield; a few
  departures move the total.
- **Secondary estimates.** A frequently quoted £12bn/yr for 1% above £10m is a secondary citation of
  the WTC work and is not used here.[^nesta]

## Design that protects the yield

- One register built from HMRC data; standard valuation rules for unlisted shares, land and trusts.
- Deferral with interest for illiquid assets (founders' shares, farms within the threshold).
- Few reliefs: every exemption becomes a shelter.
- An exit charge on unrealised wealth for those who leave within a set period after the tax starts.
- Announce and value on a fixed date before the start, to limit pre-emptive restructuring.

## The sliding scale (adopted, decision C61)

Modelled 13 December 2026 with [`models/wealth_tax_bands.py`](../models/wealth_tax_bands.py). Wealth above
£10m is spread across bands using a Pareto curve fitted to the WTC figures (22,000 people, £884bn), which
puts about 2,900 people above £50m, 400 above £250m and 70 above £1bn. Each band's base shrinks further
as its rate rises above 1%, using the same avoidance evidence as above.

| Schedule | Low avoidance | High avoidance | High avoidance plus flight |
|---|---:|---:|---:|
| Flat 1% above £10m (previous R03) | £8.8bn | £7.8bn | £6.2bn |
| **1% to £50m, 1.5% to £250m, 2% above (adopted, C61)** | £13.1bn | £10.7bn | £7.4bn |
| As above, plus 3% above £1bn | £15.2bn | £11.7bn | £7.4bn |
| 1%, 2%, 3.5%, then 5% above £1bn (tested only) | £20.4bn | £13.5bn | £6.8bn |

What it shows:

- **A sliding scale to 2% could add £1–4bn a year**, but half or more of the gain comes from a few
  hundred people above £250m, so the estimate is fragile.
- **Going from 2% to 3% adds nothing in the stress case.** The extra rate is offset by people leaving.
- **5% raises less than 2% in the stress case.** It is above the typical real return on large fortunes,
  so it eats into capital and makes leaving or sheltering worth the cost.
- **Under C48 the gain is not extra spending money.** Any extra yield would be matched by larger cuts to
  income tax and NI, unless that decision is changed.
- **Caveats.** The Pareto fit uses 2020 data and may put too much or too little wealth at the very top.
  Avoidance evidence above 1% is thin. Because of this, C61 is scored at the worst case only (£7.4bn), and
  the rates should be reviewed once two years of returns are in.

## Scoring in the cost register

Line **R03** (C61 sliding scale): low £7.4bn, high £13.1bn, confidence **low**, nature *cash, uncertain*. The framework
should spend no more than the low figure until two years of receipts are known.

[^wtc]: Wealth Tax Commission (December 2020), *A wealth tax for the UK: final report*, Table ES.2, citing Advani, Hughson and Tarrant (2020), *Revenue and distributional modelling for a UK wealth tax*. https://www.lse.ac.uk/asset-library/information/wealthtaxcommission-final-report.pdf
[^nesta]: Nesta, *Fiscal options: an argument against a wealth tax*. https://www.nesta.org.uk/blog/fiscal-options-an-argument-against-a-wealth-tax/
