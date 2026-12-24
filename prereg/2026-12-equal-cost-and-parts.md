# Preregistration: the design against a basic income at equal cost, what each part adds, and children (Dec 22, 2026)

Committed Dec 22, 2026, before any outcome of this study was read. Engine: compassionism-simulation at `50bc51d1d551697232fdaa74421325ce66432de6` (release v5.9.23). Job: compassionism-simulation `runner/jobs/compare-parts.js`; the commit it runs from is recorded in each result file.

## Why
The review of Dec 22 (`audits/2026-12-22-state-review-before-papers.md`) found that the papers rest on three things never measured on the release engine: how the design compares with other ways of spending the same money, what each of its five parts adds, and results for children. The owner chose to measure them before the papers that rely on them are corrected.

## What was already known
- The same questions on earlier engines. On v5.6, at equal full cost, poverty severity fell 6.80 points under Compassionism, 7.85 under a basic income and 8.05 under a negative income tax, with prices rising 41.8, 62.4 and 75.4 points. On an earlier engine the Basic Unit carried 96 to 98% of the effect and the parts overlapped.
- The published main effects of the two designs on the release engine. The Compassionism rows here should reproduce them.
- From preparing this study: that every row runs and passes the accounting checks (pass or fail only), run times, and programme costs on seeds 1-20 (Reference, 20 years, full backing: C2.2 $81,141 per adult a year, of which Basic Units $16,759, conversion $62,329, price cuts $2,226; release design $38,132, of which $12,106, $24,017 and $2,177). No poverty, wealth, price or children's outcome of a new row was read.

