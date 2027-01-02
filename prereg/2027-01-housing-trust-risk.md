# Preregistration: why small housing trusts pay late, and what it takes to fix it

Committed Jan 2, 2027 by S137, before any run of these rows. Engine: none of the Compassionism Simulation. Scripts: `tools/portability_sim.py` (extended by switches; with all of them off it must reproduce `data/portability-sim.json` exactly) and `tools/trust_risk_sim.py` in BetterToBest/research-hub. It follows `2027-01-housing-portability.md`, whose rows stay as published.

## Why
A further outside review asked for four things: a matched comparison of the yearly and monthly models, the complete charter in the monthly model, gradual vesting under shocks that hit several trusts together, and a rental network with the same moving rights.

## Questions
- Q1. With the same financing and smooth flows, do the yearly and monthly models agree? Which random part then causes late payment?
- Q2. What does the complete charter change: forced moves and deaths that vest at once, hardship draws, and returning residents whose credits revive?
- Q3. Does vesting a fifth each year make payment less reliable than the five-year wait?
- Q4. What do downturns do when they strike all trusts together, or each alone?
- Q5. What extra monthly support meets the launch mark (no more than 10% of trusts ever pay late or short in 30 years)?
- Q6. What does a rental network with protected savings, the same homes, aid and moving rights deliver?

## Design
50 homes a trust, 360 months, 200 networks, seeds 1-200, repairs at $263 a month, loan $44,342, no refinancing. Three trusts, except Q1, which uses one trust and no moves.
- **Q1, in order:** the yearly ledger; a monthly ledger with smooth flows; then the household model with random departures only; then adding, one after another, empty homes, missed payments, lumpy repairs, and cost differences. Each part is also added alone to random departures. A part that is off is replaced by its average (2.5% of payments for empty homes, 2.5% for missed payments, $263 for repairs). 7 cents.
- **Complete charter (assumed rates):** 25% of departures are forced and 10% are deaths, and both vest at once. Of households that lose the ability to pay, 64% (about 5% of all households a year) draw a quarter of their credits, at most once in 12 months; the credits are removed at once and the draw is paid first. 10% of those who leave by choice with unvested credits return to the same trust within five years, when a home opens, with credits and years restored.
- **Vesting:** five-year wait, or a fifth for each completed year.
- **Downturns (assumed):** start with probability 1 in 96 a month and last 24 months. Inability to pay starts three times as often, departures rise by half, empty homes fill half as fast, and outside aid is held back until the downturn ends. Either every trust at once, or each trust on its own clock.
- **Values:** 7 cents, and 15 cents, each with the monthly aid the yearly ledger needs under that vesting rule.
- **Support grid:** $0, 50, 75, 100, 150, 200 and 300 a month per home, for both vesting rules, both values, with no downturns and with shared ones.
- **Single changes** (complete charter, five-year wait, 7 cents): repairs half as often and twice as large; 21% a year leaving in the first three years and 8% after; departures doubled in the year after vesting.
- **Rental network:** the same homes, repairs, loan, aid and moving rules. The tenant's account gets the cents per credit that the surplus and aid can fund, from the first day, and is paid in full on leaving.

## Outcomes
Primary: share of trusts that ever pay late (after 12 months) or short; share of vested claims by households leaving that are paid late or short. Secondary: share of networks with any such trust; share of trusts failing by year 10; median year of first failure among those that fail; median and 95th-percentile delay of claims paid late; transfers settled in 12 months; cash per household leaving the network; share of leavers with no claim; share of trusts whose operating reserve runs out. Claims made in the last 12 months are not scored.

## Analysis
The network is the independent unit: intervals are 95%, from the spread between networks. Vesting rules and downturns are compared as paired differences on the same seeds.

## Decision rules
- The two models **agree** if, with smooth flows, dollars paid to leavers over 30 years and the payout fund at year 30 both differ by no more than 5%. If not, the difference is reported and explained before anything else is read.
- Gradual vesting is called **less reliable** only if the paired difference in the share of failing trusts has a 95% interval wholly above zero.
- The support **needed** is the smallest amount on the grid whose interval for failing trusts lies wholly at or below 10%. If none does, the paper says so.
- No setting is changed to reach a mark.

## Reporting
Every row goes to `data/trust-risk-sim.json` and is summarized in the paper. All behaviour is assumed: these results say how the rules work, not what residents do.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.
