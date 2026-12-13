# Models

Two small, readable Python models behind the budget annexes. No dependencies; run with `python3`.

| Model | What it does | Used in |
|---|---|---|
| [`essentials_household_model.py`](./essentials_household_model.py) | Compares current Universal Credit with the Essentials Guarantee for ten household types, four earnings bands and disability status, with the 55% taper and protected disability and carer amounts | [welfare savings](../budget/welfare-savings.md), [ten-year budget](../budget/ten-year-budget.md) |
| [`ten_year_budget.py`](./ten_year_budget.py) | Profiles the cost register's firm lines from 2027/28 to 2036/37, on the planned rollout path and on a gated path that stays within budget | [ten-year budget](../budget/ten-year-budget.md) |

Every estimate is marked `EST` in the code. Official inputs are DWP 2026/27 benefit rates, DWP and NISRA
Universal Credit statistics (August 2026), Defra Family Food and Ofgem.

- `settlement_model.py`: earned settlement (C59) against the government's ten-year route; feeds line C21 and the ten-year budget.
- `wealth_tax_bands.py`: banded wealth tax option (not adopted) with avoidance rising by rate; illustrative alongside line R03.
