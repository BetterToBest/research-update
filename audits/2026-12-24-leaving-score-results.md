# Results: does a score of what leaving a job costs match the hardship that follows?

Dec 24, 2026. The check in [the preregistered plan](../prereg/2026-12-leaving-score-check.md) was run once, as frozen, after the plan was public (merge commit `9a86ed6`). Everything the plan lists is below. Full output: [results.json](2026-12-24-leaving-score/results.json), with [the run log](2026-12-24-leaving-score/run.txt).

**Added later on Dec 24, 2026:** [an exploratory follow-up](2026-12-24-leaving-score-followup.md) looked at partners, moves, local prices, gig work and other factors, and at better versions of the score. It did not change this result.

## The answer

**The score did not pass.** High scorers did have more hardship after a job ended. But high scorers who *kept* their jobs also had more hardship: a gap of 6.6 points, against 9.1. So this check gives no support to the claim that the score measures the hardship that leaving **adds**.

| Question | Gap in points (95% range) | Census method | Verdict |
| --- | --- | --- | --- |
| Q1. Among people whose job ended, is hardship more common for high scorers? | 9.1 (2.4 to 15.9) | 9.1 (3.0 to 15.2) | Unsettled |
| Q2. Is that gap wider than among people who kept their jobs? | 2.4 (−4.4 to 9.4) | 2.4 (−3.7 to 8.6) | **Counts against** |
| Q3. Does the gap hold among people with under three months of savings? | 5.3 (−2.8 to 14.1) | 5.3 (−2.5 to 13.1) | Unsettled |

The bar, set in advance, was 10 points with the 95% range all above zero. All three predictions were yes. None was met.

- **Q1** has a range above zero, so the link shows up in these data, but the estimate is under the bar.
- **Q2** mattered most. Its whole range is below 10 points. An extra effect of zero fits the data, and so does one of up to about 9 points.
- **Q3** cannot be told either way.

**What the rules say to do.** The plan's table has no row for this exact mix, so its last row applies: the check could not tell, and nothing is claimed for the score. That row should not hide the answer to Q2, which counts against the score's central claim.

## What happened to people

Share with hardship: rent, mortgage or utility bill not paid in full, or low food security.

| Group | Score under 1 day | 1 to 29 days | 30 days or more |
| --- | --- | --- | --- |
| Job ended: the year before | 15.2% | 26.4% | 37.4% |
| Job ended: the year it ended | 17.6% | 25.4% | 37.2% |
| Kept the job: the year before | 8.2% | 15.4% | 26.5% |
| Kept the job: the next year | 7.0% | 12.4% | 21.9% |
| People, job ended | 916 | 69 | 320 |
| People, kept the job | 16,675 | 1,109 | 4,643 |

People scoring 30 days or more averaged 109 days. Their hardship was already high the year before, and it did not rise in the year the job ended. The gaps in the first table are smaller than the raw differences here because they allow for hardship the year before, hardship built into the job (H₀) and the year.

## Simpler measures ranked people better

Take one person who had hardship after a job ending and one who did not. How often does each measure rank the first as worse off? A coin flip scores 0.50.

| Measure | Ranks correctly (95% range) | Added to hardship the year before, tested on people left out |
| --- | --- | --- |
| Hardship the year before, and the year, alone | | 0.750 |
| The score | 0.616 (0.577 to 0.654) | 0.772 |
| Household income against the budget | 0.704 (0.668 to 0.741) | 0.809 |
| Months of savings | 0.736 (0.698 to 0.774) | 0.813 |

The score ranked people worse than savings by 0.121 (0.080 to 0.163) and worse than income by 0.089 (0.047 to 0.129). This was a secondary result and does not decide the verdict, but it is not close. One plain reason: 70% of the people whose job ended scored under 1 day, and the score barely separates them, yet 18% of them had hardship.

## Was the money forecast right?

Share of the budget covered by household income in the months after the ending, up to December:

| | Under 1 day | 1 to 29 days | 30 days or more |
| --- | --- | --- | --- |
| Forecast | 97% | 74% | 58% |
| What happened | 95% | 88% | 69% |

The order was right, but high scorers' income fell less than forecast. Person by person, the match was modest (correlation 0.37).

## Side checks

None of these changes the verdict. All gaps are in points, with 95% ranges.

