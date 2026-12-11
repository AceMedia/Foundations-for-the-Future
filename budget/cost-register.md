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
| R01 | Vice duty earmark (10–15% of existing receipts) | R | **Transfer** | Govt receipts | 2.4 | 3.6 | VICE | M | [health-and-care-betterment-revenue](./health-and-care-betterment-revenue.md) |
| R03 | Annual wealth tax, 1% above £10m, **funding the Essentials Guarantee** (decided 11 Dec 2026) | R | Cash, uncertain (avoidance, valuation, flight) | New | 6.2 | 8.8 | WELFARE | L | [wealth-tax](./wealth-tax.md) |
| R04 | CGT base reform: real gains only, end uplift at death, cut reliefs | R | Not yet costed | New | 0 | 0 | – | L | [tax-revenue](./tax-revenue.md) |
| R05 | Proportional property tax replacing council tax and residential SDLT | R | Neutral by design (0.71%) | New | 0 | 0 | – | M | [tax-revenue](./tax-revenue.md) |
| R06 | 0.75% care contribution (employees, employers above a small-employer allowance, self-employed), ring-fenced to care | R | Cash, new tax (HMRC direct effect, before wage and profit knock-ons) | New | 13.8 | 14.8 | CARE | M | [adult-social-care-costs](./adult-social-care-costs.md) |
| R02 | BBC net new commercial income | R | Cash (BBC, not Exchequer) | New | 0.35 | 2.0 | BBC | L | [bbc-funding](./bbc-funding.md) |
| C01 | Dementia and end-of-life care guarantee | C | Recurring | New | 5.2 | 7.4 | CARE, VICE | M | [social-care-and-end-of-life-savings](./social-care-and-end-of-life-savings.md) |
| C02 | Adult social care settlement (demand, fair fees, Band 3 pay), net of govt £0.5bn, 2028/29 | C | Recurring | New | 8.2 | 8.2 | CARE | M | [adult-social-care-costs](./adult-social-care-costs.md) |
| C03 | Defence: government baseline (about £80bn by 2029); 3.5% by 2035 needs about £25bn more | C | Recurring | Govt baseline, not counted as new | 0 | 0 | – | M | [defence](../defence/defence-and-aid-resilience.md) |
| C10 | Essentials Guarantee: essentials handled in bulk plus £200 a month free money (single adult basis, about 6.6m UC households) | C | Recurring, net of standard allowance replaced | New | 6.8 | 6.8 | WELFARE, FOOD | L | [welfare-savings](./welfare-savings.md) |
| C05 | Housing build-out: net cost of homes (debt service less net rent); capital £4.8–12.1bn/yr financed; target: end TA by 2031; further homes conditional on cost-effectiveness | C | Recurring, rising | New, on top of Govt £1.5bn | 0.27 (2028) | 1.9 (2031); up to 4.3 (2037) if 30k/yr continued | HOUSING | L | [housing-savings](./housing-savings.md) |
| C06 | BBC protected-core grant | C | Recurring, replaces licence | New | 1.9 | 3.5 | BBC | L | [bbc-funding](./bbc-funding.md) |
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
gave £4.2–8.2bn before the December 2026 housing recosting and £3.7–7.35bn after it, including the dynamic skills figure; the README's quoted lines sum to £3.1–6.2bn) mix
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
- FOOD: S05 depends on S12 and C04 being delivered. It is a consequence, not a separate source.
- HOUSING: S02 cannot arrive before C05 builds the homes; S01 and S04 share the same households.
- SKILLS: S08 and S11 share employment outcomes for the same people.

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

## Net position, rebuilt (11 December 2026, indicative, around 2031)

The headline is **net additional cash available to spend**, after the commitments that are firm.
Conditional commitments switch on only if that number is positive.

| Firm lines | Low | High |
|---|---:|---:|
| Cashable savings (S01, S02, S06, S09), net of the build lag | +1.9 | +3.85 |
| Immigration (S10), net of extra staffing | +1.0 | +2.0 |
| Procurement upside (S12, S13), only if not already inside S06/S09 | 0 | +1.0 |
| Care: contribution (R06) less settlement and guarantee (C01, C02), ring-fenced | −1.8 | +1.4 |
| Vice earmark (R01): receipts diverted from general funds | −3.6 | −2.4 |
| Housing: net cost of homes to end temporary accommodation (C05, 2031) | −1.9 | −1.9 |
| Essentials Guarantee (C10) at £200 a month free money | −6.8 | −6.8 |
| Wealth tax (R03), funding the Essentials Guarantee | +6.2 | +8.8 |
| NHS front line and capital additions (C11 to C16) | −6.5 | −3.3 |
| **Net additional cash available (firm lines)** | **−11.5** | **+2.6** |

| Conditional lines (only if the firm position allows) | Cost |
|---|---:|
| Aid steps towards 0.7% (C08) | up to −14.6 by 2031 |
| BBC protected-core grant once the licence ends (C06) | −1.8 to −3.4 |
| Housing beyond temporary accommodation, if cost-effective (C05) | up to −2.4 more by 2037 |
| CGT base reform (R04) | not yet costed |

**Reading it.** With the wealth tax funding the Essentials Guarantee and the NHS and capital additions
now included, the firm programme runs from a shortfall of about £11.5bn to a surplus of about £2.6bn a
year around 2031. The biggest uncertain lines are the dental service and hospital backlog (estimates),
the vice earmark moving £2.4–3.6bn from elsewhere, and where the wealth tax lands. Under the fiscal
rule the gap is closed by efficiency, phasing the larger additions (dental access, hospital backlog,
roads) and the Essentials Guarantee roll-out, before any further tax. Care is funded by its own contribution.
Under the fiscal rule (decision C24), aid steps, a BBC grant and further housing happen only from a
positive balance, and the wealth tax is used only if the firm lines cannot be met any other way. Government baseline programmes (DHSC budget, Warm Homes Plan, NPR, Sizewell C, grid) are not counted;
only Foundations additions are (see [NHS and capital programmes](./nhs-and-capital-programmes.md)).

## Still to do

- Year-by-year (years 1–5 and 10) profiles with lags, capital/resource split and financing.
- Cost C02 and C07 in their own budget files (issue #34). C04 and C05 were modelled in December 2026; S01 and S02 were recosted from that model (S02 fell from £1.0–2.0bn to £0.1–0.5bn).
- Replace "TBD" with modelled ranges, and record source dates for every figure.

[^obr]: OBR (October 2026), *Economic and fiscal outlook*. https://www.gov.uk/government/publications/october-2026-economic-and-fiscal-outlook/economic-and-fiscal-outlook-october-2026
