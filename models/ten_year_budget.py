"""Ten-year budget profile, 2027/28 to 2036/37 (nominal £bn a year).

Brings together the cost register's firm lines year by year. Each line has a pessimistic (low)
and optimistic (high) path; positive numbers are money available, negative are costs.
Assumptions are stated beside each line; sources are in budget/cost-register.md.
Run: python3 models/ten_year_budget.py
"""
import importlib.util, pathlib

YEARS = list(range(2027, 2037))           # 2027 means 2027/28
INFL = 0.025                              # EST nominal growth of costs
EARN = 0.035                              # EST nominal earnings growth (care contribution base)

# Planned Essentials Guarantee coverage (gated each year on balance, decision C53)
ROLLOUT = {2027: 0.0, 2028: 0.05, 2029: 0.15, 2030: 0.30, 2031: 0.50,
           2032: 0.65, 2033: 0.80, 2034: 0.90, 2035: 1.0, 2036: 1.0}

# Share of the planned NHS additions funded each year (decision C54: the guarantee comes first)
NHS_SHARE = {}

def ramp(year, start, full_year, low, high):
    """Linear ramp from 0 in `start` to full value in `full_year`."""
    if year < start:
        return 0.0, 0.0
    f = min(1.0, (year - start + 1) / (full_year - start + 1))
    return low * f, high * f

def c11_13(year):
    """Phasing from budget/nhs-and-capital-programmes.md (C35): dental ramps from 2028 to full by 2035;
    hospital backlog spread over 15 years from 2028; roads at half pace to 2031/32, then full."""
    if year < 2028:
        return 0.0, 0.0
    d = ramp(year, 2028, 2035, 1.0, 2.1)
    h = (0.8 * 10 / 15, 1.6 * 10 / 15)
    r = (0.3, 0.6) if year <= 2031 else (0.6, 1.2)
    return d[0] + h[0] + r[0], d[1] + h[1] + r[1]

def settlement_cost(year):
    p = pathlib.Path(__file__).with_name("settlement_model.py")
    spec = importlib.util.spec_from_file_location("sm", p); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.cost(year)

def household_core():
    p = pathlib.Path(__file__).with_name("essentials_household_model.py")
    spec = importlib.util.spec_from_file_location("hm", p); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.run(verbose=False)

