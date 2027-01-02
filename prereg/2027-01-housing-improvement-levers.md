# Preregistration: what would make a housing trust cheaper to live in and steadier to run

Committed Jan 2, 2027 by S172, before any run of these rows. Engine: none of the Compassionism Simulation. The housing models are those of the real estate paper, pinned at BetterToBest/research-hub commit `f52b2d2` (pull request 60): `tools/real_estate_ledger.py` (yearly) and `tools/portability_sim.py` (household by household, monthly). The study scripts are in `audits/s172/`. Runs on the session machine; no paid computing.

## Why
Recent corrections made Public Trust Housing (PTH) look weaker: a credit funds 7 cents and not 40, two thirds of small trusts pay someone late, and a nonprofit rental with savings pays leavers about the same. The owner asked where the design could do better at holding housing costs down, and which factors that change the outcome are not yet measured. Reading the three papers and the code found choices that are not findings:
- money in the repair fund never comes back out, while repair shortfalls are taken from the operating reserve, which must be refilled before any leaver is paid;
- the 18-month operating reserve almost never runs out, while leavers wait for years;
- reserves of about $23,600 a home earn nothing;
- each trust meets its own large repairs, with no sharing between trusts;
- payments and costs never rise, yet the loan costs 7.2%, a rate that includes expected inflation. That treats the loan as far dearer in real terms than it would be.

## Questions
- Q1. With no added public money, how much do five changes to the money rules reduce late payment, alone and together?
- Q2. What does the trust support once dollars are treated consistently: the credit value, or instead a lower payment?
- Q3. Against a rental with savings on the same terms, does PTH gain anything when both buildings carry the same risk? Does pooling allow a smaller reserve?
- Q4. Which levers lower the monthly payment itself, and by how much?
- Q5. What does a household save over time if market rents outgrow incomes, and what happens to public cost after the loan is repaid?
- Q6. How much would each unmeasured factor have to move to change the answer?

## Design
**Model and switches.** `audits/s172/trust_engine.py` is a copy of the monthly model with added switches. With all of them off it must give output identical to the pinned original on every row tested (checked before the runs). No new random draws. 50 homes, 3 trusts, 360 months, 200 networks, seeds 1-200, repairs at $263 a month, loan $44,342, grant $80,658, the complete charter, a fifth vesting each year, 7 cents, unless a row says otherwise. Downturns: none, and all trusts together.

**Q1, five rules (full factorial, 32 cells, each with and without downturns).**
- A, two-way repair fund: each January, repair money above 36 months of deposits refills the operating reserve, and the rest goes to the payout fund.
- B, start with repair money: 6 of the 18 reserve months are put in the repair fund on day one, and the operating reserve target becomes 12 months. The same total is raised.
- C, share the refill: while the operating reserve holds at least two thirds of its target, half of any surplus goes to the payout fund.
- D, reserves earn interest: 2% a year above inflation on all three funds (10-year inflation-protected Treasuries yielded about 2.8% in December 2026).
- E, shared repair fund: the trusts in a network pool their repair funds.
"Package" means all five. Also the package and the unchanged rules at 15 cents with the aid the paper gives ($55.6 a month), and the package with $25, 50, 75 and 100 a month of extra aid at both values.

**Q2, consistent dollars.** Central case: incomes and payments rise 2.2% a year (the market's 10-year inflation expectation in December 2026, so no real income growth), running costs and repairs 3.0% (tax-credit housing, 2010-2019, Novogradac), reserve target rising with costs, reserves earning 4.2% (2% real). Swept in the yearly ledger: income growth 0, 2.2, 3.0%; cost growth minus income growth -0.5 to +1.5 points; loan rate 5.0, 6.0, 7.2%; repairs $40, 150, 263. For each: the highest value per credit that pays every leaver within 12 months for 30 years with no refinancing and no aid, in today's dollars; and, holding 7 cents, the largest yearly amount by which payments can grow more slowly than incomes. In the monthly model: 7, 10, 15, 20 and 25 cents, package, central case; 7 cents with unchanged rules, central case; and 9, 11, 13, 15 cents, package, with level dollars.

**Q3, equal risk.** Two rentals with the same homes, aid and moves. Rental 1 is the paper's: a fixed deposit into tenants' accounts, whatever the trust's year is like. Rental 2 refills the operating reserve first, as PTH does, and then puts the whole remaining surplus in tenants' accounts. Each with unchanged rules and with A, B, D and E, in level and consistent dollars. Reserve sweep: 6, 9, 12 and 18 months, for PTH and both rentals, with downturns.
Money is followed per home over 30 years as: cash paid to leavers, what current residents hold at the end, and what the trust holds net of residents' claims.

**Q4 (arithmetic, no random numbers).** The payment that carries the $125,000 home at the paper's grant of $80,658 and a 7-cent surplus: loan rate 6% and 5%; a 40-year loan; property tax exemption (running costs 25% lower, the government paper's assumption); running costs 10% lower; repairs at $150; empty homes and missed payments at 3%; interest on reserves; $10,000 more grant. One at a time, and together, with the overlap shown.

