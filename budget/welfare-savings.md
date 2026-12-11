# Welfare and Well-being Savings

This file captures **efficiency gains and avoided costs** within the welfare system and wider well-being agenda. The emphasis is on reforms that improve outcomes while cutting churn, duplication, and hidden fiscal drag.

---

## Key mechanisms

- **Admin simplification**  
  Streamline assessment/sanctions, cut appeals overhead.  
  ↳ See: [`../welfare/welfare-and-wellbeing-reform.md`](../welfare/welfare-and-wellbeing-reform.md)

- **Stable support vs sanctions churn**  
  Evidence suggests Housing First / steady benefit models reduce crisis costs.

- **Bulk procurement & distribution**  
  Community-scale food programmes can lower cost vs emergency/crisis spend.  
  ↳ See: [`../welfare/bulk-food-procurement.md`](../welfare/bulk-food-procurement.md)

- **Loneliness/productivity impact**  
  Well-being initiatives reduce isolation → improved productivity/tax base.  
  ↳ See: [`../welfare/welfare-and-wellbeing-reform.md`](../welfare/welfare-and-wellbeing-reform.md)

- **Recovery without stigma / medical relief affordability**  
  Easier treatment access and lower-cost prescribed relief can reduce crisis spend, debt, and labour-market exit.  
  ↳ See: [`../health/vice-taxation-and-betterment.md`](../health/vice-taxation-and-betterment.md)

---

## Indicative saving categories

| Mechanism | Current cost pressure | Potential saving | Linked detail |
|---|---|---|---|
| Admin churn & appeals | DWP admin + tribunals | £0.1–£0.2bn/yr | Welfare reform chapter |
| Crisis interventions (food/energy) | LA emergency budgets | £0.05–£0.1bn/yr | Welfare + Economy |
| Sanctions churn | Higher long-term costs | £0.1–£0.2bn/yr | Welfare reform |
| Productivity drag | Employer losses | £0.2–£0.4bn/yr | Economy |
| Delayed treatment / unmanaged pain | Crisis support, instability, work loss | TBD | Welfare + Health |

---

## Verified anchor figures

- The National Audit Office (2016) found that the overall fiscal effect of benefit sanctions was unknown, and that DWP did not know whether they worked as intended.
- Loneliness costs UK employers around **£2.5bn/yr** (British Red Cross).


---

## Modelling approach

The ranges are conservative and rest on the verified anchors above:

- **Admin and appeals:** the avoided cost of the sanction-and-tribunal machinery, whose overall fiscal effect the NAO found to be unknown, replaced by simpler support.
- **Crisis interventions:** the avoided local-authority emergency spend on food and energy hardship as essentials are secured directly.
- **Loneliness:** a share of the £2.5bn productivity cost, shown as an economy-wide effect rather than a direct budget saving, to avoid double-counting with the summary.
- **Recovery and prescribed relief:** held as avoided crisis spend and reduced worklessness, shown but not yet counted pending health-system data.

The cost of the direct-provision model itself (procuring homes, food and energy for recipients) is treated separately and is the larger modelling task.

---

## The Essentials Guarantee: cost model (December 2026, rebuilt after review)

*Built for issue #29 to Shane's design (decisions C33, C36, C37): the state handles the essentials,
bought in bulk, and people keep more flexible money than they have left today. Indicative; every
figure marked *est.* is an estimate to replace with DWP household data.*

### The rule

- Rent, council tax, energy, water, food and household basics, phone and broadband are handled.
- Flexible money is **£200 a month for a single adult, £100 for a second adult and £50 per child**, and
  **never less than what the household has left today plus the bulk-buying saving**, so no household
  is worse off.
- A further 10% of the essentials' value is allowed for **adequacy**: households that under-heat or
  under-eat today get enough.

### By household type, per month (DWP 2026/27 rates and August 2026 caseload)

| Household (share of UC households with a payment) | UC allowance and child elements | Essentials at shop prices | Left today | Flexible money under the guarantee | Better off by | Extra cost to the state |
|---|---:|---:|---:|---:|---:|---:|
| Single, 25 or over (44%, *est.*) | £425 | £339 | **£86** | **£200** | £114 | £117 |
| Single, under 25 (6%, *est.*) | £339 | £339 | **£0** | **£200** | £200 | £203 |
| Couple, no children (6%, *est.*) | £667 | £543 | £124 | £300 | £176 | £181 |
| Lone parent, two children (32%, *est.*) | £1,033 | £660 | £373 | £427 | £54 | £61 |
| Couple, two children (12%, *est.*) | £1,275 | £806 | £469 | £533 | £64 | £74 |

