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

- **Admin and appeals:** the avoided cost of the sanction-and-tribunal machinery the NAO found costs more to run than it saves, replaced by simpler support.
- **Crisis interventions:** the avoided local-authority emergency spend on food and energy hardship as essentials are secured directly.
- **Loneliness:** a share of the £2.5bn productivity cost, shown as an economy-wide effect rather than a direct budget saving, to avoid double-counting with the summary.
- **Recovery and prescribed relief:** held as avoided crisis spend and reduced worklessness, shown but not yet counted pending health-system data.

The cost of the direct-provision model itself (procuring homes, food and energy for recipients) is treated separately and is the larger modelling task.

---

## The Essentials Guarantee: cost model (December 2026)

*Built for issue #29 and revised 11 December 2026 to Shane's design: the state handles the essentials
in bulk; people keep £200 a month of free money (single adult). Indicative; test inputs are marked.*

### A single adult on Universal Credit, per month

| | Today | Essentials Guarantee |
|---|---:|---:|
| Standard allowance | £425 | |
| Rent (example) | paid by housing element (about £400) | paid direct |
| Food and drink at home | £146 from the allowance | provided |
| Energy (typical single home, *estimate*) | £108 | provided, metered social tariff |
| Water | £40 | provided |
| Household basics (*estimate*) | £20 | provided |
| Phone and broadband (*estimate*) | £25 | provided, social tariff |
| **Free money left** | **about £86** (£425 − £339) | **£200** |

Sources: allowance £424.90 (DWP rates 2026/27),[^uc] food £33.63 a person a week (Defra Family
Food).[^food] Energy, basics and phone are estimates to replace with Ofgem and ONS data.

### What it costs the state

| Per single adult per month | £ |
|---|---:|
| Essentials at shop prices (excluding rent) | 339 |
| Bought in bulk: food 15% cheaper plus 10% logistics, energy 10% cheaper, basics 15% cheaper, social tariffs *(test inputs)* | about 311 |
| Free money | 200 |
| **Total paid out** (excluding rent) | **about 511** |
| Today's standard allowance | 425 |
| **Extra cost** | **about 86** |

Across about **6.6 million** Universal Credit households, the extra cost is roughly **£6.8bn a year**.
This scales a single-adult example to every household, so it is a rough order of magnitude; families,
couples and the self-employed need their own rows. Each £10 a month of free money is about £0.8bn a
year; at £114 a month (the bulk saving passed back with no extra free money) the guarantee is roughly
cost-neutral.

### Stopping consumption from rising without limit

- **Energy:** a metered annual allowance sized to the household and home, with use above it billed
  normally from free money.
- **Food and basics:** a weekly allowance chosen from a range, not unlimited supply.
- **Housing:** rent covered for a suitable home, not any home.
- **Protection:** tailored provision for disability, medical needs, carers and cold homes, with appeal.

### Scoring in the cost register

Line **C10**: about £6.8bn/yr at £200 a month, confidence **low** until piloted.

[^cap]: Ofgem (November 2026), *Energy price cap to rise by 26% from January 2027*. https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027
[^food]: Defra (2026), *Family Food FYE 2025*. https://www.gov.uk/government/statistics/family-food-fye-2025/family-food-fye-2025
[^fs]: ONS (2026), *Family spending in the UK: April 2024 to March 2025*. https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/bulletins/familyspendingintheuk/april2024tomarch2025
[^uc]: DWP, *Benefit and pension rates 2026 to 2027*; single 25+ standard allowance £424.90 a month as reported by Turn2us. https://www.turn2us.org.uk/about-us/news-and-media/latest-news/benefit-rate-increases-this-april-2026
