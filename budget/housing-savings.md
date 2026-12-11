# Housing Savings

This file collects **housing-related fiscal savings and avoided liabilities**. It links closely with the Housing and Economy sections.

---

## Key mechanisms

- **End hotel/B&B temporary accommodation** – Replace with secure social housing (Housing First).  
  ↳ See: [`../housing/housing-policy.md`](../housing/housing-policy.md)

- **Shift Housing Benefit leakage** – Move spend from PRS subsidies into bricks-and-mortar social stock.

- **Prevent safety failures** – Enforce strong standards to avoid future cladding-style bills.  
  ↳ See: [`../housing/housing-policy.md`](../housing/housing-policy.md)

- **Healthy homes → NHS savings** – Retrofit damp/cold homes to cut NHS costs.  
  ↳ See: [`../health/nhs-and-public-health.md`](../health/nhs-and-public-health.md)

---

## Indicative saving categories

| Mechanism                    | Baseline pressure          | Potential saving       | Linked detail    |
|------------------------------|----------------------------|------------------------|------------------|
| Temporary accommodation      | **£2.9 billion/yr** (LA spend, 2025/26)[^ta-cost] | £1.0–£1.65 billion/yr gross, roughly offset by financing the homes (see model below) | Housing policy   |
| HB to private landlords      | **£12.3 billion/yr** PRS housing support (GB)[^prs] | £0.1–£0.5 billion/yr *(recosted December 2026, was £1.0–2.0bn)* | Housing policy   |
| Safety failures (cladding etc.) | £5 billion+ historic bill | £0.3–£0.6 billion/yr *(avoided)* | Building standards |
| Poor housing health costs    | NHS burden *(~£1.4 billion/yr)* | £0.3–£0.6 billion/yr  | Health (see **[health-savings.md](./health-savings.md)**) |

---

## Narrative Rationale for Housing Reform

1. **Build the right homes and stop paying for hotels.**  
   Social housing and Housing First initiatives replace costly, unstable temporary accommodation with secure homes and support. Evidence shows large savings once people are stably housed instead of cycling through emergency shelters.

2. **Stop subsidising poor‑quality private rents.**  
   As new social housing comes online and private rentals are held to higher standards, reliance on Housing Benefit to prop up expensive or non‑decent rentals falls. The taxpayer stops effectively overpaying for subpar housing.

3. **Avoid the next cladding bill.**  
   Strict rules on building materials, independent inspections, and real developer liability aim to prevent another multi‑billion-pound safety crisis a decade from now. It’s cheaper to build safe than to fund massive remediation later.

4. **Healthy homes and diets save NHS money.**  
   Cold, damp, and unsafe homes drive recurring costs for the NHS (respiratory illness, injuries, mental health). Similarly, poor nutrition fuels obesity and diabetes costs. Raising housing standards, retrofitting old homes, and improving diets reduce these burdens over time.

5. **Well‑being and community pay off fiscally.**  
   Loneliness and social isolation act as an economic drag and a public health risk. Modest investments to foster community connection and personal development pay back via a healthier, more productive society – yielding higher tax receipts and lower welfare and health expenditures.

---

## Modelling approach

The ranges rest on the verified baselines above and a deliberately cautious method:

- **Temporary accommodation** *(superseded by the December 2026 model below, which uses £2.9bn for 2025/26)*: the avoided share of the £2.3bn local-authority bill as secure social housing replaces hotel and B&B placements, phased as stock comes online.
- **Housing Benefit reallocation** *(superseded by the December 2026 model below, which finds the saving much smaller)*: the largest and slowest line. Only the *growth* in the ~£30bn housing-support bill is redirected into capital, so the saving builds over a decade as public stock replaces subsidised private rent. The key uncertainty is the genuine leakage share, since rent for stock that must exist anyway is not a saving.
- **Safety failures:** an avoided future-liability share, on the principle that building safe is cheaper than remediation.
- **Poor-housing health costs:** counted in the health-savings file, not here, to avoid double-counting.

