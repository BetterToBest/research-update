# Preregistration: a confirming test of one improved housing trust charter

Committed Jan 2, 2027 by S174, before any run of these rows. Engine: none of the Compassionism Simulation. The monthly housing model is `audits/s172/trust_engine.py`, a copy of the real estate paper's `tools/portability_sim.py` (BetterToBest/research-hub `f52b2d2`) with switches. Scripts for this test: `audits/s174/`. Runs on the session machine; no paid computing.

## Why
The plan `2027-01-housing-improvement-levers.md` found money rules that cut late payment sharply with no added public money. Its strongest rows (part of the reserve used to borrow less) were added after the first results were seen, so they suggest and do not confirm. This plan fixes one charter in advance and tests it on random draws never used before.

**What was already seen.** On seeds 1-400, close relatives of these charters (with one repair fund shared by three trusts, which this charter does not have) left 1-2% of trusts paying late with level prices and 6-21% when costs outgrew incomes at 12 months, and 0-15% at 9 months. The exact charters below have never been run, apart from a five-network speed test on seeds 1-5 whose output was not printed or read.

## The charter
Same $125,000 home, same $80,658 grant, and the same total raised for reserves ($23,575 a home, 18 months of costs) as the paper. Four rules change:
1. Reserves earn interest: 2% a year above inflation.
2. The repair fund starts with money in it.
3. Each January, repair money above 36 months of deposits goes back: first to refill the operating reserve, then to the payout fund.
4. Only 12 months of the money is kept as reserves. The other 6 reduce the loan on day one.
Sharing one repair fund across trusts and sharing surplus sooner are left out: neither added anything once the others were in place.

