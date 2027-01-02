# Preregistration: does a score of what leaving a job costs match the hardship that follows?

Committed Dec 24, 2026, before any hardship answer was joined to a job ending or to the score. This check uses a public survey, not the simulation. The code is frozen with it: `prereg/checks/leaving-score/` (`fetch.sh`, `check.py`, `test_check.py`, `inputs.json`). Duke Johnson asked for it to be published and run. The score comes from an unpublished draft paper of this project.

## The score

The score **U** is the number of full days of basic living that leaving a job would leave uncovered, over the first year, beyond what would have gone uncovered anyway.

For each day t of the year after the job ends, u(t) is the share of that day's basics that the day's income and the remaining savings do not cover. Income is used first, then savings; left-over cash is saved. Call it u₁(t) if the person leaves and u₀(t) if they stay, with the same starting savings.

- U = the sum over 365 days of max(0, u₁(t) − u₀(t))
- H₀ = the hardship already there in the job, here the sum of u₀(t)

U is an average over many possible times to find new income, because nobody knows theirs in advance.

## Questions

- **Q1. Does hardship follow the score?** Among people whose job ended, is hardship more common for those scoring 30 days or more than for those scoring under 1 day?
- **Q2. Is it about leaving?** Is that gap wider than the same gap among people who kept their jobs? This matters most, because U claims to measure the hardship that leaving *adds*.
- **Q3. Does it add to counting savings?** Is the gap in Q1 still there among people with less than three months of savings?

Prediction: yes to all three.