| Version | Job endings | Q1 | Q2 | Q3 |
| --- | --- | --- | --- | --- |
| **Main result** | 1,305 | 9.1 (2.4 to 15.9) | 2.4 (−4.4 to 9.4) | 5.3 (−2.8 to 14.1) |
| Basics at 75% of the budget | 1,305 | 8.9 (2.2 to 15.6) | 1.6 (−5.5 to 8.4) | 6.1 (−2.4 to 14.4) |
| Basics at 125% | 1,305 | 9.0 (2.8 to 15.2) | 3.0 (−3.3 to 9.3) | 5.6 (−2.2 to 13.7) |
| Basics at 150% | 1,305 | 8.1 (1.9 to 14.6) | 2.4 (−4.1 to 9.0) | 5.4 (−2.3 to 13.2) |
| Own rent and utilities plus food as the budget | 1,305 | 7.8 (1.6 to 15.0) | 1.4 (−4.8 to 8.6) | 6.9 (−1.4 to 15.3) |
| Stocks and bonds counted as savings | 1,305 | 9.9 (3.1 to 16.8) | 2.8 (−4.1 to 9.8) | 6.1 (−2.2 to 15.1) |
| Money before the ending cut by 15% for tax | 1,305 | 9.3 (2.6 to 16.1) | 3.0 (−4.1 to 9.9) | 4.7 (−3.5 to 13.8) |
| Lost only | 606 | 14.9 (5.0 to 24.8) | 7.9 (−2.1 to 17.6) | 7.8 (−5.0 to 20.5) |
| Left only | 699 | 2.7 (−5.1 to 13.0) | −3.8 (−11.6 to 6.5) | 1.4 (−9.5 to 13.8) |
| Only savings the household reported | 902 | 11.1 (3.4 to 19.4) | 3.7 (−4.1 to 12.1) | 5.7 (−3.7 to 16.1) |
| Unlinked jobs with no work in January added | 1,901 | 10.9 (4.9 to 17.1) | 4.2 (−2.0 to 10.5) | 5.4 (−2.3 to 13.4) |
| Only paths seen for all 12 months | 1,305 | 10.0 (2.9 to 16.9) | 2.9 (−4.4 to 9.7) | 6.7 (−2.0 to 15.6) |
| Survey weights alone | 1,305 | 8.8 (2.1 to 15.9) | 2.3 (−4.7 to 9.5) | 4.8 (−3.6 to 13.7) |
| No weights | 1,305 | 9.8 (4.1 to 15.8) | 2.4 (−3.5 to 8.5) | 6.7 (−0.5 to 14.5) |

### Other outcomes and other years

| Version | Job endings | Q1 | Q2 | Q3 |
| --- | --- | --- | --- | --- |
| Rent or mortgage alone | 1,305 | 9.4 (3.7 to 14.6) | 7.1 (1.4 to 12.2) | 9.9 (3.1 to 16.1) |
| Utility bill alone | 1,305 | 8.9 (3.3 to 14.5) | 5.6 (−0.1 to 11.2) | 7.9 (0.9 to 14.5) |
| Food shortage alone | 1,305 | 5.7 (0.2 to 11.8) | 0.5 (−5.2 to 6.8) | 1.1 (−6.5 to 9.1) |
| Food count, 0 to 6 (answers, not points) | 1,305 | 0.21 (−0.03 to 0.46) | 0.06 (−0.19 to 0.32) | 0.02 (−0.29 to 0.36) |
| The year after a July to December ending | 391 | 9.3 (−4.1 to 24.0) | 3.1 (−10.4 to 17.8) | 3.2 (−14.3 to 22.2) |
| Jobs that ended in 2020 or 2021 | 703 | 8.3 (0.2 to 18.8) | 3.6 (−4.6 to 14.1) | 4.9 (−5.2 to 17.0) |

Across the 18 versions measured in points, Q2 is never supported: 11 count against it and 7 are unsettled. Q1 is supported in 3 (lost only, reported savings, unlinked jobs added) and unsettled in 15.

**Two rows could tempt a reader.** For rent or mortgage alone, the Q2 range is above zero (7.1 points, 1.4 to 12.2). For lost jobs only, Q2 is 7.9 points (−2.1 to 17.6). Both are under the bar. With this many versions, one range clear of zero can turn up by chance. They are leads for a new plan on new data, not findings.

## Limits

- This is prediction, not proof of cause: people whose jobs end differ from those who keep them.
- Only 57% of people with a December job were seen again the next year. Weights adjust for the differences that were measured, not for the rest.
- Hardship is a yes or no for the whole household and the whole year, so some came before the ending. That can hide a real effect.
- Help from family, borrowing and food stamps are not in the score.
- It tests the money part of the measure, for jobs, in the United States. It says nothing about whether the score predicts who refuses an order, or about landlords, partners or other holds.

## How it was checked

- Before the run, the code was tested on made-up answers with a known truth, and rehearsed from start to finish on made-up files.
- After the run, Q1 and Q2 were recomputed with scores written earlier in separate code and separate extracts of the survey, using the survey's own weights: 7.6 and 1.7 points, against 8.8 and 2.3 from the frozen code with the same weights. The small differences probably come from how the two versions pick the borrowed paths and count income, which was not traced further. The conclusion is the same.
- Nothing in the plan or the code was changed after the first run. There are no amendments.
