"""Banded wealth tax: yield by band with avoidance that rises with the rate. Annual £bn, 2020 base.

Calibration (Wealth Tax Commission, Advani, Hughson and Tarrant 2020):
  22,000 people above £10m; taxable wealth above £10m £884bn (low avoidance case before any response).
  Wealth above £10m is modelled as Pareto. Mean excess per person = £884bn / 22,000 = £40.2m,
  which for a Pareto tail implies alpha = 1 + 10 / 40.2 = 1.25.
Behaviour: the annex's three bases (£884bn, £777bn, £621bn) are already net of the response to a
  1% rate. Each band above 1% keeps a further exp(-e x (rate - 1)) of its base, with e set from the
  same evidence: 1% loses 7% (low), 17% (high) or 17% then a further 20% (high plus flight). Applying the same e at 2-3% is an
  assumption: evidence above 1% is thin, and the true response may be steeper at the very top.
Run: python3 models/wealth_tax_bands.py
"""
import math

N, T, BASE = 22_000, 10.0, 884_000.0          # people, threshold £m, excess wealth £m
ALPHA = 1 + T / (BASE / N)
CASES = {"low avoidance": (1.0, -math.log(0.93)),
         "high avoidance": (777 / 884, -math.log(0.83)),
         "high plus flight": (621 / 884, -math.log(0.83 * 0.80))}

def people_above(w):
    return N * (T / w) ** ALPHA

def wealth_above(w):
    """Total wealth of people above w, in £m (Pareto)."""
    return people_above(w) * w * ALPHA / (ALPHA - 1)

def band_base(lo, hi):
    """Wealth falling between lo and hi, summed over everyone above lo, £m."""
    def slice_from(x):   # sum over people of max(0, wealth - x)
        return wealth_above(x) - x * people_above(x)
    return slice_from(lo) - (slice_from(hi) if hi else 0.0)

SCHEDULES = {
    "Flat 1% (previous R03)": [(10, None, 1.0)],
    "Sliding to 2% (adopted, C61)":  [(10, 50, 1.0), (50, 250, 1.5), (250, None, 2.0)],
    "Sliding to 3%":  [(10, 50, 1.0), (50, 250, 1.5), (250, 1000, 2.0), (1000, None, 3.0)],
    "Sliding to 5% (tested, not proposed)": [(10, 50, 1.0), (50, 250, 2.0), (250, 1000, 3.5), (1000, None, 5.0)],
}

def run(schedule, case):
    scale, e = case
    total, rows = 0.0, []
    for lo, hi, rate in schedule:
        b = scale * band_base(lo, hi) * math.exp(-e * (rate - 1))
        y = b * rate / 100 / 1000
        total += y
        rows.append((lo, hi, rate, people_above(lo), y))
    return total, rows

if __name__ == "__main__":
    print(f"alpha = {ALPHA:.3f}; check base above £10m = £{band_base(10, None)/1000:.0f}bn")
    for lo in (10, 50, 250, 1000):
        print(f"  people above £{lo}m: {people_above(lo):,.0f}")
    for name, sch in SCHEDULES.items():
        print(f"\n{name}")
        for case, e in CASES.items():
            total, rows = run(sch, e)
            parts = ", ".join(f"{r[2]}% from £{r[0]}m: {r[4]:.1f}" for r in rows)
            print(f"  {case:17s} £{total:5.1f}bn   ({parts})")
