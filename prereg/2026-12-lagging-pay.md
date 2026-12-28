# Preregistration: held prices when pay and payments lag behind prices (Dec 28, 2026)

Committed Dec 28, 2026, before any run of this study. Engine and job: compassionism-simulation at `472822f546250c0c97e72f7b97ee45b0759f1e96` (option `mo`, MODEL_SPEC 14.18; `runner/jobs/lagging-pay.js`; sources `sources/lagging_pay.md`). It follows the study of held prices without lags (`prereg/2026-12-held-prices.md`).

## Why
The owner (Dec 28) asked how a study could show the poverty protection of stable prices when payments lag behind rising ones, which is what the Basic Living Economic Index paper describes with its stock and flow, economic drain and financial bandwidth. In the first study pay and payments rose in the same year as prices, so nobody was ever behind, and that report named this as the case where held prices should help most.

## What was already known
- All results of the first study: held prices never beat the same money as cash by its rule, and beat the percentage discount by less than a material amount.
- From building this, one pilot on four seeds (Reference, 4% inflation, full-coverage design), before the plan was written. It compared held prices with the percentage discount only. Months with nothing left after basics: 4.41% against 4.33% held with a yearly raise, 5.08% against 5.00% a year later still, 12.54% against 12.42% when payments never rise. Without a programme 36.7%. So a small gain over the discount is expected. Costs and matched cash amounts of the Reference cells on seeds 1-20 were also seen. No outcome of any cash or basic income row was read.
- The size of the lag will drive much of the result. The lengths below come from sources or are labelled as chosen.

## Questions
- **Q1.** When pay and payments lag, what does holding Foundation prices do, compared with today's percentage discount?
- **Q2.** Does it protect people better than the same total money as cash, on top of the same design?
- **Q3.** Does a basic income beside held prices do better than a basic income alone of the same total cost?
- **Q4.** Does the answer depend on how late pay and payments are, on inflation, or on how much of people's shopping the Foundations reach?

## Design
**Months.** Prices rise month by month and average to the year's level. After each year is settled, every household's twelve months are followed: income as it arrives, basics at the prices that household pays, savings held in deposits, then borrowing at the credit card rate (22.08%, Federal Reserve) up to $2,500 an adult. The interest is charged to the household.

**Timing**