The central caveat is timing: capital outlay precedes savings by years, so this is a steady-state, not a year-one, figure. A full build-rate ramp and unit-cost model is the next refinement.

---

## Year-by-year model (December 2026)

*Built for issue #28. All figures England unless stated; indicative; test inputs are marked.*

### Inputs

| Input | Figure | Source |
|---|---:|---|
| Households in temporary accommodation, 30 June 2026 | 136,280 | MHCLG[^ta-stock] |
| Council TA spend, 2025/26 (gross) | £2.935bn | MHCLG via LGA/Shelter[^ta-cost] |
| Council TA spend, 2024/25: gross / net after subsidy and contributions | £2.842bn / £1.43bn | LGA[^ta-lga] |
| DWP Housing Benefit subsidy reimbursed for TA, 2024/25 | £0.911bn | LGA[^ta-lga] |
| Total scheme cost per new affordable home (AHP 2021–26, outside London) | £242,246 | Homes England[^tsc] |
| Average general needs social rent (PRPs, 2024/25), uprated 3% | £118.15/wk, about £6,330/yr | RSH[^rsh] |
| Housing support to private renters (2023/24, 2024/25 prices, GB) | £12.3bn | Parliamentary answer[^prs] |
| Private-renting households on housing support | about 1.9m *(estimate: 1.6m on UC Nov 2024 plus legacy HB)* | NRLA/Stat-Xplore[^prs] |
| Management, maintenance and major repairs per home (median headline social housing cost, 2025) | £5,690/yr | RSH value-for-money metrics[^vfm] |
| London: GLA grant benchmark per social rent home, 2026–36 | £220,000 (grant only) | GLA[^gla] |
| London: total scheme cost per home | about £425,000 *(estimate: grant benchmark plus borrowing against rent)* | |
| Council borrowing rate, 40-year annuity | 4.5–5.5% *(test input)* | |

### What one new social home costs and saves each year

| Per home, per year (outside London, £242k) | 4.5% | 5% | 5.5% |
|---|---:|---:|---:|
| Debt service | £13,160 | £14,120 | £15,100 |
| less net rent (rent £6,330 − running costs £5,690) | −£640 | −£640 | −£640 |
| **Net annual cost of the home** | **£12,530** | **£13,480** | **£14,460** |
| London (about £425k, rent £8,290) | £20,500 | £22,170 | £23,890 |

| If the home houses... | Public cost avoided | Net effect per home (5%, outside London) |
|---|---:|---:|
| A household now in temporary accommodation | about £18,400 (council net £1.43bn plus DWP subsidy £0.91bn over ~127,000 households), less £6,330 social rent = **£12,100** | **net cost of about £1,400** |
| A private-renting household on housing support | about £6,470 PRS support less ~£6,330 rent support for the social tenancy, so **£0–1,500** | **net cost of about £12,000–13,500** |

**The honest finding.** Using the regulator's actual running costs (£5,690 a home, not the £4,500 first
assumed), rents barely cover running costs, so almost all the debt is a public cost. Homes that end
temporary accommodation come **close to paying for themselves** (a net cost of about £1,400 a home a
year outside London); homes for private renters on housing support cost about £12,000–13,500 a year
each. In London the build cost is far higher, so a London home costs about £22,000 a year; it only
breaks even for temporary accommodation if London's temporary accommodation costs are well above the
national average, which they probably are but which this model has not yet measured. The earlier
£1.0–2.0bn/yr "leakage" saving remains recosted at **£0.1–0.5bn/yr**. The case for the wider programme
rests on security, standards, health, a public asset worth more than its debt, and rents that exceed
costs once loans are repaid, not on benefit savings.

Some households in temporary accommodation will always need a short stay, so not every place can be
ended.

### Ten-year profile at the chosen target (5% borrowing)

Target decided by Shane on 11 December 2026 and revised the same day: **end temporary
accommodation first (about 140,000 homes by 2031); further building only where cost-effective, cheapest
routes first** (buying and refurbishing empty homes before new build). The years after 2031 below show
the cost **if** 30,000 new-build homes a year continued; that is a ceiling, not a target. The
temporary accommodation count is a snapshot: new homelessness and turnover mean the stock needed to end
it will be larger than 140,000 over time.

