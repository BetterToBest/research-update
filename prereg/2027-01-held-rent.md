# Preregistration: held rents beside held prices, when rents outpace prices and landlords respond (Jan 1, 2027)

Committed before any run of this study. Engine and job: compassionism-simulation at `37c11b1e7c0e7dfa20134cec54eb3c2fc340358e` (options `rn`, `po.hold` `r`, `rs`, `x`, `e`, and `hc.even`, MODEL_SPEC 14.19; `runner/jobs/held-rent.js`; sources `sources/held_rent.py`). It follows `prereg/2026-12-held-prices.md` and `prereg/2026-12-lagging-pay.md`.

## Why
Both earlier studies held the prices of food, utilities and public transportation, about 14% of a single adult's basket, and found no advantage over the same money as cash. Rent is the largest basic cost and was left out. The owner (Jan 1) asked for a study that holds rent too, lets landlords raise market rents, and compares with the same money as cash, and for anything else worth covering.

## What was already known
- **The two earlier studies.** Held prices never beat the same money as cash by their rule, with or without late pay (differences on poverty under a third of a point with late pay). A basic income of the same total cost left fewer adults below the cost of living than the design; one of the smaller size left far more.
- **The policy levers study** (500 seeds, older engine v5.1.1, compassionism-simulation `dev/reports/s54-levers.md`): landlords who raise rents in response to Basic Units add 2.6, 4.4 and 6.3 points of adults below the cost of living under full coverage (Reference, Adverse, Stress) and 7.2, 8.1 and 2.9 in the opt-in design. A rent cap undoes that under full coverage and partly in the opt-in design. Public Trust Housing (PTH) has always been a 35% discount that rises with market rents.
- **From building this, two seeds (Reference, 20 years, 4% inflation, rents 1.2% a year faster), seen before this plan was written.** Full coverage, years below the cost of living: 3.76% with the percentage discount, 3.73% with rent held, 3.67% with everything held, 3.54% with medical care and childcare too, 3.54% with PTH reaching 35% of adults, 36.1% without a programme. With landlords responding, 4.21% held, and 4.07% for the percentage discount with $1,000 of cash a year, which was not matched to any cost. Opt-in, held: 17.24%. So a small gain over the percentage discount is expected, and landlords' response costs about half a point. No matched cash row and no basic income row was read.
- **Also seen, one or two seeds, Reference, 8% inflation, full coverage and opt-in:** what people pay for the basket rose 8.2% a year with the percentage discount, 8.8 to 9.1% with everything held, and 10.1 to 16.5% at the widest reach, because the added subsidy, matched by no output, raised all prices (the market price of the same basket rose 8.5, 9.4 to 9.7 and 11.0 to 18.4%). With that subsidy matched by output (full coverage, widest reach) it rose 7.75%, and 7.1% with medical care and childcare held too. So inflation from the unmatched subsidy is expected to matter, and both readings are in the plan.

## Questions
- **Q1.** What does holding rent in community housing do, alone and with the other held prices, compared with today's percentage discount?
- **Q2.** Does it protect people better than the same total money as cash, on top of the same design?
- **Q3.** Does a basic income beside held prices and held rents do better than a basic income alone of the same total cost?
- **Q4.** Do the answers change when rents outpace other prices, when landlords raise rents in response to programme money, or when payments are adjusted monthly?
- **Q5.** Does it matter how many adults community housing reaches?

## Design
**Held rent.** A PTH member keeps paying the first year's rent (35% below that year's market rent). Without it the member pays 35% below the current year's market rent. Private rents are never held. The papers give a pay-in below the market rent and do not say how it changes over the years, so this is a modelling assumption. About 17 to 20% of adults live in PTH in Reference and Adverse, 10% in Stress.

**Who pays.** The programme pays all of the added gap, as new money matched by no output. That is the cautious case.

**Rents.** Market rent rises 1.2% a year faster than other prices (CPI rent over CPI less shelter, Dec 2004 to Dec 2025; 1.7% over the last 11 years; 20-year spans since 1947 run from −1.2% to +1.3%). 65.4% of households own their home and are spared the extra rise (Census Bureau). The model draws no tenure, so the wealthiest households at the start are taken as owners.