**Official inputs.**[^ucstats][^rates] 7.2 million households were on Universal Credit in August 2026, 6.7
million of them with a payment; 44.1% of those had children; 37.6% of people on UC were in work. Average
payments were £830 for a single person with no children, £1,470 for a couple with children and £1,090
overall. 2026/27 rates: single £424.90 (25 or over) and £338.58 (under 25), couple £666.97, child element
about £304, carer amount £209.34, limited capability for work and work-related activity £217.26 (new
claims) and disabled child additions £164.79 or £514.71 a month.

**Estimates still to replace.** The split of the 55.9% without children and the 44.1% with children
between household types comes from Stat-Xplore family-type tables (shown in the bulletin's charts but not
quoted in its text), so the shares above are *est.*; food £33.63 a person a week (Defra), children at 70%
*est.*;[^food] energy £1,300 (single) and £1,700 (couple) *est.*, £2,166 (family, Ofgem typical);[^cap]
water, basics, phone and broadband *est.*; bulk discounts are *test inputs*.

**Disability and carer amounts are fully protected (decision C46).** The limited capability, carer and
disabled child amounts are paid on top as flexible money and are **never reduced by the earnings
taper**, so disabled people and carers keep them in full when they work. Out of work this changes
nothing; for those in work it is a new cost, estimated at **£0.3–0.6bn a year**. PIP stays as cash too.
Official rates also include £528.34 for couples both under 25, £351.88 for a first child born before
April 2017 and £429.80 for protected, severely disabled or terminally ill claimants; the two-child limit
ended in April 2026, so larger families must be modelled.

### Household model (December 2026)

A rerunnable model, [`models/essentials_household_model.py`](../models/essentials_household_model.py),
now replaces the five-row table above for costing. It covers ten household types (including one-child
and three-plus-child families and young couples), four earnings bands with the 55% taper applied to both
current UC and the guarantee, and households with and without a disability element, whose disability and
carer amounts are protected (C46). Its core cost is about **£8.1bn a year**, including taper effects and the
protection; with newly entitled households, rent shortfalls, Pension Credit opt-in and running costs the
full guarantee is about **£9.5–10.7bn** in 2026/27 prices. Results and the ten-year profile are in the
[ten-year budget](./ten-year-budget.md).

### National cost (earlier five-type estimate)

| Part | £bn a year |
|---|---:|
| Core guarantee: about 6.9 million households (6.7 million in Great Britain plus 227,140 in Northern Ireland, NISRA August 2026[^nisra]), weighted by household type | **8.5** |
| Rent above the housing element, covered for a suitable home (about half of private renters on UC face a shortfall, *est.* £100 a month on average) | 0.5–1.0 |
| Pension Credit households who opt in (about 30% of roughly 1.4 million, *est.*) | 0.4–0.6 |
| Running the delivery system | 0.3–0.6 |
| **Total** | **9.7–10.7** |

This replaces the earlier £7.9bn (four household types, estimated rates) and £6.8bn (one single adult
scaled up).

**Work (decision C45).** With 37.6% of people on UC in work (July 2026), the guarantee has to keep work
paying. The household amounts (£200 for a single adult and so on) are the **out-of-work level**.
Earnings above any work allowance (£427 or £710 a month for households with children or limited
capability for work; none for others) reduce the award at the normal **55% UC taper**: first the
flexible money, then as a contribution towards the essentials. The 55% rate and work allowances are
UC's; the order (flexible money first) is a new mechanism for the guarantee. So a single
adult with no work allowance keeps 45p of every £1 earned, and their £200 is fully replaced by earnings
at about £364 a month; above that their earnings keep raising their income while they start paying
towards essentials. Disability and carer amounts are never tapered (C46).

**Still to model** (a full household microsimulation is the next step):
- **Council tax** (UC does not cover it; Council Tax Reduction and its replacement by the property tax).
- **More household types**: one child, three or more children, young couples, multigenerational homes.
- **New claimants** drawn in by a more generous offer, and the treatment of sanctions, deductions and
  the benefit cap.

