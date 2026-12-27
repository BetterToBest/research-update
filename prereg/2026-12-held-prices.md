# Preregistration: holding the price of essentials, against giving the same money as cash (Dec 27, 2026)

Committed Dec 27, 2026, before any outcome of this study was read. Engine and job: compassionism-simulation at `70847152459b5715835041603f77eb74d1fbeddc` (option `po.hold`, MODEL_SPEC 14.17; `runner/jobs/held-prices.js`).

## Why
The owner (Dec 27): the main advantage of Public Trust Foundations (PTF) over a basic income is that they subsidise essentials so that prices stay stable. When inflation rises, people pay the same amount and providers are paid the increase. Society still bears that cost, as new money, but people are squeezed less than under a basic income with nothing to keep prices stable.

No run so far tests this. The engine priced a PTF good at a percentage off the year's market price, so it rose with inflation. The finding that PTFs "add nothing measurable" is about that discount only.

## What was already known
- The earlier results on the percentage discount (`prereg/2026-12-equal-cost-and-parts.md`), and that cash and Basic Units already follow prices in every design, so a basic income is not left behind by inflation in the model.
- From building this: every row runs and passes the accounting checks (pass or fail); two unit tests on one seed (the added subsidy is above zero without backing; paying it with new money raises inflation more than paying it by a contribution; with no backing the held price falls to 0.2% of the discounted market price by year 19). Programme costs and matched cash amounts for four of the Reference cells on seeds 1-20 (20 years). At full backing with no outside inflation the held price costs almost nothing extra ($34 of cash a year matches it in the full-coverage design), because prices hardly rise. No poverty, wealth or children's outcome of a new row was read.

## Questions
- **Q1.** What does holding PTF prices do, compared with today's percentage discount?
- **Q2.** Does holding prices protect people better than giving the same total money as cash, on top of the same design?
- **Q3.** Does a basic income with held PTF prices do better than a basic income alone of the same total cost? This is the owner's claim in its plainest form.
- **Q4.** Does the subsidy push up other prices, and by how much?

## Design
**The held price.** At a PTF, food, utilities and public transportation keep their first-year price for the whole run. Providers' costs follow the market and public money pays the whole gap. Main reading: all of that added subsidy is new money with no output matched to it, since holding a price produces nothing. The rest of the design's money keeps its own backed share.

**Public transportation** is BEA's ground transportation: 6.1% of household transport spending without air and water travel (`sources/held_prices.py`). It is wider than city transit (it includes taxis and intercity bus and rail). Fares start at today's level, with no opening discount, because the Hub gives no figure; today's public support of transit is taken to go on in every row.

**Reach** is the PTFs' share of these sales, which grows to at most 49% of purchases, as in the release. The rest is bought at market prices.

**Settings** (how much inflation there is, and why):

| Setting | Design's new money matched by output | Outside inflation |
|---|---|---|
| `a1` | all | the environment's own (0% Reference, 2% Adverse and Stress) |
| `a0.5` | half | the environment's own |
| `a0` | none | the environment's own |
| `o4` | all | 4% a year, wages following it |
| `o8` | all | 8% a year, wages following it |

**Part M, 63 rows** (20 and 40 years). Three no-programme rows, then for the full-coverage and the opt-in design in each setting:

