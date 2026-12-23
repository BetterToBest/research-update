# Preregistration: the history check on the release, and the 2021 child tax credit (Dec 22, 2026)

Committed Dec 22, 2026, before any figure of either test was read. Engine: compassionism-simulation release v5.9.23 (`50bc51d`) plus one switch, the 2021 credit's rules (`sn.ctc21`, off by default, off = identical). The commit is recorded in the result files. Tools: `dev/tools/history_check.js --row=release`, `dev/tools/child_credit_check.js`.

## Why
The model is judged on two things it can be checked against. The recession check was run on v5.6 only, and two of its findings were misses. The 2021 credit is a real cash programme whose effect on child poverty was measured, and nothing in the model was built from it.

## What was already known
- The v5.6 recession check (`dev/reports/v5-34-history-check.md`): right direction; the rise in poverty 2.6 times the official one; the peak two years late; the safety net absorbing 0.5% of the rise against 73% in the data.
- The release's 2005-2025 and policy-era runs, which also miss the fall in official poverty over those years.
- For the credit: nothing from the model. The tools were tested on 2 and 3 seeds with the output not printed; only the number of comparisons and the names of the fields were looked at.

## Test A: the recession check, rerun
The seven comparisons, bands, scripted recession and data of `dev/plans/s146-history-check.md`, unchanged, on the release's no-programme main row (Reference, 500 adults, seeds 1-500, shock minus no shock). Two comparisons are added now, because the v5.6 report blamed part of its misses on the model's higher poverty line:
- **8.** The rise at the model's peak on the *official* poverty line and money income: between half and double the official rise (1.3 to 5.2 points).
- **9.** The share of the 2007-2012 rise the safety net absorbs, on the official line: within 20 points of the data's 73%.

## Test B: the 2021 child tax credit
- **Runs.** The release's no-programme row in Reference with today's safety net (SNAP, EITC, child credit under 2025 law), against the same with the 2021 credit: $3,600 per child under 6, $3,000 per child aged 6 to 17, fully refundable, no earnings needed, both phase-outs, moved to 2025 dollars by CPI-U. Seeds 1-500, paired. Read in the second year. The model lets work respond.
- **Measure.** Children in households whose resources (money income, SNAP and refundable credits, less payroll tax and income tax after credits) are below the official poverty line for their size.
- **Data.** Census's supplemental measure for 2021: the credit lifted 2.9 million children above the line, 2.1 million of them because of the 2021 expansion (SEHSD-WP2022-24, read through its published summary because census.gov is not reachable from the session). The revised 2021 rate is 5.1% (repository series). The often-quoted 9.2% is the rate with *no* child credit at all: 2.9 million children are 4.0 points of the rate, the gap between 5.2% and 9.2%. The expansion alone is therefore 2.1/2.9 of 4.0, or 2.9 points, from about 8.0% to 5.1%, a fall of 36%. The review of Dec 22 read 9.2% as the rate without the expansion; that was wrong, and this replaces it.
- **Main reading:** every eligible family gets the credits, as Census's estimate assumes. **Beside it:** the engine's own share of families that claim (81%).
- **Comparisons.** (1) Child poverty falls: the 95% interval is below zero. (2) The fall in points is between half and double 2.9. (3) The fall as a share of the starting rate is between half and double 36%.
- **Reported without a verdict:** the same on a line 20% higher (nearer the supplemental line for renters); the official rate, which ignores the credit; hours and employment.

## Limits, stated with the results
The model's population is built from 2022 data, so only changes are compared. The baseline is 2025 law, not the 2020 law the data's comparison uses; in the same dollars the two credits are within about 10% of each other. The model has no housing aid, medical or work-expense deductions, and no stimulus payments, which also lowered 2021 poverty and so left fewer children near the line for the credit to lift.

## Decision rules
Verdicts are *matches*, *same direction, different size* or *does not match*, computed by the tools. No constant is changed after a result. Every comparison is published, beside the v5.6 verdicts for Test A, on the findings page and in a plain-words report. A miss is stated in the papers' limits wherever they discuss recessions, the safety net or children.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1 (Dec 22, 2026, after the first run of both tests).**
1. *Test A, a defect.* The first run's "no safety net" arm was not one: the release's no-programme row already carries today's safety net, so both arms had it, and comparison 5 (0.2% absorbed) measured nothing. It was found from the output: benefits were not zero in that arm. The arm now has no safety net, and the whole check is rerun on the same seeds. No comparison, band or other setting changes. The first run's figures were 0.98, 1.95, 3.07, 3.85 and 4.08 points for 2008-2012 with the safety net, and that arm is unchanged by the fix. The report gives only the rerun.
2. *Test B, settings stated.* Both arms run with SNAP's work rule off (it was suspended in 2021) and the child and dependent care credit off (the poverty measure's tax step cannot separate it). The plan said "the release's no-programme row with today's safety net" without naming these two. The run stands.
