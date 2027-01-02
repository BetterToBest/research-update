# A confirming test of better money rules for the housing trust (Jan 2, 2027)

Plan, committed before any run: `prereg/2027-01-improved-housing-charter.md`. Scripts and results: `audits/s174/` (every row in `tables.md`). 198 rows, 400 simulated networks of three 50-home trusts each, on random draws not used before (seeds 1001-1400). Free, on the session machine.

## In short
- **The better money rules hold up.** With the same total public money, they cut the share of trusts that ever pay a leaver late or short from 69% to 1%, and from 84% to 3% with downturns, when payments and costs stay level. This assumes that reserves earn 2% a year above inflation.
- **They are not enough on their own if costs outgrow incomes.** The share is then about 10%, and 22% with downturns, against 99% or more under the present rules. The paper's launch mark is 10%.
- **The version to suggest keeps 9 months of costs in reserve:** 6 in the operating reserve, 3 in the repair fund. The other 9 months of the same money reduce the loan. It beat the 12-month version in every setting. Its 6-month operating reserve meets the four to six months recommended to state housing agencies.
- **The credit still does not beat a rental with savings on money.** Given the same rules and interest, neither is better in any of 48 comparisons.
- **The result leans on interest.** If reserves only keep up with inflation, the charter still meets the mark in normal times (8%) but not with downturns (21%).

The paper's baseline charter is not changed by this. That is the owner's decision.

## The charter tested
Same home, grant ($80,658) and money raised for reserves ($23,575 a home) as the paper. Four rules change: reserves earn 2% a year above inflation; the repair fund starts with money in it; repair money above 36 months of deposits goes back each January; and only part of the 18 months is kept, the rest reducing the loan.

