Confirming test of one improved housing charter (plan: `prereg/2027-01-improved-housing-charter.md`; reading: `audits/2027-01-02-improved-housing-charter.md`).

Needs Python 3 with numpy and a checkout of BetterToBest/research-hub at commit `f52b2d2`, named in `HUB`. The model is `../s172/trust_engine.py`.

```bash
export HUB=/path/to/research-hub
python3 ../s172/check_same.py   # the copied model equals the original with its switches off
python3 run.py                  # 198 rows, 400 networks each, seeds 1001-1400 (14 minutes on 4 cores) -> rows.json.gz
python3 after_loan.py           # payments before and after the loan is repaid -> after_loan.json
python3 analyse.py              # decision rules -> results.json, and tables.md with every row
```
`net` in `rows.json.gz` holds one value per simulated network. In row names, `calm` and `down` mean without and with downturns, and `level`, `same` and `outgrow` are the price settings. `C12`, `C9` and `C9-thin` are defined in the plan.