**Landlords.** Where they respond, rents of renters outside PTH rise by half of what programme money adds to their housing budgets. Every programme dollar counts alike, Basic Units, converted money and cash. The half is a design parameter; 1.41 is the largest published response (Susin 2002, already in the engine).

**Everything else** as in the lagging-pay study's main case: 4% outside inflation with wages following, pay raised once a year, payments set each January from August's prices, 500 adults, seeds 1-500, paired.

| Setting | What |
|---|---|
| `base` | rents rise like other prices |
| `rise` (main) | rents rise 1.2% a year faster |
| `land` | `rise`, and landlords respond |
| `rmon` | `rise`, with payments adjusted every month (the design's own rule) |
| `histb`, `histr` | US prices of 2005 to 2025, with rents at the average price, or on their actual path |

**Part M, 76 rows** (20 and 40 years; Reference, Adverse, Stress): `base`, `rise`, `land`, `rmon`. **Part H, 38 rows** (21 years): `histb`, `histr`. In each setting, one no-programme row, then for the full-coverage and the opt-in design:

| Row | What |
|---|---|
| `pct` | the design with today's percentage discounts, PTH's included |
| `heldE` | food, utilities and public transportation held |
| `heldR` | only PTH rent held |
| `held` | all four held |
| `heldRcash` | `pct` plus cash to everyone, total cost equal to `heldR` |
| `pctcash` | `pct` plus cash to everyone, total cost equal to `held` |
| `ubi` | a basic income alone, total cost equal to `held` |
| `ubibu` | the same at a smaller cost: what `held` spends on Basic Units and price cuts, leaving out the premium on converted Basic Units |
| `ubiheld` | a basic income beside Foundations with held prices (49% reach) and PTH with held rents, total cost equal to `held` |

Both sizes of basic income are always reported together.

**Part S, 90 rows** (20 years; the three environments): readings that never supply a headline.
- In `rise` and `land`: PTH reaching 35% and 60% of adults, each with equal-cost cash.
- In `rise`: the trust itself bears the 55% of the rent gap that is not running cost (BEA: 55% of rents is the net return on capital); medical care and childcare at Foundations held too; the added subsidy matched by output, as the cash is (`heldb`); all new money half matched. Each with equal-cost cash, and medical care and half matching also with a basic income.
- `fast` (rents 1.7% faster), `rent` (every household rents) and `susin` (landlords respond at 1.41): `held`, `pctcash`, `ubi`, `ubibu`.
- `high` (8% outside inflation, rents 1.2% faster): the same four and `pct`; the widest reach the model allows (`wide`: Foundations at 100% of these purchases, PTH set to 95% of adults, which the model fills to about 58% because homes free up slowly and leavers do not return) and the same with medical care and childcare held (`wideall`), each with equal-cost cash; and `heldb`, `wideb`, `wideallb` with the added subsidy matched by output. It was added at the request of the NEEC work, which asks how fast the cost of basics rises for households when outside inflation is 8%. That project reads the figures against its own bar; no bar is used here.

Amounts of cash come from a costs-only search on seeds 1-20 (within 0.3% of the cash looked for, or of 2% of the target where that is larger). A cell that misses gives no verdict. **Where:** Kaggle notebooks (free), two at a time (`runner/kaggle/held-rent/`).

## Outcomes
**Primary** (six):
1. `fgt0PY`: years below the cost of living (%).
2. `moF0`: months with nothing left after basics and interest (%).
3. `rnB50`: years in households that pay more than half of income for housing, Basic Units counted as income (%).
4. `ppovA`: wealth poverty, average of the yearly readings (%).
5. `fgt1PY`: the depth of the shortfall below the cost of living (points).
6. `endoAnn`: inflation from the programme (points a year).

**Cost** is equal by design in the cash comparisons (Q2, Q3). In Q1 it is not, and the added cost is given beside every gain.

**A known lean.** Outcome 3 divides by income, so it is moved by cash and by lower rent, though not equally; a win on it alone does not count (rule 2).

**Children, a family of its own:** `rnKB50`, `moKF0`, `hhCostKidPY`, `hhWlthKidEnd`.

**Described, never tested:** the same outcomes for households in PTH and for the others (`rnP0H`, `rnF0H`, `rnB50H`, `rnP0O`, `rnF0O`, `rnB50O`). The two groups differ to begin with. They show who gains.

**Secondary:** the mean yearly rise of what the basket costs at the prices people pay (every cut, held price and mark-up, before Basic Units), for all adults, in PTH and outside (`rnUp`, `rnUpH`, `rnUpO`), beside the market price of the same basket (`rnUpM`), the programme price level (`plv`) and the share of the basket bought at held prices (`rnHd`, `rnHdH`, `rnHdO`), given in every setting; housing above 30% of income; landlords' mark-up; the rent part of the subsidy; rent the trust goes without and the trust's cover of its costs; days of basics in the worst month; interest; median real wealth; cost and its parts; employment; PTH's share of adults.

## Analysis
- Paired differences over 500 seeds; 95% intervals by paired bootstrap (2,000 resamples, generator seed 7101); two-sided paired t p-values, Holm-adjusted.
- Comparisons: `heldR` − `pct`, `held` − `pct` (Q1); `heldR` − `heldRcash`, `held` − `pctcash` (Q2); `ubiheld` − `ubi`, `held` − `ubi` (Q3). Holm within each design × environment × horizon × setting (6 comparisons × 6 outcomes = 36 tests; children 6 × 4 = 24). `held` − `heldE` and `held` − `ubibu` are reported with intervals.
- Synergy of held rent and held prices: (`held` − `heldE`) − (`heldR` − `pct`), claimed only where its interval excludes zero.
- Q4: the difference of each comparison between `rise` and `base`, `land` and `rise`, `rmon` and `rise`, `histr` and `histb`, with intervals. `land` minus `rise` is also what a cap on landlords' mark-ups would be worth.
- Q5 and the rest of part S: each reading against its own cash or basic income row; Holm within each design × environment × setting. `reach60` − `held` is reported with its added cost.
- Material: 1 point (shares), 0.5 points for `fgt1PY`, 1 point a year (inflation).

## Decision rules
1. *Better* or *worse*: adjusted p below 0.05, interval excluding zero, and material. Otherwise *no material difference*.
2. "Holding rent protects people better than the same money as cash" is written for a design and setting only if `held` is better than `pctcash` on outcome 1 or outcome 2, and worse on no primary outcome, in all three environments and at both horizons. The same rule for `heldR` against `heldRcash`, and for a basic income with and without held prices and rents. A win on outcome 3 alone is reported and called that.
3. A Q4 change is written as a finding only where its interval excludes zero in the same direction in all three environments.
4. Results that are real but below the material size are given as figures and called small.
5. If no setting passes rule 2, the summary says that the model does not show the advantage even with rent held, and names what it still leaves out. If cash is better, the summary says so in its first lines.
6. `rise` in Reference is the headline; Adverse, Stress, `land` and the price history stand beside it.
7. Checks before anything is read: with the options removed `pct` equals the published release rows; `pct` and `heldE` in `base` equal the lagging-pay study's `pct` and `held` at the same setting; the accounts balance; three pieces rerun elsewhere match. If not, nothing is reported until the cause is found.

## Limits stated with every result
- The number of homes does not respond to rents, and held rents bring no waiting list, lower upkeep or loss of homes. Landlords' responses have a fixed strength.
- PTH's reach is set, not explained. The cost and time of building or buying homes to reach 35% or 60% of adults is not fully in the programme's cost, so those readings show what reach is worth, not that it can be had at that price.
- Tenure is read from wealth, once, at the start. Nobody moves, buys or is evicted.
- The added subsidy is matched by no output in the main rows while the cash is fully matched. This leans against held prices on inflation; `heldb` removes the lean.
- Equal cash goes to every adult, while held rent goes to PTH members only, who are not chosen by need. Part of any difference is who gets the money.
- The quantity of basics is fixed, and households do not cut back inside the year beyond the yearly spending rule.

## Reporting
Every cell is published, including null and unfavourable results, in the results deposit and on the findings page, with a plain-words report.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.