**How small a reserve may be.** The National Council of State Housing Agencies recommends operating reserves of "no less than four to six months of projected operating expenses plus debt service payments and annual replacement reserve payments" ([2023 summary, item 18](https://www.ncsha.org/wp-content/uploads/SUMMARY-NCSHA-Housing-Credit-Recommended-Practices_October-2023.pdf), opened). Delaware's housing authority requires six months, or four for federally subsidized projects, kept in separate accounts ([underwriting guidelines](https://www.destatehousing.com/wp-content/uploads/2024/02/nhtf-underwriting.pdf), section C, opened). A month is counted here the same way: running costs, repair deposit and loan payment. So the versions are:

| Name | Operating reserve | Repair fund at the start | Used to borrow less | Against the four-to-six-month floor |
|---|---|---|---|---|
| **C12, the main charter** | 6 months | 6 | 6 | Meets it |
| C9 | 6 months | 3 | 9 | Meets it |
| C9-thin (the Jan 2 row without the shared fund) | 3 months | 6 | 9 | Below it: reported, not proposed |
| Present rules | 18 months | 0 | 0 | Meets it; reserves earn nothing |
| Present rules with interest | 18 months | 0 | 0 | Meets it; shows how much of the gain is interest alone |

## Design
50 homes, 3 trusts, 360 months, the complete charter with a fifth vesting each year, repairs $263 a month, all as in the paper's Section 4.9. **400 networks per row, seeds 1001-1400**, the same seeds in every row. Prices: **level**, or **costs outgrow incomes** (incomes, payments and aid rise 2.2% a year, running costs and repairs 3.0%, reserve target with costs, interest 4.2%). Downturns: **none**, or **all trusts together**. That makes four settings.

- **Block 1, the charter.** Five versions above, four settings, three credit values: 7 cents with no aid; 15 cents with the paper's $55.6 a month of aid; 15 cents with no aid. 60 rows.
- **Block 2, the rental with savings.** Same homes, aid, moves, and the same reserve rules as C12, C9 and the present rules with interest. Tenants' accounts earn the same interest as the trust's funds. Rental 1 makes the paper's fixed monthly deposit ($45 a home, plus the aid at 15 cents), and its building's own surplus fund tops up its reserve. Rental 2 refills its reserve first and then puts the whole surplus in tenants' accounts. Four settings, both aid levels. 48 rows. New switch `fund_backs` (off by default): in the Jan 2 rows Rental 1 could be counted as out of reserve while its surplus fund was full, which was unfair to it.
- **Block 3, interest.** C12 at 7 cents with interest at 0, 1 and 3% above inflation, four settings. 12 rows. Also C12 plus one shared repair fund, four settings. 4 rows.
- **Block 4, payments that grow slower than incomes.** C12 at 7 cents, payments growing 0, 0.2, 0.5 and 1.0 points slower than incomes, with costs rising as fast as incomes (2.2%) or faster (3.0%), with and without downturns. 14 new rows (the 3.0% rows with no slowdown are in block 1).
- **Block 5, unmeasured factors.** C12 at 7 cents with downturns, level prices and costs outgrowing incomes, one factor at a time. Yearly departures 3, 5, 7, 13, 15, 20% (base 10); spells of missed payments x0.25, 0.5, 0.75, 1.5, 2, 3; large repairs x0.7, 0.8, 0.9, 1.1, 1.2, 1.3; running costs x0.90, 0.95, 0.98, 1.02, 1.05, 1.10; the monthly chance of filling an empty home 15, 25, 35, 75, 100% (base 50). Plus running costs $21 a month lower. 60 rows.
- **Arithmetic, no random numbers.** The payment needed after the loan is repaid (year 31 and year 45), in today's dollars and as a share of income, with costs rising 0, 0.4 and 0.8 points faster than incomes.

## Outcomes
Primary: the share of trusts that ever pay a leaver late (over 12 months) or short in 30 years. Secondary: trusts whose operating reserve runs out; vested leavers paid late or short; cash per leaver; money per home over 30 years as cash paid to leavers plus what residents hold, and what the trust holds net of residents' claims.

## Analysis
Networks are the independent units; 95% intervals as in the earlier plan. Differences are paired by seed. The main test is C12 at 7 cents, and at 15 cents with aid, in four settings: 8 cells. Everything else is secondary and is labelled so.

## Decision rules
1. **The launch mark** (at most 10% of trusts ever late or short) is *met* when the whole interval is at or below 10%, *missed* when it is wholly above, and otherwise *not settled*.
2. C12 is called **better than the present rules** at a credit value only if the paired difference is wholly below zero in all four settings. It is called **enough without extra money** only if the mark is met in all four; otherwise the settings where it is met are named one by one.
3. **Safety:** the change in the share of trusts whose operating reserve runs out is reported beside every late-payment figure. If its interval is wholly above zero in a setting, the text says that the charter trades building safety for payment on time there.
4. C12 is **better than the rental at equal risk** in a setting only if residents end with more (interval above zero), the trust holds no less, and its reserve runs out no more often, than the rental with the same rules. The reverse makes the rental better. Anything else is "neither".
5. The result **depends on interest** in a setting where the verdict of rule 1 changes at 0% above inflation.
6. **Factors, first answer:** the point where the share of late trusts crosses 10%, by straight-line reading between tested levels, and the nearest tested level whose whole interval is on the far side. **Second answer:** the paper's money test needs PTH to run about $21 a month per home cheaper than the rental. For each factor moved in the trust alone, the level at which the money per home (residents plus trust) gains as much as the $21 row does. "Not reached" is reported where no tested level gets there.
7. C9 replaces C12 as the suggested version only if it is better on late payment (paired interval below zero) in every setting and its reserve does not run out more often in any.
8. No setting is changed to reach a mark.

## Reporting
Every row goes to `audits/s174/results.json` and a table in the report. All household behaviour, repairs and downturns are assumed: results say how money rules behave, not what residents do. A new section for the real estate paper follows from the verdicts above. The paper's baseline charter (Section 2.4) is not changed; that is the owner's decision.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.