| Setting | Pay | Programme payments (Basic Units and cash alike) |
|---|---|---|
| `now` | follows prices every month (today's convention) | the same |
| `yr` (main) | raised once a year, each adult in their own month, to that month's prices | set each January from August's prices, Social Security's rule |
| `late` | the same, a year later | the same, a year later |
| `nev` | as `yr` | never raised |

Today's safety net follows its law (`yr`) in every row except in `now`. The opt-in design's rule that payments rise only when inflation passes 5% is set aside here, so that both designs lag alike.

**Inflation.** 2%, 4% or 8% a year from outside, wages following it with the lag; or the United States' own price path of 2005 to 2025 (part H). The number after the timing is the inflation (`yr4`); `h` is the history.

**Part M, 90 rows** (20 and 40 years; Reference, Adverse, Stress): settings `now4`, `yr2`, `yr4`, `yr8`, `late4`, `nev4`. **Part H, 60 rows** (21 years): `nowh`, `yrh`, `lateh`, `nevh`. In each setting, one no-programme row, then for the full-coverage and the opt-in design:

| Row | What |
|---|---|
| `pct` | the design with today's percentage discount |
| `held` | the design with held prices for food, utilities and public transportation |
| `pctcash` | `pct` plus cash to everyone, total cost equal to `held` |
| `ubi` | a basic income alone, total cost equal to `held` |
| `ubiheld` | a basic income beside Foundations with held prices (49% reach from the second year), total cost equal to `held` |
| `ubibu`, `ubiheldbu` | the last two at a smaller cost: what `held` spends on Basic Units and price cuts, leaving out the premium on converted Basic Units |

Both sizes are always reported together, because most of the design's gross cost is conversion. A payment that is never raised is matched on its cost over the whole run, so its cash starts higher and is worth less each year.

**Part S, 66 rows** (20 years; `yr4` and `late4`): Foundations reaching 75% and 100% of these purchases, each with equal-cost cash, and at 100% a basic income alone and beside held prices; all transport held (an upper reading), with its cash; monthly swings in pay (coefficient of variation 0.39, US Financial Diaries), with cash and a basic income; new money half matched by output, with cash and a basic income.

All new money is fully matched by output except the added subsidy of a held price, which is matched by none, and the half-matched rows. Amounts of cash come from a costs-only search on seeds 1-20 (within 0.3% of the cash looked for, or of 2% of the target where that is larger). A cell that misses gives no verdict.

**Seeds** 1-500, paired. **Population** 500 adults. **Where:** Kaggle notebooks (free), two at a time (`runner/kaggle/lagging-pay/`).

## Outcomes
**Primary** (six):
1. `moF0`: months with nothing left after basics and interest, the paper's financial bandwidth of zero (% of adult-months).
2. `moB30W`: years whose worst month has under 30 days of basics in savings, at the prices the household pays (% of adult-years).
3. `fgt0PY`: years below the cost of living (%).
4. `ppovA`: wealth poverty, average of the yearly readings (%).
5. `moInt`: interest on borrowing inside the year, the drain (dollars per adult a year).
6. `endoAnn`: inflation from the programme (points a year).

**A known lean.** Outcome 2 counts a lower price and does not count income, so it favours held prices over cash. `moP30W`, the paper's own formula with 12% of the month's income and Basic Units in it, is always shown beside it.

**Children, a family of its own:** `moKF0`, `moKB30W`, `hhCostKidPY`, `hhWlthKidEnd`.

**Secondary:** the same months in the last year; years with any short month; mean days in the worst month; the adult-years below 30 days at one price for all (the first study's measure); interest over income; years with borrowing; basics left unpaid; median real wealth; pay and payments as a share of what they would be without the lag; subsidy, cost and its parts; reach; employment.

## Analysis
- Paired differences over 500 seeds; 95% intervals by paired bootstrap (2,000 resamples, generator seed 6302); two-sided paired t p-values, Holm-adjusted.
- Comparisons: `held` − `pct` (Q1), `held` − `pctcash` (Q2), `ubiheld` − `ubi` and `ubiheldbu` − `ubibu` (Q3), `held` − `ubi`. Holm within each design × environment × horizon × setting (5 comparisons × 6 outcomes = 30 tests; children 5 × 4 = 20).
- Q4: the difference of each comparison between `yr4` and `now4`, `late4` and `now4`, `nev4` and `now4`, with intervals.
- Part S: each reading against its own cash or basic income row. Holm within each design × environment × setting. It never supplies a headline.
- Material: 1 point (shares), 1 point a year (inflation), and for interest 10% of the no-programme row's interest in the same cell.

## Decision rules
1. *Better* or *worse*: adjusted p below 0.05, interval excluding zero, and material. Otherwise *no material difference*.
2. "When pay and payments lag, holding prices protects people better than the same money as cash" is written for a design and setting only if `held` is better than `pctcash` on outcome 1 or outcome 3, and worse on no primary outcome, in all three environments and at both horizons. A win on outcome 2 alone does not count, because of its lean; it is reported and called that. The same rule for a basic income with and without held prices, at each size of cost separately.
3. "The advantage grows with the lag" is written only where the Q4 difference is in that direction with an interval excluding zero in all three environments.
4. Results that are real but below the material size are given as figures and called small.
5. If no setting passes rule 2, the summary says that the model does not show the advantage even with lags, and names what it still leaves out.
6. `yr4` in Reference is the headline; Adverse, Stress and the price history stand beside it. `nev` is never the headline, because no one proposes it; it shows what a payment with no indexing rule does.
7. Checks before anything is read: with the option removed, `pct` equals the published release rows; the accounts balance; three pieces rerun elsewhere match. If not, nothing is reported until the cause is found.

## Limits stated with every result
- The quantity of basics is fixed. No shortage, queue, resale or loss of provider efficiency can appear when prices are held.
- A held price covers food, utilities and public transportation, about 14% of a single adult's basket, and only the Foundations' share of those purchases. Rent is not held.
- Households do not cut back or plan ahead inside the year beyond the yearly spending rule, so months short may be overstated in every row alike.
- Pay raises catch up in full when they come. Many workers' do not; one third see no raise in a year.
- Several sources for the lags were read as search extracts, because their sites are blocked in the working environment (`sources/lagging_pay.md` says which).

## Reporting
Every cell is published, including null and unfavourable results, in the results deposit and on the findings page, with a plain-words report.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

### Amendment 1 (Dec 28, 2026, before any outcome of the study was read)
**Reason.** The owner pointed out that late payments had been tested before. They had, and the plan above should have said so. The study of limits on supply and indexing (`prereg/2026-11-s82-v6-supply-indexing.md`, results Nov 18, 2026, compassionism-simulation `dev/reports/s82-supply-indexing.md`) ran the Basic Unit an eighth of a year, a quarter, one year and two years behind the price of the needs, and wages that follow only part of programme inflation, made up a year later or never. The owner also said then that a yearly adjustment is fine but the ideal is quarterly or monthly. The plan above has neither.

**What that study already showed,** and this one should be read beside:
- Basic Units a year behind cost the design 0.05 points of basket poverty in Reference at full backing (0.24 Adverse, 0.36 Stress), 3.6 to 6.5 at half backing and 7.0 to 11.1 with no backing (20 years). A quarter behind costs 0.01 to 0.09, 0.6 to 1.4 and 1.5 to 2.7.
- With no backing, wages that never make up half of programme inflation leave basket poverty higher than with no programme.

**What it did not test,** and why this study goes on: held prices (its Foundation prices rose with the market), cash or a basic income of the same cost, inflation from outside the programme with lags (its lags acted on programme inflation), and months inside a year.

**Added: part D, 30 rows** (20 and 40 years; Reference, Adverse, Stress), the arms of part M in two settings at 4% inflation, with pay as in `yr`:

| Setting | Programme payments |
|---|---|
| `qtr4` | adjusted at the start of each quarter from the prices two months before (a quarter of a year behind on average) |
| `mon4` | adjusted every month from the prices a month and a half before (an eighth of a year behind) |

They are read by the same outcomes, comparisons, Holm families and rules as part M, and Q4 gains the differences `qtr4` and `mon4` minus `now4`. They are the design's own rule, so every table and summary shows them beside `yr4`, which stays the headline. The first summary sentence on payment timing names the delay.

**Commit.** Part D and every slice started from now on run on compassionism-simulation `eca5dc127c9a102b6f8ef932ecd617607687e400`. The first two slices (part M Reference at 20 years, part H) started on `472822f546250c0c97e72f7b97ee45b0759f1e96`. The change only adds the two settings: parts S (66 rows, two seeds) and H (60 rows, one seed) gave identical values on both commits.
