# Cost Register: One Ledger for Every Saving, Revenue and Spending Line

*The single source the other budget files should reconcile to. Built 11 December 2026 from the
existing budget files; figures are theirs unless marked. All £bn/yr, steady state, nominal, unless
stated. Indicative throughout.*

This register exists because the budget files were written one at a time. Read together, some lines
are counted twice, some avoided costs are presented as cash, and one revenue stream is claimed by more
than one programme. Each line below has one ID, one owner file and one classification, so it can be
checked independently.

## How each line is classified

- **Type:** S = saving, R = revenue, C = new cost.
- **Nature:** *Cash* = releases money from a budget line; *Avoided* = stops future spending rising, no
  cash returned to the Treasury; *Liability* = avoids a one-off future bill; *GVA* = wider economic
  value, not public money; *Transfer* = moves existing money from one use to another (creates a gap
  elsewhere).
- **Baseline:** *New* = Foundations proposal; *Govt* = already government policy or spending.
- **Overlap key:** lines sharing a key draw on the same pound and must not be summed without netting.
- **Confidence:** H / M / L.

## The register

| ID | Line | Type | Nature | Baseline | Low | High | Overlap key | Conf. | Owner file |
|---|---|---|---|---|---:|---:|---|---|---|
| S01 | Temporary accommodation reduction (gross, before financing in C05) | S | Cash (councils and DWP) | New | 1.0 | 1.65 | HOUSING | M | [housing-savings](./housing-savings.md) |
| S02 | Housing Benefit shift from private rent to social homes (recosted Dec 2026) | S | Cash, after build lag | New | 0.1 | 0.5 | HOUSING | L | [housing-savings](./housing-savings.md) |
| S03 | Building safety, avoided remediation | S | Liability | New | 0.3 | 0.6 | – | L | [housing-savings](./housing-savings.md) |
| S04 | Poor housing, NHS demand | S | Avoided | New | 0.3 | 0.6 | NHS-DEMAND, HOUSING | L | [health-savings](./health-savings.md) |
| S05 | Diet and obesity, NHS demand | S | Avoided | New | 0.2 | 0.4 | NHS-DEMAND, FOOD | L | [health-savings](./health-savings.md) |
| S06 | Welfare admin and crisis churn | S | Cash | New | 0.2 | 0.5 | WELFARE-ADMIN, PROCURE | M | [welfare-savings](./welfare-savings.md) |
| S07 | Loneliness and isolation | S | GVA (economy-wide) | New | 0.2 | 0.4 | – | L | [welfare-savings](./welfare-savings.md) |
| S08 | Skills and NEETs | S | Mixed: direct tax/benefit plus dynamic GVA | New | 0.8 | 1.5 | SKILLS | L | [education-and-skills-savings](./education-and-skills-savings.md) |
| S09 | Government admin and duplication | S | Cash, after transition cost | New | 0.6 | 1.2 | PROCURE, WELFARE-ADMIN | L | [governance-and-admin-savings](./governance-and-admin-savings.md) |
| S10 | Immigration: faster decisions, fewer hotel nights | S | Cash, net of extra staffing | New | 1.0 | 2.0 | – | M | [immigration-savings](./immigration-savings.md) |
| S11 | Reoffending and prison churn | S | Avoided (prison places) | New | TBD | TBD | SKILLS | L | [justice-savings](./justice-savings.md) |
| S12 | Bulk food procurement | S | Cash, if delivered | New | 0.5 | 0.7 | FOOD, PROCURE | L | [consolidated-position](./consolidated-position.md) |
| S13 | Public procurement consolidation | S | Cash, if delivered | New | 0.1 | 0.3 | PROCURE | L | [governance-and-admin-savings](./governance-and-admin-savings.md) |
| R01 | ~~Vice duty earmark~~ dropped (C50): vice duties stay in general funds | R | n/a | Govt receipts | 0 | 0 | VICE | M | [health-and-care-betterment-revenue](./health-and-care-betterment-revenue.md) |
| S14 | Efficiency target, 1% a year path shown (target raised to 1.7%, 2% stretch, C55 to C57) across departments (C51), counted only once audited | S | Cash, if delivered | New | 4.0 | 6.0 | PROCURE, WELFARE-ADMIN | L | [governance-and-admin-savings](./governance-and-admin-savings.md) |
| R03 | Annual wealth tax, sliding 1% / 1.5% / 2% above £10m (C61), **funding the Essentials Guarantee** (decided 11 Dec 2026) | R | Cash, uncertain (avoidance, valuation, flight) | New | 7.4 | 13.1 | WELFARE | L | [wealth-tax](./wealth-tax.md) |
| R04 | CGT base reform: real gains only, end uplift at death, cut reliefs | R | Not yet costed | New | 0 | 0 | – | L | [tax-revenue](./tax-revenue.md) |
| R05 | Proportional property tax replacing council tax and residential SDLT | R | Neutral by design (0.71%) | New | 0 | 0 | – | M | [tax-revenue](./tax-revenue.md) |
| R06 | 1% care contribution (employees, employers above a small-employer allowance, self-employed), ring-fenced to care | R | Cash, new tax (HMRC direct effect 2028/29, UK-wide, before wage and profit knock-ons) | New | 18.8 | 19.3 | CARE | M | [adult-social-care-costs](./adult-social-care-costs.md) |
| R07 | Tax havens and tax gap package: offshore unit, published offshore gap, public ownership registers in the Overseas Territories and Crown Dependencies, country-by-country reporting (C58); scored at zero until OBR-certified, as the government's own measures already target £10bn | R | Cash, uncertain | New | 0 | 0 | – | L | [tax-and-fiscal-reform](../economy/tax-and-fiscal-reform.md) |
| R02 | BBC net new commercial income | R | Cash (BBC, not Exchequer) | New | 0.35 | 2.0 | BBC | L | [bbc-funding](./bbc-funding.md) |
| C01 | Dementia and end-of-life care guarantee | C | Recurring | New | 5.2 | 7.4 | CARE, VICE | M | [social-care-and-end-of-life-savings](./social-care-and-end-of-life-savings.md) |
| C02 | Adult social care settlement (demand, fair fees, Band 3 pay), net of govt £0.5bn, 2028/29 | C | Recurring | New | 8.2 | 8.2 | CARE | M | [adult-social-care-costs](./adult-social-care-costs.md) |
| C03 | Defence: government baseline (about £80bn by 2029); 3.5% by 2035 needs about £25bn more | C | Recurring | Govt baseline, not counted as new | 0 | 0 | – | M | [defence](../defence/defence-and-aid-resilience.md) |
| C10 | Essentials Guarantee core, DWP 2026/27 rates and August 2026 caseload (6.9m households incl. NI est.), no household worse off, adequacy allowance | C | Recurring, net of UC replaced | New | 8.5 | 8.5 | WELFARE, FOOD | M | [welfare-savings](./welfare-savings.md) |
| C10b | Disability and carer amounts protected from the earnings taper (C46) | C | Recurring | New | 0.3 | 0.6 | WELFARE | L | [welfare-savings](./welfare-savings.md) |
| C10a | Essentials Guarantee: rent shortfalls, Pension Credit opt-in and running costs | C | Recurring | New | 1.2 | 2.2 | WELFARE | L | [welfare-savings](./welfare-savings.md) |
| C17 | Student loan reform (inflation-only interest, earlier write-off) | C | Recurring (higher unrepaid share) | New | 1.0 | 2.0 | – | L | [education](../education/education-and-skills.md) |
| C18 | Education for the age of AI (teacher training, tools, learning accounts) | C | Recurring | New | 0.2 | 0.5 | – | L | [education](../education/education-and-skills.md) |
| C19 | Childcare choice, including parental care and public places where the market fails | C | Recurring | New | 0.5 | 1.5 | – | L | [childcare](../education/childcare-and-families.md) |
| C20 | SEND deficit write-off, one-off, tied to formula reform | C | One-off (not in annual totals) | New | 3.0 | 5.0 | – | L | [childcare](../education/childcare-and-families.md) |
| C21 | Earned settlement at five years (three or four on the fast track) rather than the government's ten (C59): earlier benefits plus health surcharge and visa fees no longer paid; retention gains scored at zero | C | Recurring, full from 2032/33 | New | 0.6 | 1.3 | WELFARE | H | [immigration](../immigration/immigration.md) |
| C05 | Housing build-out: net cost of homes (debt service less net rent); capital £4.8–12.1bn/yr financed; target: end TA by 2031; further homes conditional on cost-effectiveness | C | Recurring, rising | New, on top of Govt £1.5bn | 0.27 (2028) | 1.9 (2031); up to 4.3 (2037) if 30k/yr continued | HOUSING | L | [housing-savings](./housing-savings.md) |
| C06 | BBC protected-core grant | C | Recurring, replaces licence | New | 1.8 | 3.4 | BBC | L | [bbc-funding](./bbc-funding.md) |
| C08 | Restore aid towards 0.7% of GNI, **conditional on fiscal room and results**; ceiling if stepped 0.1 points a year from 2028 | C | Recurring, conditional | New | 0 | 14.6 (2031 ceiling) | ASYLUM-ODA | M | [aid-restoration](./aid-restoration.md) |
| C11 | Salaried public dental service (adult access 40% towards 60%) | C | Recurring | New | 1.0 | 2.1 | NHS | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C12 | Hospital repair backlog cleared over ten years, above baseline capital | C | Capital | New | 0.8 | 1.6 | NHS | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C13 | Local roads backlog cleared faster | C | Capital/maintenance | New | 0.6 | 1.2 | – | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C14 | Mental health crisis cover (Right Care, Right Person condition) | C | Recurring | New | 0.3 | 0.5 | NHS | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C15 | Court capacity (sitting days, judges) | C | Recurring | New | 0.3 | 0.5 | – | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C16 | Disability Employment Guarantee | C | Recurring | New | 0.3 | 0.6 | WELFARE | L | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |
| C07 | Government baseline programmes (DHSC budget, Warm Homes Plan, NPR, Sizewell C, grid): not counted as Foundations costs | C | Baseline | Govt | 0 | 0 | – | M | [nhs-and-capital-programmes](./nhs-and-capital-programmes.md) |