**Already known.** McKernan, Ratcliffe and Vinopal ([Urban Institute, 2009](https://www.urban.org/research/publication/do-assets-help-families-cope-adverse-events)) used the 1996 and 2001 rounds of the same survey to follow families with children. After an involuntary job loss, 44% of families with little savings were deprived in two or more ways, against 16% of other families. A yes to Q1 alone would therefore not be news.

## Data

The US Census Bureau's Survey of Income and Program Participation (SIPP), [public files for 2018 to 2025](https://www2.census.gov/programs-surveys/sipp/data/datasets/), which cover the years 2017 to 2024. Each household is interviewed once a year for up to four years. Checksums (SHA-256) of the files used:

| File | SHA-256 |
| --- | --- |
| pu2018_csv.zip | `ab26c1eca7dbe021cff81b9a2522caffad02e9fd23a40dba6c7741039ce176ba` |
| pu2019_csv.zip | `c648b45506b5c5ca76386c379b561ab34fc6cb81a9817abb00721f43bfa18ea2` |
| pu2020_csv.zip | `7e6f2b6c7913f9c1e9ed6cf0b644b479981633902411efa488094f3ccdc3a693` |
| pu2021_csv.zip | `3fde59d11af2ada49ed3fd92db61427d5f7c85bf66bb7fa38c5992d5ac9782ca` |
| pu2022_csv.zip | `0b165cdbc5fd0d6df307488c82b6b7435fd6ef08b46eb4e5cc22e7cb5a981213` |
| pu2023_csv.zip | `9c5363d56aca2041db20d46d17b81e9be931eb5b18bd5f5238b367d2dd7fb74b` |
| pu2024_csv.zip | `3a78b26988c76c02b9e206f72507390fb6ec9dac7974ec31aa90abc9d9809764` |
| pu2025_csv.zip | `570798a6f512c8f82af311ee01a1668d178063c9076c18a05bc3a5a0039b67ed` |

## Design

**Who is counted.** People aged 25 to 59 with an employer job in December, in a household due another interview, who were seen again the next year. The job is their best-paid one that December. A person counts once for each year they qualify.

- **Job ended:** that job ended between January and June of the next year. *Lost* means closed or moved, slack work, position abolished, temporary job over, fired, or another involuntary reason. *Left* means bad conditions, family, health, or another personal reason.
- **Kept the job:** still held it the following December.
- **Not in the main result:** people who moved straight to another job, retired or went to school; endings from July to December; and jobs whose record does not link to the next year.

January to June is used because hardship is recorded for the calendar year. Jobs that ended in 2018, 2019, 2022, 2023 and 2024 decide the result. Those that ended in 2020 and 2021 are reported separately, because [federal additions of $600 and then $300 a week](https://pandemicoversight.gov/news/articles/how-much-money-did-pandemic-unemployment-programs-pay-out) to unemployment benefits broke the usual link between lost pay and unpaid bills.

**How each person is scored.** Everything about the person comes from before the ending.

| Part | What is used | Basis |
| --- | --- | --- |
| Cost of the basics | The official Supplemental Poverty Measure budget for the year before, by renter, owner with a mortgage or owner without, [as corrected July 17, 2026](https://www.bls.gov/pir/spm/spm_thresholds_2024_correction.htm) (older published series for 2017 and 2018), adjusted for family size with the [Census Bureau's three-part scale](https://www2.census.gov/programs-surveys/supplemental-poverty-measure/datasets/spm/spm_techdoc.pdf) | External source |
| Savings | Household bank, savings and money market accounts and certificates of deposit on December 31 | Survey |
| Income that stops | Average monthly pay from the job, October to December, before tax | Survey |
| Income that stays | All other household income, same months | Survey |
| Income that replaces it | Other people's monthly new pay plus unemployment benefits, as a share of their old pay, for 12 months | Survey |

Money within a month is taken to arrive evenly. The replacement income is **borrowed**: for each person, every path is used from people in other households whose job ended the same way (lost or left), with pay in the same third and the same age group (under 40, or 40 to 59). Paths come from the five normal years. Where a path is seen for less than 12 months, its last month is carried forward. A path never exceeds three times the old pay. People who kept their jobs are scored as if the job had ended, averaging lost and left in the proportions seen among those whose job ended.

**Three bands:** under 1 day, 1 to 29 days, 30 days or more.

## Outcomes

**Primary.** In the year the job ended, the household did at least one of these, as answered by the household itself: did not pay the full rent or mortgage; did not pay the full gas, oil or electricity bill; had low or very low food security (two or more yes answers of six). Answers the Census Bureau filled in are dropped, because it [advises against using some of them](https://www.census.gov/programs-surveys/sipp/tech-documentation/user-notes/2023-usernotes/2023-hot-deck-alloc-bias.html). The same outcome for the year before is the starting point, under the same rule.

**Secondary, never deciding.** Each of the three hardships alone and the 0-to-6 food count; hardship the year after an ending in July to December of 2018, 2022 or 2023; forecast against actual income after the ending; the 2020 and 2021 endings; and how well U ranks people beside months of savings and income.

## Analysis

- **Q1:** weighted linear regression among people whose job ended. Outcome: hardship. Terms: the middle band, the top band, hardship the year before, any H₀, H₀ in years, and the year of the ending. The answer is the top-band term, in percentage points.
- **Q2:** the same regression among people who kept their jobs. The answer is Q1's top-band term minus theirs.
- **Q3:** Q1's regression among people whose savings cover less than three months of the basics.
- **Weights:** the survey's December weight before the ending, raised for people like those who dropped out or gave no hardship answer (by year, pay third, age group, owner or not, and hardship the year before).
- **95% range:** households are redrawn 2,000 times (seed 20261224). Each time the borrowed paths, scores, bands, weights and regressions are redone. The pay thirds are held fixed. As a second method, Q1 to Q3 are also given with the Census Bureau's 240 replicate weights (Fay's method, 0.5), scores held fixed.
- **No correction for three questions.** The main claim needs Q1 *and* Q2, which makes it harder to pass, not easier.

## Decision rules

The smallest gap worth having is **10 percentage points** (a design parameter). If about 100 days without basics does not raise the chance of even one missed bill or food shortage by that much, U is not a useful measure of hardship.

| Verdict | When |
| --- | --- |
| Supported | The estimate is 10 points or more and the 95% range is all above zero |
| Counts against | The whole 95% range is below 10 points |
| Unsettled | Anything else; reported as "we cannot tell", never as "no effect" |

| Result | What is said |
| --- | --- |
| Q1 and Q2 supported | The score passed its first check, with the limits below |
| Q1 supported, Q2 counts against | It finds people already struggling, not what leaving costs; the claim is withdrawn |
| Q1 counts against | It fails as a measure of hardship; it is dropped or rebuilt |
| Q3 counts against | Counting months of savings does the job, and the simpler rule is recommended |
| Any other mix | The check could not tell, and nothing is claimed from it |

**How often this gives a clear answer.** The final code was run on made-up hardship answers laid over the real people, 400 times a row, for Q2:

| True extra hardship | Supported | Counts against | Unsettled |
| --- | --- | --- | --- |
| None | 1% | 73% | 27% |
| 5 points | 13% | 23% | 63% |
| 10 points | 51% | 2% | 47% |
| 15 points | 89% | 0% | 11% |
| 20 points | 99% | 0% | 1% |

The 95% range is about 8 points either way for Q1 and Q2, and 9 to 10 for Q3.

## Side checks (always reported, never changing the verdict)

Basics at 75%, 125% and 150% of the budget; the household's own rent and utilities plus the USDA Thrifty Food Plan as the budget; stocks and bonds counted as savings; all money before the ending cut by 15% to stand in for tax; lost only; left only; only households whose savings figures were all reported; people with an unlinked job and no work in January counted as job endings; only paths seen for all 12 months; survey weights alone; no weights; and U in days instead of bands.

## What has been seen before this was committed

- The survey's guides, question lists and error notes.
- Counts, savings, incomes, job endings and scores. In the five deciding years: 1,420 people whose job ended (1,004 under 1 day, 76 at 1 to 29, 340 at 30 or more) and 23,789 who kept it.
- Yearly hardship rates for *all* people aged 25 to 59 (15% to 21%), and how many answers were reported (about 93% each year). These are not split by job ending or score.
- The secondary income forecast, which holds no hardship answer, showed up while the code was tested: the household's budget was 95%, 87% and 69% covered in the three bands, against forecasts of 97%, 73% and 58%.

Hardship among people whose jobs ended, and hardship by score, had **not** been looked at.

## Limits known in advance

- It is prediction, not proof of cause: people who lose jobs differ from those who keep them.
- Only 57% of people with a December job were seen again the next year, and 15% of those have a job record that does not link.
- The hardship answers are yes or no, for the whole household and the whole year, so some hardship came before the job ended.
- In about a third of households, part of the savings figure was filled in by the Census Bureau.
- Food stamps, borrowing and help from family are left out of the score.
- It says nothing about whether U predicts who will refuse an order, or about any relationship other than a job.

## Reporting

It is run once, as frozen, on the session machine, at no cost: `python3 check.py prep DATA`, then `python3 check.py run DATA results.json`. Every result above is published in this repository, whichever way it goes, with the full output file beside the report.

## Amendments

Dated, with the reason, below this line. Nothing above changes after the first run.
