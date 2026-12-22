# Preregistration: conversion fee options on the release engine (Dec 22, 2026)

Committed Dec 22, 2026, before any outcome of this study was read. Engine: compassionism-simulation at `50bc51d1d551697232fdaa74421325ce66432de6` (release v5.9.23). Job: compassionism-simulation `runner/jobs/fee-options.js`; the commit it runs from is recorded in each result file.

## Why
The conversion fee (the conversion tax in the engine) is a policy setting for each community to decide democratically. This study tells such a decision what each kind of fee does: who is better off, what happens to prices, what people keep, and what the programme costs. It does not choose a fee.

## What was already known
- **Before v4.0.** The page had a fee slider (0-30%). No saved sweep was found. Reruns on Dec 22 of the engines of v1.0, v2.1, v3.3 and v3.9 (40 seeds, two settings, fees 0-30%) gave higher median wealth at every lower fee. Participation was a separate slider there, so no fee could put anyone off. The page's "10-15% optimal" was fixed text, not a computed result.
- **The policy-levers study** (`prereg/2026-11-levers-addendum.md`): flat base fees 0-40%, rises of 0, 4 and 8 points, caps of 50 and 75%, a separate business fee. Pilot on 50 seeds (reported) and stage 1 on 500 seeds (engine `ce8d030`, folder `n1-ce8d030` in the deposit, checksums verified; its fee rows were read on Dec 22 before this plan was written). With nothing backed by new output, at 20 years: basket poverty is lowest at a 0% fee in both designs; participation moves by about 1 point at most; a higher fee lowers inflation in the opt-in design, and in the full-coverage design raises it up to about 30%.
- **Not known:** any of this on the release engine, at full or half backing, or with the programme paid for by a contribution; caps that bind; schedules compared at the same revenue; 40 years.
- **From preparing this study:** that every row runs and passes the accounting checks (pass or fail only), run times, and the search for same-revenue rates (it reads fee revenue only; its log prints "matched" or not). No poverty, wealth, price, participation or children's outcome of a new row was read.

## Questions
- **Q1. Level.** With a flat fee, what does each rate from 0 to 60% do to the outcomes? Is there a rate in between that beats both ends?
- **Q2. Shape.** At the same revenue, does it matter whether the fee is flat, rising, capped, or charged only to businesses or only to people?
- **Q3. Who.** How do participants, non-participants and children fare under each option, and what do people keep of what they convert?
- **Q4. Setting.** Do the answers change with the design, the backing, how the programme is paid for, the economy or the horizon?

## Design
The fee on a conversion at rate r is `min(cap, base + rise × max(0, r − 3))`. The engine lowers the base by up to 18% with use of the citizens' portal; rates below are before that, and the share actually withheld is reported beside every row.

