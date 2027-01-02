# The tested money rules become the housing charter's baseline (Jan 2, 2027)

Decision D72, answered "Make them the baseline charter". This note records what was recomputed, the choices made on the way, and what got worse. It is a recomputation of a yearly calculation with no random draws, not a new study: no monthly simulation was run. The late-payment shares come from the preregistered test of the same rules (`audits/2027-01-02-improved-housing-charter.md`).

## The rules
18 months of costs are still raised on top of the grant. Nine cut the loan on day one, six open the operating reserve, three open the repair fund. The funds earn 2% a year above inflation (assumed). Repair money above three years of deposits goes back each January, first to the operating reserve, then to the payout fund.

## What changed (shared $125,000 home, $75,200 of public money in both cases)
| Figure | First rules | Baseline now |
|---|---|---|
| Loan; payment | $72,900; $495 | $61,400; $417 |
| Surplus a month | $74 | $172, with $19 of interest |
| Cash per credit from the surplus | 7 cents | 17 cents (14 with repairs at $263) |
| 15 cents in the yearly ledger | needs refinancing or $18 a month | needs neither |
| Net public cost per household-year, 15 cents | $2,011 | $1,076 |
| PTH against a rental with savings, same public cost | 3% more per leaver | 8% less |
| Operating reserve in a deep downturn | lowest $3,000 | runs out in year 8, $7,100 short |
| Cleveland: aid; homes per $10 million | $62; 64 | $20; 73 |
| Small trusts ever late or short at 15 cents, level prices, no downturns / downturns (monthly test) | 66% / 84% with $56 of aid | 1% / 3% with $56; 12% / 30% with none |

## Choices
- **The 15-cent target stays.** The smooth ledger could pay up to 30. The monthly test shows 15 is already late too often without aid, so the ceiling is reported and not used.
- **No refinancing in the base case.** The charter does not need it. It is kept as a test row.
- **Comparisons are matched on net public cost.** With no aid needed at 15 cents, the old match ("the same aid") would have let other vesting rules pay out more money. Each rule now gets the value that costs the same as the baseline.
- **Savings earn the same 2% as the trust's funds,** in the rental and in protected cents. This does not explain the move from 3% ahead to 8% behind: with no interest anywhere it is also 8% behind. The cause is the cushion. At 15 cents the trust pays out less than it collects and holds $43,200 a home in its payout fund by year 30. At 20 cents the gap is 3%, and from 24 cents the two are level (`same_cost_by_cents` in the results file).
- **With no loan, only nine months are raised** (Cleveland with a full grant).
- **Sections 4.8 and 4.9 keep their results** and are labelled as run under the first rules.
- The government paper's public shares (42%, 65%, the city table) still leave out the reserve money, as they did, and now say what that money does.

## Caught while checking
- Two searches had ranges that were too narrow for the new rules (the rental's aid stopped at -$40, the spare room at $120). Widened before any figure was used.
- A draft sentence said the payout fund exceeds the shortfall in a deep downturn. It does not ($5,100 against $7,100). Corrected before the commit.
- A draft said interest on savings caused the 8%. A check by cents per credit showed it is the cushion. Corrected before the commit.

## Where
research-hub `tools/real_estate_ledger.py` (new settings, all off by default: the first rules' output was identical before the baseline was switched), `tools/build_real_estate.py`, `data/real-estate-transformation.json`; five new cases in `tools/test_housing_charter.py`.