## What the register changes

**1. The "£3–6bn direct savings" headline was mislabelled.** The lines summed to that range (S01 to S09
gave £4.2–8.2bn before the December 2026 housing recosting and £3.7–7.35bn after it, including the dynamic skills figure; the README's quoted lines sum to about £3.2–6.4bn) mix
four different kinds of money. Split honestly, using S01 to S09:

| Nature | Lines | Low | High |
|---|---|---:|---:|
| Cash-releasing (after lags and transition costs) | S01, S02, S06, S09 | 1.9 | 3.85 |
| Avoided NHS demand (frees capacity, not cash) | S04, S05 | 0.5 | 1.0 |
| Avoided future liability | S03 | 0.3 | 0.6 |
| Wider economic value, partly fiscal | S07, S08 | 1.0 | 1.9 |
| **All lines, not a cash total** | | **3.7** | **7.35** |

Only the first row should be called *direct* or *cashable*. The headline in
[summary-of-savings](./summary-of-savings.md) is relabelled accordingly.

**2. Overlaps to net before any total.**
- PROCURE: S06, S09, S12 and S13 all assume cheaper buying and less admin. Count each pound once; until
  modelled, treat S12 and S13 as the upside of S06 and S09, not additional.
- FOOD: S05 depends on S12 and C10 being delivered. It is a consequence, not a separate source.
- HOUSING: S02 cannot arrive before C05 builds the homes; S01 and S04 share the same households.
- SKILLS: S08 and S11 share employment outcomes for the same people.

*Points 3 and 4 describe the vice earmark as it stood before decision C50 dropped it; kept as history.*

**3. The vice earmark is a transfer, not new money.** R01 diverts receipts that already fund general
spending. Unless an offset is named, ring-fencing £2.4–3.6bn creates a hole of the same size elsewhere.
The current base is about £23.9bn (OBR 2025/26 forecast as used in the existing files); the OBR's
October 2026 forecast puts 2026/27 nearer £25bn (alcohol about £13bn, tobacco about £7bn,
betting and gaming about £5bn, to verify against the detailed tables).[^obr] That forecast is not
extra money either. Falling tobacco receipts are a success, not a shortfall to correct.

**4. The vice earmark is claimed twice.** The Betterment Fund's 40/25/20/15 rule gives social care and
end-of-life dignity 25%: £0.60bn at a 10% earmark, £0.90bn at 15%. But the care costings say a 10%
earmark (£2.4bn) "could broadly fund the core dignity-and-community layer". Both cannot be true. Under
the allocation rule, the care guarantee (C01, £5.2–7.4bn net) receives at most £0.6–0.9bn from R01,
leaving **£4.3–6.8bn/yr to general taxation**, not "part-funded by the vice earmark" in any large sense.
The alternatives (give care a bigger share, or raise the earmark) are a choice for Shane and are logged
in the [decision log](../implementation/decision-log.md).

**5. Immigration is now in the net position.** S10 (£1–2bn) was mentioned in the consolidated position
but not carried into its arithmetic. It is now, with the caveat that it is net of the extra staffing
and support that produce it.

**6. Government baseline is separate.** Budget 2026 measures (the £1.5bn housing programme, Machine
Games Duty changes, property and savings tax rates) are the government's, not this framework's, and are
not counted here as Foundations savings or revenue.

## Net position, reconciled with the ten-year model (11 December 2026; 2031/32, nominal)

All annual £bn, in 2031/32 cash terms, and identical to the 2031/32 column of the
[ten-year model](./ten-year-budget.md) (`models/ten_year_budget.py`). Only money that is genuinely
available to spend is counted: ring-fenced care money stays with care, the wealth tax is counted at its
prudent low end, and lines that overlap are counted once.

| Firm lines | Low | High |
|---|---:|---:|
| Cashable savings (S01, S06, S09); S02 excluded because private renters are not rehoused by 2031 | +1.8 | +3.35 |
| Immigration (S10), net of dynamic tax; aid overlap not yet separately modelled | +0.5 | +1.5 |
| Procurement (S12, S13): counted inside the Essentials Guarantee's bulk prices, not again here | 0 | 0 |
| **Care block, England**: 1% care contribution, England share, against care costs (any surplus stays with care) | **−1.8** | **0** |
| Housing: net cost of homes to end temporary accommodation (C05) | −1.89 | −1.89 |
| Essentials Guarantee (C10, C10a) at **50% of eligible households** (C49), from the household model (£9.5–10.7bn full cost in 2026/27 prices, uprated 2.5% a year) | −6.08 | −5.40 |
| Disability and carer amounts protected (C46) for households not yet on the guarantee (C52) | −0.34 | −0.17 |
| Wealth tax (R03, C61 sliding scale), prudent low end only | +7.4 | +7.4 |
| Tax-neutral offset for the wealth tax only (C48): income tax and NI cut to match | −7.4 | −7.4 |
| Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected (C35) | −1.6 | −0.9 |
| Dental, hospital backlog, roads (C11 to C13), phased (C35), funded after the guarantee (C54) | −2.72 | −1.33 |
| Earned settlement at five years (C21, C59), 80% phased in | −1.2 | −0.59 |
| Education for the age of AI (C18) | −0.5 | −0.2 |
| Childcare choice (C19) | −1.5 | −0.5 |
| **Net additional cash available (firm lines)** | **−15.3** | **−6.1** |
| Efficiency on the 1% path (C51), *only if delivered and audited* | +4.0 | +6.0 |
| **Net position with 1% efficiency** | **−11.3** | **−0.1** |
| Efficiency at the 1.7% target (C57), *only if delivered and audited* | +6.8 | +10.2 |
| **Net position with 1.7% efficiency** | **−8.5** | **+4.1** |

**What changed in the reconciliation.** The guarantee and the protected disability and carer amounts now
come from the household model and are uprated to 2031/32 cash (the old snapshot used earlier, lower
figures); the NHS and capital additions are split into protected (C14 to C16) and deferrable (C11 to
C13) lines; and the ten-year model now uses this register's care block and the C35 phasing exactly.

**Under C54 in practice.** The table shows C11 to C13 at their planned phasing. Because the guarantee is
funded first, in the central case most of C11 to C13 is in fact deferred from about 2029/30 unless
efficiency runs well above the target (see the [ten-year budget](./ten-year-budget.md)).

**Full rollout sensitivity.** At full coverage the guarantee adds a further £5.4–6.1bn in 2031/32, so the
firm position would be about **£21bn to £11.5bn short**, or **£14.5bn to £1.5bn short** at 1.7% efficiency.
That is why further regions join only when the register shows room (decision C53).

**Efficiency overlap.** S14 shares overlap keys with S06 and S09 (admin and procurement). It counts only
savings shown to be additional to existing government plans and to S06 and S09, against a defined
departmental spending base, and does not compound unless audited each year.

The vice earmark (R01) no longer appears: vice duties stay in general funds (decision C50).

**Care block note.** By 2031 the care settlement rises to about £10–11bn and the cap and dementia
guarantee to about £5.6–8.0bn: £15.6–19.0bn in all. The 1% contribution raises about £20.5–21.0bn
UK-wide by then, of which England's share (about 84%, *est.*) is £17.2–17.6bn. With the vice earmark
dropped (C50), England's care money is £17.2–17.6bn against £15.6–19.0bn of cost: from a £1.8bn gap to a
£2.0bn surplus, which stays ring-fenced to care. The care contribution **adds** to the tax burden
(C48), taking it to about 39.1% of GDP (against the OBR forecast of 38.6% for 2031/32).

| One-off, not in the annual totals | £bn |
|---|---:|
| SEND deficit write-off (C20) | 3.0–5.0 |
| Wealth tax set-up (government) | about 0.6 |

| Conditional lines (only if the firm position allows) | Cost |
|---|---:|
| Aid steps towards 0.7% (C08) | up to −14.6 by 2031 (illustrative ceiling) |
| BBC protected-core grant once the licence ends (C06) | −1.8 to −3.4 |
| Housing beyond temporary accommodation, if cost-effective (C05) | up to −2.4 more by 2037 |
| CGT base reform (R04) | not yet costed (revenue) |
| Student loan reform (C17), gated by decision C42 | −1.0 to −2.0 |

**Reading it.** In 2031/32 the firm programme runs from **about £15bn short to about £6bn short**;
from **about £11bn short to break-even** with 1% efficiency; and from **about £8.5bn short to £4bn
spare** at the 1.7% target. Earned settlement (C21) adds £0.6–1.2bn of this. The care contribution adds to the tax burden (about 39.1% of GDP against the
OBR forecast of 38.6% for 2031/32); the wealth tax is offset by equal cuts to income tax and NI; the
Essentials Guarantee reaches about half of eligible households by 2031; and the vice earmark is dropped.
Conditional aid, a BBC grant, more housing and student loan reform still wait for a positive balance.
Still to cost: assisted dying oversight, legal aid, the northern relocation, recurring SEND reform, care
providers' reimbursement and London housing risk.

**Ten-year view.** The year-by-year profile to 2036/37 is in the [ten-year budget](./ten-year-budget.md),
which now uses exactly the lines above. See it for coverage under each efficiency rate.

## Still to do

- Year-by-year (years 1–5 and 10) profiles with lags, capital/resource split and financing.
- Replace every *est.* input with official data (DWP household mix, child elements, devolved shares).
- Replace "TBD" with modelled ranges, and record source dates for every figure.

[^obr]: OBR (October 2026), *Economic and fiscal outlook*. https://www.gov.uk/government/publications/october-2026-economic-and-fiscal-outlook/economic-and-fiscal-outlook-october-2026