| Row | What |
|---|---|
| `nop` | the design without PTFs |
| `pct` | the design with today's percentage discount |
| `held` | the design with held prices |
| `pctcash` | `pct` plus cash to everyone, sized so the total cost equals `held` |
| `ubi` | a basic income alone, same total cost as `held` |
| `ubiheld` | a basic income beside PTFs with held prices (reach 49% from the second year, since there are no Basic Units to build the PTFs' capital), same total cost as `held` |

All cash is new money at the setting's backed share, and follows prices by the rule of the design beside it. The price rule counts cash payments as income (`yc: 'cash'`).

**Part S, 48 rows** (20 years; settings `a0.5` and `o4`; both designs). Other readings of `held`: half of each price rise held; food and utilities only; all transport held (an upper reading, since no PTF sells cars); PTF reach of 75% and 100%; the subsidy matched by output at the setting's share; the subsidy paid by the contribution; Basic Units and the subsidy also counted as income in the price rule. All transport, both reaches and the last reading have their own equal-cost cash row.

**Amounts** come from a costs-only search on seeds 1-20 (`--match`; within 0.3% of the cash looked for, or of 2% of the target where that is larger). A cell that misses is reported as not matched and gives no verdict. Realised costs on all seeds are published.

**Environments** Reference, Adverse, Stress. **Seeds** 1-500, paired across rows. **Population** 500 adults. **Where:** Kaggle notebooks (free), two at a time (`runner/kaggle/held-prices/`).

## Outcomes
**Primary:** adult-years below 30 days of basic living (`bNAPy`, points); adult-years below the cost of living (`fgt0PY`, points); wealth poverty, average of the yearly readings (`ppovA`, points); median real wealth at the end (`wtMedE`, dollars); inflation from the programme (`endoAnn`, points a year).
**Children, a family of its own:** years below the family's cost of living (`hhCostKidPY`) and below 30 days of basic living (`hhBleiKidPY`), too little wealth at the end (`hhWlthKidEnd`).
**Secondary:** depth and severity of basket poverty, the added subsidy on average and in the last year, the held price against the discounted price by year, programme cost and its parts, price level, employment, hours, income inequality, reach.

## Analysis
- Paired differences over 500 seeds; 95% intervals by paired bootstrap (2,000 resamples, generator seed 6301); two-sided paired t p-values, Holm-adjusted.
- Four comparisons: `held` − `pct` (Q1), `held` − `pctcash` (Q2), `ubiheld` − `ubi` (Q3), and `held` − `ubi`. Holm within each design × environment × horizon × setting (4 comparisons × 5 outcomes = 20 tests; children 4 × 3 = 12). `held` − `nop` and `pct` − `nop` are shown without verdicts.
- Part S: each reading against `pct`, and against its equal-cost cash row where it has one. Holm within each design × environment × setting. It never supplies a headline.
- Material: 1 point (shares of people), 1 point a year (inflation), 5% of the no-programme median real wealth in the same setting.

## Decision rules
1. *Better* or *worse*: adjusted p below 0.05, interval excluding zero, and material. Otherwise *no material difference*.
2. "Holding prices protects people better than the same money as cash" is written for a design and setting only if `held` is better than `pctcash` on basket poverty or basic living, and worse on no primary outcome, in all three environments and at both horizons. Otherwise the text names what it wins and loses, in the same sentence. The same rule for a basic income with and without held prices.
3. "The subsidy raises other prices" is written where `held` has materially higher inflation than `pct`. If the difference is smaller, the figure is given and called small.
4. If no setting passes rule 2, the summary says that the model does not show the advantage, and names what the model leaves out that could matter.
5. Reference is the headline; Adverse and Stress stand beside it in every table.
6. Checks before anything is read: `pct` at `a1` equals the published release design rows, and the no-programme row the published one, on every shared series and seed. If not, nothing is reported until the cause is found.

## Limits stated with every result
- The quantity of essentials a household needs is fixed. Nobody buys more because a price is held, and no shortage, queue, resale or loss of provider efficiency can appear. Real price controls have shown these problems.
- Basic Units and cash follow prices once a year (cash in the opt-in design only after prices rise more than 5%). Squeezes within a year, or a payment that is slow to be raised, are not modelled. Those are where a held price would help most, so the comparison may understate it.
- A held price reaches only the PTFs' share of these purchases, and covers about 14% of a single adult's basket (food 9.0%, utilities 3.5%, public transportation 1.2%).
- The basic income's backing at the same share as the design's is an assumption, as in the earlier study.

## Reporting
Every cell is published, including null and unfavourable results, in the results deposit and on the findings page, with a plain-words report.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.