| Year | New homes | Cumulative | Capital (£bn, financed) | Net cost of homes (£bn) | Savings (£bn) | Net revenue position (£bn) |
|---|---:|---:|---:|---:|---:|---:|
| 2028 | 20,000 | 20,000 | 4.8 | 0.27 | 0.24 | 0.0 |
| 2029 | 30,000 | 50,000 | 7.3 | 0.67 | 0.61 | −0.1 |
| 2030 | 40,000 | 90,000 | 9.7 | 1.21 | 1.09 | −0.1 |
| 2031 | 50,000 | 140,000 | 12.1 | 1.89 | 1.65 | −0.2 |
| 2032 | 30,000 | 170,000 | 7.3 | 2.29 | 1.68 | −0.6 |
| 2033 | 30,000 | 200,000 | 7.3 | 2.70 | 1.71 | −1.0 |
| 2034 | 30,000 | 230,000 | 7.3 | 3.10 | 1.74 | −1.4 |
| 2035 | 30,000 | 260,000 | 7.3 | 3.50 | 1.77 | −1.7 |
| 2036 | 30,000 | 290,000 | 7.3 | 3.91 | 1.80 | −2.1 |
| 2037 | 30,000 | 320,000 | 7.3 | 4.31 | 1.83 | −2.5 |

All at the outside-London cost; London homes would add to the net cost. Savings assume £12,100 per TA household and £1,000 per private renter rehoused.  Overlaps: NHS savings from better homes are in [health savings](./health-savings.md),
not here; the government's own £1.5bn programme is baseline and excluded.

## References

[^ta-cost]: Shelter (2025), *Bill for homeless accommodation soars by 25% hitting £2.8bn*, from MHCLG local authority revenue outturn: £2.842bn in 2024/25, with £2.935bn reported for 2025/26 (£2.29bn in 2023/24). https://england.shelter.org.uk/media/press_release/bill_for_homeless_accommodation_soars_by_25_hitting_28_bn_
[^ta-stock]: MHCLG (2026), *Statutory homelessness in England: April to June 2026*. https://www.gov.uk/government/statistics/statutory-homelessness-in-england-april-to-june-2026/statutory-homelessness-in-england-april-to-june-2026
[^ta-lga]: Local Government Association, *Temporary accommodation costs to councils: LGA response*. https://www.local.gov.uk/about/news/temporary-accommodation-costs-councils-lga-response
[^tsc]: Homes England (2025), *2021 to 2026 Affordable Homes Programme summary to end of March 2025*, Table 3. https://www.gov.uk/government/publications/affordable-homes-programme-2021-to-2026-summary-to-end-of-march-2025/2021-to-2026-affordable-homes-programme-summary-to-end-of-march-2025
[^rsh]: Regulator of Social Housing, *Private registered provider social housing stock and rents in England 2024 to 2025*. https://www.gov.uk/government/statistics/private-registered-provider-social-housing-stock-and-rents-in-england-2024-to-2025/private-registered-providers-stock-and-rents-in-england-summary-key-facts
[^prs]: UK Parliament written answer: private rented sector housing support £12.3bn in 2023/24 (2024/25 prices), £3.9bn Housing Benefit and £8.4bn UC housing element. https://parallelparliament.co.uk/question/60301/housing-benefit Caseload: NRLA (2025), citing DWP Stat-Xplore. https://www.nrla.org.uk/news/half-of-private-renters-reliant-on-benefits-face-rent-shortfall-news
[^vfm]: Regulator of Social Housing (March 2026), *Value for money metrics and reporting 2025*. https://www.gov.uk/government/publications/value-for-money-metrics-and-reporting-2025
[^gla]: Greater London Authority, *Affordable Housing Monitor* and 2026–36 programme funding guidance. https://www.london.gov.uk/sites/default/files/2026-01/1764%20-%20Housing%20Committee%20-%20Affordable%20Housing%20Report%20FINAL.pdf
