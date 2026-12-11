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

### By household type, per month

| Household (share of UC caseload, *est.*) | UC allowance and child elements | Essentials at shop prices | Left today | Flexible money under the guarantee | Better off by | Extra cost to the state |
|---|---:|---:|---:|---:|---:|---:|
| Single adult (55%) | £425 | £339 | **£86** | **£200** | £114 | £117 |
| Couple, no children (5%) | £667 *est.* | £543 | £124 | £300 | £176 | £181 |
| Lone parent, two children (25%) | £1,025 *est.* | £660 | £365 | £419 | £54 | £61 |
| Couple, two children (15%) | £1,267 *est.* | £806 | £461 | £525 | £64 | £74 |

Inputs: single allowance £424.90 (DWP 2026/27);[^uc] food £33.63 a person a week (Defra), children at
70% *est.*;[^food] energy £1,300 (single), £1,700 (couple) *est.*, £2,166 (family, Ofgem typical);[^cap]
water £40–50, basics £20–40, phone and broadband £25–40 *est.*; child element about £300 a month *est.*;
couple allowance £667 *est.* Bulk prices: food 15% below retail plus 10% logistics, energy 10% below,
basics 15% below, phone and broadband 20% below on social tariffs (*test inputs*).

### National cost

Weighted across about **6.6 million** Universal Credit households, the guarantee costs about **£7.9bn a
year** more than today (up from the £6.8bn first estimated, which scaled a single adult to everyone and
left out the adequacy allowance).

What this still leaves out, to be modelled:
- **Working households** (around a third of the caseload) get less UC; their essentials are covered and
  withdrawn gradually as earnings rise, so work always pays. The net cost depends on that taper.
- **Housing shortfalls** where rent is above the housing element.
- **Pension Credit households** that opt in: at about 30% take-up of roughly 1.4 million households and
  a similar gain, roughly **£0.4–0.6bn** a year *est.*
- **Set-up and running costs** of the delivery system: *est.* £0.3–0.6bn a year once running.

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

Line **C10**: about **£7.9bn a year**, plus about £0.4–0.6bn for pensioners who opt in and £0.3–0.6bn
running costs. Confidence **low** until piloted.

[^cap]: Ofgem (November 2026), *Energy price cap to rise by 26% from January 2027*. https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027
[^food]: Defra (2026), *Family Food FYE 2025*. https://www.gov.uk/government/statistics/family-food-fye-2025/family-food-fye-2025
[^fs]: ONS (2026), *Family spending in the UK: April 2024 to March 2025*. https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/bulletins/familyspendingintheuk/april2024tomarch2025
[^uc]: DWP, *Benefit and pension rates 2026 to 2027*; single 25+ standard allowance £424.90 a month as reported by Turn2us. https://www.turn2us.org.uk/about-us/news-and-media/latest-news/benefit-rate-increases-this-april-2026
