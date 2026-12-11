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

## Direct provision: cost envelope (December 2026)

> **Revised 11 December 2026:** provision in kind is now **voluntary opt-in**, with cash as the default,
> and everyone on benefits gets a **protected basic living and well-being allowance**. Each £10 a week
> added for about 7 million benefit households (6.58 million on Universal Credit plus other disability
> and legacy benefit households, an estimate) costs about **£3.6bn a year**; ring-fencing part of
> existing awards instead costs nothing extra but gives less. The envelope below now applies only to
> households that opt in, and the energy figure should use single-person consumption for single
> adults.

*Built for issue #29. Indicative; test inputs are marked. The question is what it costs to provide
housing, energy and food in kind, net of the cash it replaces, with a cash option for anyone who wants
it (decided 11 December 2026).*

### What the essentials cost a household now

| Essential | Typical cost | Source |
|---|---:|---|
| Energy, typical dual-fuel household, Jan–Mar 2027 cap | £2,166/yr | Ofgem[^cap] |
| Food and non-alcoholic drinks eaten at home | £33.63 per person per week, about £1,750 per person a year | Defra Family Food FYE 2025[^food] |
| Food and non-alcoholic drinks, average household | £73.70/wk, about £3,830/yr | ONS Family Spending FYE 2025[^fs] |
| Rent | see [housing savings](./housing-savings.md) | |
| Universal Credit standard allowance, single 25+, 2026/27 | £424.90/month, about £5,100/yr | DWP benefit rates[^uc] |

**The key point.** For a single adult, typical energy and food come to about £3,900 a year, roughly
three-quarters of the £5,100 standard allowance. Direct provision mostly **re-labels money the state
already pays**: it delivers part of the allowance as energy and food rather than cash. It is not free,
but it is not a new £6,000 per household either.

### Net cost per household

| Line | Per household per year |
|---|---:|
| Value of energy and food provided | about £3,900 (single) to £6,000 (family) |
| less cash allowance withdrawn in exchange | −the same amount |
| **plus** raising consumption to adequacy where households now under-heat or under-eat *(test input: 10–20% of value)* | +£400–1,200 |
| **plus** logistics, distribution and admin *(test input: 8–15% of food value; energy via supplier account, low)* | +£150–550 |
| **less** bulk procurement saving on food *(test input: 10–20%)* | −£175–750 |
| **less** crisis savings (food banks, emergency energy, admin churn; already in table above) | counted above |
| **Net cost per household taking provision** | **about £150–1,400** |

At scale, if 1 million households took provision rather than the cash option, the net cost would be
about **£0.15–1.4bn/yr**, mostly the deliberate cost of making sure people are warm and fed. Households
choosing cash cost nothing extra.

### Stopping consumption from rising without limit

Covering bills in kind invites the question: what stops use rising? The answer is the same as for any
allowance:
- **Energy:** a metered annual kWh allowance at a social tariff, sized by household and home, with
  use above it billed normally. Smart or standard meters already measure it; no new data collection.
- **Food:** a fixed weekly allowance or credit at participating suppliers, not unlimited supply.
- **Housing:** rent covered for a suitable home, not any home.
- **Protection:** adjustments for disability, medical equipment, carers and cold homes, with appeal.

### Scoring in the cost register

Line **C04**: £0.15–1.4bn/yr per million participating households, confidence **low**. Pilot first and
measure take-up, cost per household and whether the cash option is used.

[^cap]: Ofgem (November 2026), *Energy price cap to rise by 26% from January 2027*. https://www.ofgem.gov.uk/press-release/energy-price-cap-rise-26-january-2027
[^food]: Defra (2026), *Family Food FYE 2025*. https://www.gov.uk/government/statistics/family-food-fye-2025/family-food-fye-2025
[^fs]: ONS (2026), *Family spending in the UK: April 2024 to March 2025*. https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/bulletins/familyspendingintheuk/april2024tomarch2025
[^uc]: DWP, *Benefit and pension rates 2026 to 2027*; single 25+ standard allowance £424.90 a month as reported by Turn2us. https://www.turn2us.org.uk/about-us/news-and-media/latest-news/benefit-rate-increases-this-april-2026
