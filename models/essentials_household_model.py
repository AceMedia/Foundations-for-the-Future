"""Essentials Guarantee household model.

Compares, for each household type, current Universal Credit with the Essentials Guarantee
(decisions C33, C33a, C43, C45, C46, C52). Monthly figures, 2026/27 prices.

Official inputs: DWP benefit and pension rates 2026/27; DWP UC statistics August 2026;
NISRA UC statistics August 2026. Everything marked EST is an estimate to replace with
Stat-Xplore and household expenditure data. Run: python3 models/essentials_household_model.py
"""

# ---- Official 2026/27 UC rates (monthly) -------------------------------------------
SINGLE_25 = 424.90
SINGLE_U25 = 338.58
COUPLE_25 = 666.97
COUPLE_U25 = 528.34
CHILD = 303.94          # ordinary child element (two-child limit ended April 2026)
LCWRA = 217.26          # new-claim rate; 429.80 for protected/severe/terminal
CARER = 209.34
WORK_ALLOWANCE_HOUSING = 427.0   # with housing element, households with children or LCW
TAPER = 0.55

# ---- Caseload --------------------------------------------------------------------
GB_PAID = 6_700_000
NI_PAID = 227_140
HOUSEHOLDS = GB_PAID + NI_PAID

# ---- Essentials basket (monthly, shop prices) -------------------------------------
FOOD_ADULT = 33.63 * 52 / 12      # Defra Family Food FYE 2025, per person
CHILD_FOOD_FACTOR = 0.7           # EST
ENERGY = {1: 1300, 2: 1700, 3: 2166, 4: 2166, 5: 2400, 6: 2600}   # annual, by household size; EST except 2,166 (Ofgem typical)
WATER = {1: 40, 2: 45, 3: 50, 4: 50, 5: 55, 6: 60}                # EST
BASICS_PER_PERSON = 12            # EST, toiletries and cleaning
PHONE = {1: 25, 2: 35}            # EST, 40 for 3+ people

# ---- Bulk prices (test inputs) -----------------------------------------------------
FOOD_DISCOUNT, LOGISTICS = 0.15, 0.10
ENERGY_DISCOUNT, BASICS_DISCOUNT, PHONE_DISCOUNT = 0.10, 0.15, 0.20
ADEQUACY = 0.10                   # allowance so nobody under-heats or under-eats, on bulk cost

# ---- Flexible money rule -----------------------------------------------------------
def flexible_design(adults, children):
    return 200 + 100 * (adults - 1) + 50 * children

# ---- Household types: (name, adults, children, under25, share of paid households EST)
TYPES = [
    ("Single, 25 or over",        1, 0, False, 0.44),
    ("Single, under 25",          1, 0, True,  0.06),
    ("Couple, no children",       2, 0, False, 0.05),
    ("Couple under 25, no children", 2, 0, True, 0.009),
    ("Lone parent, one child",    1, 1, False, 0.14),
    ("Lone parent, two children", 1, 2, False, 0.12),
    ("Lone parent, three+ children", 1, 3, False, 0.06),
    ("Couple, one child",         2, 1, False, 0.04),
    ("Couple, two children",      2, 2, False, 0.05),
    ("Couple, three+ children",   2, 3, False, 0.031),
]

# Work and disability mix within each type (EST, consistent with 37.6% of people in work)
WORK_BANDS = [            # (share, monthly earnings above work allowance)
    (0.62, 0.0),          # not working
    (0.18, 400.0),        # low earnings
    (0.14, 900.0),        # moderate earnings
    (0.06, 1600.0),       # higher earnings, near the end of UC entitlement
]
LCWRA_SHARE = 0.25        # EST share of households with a health or disability element
CARER_SHARE = 0.05        # EST


def basket(adults, children):
    size = adults + children
    food = FOOD_ADULT * (adults + CHILD_FOOD_FACTOR * children)
    energy = ENERGY[min(size, 6)] / 12
    water = WATER[min(size, 6)]
    basics = BASICS_PER_PERSON * size + 8
    phone = PHONE.get(size, 40)
    retail = food + energy + water + basics + phone
    bulk = (food * (1 - FOOD_DISCOUNT) * (1 + LOGISTICS) + energy * (1 - ENERGY_DISCOUNT)
            + water + basics * (1 - BASICS_DISCOUNT) + phone * (1 - PHONE_DISCOUNT))
    return retail, bulk


def allowance(adults, children, under25):
    if adults == 1:
        base = SINGLE_U25 if under25 else SINGLE_25
    else:
        base = COUPLE_U25 if under25 else COUPLE_25
    return base + CHILD * children


def run(verbose=True):
    total_monthly = 0.0
    rows = []
    for name, adults, children, u25, share in TYPES:
        allow = allowance(adults, children, u25)
        retail, bulk = basket(adults, children)
        left_today = allow - retail
        saving = retail - bulk
        flex = max(flexible_design(adults, children), left_today + saving)
        guarantee_value = bulk * (1 + ADEQUACY) + flex      # what the guarantee provides out of work
        type_cost = 0.0
        for wshare, earn in WORK_BANDS:
            for dis in (False, True):
                dshare = LCWRA_SHARE if dis else 1 - LCWRA_SHARE
                extra = LCWRA if dis else 0.0
                carer = CARER * CARER_SHARE
                # current UC: whole award tapered
                cur = max(0.0, allow + extra + carer - TAPER * earn)
                # guarantee: essentials and flexible money tapered; disability and carer
                # amounts protected from the taper (C46)
                new = max(0.0, guarantee_value - TAPER * earn) + extra + carer
                type_cost += wshare * dshare * (new - cur)
        rows.append((name, share, allow, retail, left_today, flex, flex - left_today, type_cost))
        total_monthly += share * type_cost
    annual_bn = total_monthly * 12 * HOUSEHOLDS / 1e9
    if verbose:
        print("| Household (share EST) | UC allowance | Essentials at shop prices | Left today | Flexible money | Better off by | Average extra cost to state |")
        print("|---|---:|---:|---:|---:|---:|---:|")
        for name, share, allow, retail, left, flex, gain, cost in rows:
            print(f"| {name} ({share*100:.1f}%) | £{allow:,.0f} | £{retail:,.0f} | £{left:,.0f} | £{flex:,.0f} | £{gain:,.0f} | £{cost:,.0f} |")
        print(f"\nHouseholds: {HOUSEHOLDS:,}")
        print(f"Core annual cost (incl. taper effects and C46 protection): £{annual_bn:.2f}bn")
    return annual_bn


if __name__ == "__main__":
    assert abs(sum(t[4] for t in TYPES) - 1.0) < 1e-6, "type shares must sum to 1"
    run()