def lines(year, core):
    g = (1 + INFL) ** (year - 2026)
    L = {}
    L["Cashable savings (S01, S06, S09)"] = ramp(year, 2028, 2031, 1.8, 3.35)
    s02 = ramp(year, 2032, 2036, 0.1, 0.5)
    L["Housing Benefit saving, private renters (S02)"] = s02
    L["Immigration, net (S10)"] = ramp(year, 2028, 2030, 0.5, 1.5)
    # Care: England share of 1% contribution vs settlement + cap/dementia guarantee; surplus ring-fenced
    if year >= 2028:
        e = (1 + EARN) ** (year - 2028)
        # Calibrated to the cost register's 2031/32 care block: England contribution £17.2–17.6bn,
        # care costs £15.6–19.0bn (settlement plus cap and dementia guarantee)
        rev_lo, rev_hi = 15.51 * e, 15.87 * e
        c = (1.045) ** (year - 2028)                       # EST care cost growth incl. demand
        cost_lo, cost_hi = 16.65 * c, 13.67 * c
        L["Care block, England (surplus ring-fenced)"] = (min(0.0, rev_lo - cost_lo), min(0.0, rev_hi - cost_hi))
    else:
        L["Care block, England (surplus ring-fenced)"] = (0.0, 0.0)
    full_lo = (core + 0.2 + 0.5 + 0.4 + 0.3)            # core + new entrants + rent + pensioners + running
    full_hi = (core + 0.4 + 1.0 + 0.6 + 0.6)
    share = ROLLOUT[year]
    L["Essentials Guarantee (planned rollout share %.0f%%)" % (share * 100)] = (-full_hi * share * g, -full_lo * share * g)
    # C46 nationally from the start for households not yet covered by the guarantee
    L["Disability and carer protection outside rolled-out areas (C52)"] = ((-0.6 * (1 - share) * g, -0.3 * (1 - share) * g) if year >= 2028 else (0.0, 0.0))
    L["Wealth tax less matching cuts to income tax and NI"] = (0.0, 0.0)
    housing = {2027: 0.0, 2028: 0.27, 2029: 0.67, 2030: 1.21}
    h = housing.get(year, 1.89)
    L["Housing to end temporary accommodation (C05)"] = (-h, -h)
    # C14 to C16 (crisis cover, courts, Disability Employment Guarantee) are protected, not phased (C35)
    plo, phi = ramp(year, 2028, 2029, 0.9, 1.6)
    L["Crisis cover, courts, Disability Employment Guarantee (C14 to C16), protected"] = (-phi, -plo)
    # C11 to C13 (dental, hospital backlog, roads) are funded after the guarantee (C54)
    nlo, nhi = c11_13(year)
    nlo, nhi = nlo * NHS_SHARE.get(year, 1.0), nhi * NHS_SHARE.get(year, 1.0)
    L["Dental, hospital backlog, roads (C11 to C13), after the guarantee"] = (-nhi, -nlo)
    sl = settlement_cost(year)
    L["Earned settlement at five years (C21, C59)"] = (-sl[1] * g, -sl[0] * g)
    a = ramp(year, 2028, 2029, 0.2, 0.5); L["AI in education (C18)"] = (-a[1], -a[0])
    ch = ramp(year, 2028, 2030, 0.5, 1.5); L["Childcare choice (C19)"] = (-ch[1], -ch[0])
    return L

EFF = lambda y: ramp(y, 2027, 2030, 4.0, 6.0) if y <= 2031 else (min(4.0 + 1.0 * (y - 2031), 8.0), min(6.0 + 1.2 * (y - 2031), 10.0))

