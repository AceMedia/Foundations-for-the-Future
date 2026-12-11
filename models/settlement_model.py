"""Earned settlement costing (decision C59): five-year route with milestones, against the
government's ten-year standard route (with its own reductions). Annual £bn, 2026/27 prices.

Cost = person-years in which people are settled under C59 but would still be on a visa under the
government baseline, times what the state loses or pays per person-year:
  benefits (MAC-based: about £2,000 per worker and £4,000 per dependant over five years),
  plus an Essentials Guarantee uplift, plus the Immigration Health Surcharge and visa-extension fees
  no longer paid. Retention gains (skilled people staying because settlement is quicker) are real but
  unquantified, so scored at zero. Every input marked EST is an estimate.
Run: python3 models/settlement_model.py
"""

# (low-cost case, high-cost case)
FLOW = (150_000, 200_000)        # settlements a year excluding refugees; 199,628 in the year to June 2026 (Home Office), EST forward
DELAY = (0.6, 0.8)               # share of the extra five years the government baseline really delays, after its reductions, EST
FAIL = (0.25, 0.15)              # share who miss C59 work/English milestones and so wait longer anyway, EST
WORKER_SHARE = 0.55              # EST
BEN_WORKER, BEN_DEP = 400, 800   # benefit cost per person-year (MAC-derived: £2,000 and £4,000 over five years)
EG_UPLIFT = 0.20                 # Essentials Guarantee adds about 20% to benefit cost, EST (core cost / UC households)
IHS = 950                        # blended Immigration Health Surcharge per person-year (adults £1,035, children £776)
FEES = 300                       # visa-extension fees per person-year, averaged, EST
YEARS_TO_FULL = {2027: 0.0, 2028: 0.2, 2029: 0.4, 2030: 0.6, 2031: 0.8}   # ramp from rules in force April 2028

def per_person_year():
    ben = WORKER_SHARE * BEN_WORKER + (1 - WORKER_SHARE) * BEN_DEP
    return ben * (1 + EG_UPLIFT), IHS, FEES

def steady_state():
    b, i, f = per_person_year()
    out = []
    for k in (0, 1):
        py = FLOW[k] * 5 * DELAY[k] * (1 - FAIL[k])
        out.append((py, py * b / 1e9, py * i / 1e9, py * f / 1e9))
    return out

def cost(year):
    """Nominal-neutral cost (low, high) in £bn for a given year (2027 = 2027/28)."""
    s = steady_state(); r = YEARS_TO_FULL.get(year, 1.0)
    return tuple(r * (x[1] + x[2] + x[3]) for x in s)

if __name__ == "__main__":
    b, i, f = per_person_year()
    print(f"Per person-year: benefits incl. guarantee £{b:,.0f}, surcharge £{i:,.0f}, fees £{f:,.0f}")
    for name, (py, ben, ihs, fees) in zip(("Low", "High"), steady_state()):
        print(f"{name}: {py:,.0f} person-years; benefits £{ben:.2f}bn, surcharge £{ihs:.2f}bn, fees £{fees:.2f}bn, total £{ben+ihs+fees:.2f}bn")
    print("By year:", {y: tuple(round(c, 2) for c in cost(y)) for y in range(2027, 2037)})