**How small may a reserve be?** The National Council of State Housing Agencies recommends at least four to six months of running costs, loan payments and repair deposits ([2023 summary, item 18](https://www.ncsha.org/wp-content/uploads/SUMMARY-NCSHA-Housing-Credit-Recommended-Practices_October-2023.pdf)). Delaware's housing authority asks for six, or four for federally subsidized projects ([guidelines, file dated 2017 and posted in 2024, "Operating Reserve Escrow"](https://www.destatehousing.com/wp-content/uploads/2024/02/nhtf-underwriting.pdf)). Both were opened. These are rules for tax-credit and state-funded housing. A trust's own lender could ask for more. The best row of the earlier review kept only 3 months in the operating reserve, so it would not pass.

## Trusts that ever pay a leaver late or short in 30 years
95% intervals in brackets. The mark is met when the whole interval is at or below 10%.

| Rules, at 7 cents a credit and no extra money | Level prices | Level, downturns | Costs outgrow incomes | Costs outgrow incomes, downturns |
|---|---|---|---|---|
| Present rules | 69% (67-71) | 84% (82-86) | 99% (99-100) | 100% (99-100) |
| Present rules, reserves earn interest | 29% (26-31) | 49% (47-52) | 49% (47-52) | 66% (64-69) |
| New rules, 12 months kept (the main test) | 2% (1-3) | 7% (5-8) | 13% (11-15) | 26% (23-28) |
| **New rules, 9 months kept (6 operating, 3 repair)** | **1% (0-1)** | **3% (2-4)** | **10% (9-12), not settled** | **22% (19-24)** |
| New rules, 9 months kept (3 operating, 6 repair): below the floor | 1% (0-1) | 2% (1-3) | 7% (6-9) | 17% (15-19) |

| Rules, at 15 cents | Level prices | Level, downturns | Costs outgrow incomes | Costs outgrow incomes, downturns |
|---|---|---|---|---|
| Present rules, $56 a month of aid | 66% | 84% | 99% | 100% |
| New rules, 12 months kept, $56 of aid | 2% | 6% | 12% (10-13), not settled | 26% |
| **New rules, 9 months kept, $56 of aid** | **1%** | **3%** | **8% (7-10)** | **21% (19-24)** |
| New rules, 9 months kept, no aid | 12% | 30% | 47% | 66% |

"Costs outgrow incomes" means incomes and payments rise 2.2% a year and costs 3.0%.

**Verdicts under the plan's rules**
1. Both versions beat the present rules in all four settings, at both values. Neither is "enough without extra money", because the mark is missed when costs outgrow incomes and downturns strike.
2. The 9-month version replaces the 12-month one: fewer late trusts in every setting, and a reserve that runs out no more often.
3. Building safety: the reserve runs out less often than under the present rules (13% against 46% in the hardest setting). Interest is the reason. Against the present rules with interest, the smaller reserve runs out more often when costs outgrow incomes: 6% against 2%, and 13% against 8% with downturns.
4. 15 cents without aid misses the mark in every setting.
5. Sharing one repair fund across the three trusts changed nothing measurable.

**What leavers get, 7 cents** (share of vested leavers paid late or short, then average cash per leaver)
| Rules | Level prices | Level, downturns | Costs outgrow incomes | Costs outgrow incomes, downturns |
|---|---|---|---|---|
| Present rules | 49%, $3,898 | 64%, $2,621 | 82%, $853 | 86%, $542 |
| New rules, 12 months kept | 0.7%, $6,355 | 2.8%, $5,852 | 2.6%, $7,943 | 7.0%, $6,988 |
| New rules, 9 months kept | 0.3%, $6,377 | 1.3%, $5,915 | 1.9%, $8,034 | 5.6%, $7,148 |

**What interest is worth** (12-month version, 7 cents)
| Interest above inflation | Level prices | Level, downturns | Costs outgrow incomes | Costs outgrow incomes, downturns |
|---|---|---|---|---|
| 0% | 8% (6-9) | 21% | 35% | 54% |
| 1% | 4% | 12% (10-14) | 22% | 38% |
| 2% | 2% | 7% | 13% | 26% |
| 3% | 1% | 3% | 7% | 16% |

## Against a rental with savings, under the same rules
Tenants' accounts earn the same interest as the trust's funds. Two rentals bracket the choice. One makes a fixed deposit every month. The other refills its reserve first and then gives tenants everything left. Nine-month version, 7 cents, per home over 30 years:

| Setting | Residents are paid and hold: PTH | Fixed deposit | All surplus | Trust holds more (+) or less (-) than: fixed deposit | all surplus | Reserve runs out: PTH / fixed / all surplus |
|---|---|---|---|---|---|---|
| Level prices | $25,100 | $18,900 | $61,100 | -$7,600 | +$42,200 | 0% / 0% / 0% |
| Level, downturns | $24,600 | $18,500 | $52,100 | -$7,600 | +$32,500 | 0% / 1% / 0% |
| Costs outgrow incomes | $33,700 | $31,100 | $57,800 | -$5,900 | +$40,300 | 6% / 10% / 9% |
| Costs outgrow incomes, downturns | $32,000 | $30,100 | $46,000 | -$5,500 | +$26,600 | 13% / 20% / 19% |

What residents gain, the building loses, and the other way round. So the plan's rule gives "neither" in all 48 comparisons. One thing does differ: when costs outgrow incomes, the PTH building's reserve runs out less often than either rental's, because leavers wait. In good years PTH residents stop at 7 cents a credit while the trust's funds grow. The plan did not test how much more a trust could then safely pay.

## Payments after the loan is repaid
The payment that covers costs and sets aside 7 cents a credit, in today's dollars, and as a share of the median renter's income. These sums leave out chance.

| 9-month version | First year | Year 30 | Year 31, loan repaid | Year 45 |
|---|---|---|---|---|
| Costs rise with incomes | $1,344 (28%) | $1,229 (26%) | $1,099 (23%) | $1,099 (23%) |
| Costs rise 0.4 points faster | $1,349 (28%) | $1,366 (29%) | $1,240 (26%) | $1,310 (28%) |
| Costs rise 0.8 points faster | $1,353 (28%) | $1,519 (32%) | $1,399 (29%) | $1,561 (33%) |

The saving is real but smaller than it looks. By year 31, 30 years of rising incomes have already shrunk the loan payment, so repaying it takes about $130 off the needed payment. If costs rise 0.8 points faster than incomes, the saving is gone again before year 45.

## Payments that grow slower than incomes
12-month version, 7 cents. A household starts at 30% of income.

| Payments grow slower by | Share of income after 20 years | Late trusts, costs rise with incomes (with downturns) | Late trusts, costs outgrow incomes (with downturns) |
|---|---|---|---|
| 0 | 30% | 0% (0%) | 13% (26%) |
| 0.2 points a year | 29% | 0% (1%) | 34% (49%) |
| 0.5 points a year | 27% | 2% (8%) | 66% (76%) |
| 1.0 point a year | 25% | 38% (51%) | 79% (82%) |

So payments could grow half a point a year slower than incomes, and the mark would still be met, but only if costs rise no faster than incomes. The earlier review said about 1 point. That came from a ledger without bad luck, and it does not hold here.

## How far each unmeasured factor must move
12-month version, 7 cents, with downturns. Nobody has measured these for a trust. The first two columns show where the share of late trusts crosses 10%. The last shows what the trust would need, and the rental not get, to gain as much as running $21 a month per home cheaper. That is the paper's money test (25% more cash for leavers at equal public cost).

| Factor (assumed now) | Level prices: now 7%, fails if | Costs outgrow incomes: now 26%, passes if | Equal to $21 a month |
|---|---|---|---|
| Households leaving each year (10%) | above about 11.6% | about 5% or fewer | about 5% |
| New spells of missed payments | 15% more | 61% fewer | 46-51% fewer |
| Large repairs | 5% more | 16% less | 8% less |
| Running costs | 1% more | 3% less | 3% less |
| Chance an empty home is filled each month (50%) | below about 38% | not reached, even at 100% | not reached |

- **Where a tested level settles it.** The crossing points above are read between tested levels. The nearest level whose whole interval is past 10% is, at level prices: 13% leaving, 50% more missed payments, 10% more repairs, 2% more running costs, 25% chance of filling. When costs outgrow incomes it is: 3% leaving, 75% fewer missed payments, 20% less repairs, 5% less running costs, and none for filling.
- **The passes are fragile.** Running costs only 1% above budget, or repairs 5% above, would undo the result with level prices and downturns.
- **Repairs and running costs matter most.** A trust whose residents kept large repairs 8% lower than in the rental would pass the money test. Halving departures or missed payments would do about the same. Filling homes faster would not be enough.

## What was not tested
How residents behave is assumed throughout, and so are repairs, arrears and downturns. The blocks on interest, slower payments and unmeasured factors used the 12-month version, as planned; the 9-month version was a little better wherever both were run. No lender has offered these terms. Interest of 2% above inflation cannot be relied on for 30 years. The extra money needed when costs outgrow incomes was not tested again. The earlier review's exploratory rows, under a different set of rules, put it at $50-75 a month.

## Checks
- The model gives output identical to the original with its switches off (185 of 185 runs). One switch was added: a rental's own surplus fund now tops up its reserve.
- Five rows were rerun on 20 networks each and matched the stored file exactly.
- The present rules on new draws match the published figures (69% and 84% here, 66-68% and 83-84% there).
- Percentages ending in exactly one half are rounded up here. `tables.md` gives one decimal.
- An outside reading by another maker's language model checked this report against the plan and every row (`audits/s174/outside-reading.md`). It found no wrong figure beyond the rounding of halves, and no choice that favored the trust over the rental. It asked for the leavers' table, the settled levels and the interest condition in the first bullet, which were then added. It is a reading, not an economist's review. Two other models did not answer.
- One addition to the plan: the payment table also covers the 9-month version, because that became the suggested one.