**Example schedule** (`main`, the engine's own, used as the reference and not as a recommendation): base 12% (18% in Stress), rise 4 points, cap 75%.

| Group | Schedules |
|---|---|
| Flat (Q1) | 0, 4, 8, 12, 16, 20, 30, 40, 60% on every conversion |
| Rising | the example's base with a rise of 2, 3 or 8 points; base 0% with a rise of 4 |
| Capped | the example with a cap of 20, 30 or 40% |
| Same revenue as the example (Q2) | flat; a rise of 8 points; a cap of 25%; businesses only (flat); people only (rise of 4) |

A rise of 3 points or less is included because take-home per unit converted then never falls as the conversion rate goes up; under the example schedule it peaks at a rate of 12.5 and falls slightly above it.

**Same revenue:** for each schedule the job finds the base rate at which fee revenue per adult-year (year-0 dollars, `mfTax`) equals the example's within 0.5%, on seeds 1-20, separately for each design, way of paying, environment and horizon. The search reads revenue and nothing else. A schedule that cannot raise it (business fees are searched up to 66%, above which a business would get less than face value) is reported as not reachable and is not run. Realised 500-seed revenue is published for every row.

**Two designs:** full coverage and opt-in. **Four ways of paying at 20 years:** new money with a backed share of 1, 0.5 or 0; and a contribution (cap 90%, the rest borrowed), where fee revenue lowers what the contribution must raise. **At 40 years:** full backing and the contribution.

**Joining sees the fee.** Every fee row uses the levers study's joining rule, in which an adult's decision counts the conversion income they expect after the fee. Without it a high fee could not put anyone off and would look free. The published rows (today's joining rule) run beside them as a check. In the full-coverage design everyone takes part, so the fee cannot affect joining there.

Rows: up to 22 schedules × 2 designs × ways of paying, plus two no-programme rows and two published rows: 180 at 20 years, 92 at 40. **Environments:** Reference, Adverse, Stress. **Seeds** 1-500, paired. **Population** 500 adults. **Where:** Kaggle notebooks (free), roughly 30 notebook-hours, only in slots released by the studies already running; no paid computing. Command: `node runner/jobs/fee-options.js --env=ref|adv|str --years=20|40 --seeds=A-B --rates=FILE --out=FILE --procs=4`.

## Outcomes
**Primary, the five of the release:** adult-years below 30 days of basic living (`bNAPy`, points); adult-years below the cost of living, basket poverty (`fgt0PY`, points); wealth poverty, the average of the yearly readings (`ppovA`, points); median real wealth at the end (`wtMedE`, dollars); inflation (`endoAnn`, points a year).
**The fee's own ledger** (descriptive, with intervals): conversion proceeds kept (`mfCvN`) and withheld (`mfTax`), dollars per adult a year; share withheld (`mfTaxSh`); programme cost (`cost`); contribution rate (`tauMean`) and debt (`gvDebtY`) where a contribution pays.
**Who:** basket and wealth poverty of participants (`gPartF0`, `gPartW`) and of those who would not join (`gNonF0`, `gNonW`); children (`hhCostKidPY`, `hhBleiKidPY`, `hhWlthKidEnd`); income inequality (`giniD`); participation (`lvJm`, `jnP5`, `jnP10`, `jnP19`); employment and hours.

## Analysis
- Paired differences over 500 seeds; 95% intervals by paired bootstrap, 2,000 resamples, generator seed 6301; two-sided paired t p-values, Holm-adjusted.
- Every row against no programme (with the contribution, against the no-programme row of that setting), and every schedule against the example.
- **Q1 family:** the 9 flat rates against each other's ends (each inner rate against 0% and against 60%), within design × way of paying × environment × horizon (7 rates × 2 ends × 5 outcomes).
- **Q2 family:** the reachable same-revenue schedules against the example, and each pair of them, within the same cell (up to 15 pairs × 5 outcomes).
- Rising and capped schedules against the example: a third family (7 × 5).
- **Q3** outcomes: a family of their own per cell.
- **Materiality:** 1 point (shares of people), 1 point a year (inflation), 5% of the no-programme median real wealth.

## Decision rules
1. One schedule is *better* or *worse* than another on an outcome if the adjusted p-value is below 0.05, the interval excludes zero and the difference is material. Otherwise *no material difference*.
2. *A best rate in between* is claimed for an outcome only if some inner flat rate is better than both 0% and 60% under rule 1. If the outcome only ever improves toward one end, the report says which end, and that the range tested stops there.
3. A shape *matters at the same revenue* on an outcome only if a same-revenue comparison passes rule 1. If none does, the report says that how much is raised matters and the shape does not, for that outcome.
4. **No schedule is named best overall.** For each design and way of paying the report lists the schedules that no other schedule beats on one primary outcome without losing on another, and names what each gains and gives up. Where different priorities (poverty, savings, prices, programme cost) point to different fees, it says so.
5. A statement is made without naming the setting only if it holds in all three environments and at every horizon run, for both designs. Otherwise its setting is named in the same sentence.
6. The fee is never described as stabilising prices on its own: a fee below 100% leaves the face value of every Basic Unit spent as new money. Its measured effect on inflation is reported with the backed share beside it.
7. If the example schedule under the levers option with today's joining rule does not reproduce the published row, or the published rows differ from the release's figures beyond rounding, nothing is reported until the cause is found.

## Limits, stated with the results
- The backed share is an assumption, not a finding.
- People respond to the fee through joining, project work and hours. The model has no evasion, no bargaining over conversion rates and no change in the quality of work; a real high fee could cost more than it shows here.
- Fee revenue is kept by the Source (it lowers new money or the contribution). Spending it on something else is a different policy and is not tested.
- The model has not been reviewed by an independent economist.

## Reporting
Every cell is published, including null and unfavourable results, in the results deposit and on the findings page, with a plain-words report. The 500-seed fee rows of the earlier levers study, which were run and archived but never written up, are reported beside it as history.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.