def main():
    core = household_core()
    print(f"Essentials Guarantee core from household model: £{core:.2f}bn (2026/27 prices)\n")
    print("| Year | Firm lines, low | Firm lines, high | Efficiency target (if audited) | With efficiency, low | With efficiency, high | Guarantee coverage |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for y in YEARS:
        L = lines(y, core)
        lo = sum(v[0] for v in L.values()); hi = sum(v[1] for v in L.values())
        e = EFF(y)
        print(f"| {y}/{str(y+1)[2:]} | {lo:+.1f} | {hi:+.1f} | {e[0]:.1f}–{e[1]:.1f} | {lo+e[0]:+.1f} | {hi+e[1]:+.1f} | {ROLLOUT[y]*100:.0f}% |")
    print("\nDetail for 2031/32 and 2036/37:")
    for y in (2031, 2036):
        print(f"\n{y}/{str(y+1)[2:]}")
        for k, v in lines(y, core).items():
            print(f"  {k}: {v[0]:+.2f} to {v[1]:+.2f}")

def gated_path(core):
    """Coverage each year limited so the central case, with audited efficiency, does not go into
    deficit (decision C53). Coverage never falls once reached."""
    out = {}; prev = 0.0
    for y in YEARS:
        best = prev
        for step in range(0, 101):
            sh = step / 100
            if sh < prev or sh > ROLLOUT[y] + 1e-9 and sh > prev:
                continue
            ROLLOUT_SAVE = ROLLOUT[y]; ROLLOUT[y] = sh
            L = lines(y, core); ROLLOUT[y] = ROLLOUT_SAVE
            central = sum((a + b) / 2 for a, b in L.values()) + sum(EFF(y)) / 2
            if central >= 0:
                best = max(best, sh)
        out[y] = best; prev = best
    return out

def print_gated(core):
    g = gated_path(core)
    print("\nGated path (central case with audited efficiency kept at or above zero):")
    print("| Year | Affordable guarantee coverage | Central balance with efficiency |")
    print("|---|---:|---:|")
    for y in YEARS:
        save = ROLLOUT[y]; ROLLOUT[y] = g[y]
        L = lines(y, core); ROLLOUT[y] = save
        c = sum((a + b) / 2 for a, b in L.values()) + sum(EFF(y)) / 2
        print(f"| {y}/{str(y+1)[2:]} | {g[y]*100:.0f}% | {c:+.1f} |")

def central(y, core):
    return sum((a + b) / 2 for a, b in lines(y, core).values()) + sum(EFF(y)) / 2

def priority_path(core):
    """Decision C54: the guarantee keeps its planned rollout and the NHS additions (C11 to C16)
    take what is left. If nothing is left, the guarantee itself slows (C53 still applies)."""
    out = {}; prev = 0.0
    for y in YEARS:
        planned = ROLLOUT[y]; best_cov, best_nhs = prev, 0.0
        for step in range(100, -1, -1):
            sh = step / 100
            if sh < prev or sh > planned:
                continue
            ROLLOUT[y] = sh; NHS_SHARE[y] = 0.0
            if central(y, core) >= 0:
                best_cov = sh
                for n in range(100, -1, -1):
                    NHS_SHARE[y] = n / 100
                    if central(y, core) >= 0:
                        best_nhs = n / 100; break
                break
        ROLLOUT[y] = best_cov; NHS_SHARE[y] = best_nhs
        out[y] = (best_cov, best_nhs, central(y, core)); prev = best_cov
    return out

def print_priority(core):
    saved = dict(ROLLOUT)
    r = priority_path(core)
    print("\nPriority path (C54: guarantee first, C11 to C13 take what is left; central case with audited efficiency):")
    print("| Year | Guarantee coverage | C11 to C13 funded | C11 to C13, £bn | Central balance |")
    print("|---|---:|---:|---:|---:|")
    for y in YEARS:
        cov, n, c = r[y]
        lo, hi = c11_13(y)
        print(f"| {y}/{str(y+1)[2:]} | {cov*100:.0f}% | {n*100:.0f}% | {n*(lo+hi)/2:.1f} | {c:+.1f} |")
    ROLLOUT.update(saved); NHS_SHARE.clear()

def print_efficiency_sensitivity(core):
    """Decision C55: efficiency above 1% a year. Scales the audited efficiency path and reruns
    the guarantee-first priority path. Shows coverage / NHS additions funded, in %."""
    base = globals()["EFF"]
    print("\nEfficiency sensitivity on the priority path (coverage % / C11 to C13 funded %):")
    print("| Efficiency a year | 2030/31 | 2031/32 | 2033/34 | 2035/36 | 2036/37 | Efficiency in 2036/37, £bn | Pessimistic balance 2036/37 |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for k in (1.0, 1.25, 1.5, 1.6, 1.7, 2.0):
        saved = dict(ROLLOUT)
        try:
            globals()["EFF"] = lambda y, k=k: (base(y)[0] * k, base(y)[1] * k)
            r = priority_path(core)            # leaves ROLLOUT / NHS_SHARE set to the path
            pess = sum(v[0] for v in lines(2036, core).values()) + EFF(2036)[0]
            eff36 = sum(EFF(2036)) / 2
        finally:
            ROLLOUT.update(saved); NHS_SHARE.clear(); globals()["EFF"] = base
        cells = " | ".join(f"{r[y][0]*100:.0f} / {r[y][1]*100:.0f}" for y in (2030, 2031, 2033, 2035, 2036))
        print(f"| {k:.2f}% | {cells} | {eff36:.1f} | {pess:+.1f} |")
    globals()["EFF"] = base

if __name__ == "__main__":
    main()
    print_gated(household_core())
    print_priority(household_core())
    print_efficiency_sensitivity(household_core())
