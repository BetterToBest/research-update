# Preregistration: what else is at play when a job ends? (exploratory follow-up)

Committed Dec 24, 2026, after [the main check](2026-12-leaving-score-check.md) was run and [published](../audits/2026-12-24-leaving-score-results.md), and before any hardship answer was looked at by the factors below. The code is frozen with it: `prereg/checks/leaving-score/followup.py` and `fetch_followup.sh`. They use the main check's code unchanged.

**This follow-up is exploratory.** The main result is known: the score did not pass. Nothing here can change that verdict. The same people are used again, so anything found is a lead for a new plan on new data, never a pass.

## Why

After the main result, Duke Johnson asked whether support from a partner, moving somewhere cheaper, or gig work that goes unreported could be at play, and asked for everything that can be evaluated to be evaluated.

## Questions

- **A. Can the score be fixed?** Does any better version of it pass the main check's rules?
- **B. What else goes with hardship after a job ends?**
- **C. Does the main result change** when everything known beforehand about the person and place is allowed for?
- **D. Does the score work for some groups** and not others?
- **E. Does it match other kinds of strain,** or hardship the year after?
- **F. Does the score add anything** once savings, income and the other factors are known?

No prediction is made.

## Data

The same SIPP files, people, weights and hardship answers as the main check, for jobs that ended in 2018, 2019, 2022, 2023 and 2024. Local prices are the [Regional Price Parities](https://www.bea.gov/data/prices-inflation/regional-price-parities-state-and-metro-area) of the US Bureau of Economic Analysis, for the metropolitan and the other part of each state, each year.

| File | SHA-256 |
| --- | --- |
| PARPP.zip | `46e0d608b3927433435f818c61d3f82d1a638838f12a0ba6894d2096df5ca3a8` |
| SARPP.zip | `41de98591cd98b9b89127f576c62ccfc39a23847ade62b97d2db33997bfb492e` |

## Design

**A. Versions of the score.** Each changes one thing, then all are combined.

| Version | What changes |
| --- | --- |
| Partner's pay not shared | A partner's pay is left out of the household's other income |
| Food stamps counted | Their value before the ending is added to other income |
| Local prices | The budget is raised or lowered to local prices |
| Medical costs | The household's premiums and out-of-pocket costs are added to the budget |
| The whole household responds | The borrowed paths follow all household income and food stamps, not only the person's new pay and benefits. This lets in a partner who starts or stops work, gig work and other help that was reported |
| All fixes together | The last four at once, with the partner's pay shared |
| Hindsight, 12 months, and up to December | Not a forecast. Uses the household's own later income, food stamps, size, housing status and place, so moves count. It asks whether the shortfall in money tracks hardship even when it is known |

**B. Factors.** Among people whose job ended, each factor's own link with hardship, one at a time.

- *Known before:* partner with pay, partner without pay, child at home, renter, no college degree, woman, under 40, Black, Hispanic, disability, fair or poor health, no health insurance, food stamps, local prices, unsecured debt over a month of basics, medical costs over 10% of basics, savings under 3 months, household income below the basics, other income below the basics.
- *Seen afterward, by December:* moved, moved and pays less for housing, self-employed or other non-employer work, no pay reported, partner earns more, unemployment benefit, lump sum such as severance, time without health insurance, job ended in January to March.

**C.** The main check's three questions, with the factors known before added to the regressions: first people and place, then savings and income too.

**D. Groups known before:** partner with pay or not, child or not, renter or owner, college degree or not, under 40 or not, local prices above or below the national level.

**E. Other outcomes:** savings used up, unsecured debt up by a month of basics or more, starting food stamps, and time without health insurance, all in the year of the ending. Also the main hardship outcome the year after, for jobs that ended in 2018, 2022 or 2023.

**F. Ranking race.** Models with and without the score predict hardship for people left out of the fitting (ten groups of households). The measure is how often the model ranks someone with hardship above someone without.

## Analysis

- A, C and D use the main check's regressions and weights. B uses the same regression twice: with only the year and earlier hardship allowed for, and with the score, H₀, savings and income as well.
- **95% ranges:** households redrawn 1,000 times (400 for F, refitting every model each time).
- **Many looks:** with 28 factors in B and 12 group differences in D, some would clear zero by chance. Both sets are adjusted together with Holm's method.

## Decision rules

| Part | What is said |
| --- | --- |
| A | A version is a **lead** if questions 1 and 2 both meet the main check's "supported" rule (10 points or more, range above zero). Otherwise it does not rescue the score |
| B, D | A factor or group difference is **clear** if it holds at 5% after the adjustment, in the fuller regression for B. Otherwise it is reported as not settled |
| C, E | The ranges are reported beside the main result, with no verdict |
| F | The score **adds something** if the gain's 95% range is above zero, and the gain is worth having if it is at least 0.02 |

## What had been seen before this was committed

- All results of the main check.
- Counts of partners, moves and gig work among people whose job ended: 47% had a partner with pay, 195 of 1,420 moved, and 108 reported self-employment or other non-employer work.
- **The first four outcomes in E.** They are not in the locked hardship files, so a rehearsal of the code showed them. High scorers more often started food stamps (8.9 points, 2.5 to 16.7) and more often spent time without health insurance (19.8 points, 10.2 to 29.0). Savings used up and debt showed no clear gap. Those four are therefore descriptions, not tests.

No other hardship answer had been looked at by any factor here. The rehearsals used made-up hardship answers.

## Tests before the run

On made-up answers: a planted 8-point effect of having a partner with pay was recovered (8.2 points on average), a score that adds nothing was never called a gain in 48 made-up data sets, and the hindsight score equals the forecast score when the forecast is right.

## What cannot be evaluated with this survey

- **Work nobody reported.** Only its shadow can be looked at: people who reported no pay at all afterward.
- **Help from family and friends.** The survey asks only about help to buy food, and very few people say yes.
- **Prices in a particular town.** The public files give only the state and whether it is a metropolitan area.
- **Which came first,** the ending or the hardship, within the year.

## Reporting

Run once, as frozen, on the session machine, at no cost. Every result is published in this repository with the full output file.

## Amendments

Dated, with the reason, below this line. Nothing above changes after the first run.
