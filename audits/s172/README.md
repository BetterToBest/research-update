Housing improvement tests (plan: `prereg/2027-01-housing-improvement-levers.md`; reading: `audits/2027-01-02-housing-papers-review.md`).

Needs Python 3 with numpy and a checkout of BetterToBest/research-hub at commit `f52b2d2`, named in `HUB`.

```bash
export HUB=/path/to/research-hub
python3 check_same.py                 # the copied model equals the original with its switches off
python3 run_monthly.py                # planned rows, seeds 1-200
python3 run_monthly.py --fresh        # rows in headline_rows.json, seeds 201-400
for i in 0 1 2 3; do python3 run_monthly.py --extra $i/4 X1 X2 X3; python3 run_monthly.py --extra $i/4 X1 X2 X3 --fresh; done
python3 yearly.py                     # yearly ledger and arithmetic
python3 analyse.py                    # writes results.json
```
Add `X4` instead of `X1 X2 X3` for amendment 2. `net` in the `monthly*` and `extra*` files holds one value per simulated network.