### Delivery: the hybrid model (decided 11 December 2026)

The government buys in bulk, but people **collect from ordinary shops and supermarkets using a credit
on a normal-looking card**, choosing from a wide range, with **home delivery** for remote, disabled and
housebound households. There is no separate "benefits shop". Energy and phone run through social
tariffs on people's existing accounts; rent and council tax are paid direct.

### Health value (not counted as cash)

Tailored ranges for diabetes, coeliac disease, kidney disease, allergies and other conditions, set
with GPs and dietitians, make the right diet the easy one. Diet-related illness costs the NHS heavily
(see [health savings](./health-savings.md)), so the benefit to people's health and to NHS demand could
be large. Under the [prevention exhibit](./prevention-exhibit.md) rules it is classed as **wider value
and avoided demand**, not cash, so it strengthens the case for the guarantee without being spent twice.
Anonymised usage data, produced lawfully without relying on consent, shows what people actually need and improves the ranges over time.

**Data (decided 11 December 2026).** Aggregated, truly anonymous demand statistics are **published
openly**, not sold, so every supplier can compete and plan (decision C44). Producing them is still
regulated processing: it needs a lawful public-task basis (consent is inappropriate where people depend
on the state for food), an Article 9 condition for health-related data, a data protection impact
assessment, suppression of small regional or specialist-diet groups so no one can be singled out, and
independent sign-off before release. Individual records, including pseudonymised ones, are never sold or
shared commercially. Nobody's support depends on taking part in any optional data collection.

### Safeguards

| Risk | Safeguard |
|---|---|
| Dignity and choice | Ordinary shops, wide range, card that looks like any other, private eligibility checks |
| Rural access | Delivery or a retail credit usable locally |
| Supplier capture | Competitive regional contracts, published prices benchmarked independently, more than one supplier per area |
| Fraud and error | Supplier claims reconciled, proportionate checks, independent audit, accessible appeals |
| Work incentives | Guarantee withdrawn gradually as earnings rise; nobody loses it all on starting work |
| Domestic abuse | Each adult gets their own flexible money; confidential alternative arrangements |
| Delivery failure | Immediate cash replacement if an essential cannot be supplied |
| What "flexible money" has to cover | Clothing, travel and personal items still come from flexible money, so the amounts are set with that in mind and reviewed yearly |

### Scoring in the cost register

Rolled out region by region (decision C49), about half of households are covered by 2031, so the 2031
cost in the register is about half of the full figure: **£4.85–5.35bn**, plus the disability and carer
protection at full national cost from the start (£0.3–0.6bn, decision C52). Further regions join only
when the cost register shows room (C53). At full coverage the guarantee costs about **£10.1–11.4bn**.

Line **C10**: about **£8.5bn a year** core, and **C10a** £1.2–2.2bn for rent shortfalls, pensioner
opt-in and running costs: **£9.7–10.7bn** in all. Confidence **medium** on rates and caseload, **low** on costs until piloted.

[^cap]: Ofgem (November 2026), *Energy price cap to rise by 26% from January 2027*. https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027
[^food]: Defra (2026), *Family Food FYE 2025*. https://www.gov.uk/government/statistics/family-food-fye-2025/family-food-fye-2025
[^fs]: ONS (2026), *Family spending in the UK: April 2024 to March 2025*. https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/bulletins/familyspendingintheuk/april2024tomarch2025
[^uc]: DWP, *Benefit and pension rates 2026 to 2027*; single 25+ standard allowance £424.90 a month as reported by Turn2us. https://www.turn2us.org.uk/about-us/news-and-media/latest-news/benefit-rate-increases-this-april-2026
[^ucstats]: DWP (2026), *Universal Credit statistics, 29 April 2013 to 13 August 2026*. https://www.gov.uk/government/statistics/universal-credit-statistics-29-april-2013-to-13-august-2026/universal-credit-quarterly-statistics-29-april-2013-to-13-august-2026
[^rates]: DWP (2026), *Benefit and pension rates 2026 to 2027*. https://www.gov.uk/government/publications/benefit-and-pension-rates-2026-to-2027/proposed-benefit-and-pension-rates-2026-to-2027
[^nisra]: NISRA (2026), *Universal Credit statistics, August 2026*: 239,450 households, 227,140 with a payment. https://datavis.nisra.gov.uk/communities/universal-credit-publication-august-2026.html