## Questions
- **Q1.** Spending the same money, does each design (C2.2 and the release design) do better than a basic income and a negative income tax on basic living, basket poverty, wealth poverty, median real wealth and inflation?
- **Q2.** What does each of the five parts (Basic Unit and conversion, Pass-Through Funding, housing trusts, safe zones for the unhoused, citizens' portal) add, alone, last, and on average over all orders? Do any two reinforce or overlap?
- **Q3.** What happens to children under each design and each alternative?

## Design
**Two sizes of "equal cost".** About three quarters of C2.2's gross cost is conversion: existing dollars exchanged at face value. A cash design sized to that total is a very large one (about $81,000 per adult a year) that no one proposes, and matching only the Basic Units ignores the conversion. Both sizes are therefore run and both are reported, always side by side:
- **Full cost:** the cash design's programme cost equals the design's whole programme cost.
- **Same Basic Units:** the cash design's programme cost equals the design's spending on Basic Units alone.

**Amounts** are found by `--match` on seeds 1-20 (secant search, within 0.3% of the target; it reads costs and nothing else), separately for each environment, horizon, design and way of paying. The rule is fixed here; the amounts are published with the results. A cell that does not match within tolerance is reported as not matched and gives no verdict. The realised 500-seed cost of every row is published.

**Part C, 42 rows.** No programme (and its financed twin); then for each design, four ways of paying (new money with a backed share of 1, 0.5 and 0; and the financed setting: a contribution with a 90% cap, the rest borrowed), five rows: the design, a basic income (`ubi`) and a negative income tax (`nit`) at full cost, and the same two at Basic Unit cost. Each cash design is the release's no-programme row plus the cash, paid for by the same rule and the same backed share, with its amount following prices by the rule of the design it is matched to. The government account, which only reports, is off in the cash rows paid with new money. Endowments are left out: matched to these costs they are millions of dollars per person.

*Limit, stated with every result:* a backed share says how much of the payout is matched by new output. Giving cash the same share as Compassionism is a like-for-like assumption, not a finding; the framework's claim is that conversion is tied to work and cash is not. The rows at shares 0.5 and 0 for both sides let a reader pair any two.

**Part P, 49 rows.** All 32 on/off combinations of the five parts, at full backing, under each design (the 16 without the Basic Unit are the same rows in both designs), and the no-programme run.

**Environments:** Reference, Adverse, Stress. **Seeds** 1-500, paired across rows. **Population** 500 adults. **Horizons** 20 and 40 years. **Where:** Kaggle notebooks (free), about 57 notebook-hours, two at a time; no paid computing. Command: `node runner/jobs/compare-parts.js --part=C|P --env=ref|adv|str --years=20|40 --seeds=A-B --out=FILE --procs=4 --amounts=FILE`.

## Outcomes
**Primary, the five of round 2:** adult-years below 30 days of basic living (`bNAPy`, points); adult-years below the cost of living, basket poverty (`fgt0PY`, points); wealth poverty, the average of the yearly readings (`ppovA`, points); median real wealth at the end (`wtMedE`, dollars); inflation (`endoAnn`, points a year).
**Children (Q3), a family of its own:** children's years below their family's cost of living (`hhCostKidPY`) and below 30 days of basic living (`hhBleiKidPY`), and children in families with too little wealth at the end (`hhWlthKidEnd`), points.
**Secondary:** depth and severity of basket poverty, wealth poverty at the end (`pov`), price level, cost and its parts, contribution rate, debt, employment, hours, participation, income inequality, top 1% wealth share, last-year children's measures, children below the official line.
Outcomes are for families in the model as it stands: in the main row no one ages, and children carry their household's status.

## Analysis
- Paired differences over 500 seeds; 95% intervals by paired bootstrap, 2,000 resamples, generator seed 6301; two-sided paired t p-values, Holm-adjusted.
- **Q1:** design minus cash design. Holm within each design × environment × horizon × way of paying (5 outcomes × 4 cash rows = 20 tests).
- **Q2:** for each design, environment, horizon and outcome: each part alone against no programme; each part last (all five against the four without it); Shapley value in the outcome's own units (shares only where the total effect is material); the ten two-way interactions, each the factorial contrast averaged over the eight settings of the other three parts. Holm within each design × environment × horizon (five parts × five outcomes; ten interactions × five outcomes).
- **Q3:** each design and each cash row against no programme, and design minus cash row; Holm within each environment × horizon × way of paying.
- **Materiality:** 1 point (shares of people), 1 point a year (inflation), 5% of the no-programme median real wealth.

## Decision rules
1. *Better* or *worse than* a cash design on an outcome: the adjusted p-value is below 0.05, the interval excludes zero and the difference is material. Otherwise *no material difference*.
2. An overall sentence ("does better at equal cost") is written only if the design is better on at least one primary outcome and worse on none, at both horizons in all three environments, for that size and way of paying. Otherwise the text names the outcomes it wins and the outcomes it loses, in the same sentence.
3. A part *adds* to an outcome if its last-in effect passes rule 1 in the favourable direction. A part that does not is described as "no measurable effect in this model", with what the model leaves out about it. It is not dropped from the page.
4. A *synergy* is claimed only for an interaction whose interval excludes zero in the favourable direction after Holm, and is material. The same in the unfavourable direction is called *overlap*.
5. The headline environment is Reference; Adverse and Stress stand beside it in every table.
6. If the shared rows (`none`, the full designs) differ between parts C and P, or from the published release means beyond rounding, nothing is reported until the cause is found.

## Reporting
Every cell is published, including null and unfavourable results, in the results deposit and on the findings page, with a plain-words report.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1 (Dec 22, 2026, before any outcome was read; prompted by the owner's comment on the comparison).** Two of twelve cells had finished. Only the checks of rule 6 had been run on them, which print whether values agree. No run changes.
1. *The same backing for both is an assumption, and is stated beside every comparison.* In the framework, the claim that Basic Units are matched by new output rests on how they are issued and spent: conversion tied to work and projects, spending limited to basic needs, safeguards, and community participation. A basic income has none of these, and would most likely be introduced from the top down. A rise or fall in total output would not show the difference. Giving both the same backed share is therefore generous to the cash designs under the framework's own reasoning.
2. *The programme's backing is an assumption too.* Full backing is the design's statement, entered as a parameter. The model does not show that safeguards or participation produce the output, and has no measure of participation's effect. Neither side's backing is a finding.
3. *An added secondary reading, from rows already in the design:* the programme at full backing against each cash design at a backed share of 0.5 and 0. Same outcomes and materiality; Holm within each design × environment × horizon (5 outcomes × 4 cash rows × 2 shares = 40 tests). It answers "if the design's backing is granted and cash's is not". It is labelled that way, stands beside the like-for-like tables, and never supplies the overall sentence of decision rule 2.
4. *What cash is spent on.* Basic Units can be spent only on basic needs; cash can be spent on anything. The model has no spending on crime or other harms, so no result speaks to it. Any sentence about it, or about what taxpayers would support, needs an outside source and says what the source found, either way.

## Note 1 on the run (Dec 24, 2026; no change to the plan)

The 40-year Stress notebook of part C stopped before its first seeds. One of its 32 cash amounts did not match its target: the negative income tax at Basic Unit cost, beside the relief design at a backed share of 0.5, cost $5,404 per adult a year on seeds 1-20 against a target of $5,217 (3.6% over; the tolerance is 0.3%). The plan already says what happens to such a cell: it is reported as not matched and gives no verdict. The runner did not follow that and ended the job. It now goes on, and the tables program marks the cell. The search rule was not changed or repeated to get a match, and the cell stays in its Holm families, so they keep their size. The other matched amounts, in this notebook and in the five part C cells already collected, are all within tolerance. When this was written no outcome of part C or part P had been read, only the checks of shared rows and published means.

## Note 2 on the run (Dec 24, 2026; no change to the plan)

All twelve cells finished and passed rule 6 (768 shared series and 120 published averages compared, 0 differing). Eleven ran from runner commit `981e0a1`, the 40-year Stress cell of part C from `d26b998` (Note 1); the engine is the same. Ten cells were read, and the report drafted from them, while the last two finished runs waited to be downloaded; no run, rule or test changed after that. Results: compassionism-simulation `dev/reports/equal-cost-and-parts.md`.

## Note 3, a correction of names (Dec 24, 2026; no change to the plan)

Question 2 above misnames two of the five parts. "Pass-Through Funding" is Public Trust Foundations (the runner's switch `ptf`), "safe zones for the unhoused" is Social Zone Harmonization (`szh`), and "housing trusts" is Public Trust Housing (`pth`). The switches in the runner are the engine's own, so the design, the runs and every figure stand. The text above is left as committed.

**Amendment 2 (Dec 24, 2026, after the results were published; before any run it describes).** A defect in how part C prices cash that is not fully backed.
1. *The defect.* Prices rise by the year's unbacked new money divided by the year's cash income. MODEL_SPEC 6.12 calls that income "aggregate cash income", but the engine adds up wages, conversion income and Social Security only. A basic income or negative income tax payment is left out, so the cash designs' inflation is overstated at a backed share of 0.5 or 0. It was found in the check for the dual-currency paper (20 seeds, 20 years, three environments, not preregistered). Those figures were seen before this was written, so this rerun corrects a known error and is not a blind test. No other rule changes.
2. *What is run again.* Part C's cash rows at 0.5 and 0: 2 designs x 2 shares x 4 cash rows, in all six cells, seeds 1-500, with the cash payments counted (engine option `yc: 'cash'`, off by default). The amounts are matched again by the same costs-only search (seeds 1-20, tolerance 0.3%), since prices move the cost of a negative income tax.
3. *What is kept.* Fully backed rows have no unbacked money and contribution rows create none, so they stand. A run on seeds 1-20 checks this: the option must change no value in them. The designs' own rows receive no cash payment and stand.
4. *Analysis.* The same outcomes, families, tests, materiality and decision rules, applied to all of part C with the new rows in place of the old. These become the published result, whichever way they go. The first rows stay on record, marked as superseded.
5. *A second reading, reported beside it.* The corrected rule still leaves the Basic Units people spend out of the income in the designs' own rows, while their cost is in the new money. A reading that counts every dollar of support on both sides (`yc: 'all'`: the cash payments and the Basic Units spent) runs both designs and all cash rows at 0.5 and 0, with their amounts matched to it. It never supplies a verdict. Where it changes the direction of a published difference, the text says so.
6. *A limit to state with every partly backed row.* In the designs, project work and reinvestment count as new output even at a backed share of 0; cash has no such term. What remains of the designs' inflation advantage rests partly on that.
7. *Computing.* The session machine; no Kaggle and no paid time.

## Note 4: the older comparison on the same page (Dec 24, 2026; before its rerun)

The compare page's Part 1 (engine `cfc3322`, release v5.6, 500 seeds) has the same defect in its money-created tables. They are run again with the original command (`node harness.js testbed 500 match ENV --models=framework --fin=money --v54 --snab --slope`, 20 and 40 years, three environments) on that engine with one change: the design's cash payments are added to the income in the price step, as in Amendment 2, item 2. The command matches the amounts itself. Every row is reported again; the Compassionism rows, and the public grocery and endowment rows, which pay no yearly cash, must not change. The contribution tables stand. Nothing else is changed, and the tables replace the first ones with a dated note.

## Note 5 on Amendment 2 (Dec 24, 2026; no change to the plan)

The corrected rows (item 2) are finished: 96 rows, seeds 1-500, every amount within tolerance, so the cell of Note 1 now has a verdict. Results: compassionism-simulation `dev/reports/equal-cost-and-parts.md`. When the rows of four of the six cells were finished they were read, before the last two; no run, rule or test changed after that. The second reading (item 5) and the older comparison (Note 4) are still running.

## Note 6 on Amendment 2 (Dec 24, 2026; no change to the plan)

The second reading (item 5) and the older comparison (Note 4) are finished, 500 seeds each, every amount within tolerance. The check on seeds 1-20 (item 3) covered all six cells: 72,480 values, none different. The second reading was read as its cells finished; no run, rule or test changed after that. It changes the direction of 24 of 768 published differences, 18 of them the opt-in design's inflation against cash of the same total cost, and the report says so. In the older comparison only the designs that pay cash changed.