**Q5 (arithmetic).** Cleveland and the national example: market rent growing -1, 0, 0.8, 1 and 2 points faster than incomes (0.8 is the 2001-2022 record: real rents up 21%, renter incomes 2%, Harvard Joint Center). Household saving over 5, 10, 20 and 30 years in today's dollars. Public cost per household-year of a PTH home and of rent help over 30, 45 and 60 years.

**Q6 (package, 7 cents, shared downturns, one at a time).** Yearly departures 5, 7 and 15%; repairs 20% lower and higher; running costs 5 and 10% lower and 5% higher; new spells of missed payments half and double; empty homes filled half as fast and half as fast again; 200 homes a trust. Also, in the yearly ledger: the monthly saving in running costs that PTH, and not the rental, would need in order to pay leavers 25% more at equal public cost (the paper's money test).

## Outcomes
Primary: share of trusts that ever pay late or short in 30 years (the paper's launch mark is 10%), and share of trusts whose operating reserve runs out. Secondary: vested leavers paid late or short; cash per leaver; the three money lines of Q3; highest supported value; payment as a share of income.

## Analysis
Networks are the independent units; 95% intervals. Q1: each rule's Shapley share of the change, computed per network on the same seeds, and the interaction (package minus the sum of the five single changes).

## Decision rules
- A rule **helps** only if the 95% interval of its Shapley share is wholly below zero with and without downturns, and the share of trusts whose reserve runs out does not rise by more than 2 points.
- The package is **enough without extra public money** only if the whole interval for failing trusts is at or below 10%. Otherwise the paper's wording stays and the remaining aid is read off the grid.
- The unchanged rules, the package, and any row used in a headline are rerun on fresh seeds 201-400. If the fresh result falls outside the first interval, both are given and the fresh one is used.
- An overlap or synergy is claimed only if the interaction's interval excludes zero.
- PTH is called **better than the rental at equal risk** only if cash to leavers plus what residents hold is higher, with the interval above zero, while the trust holds no less and its reserve runs out no more often.
- No setting is changed to reach a mark.

## Reporting
Every row goes to `audits/s172/results.json`. All household behaviour is assumed: the results say how rules work, not what residents do. The three papers are not edited in this step; the report proposes wording.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1, Jan 2, 2027, after the rows above were read and before the rows below were run. Exploratory: these rows were chosen with the first results in hand, so they suggest and do not confirm.**
1. *Interest in tenants' accounts.* In the runs above a trust's funds earn interest (rule D) and the rentals' tenant accounts do not. That makes PTH look better than a rental for a reason that has nothing to do with pooling. Both rentals are rerun with accounts earning the same rate, rules A, B, D and E, in level and consistent dollars, with and without downturns. The decision rule for "better at equal risk" is read on these rows.
2. *Idle reserve money used to borrow less.* The reserve sweep left the share of late trusts unchanged from 18 months down to 6, so a large reserve protects the building and not the leavers. New rows hold 12 or 9 months of reserve and put the other 6 or 9 months of the same money into a smaller loan (rules A, D, E and A, B, D, E). Four more rows take $40 a month off the payment in the nine-month case; credits are left as they were, which overstates what the trust owes by about 3%.
3. *Costs that rise no faster than incomes.* The package in consistent dollars with costs rising 2.2% instead of 3.0%, at 7 and 15 cents.
Same seeds (1-200). Switches added to `audits/s172/trust_engine.py`: `acct_interest`, `paydown_months`; the identity check is repeated.

**Amendment 2, Jan 2, 2027. Exploratory.** The real estate paper says $75-100 a month more per home ($150 with downturns) meets its launch mark. Those tests hold payments and costs level. Added rows repeat its amounts ($75, 100, 150) under the unchanged rules in consistent dollars, and $25, 50 and 75 under the five changed rules. A first look at seeds 1-100 was taken before this note; the recorded rows are seeds 1-200 and 201-400.
