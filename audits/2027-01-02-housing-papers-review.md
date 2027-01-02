# Review of the three housing trust papers, and what would make the trust work better (Jan 2, 2027)

Papers reviewed, as they stand on their pull request branches: **real estate transformation** (research-hub 60, test plans in research-update 323), **government integration** (research-hub 70, index files in bettertobest.github.io 27) and **independent financing** (research-hub 71). Nothing in the papers was edited.

## In short
- **The papers' arithmetic is sound and they mostly agree.** Three wording problems must be fixed before merging: one in the real estate paper, two in the financing paper.
- **Some of the weak results come from the trust's money rules, not from the idea.** With the same public money, better rules cut the share of 50-home trusts that ever pay a leaver late from 68% to about 2%, and from 84% to about 6% with downturns. This assumes payments and costs stay level.
- **The biggest risk to stable housing costs is running costs that rise faster than incomes.** In that case the paper's extra $75-150 a month per home is not enough. With better rules $50-75 is.
- **Most of what a household gains is the capped payment, not the credit.** In Cleveland, ten years of paying $1,031 instead of a recent mover's $1,171 is worth about $14,500, or $18,800 if rents keep outgrowing incomes as they did from 2001 to 2022. Ten years of credits at the national example's payment are worth $9,000 to $19,300 in cash.
- **The credit still does not beat a nonprofit rental with savings on money alone.** The same better rules help the rental too. A trust would pass the paper's money test if it ran about $21 a month per home cheaper than the rental, under 3% of running costs. Nobody has measured whether it would.

## Is each pull request ready?
| Pull request | Ready? |
|---|---|
| research-hub 60, real estate | After one must-fix sentence (R1). The should-fix items are short edits |
| research-update 323, test plans | Yes. Merge with 60. Every planned row was run and reported; the one amendment is dated and labelled exploratory |
| research-hub 70, government | Yes, after 60. Update the "draft" wording (G1) in the same edit |
| bettertobest.github.io 27, index files | Yes, with 70. It has no automatic check |
| research-hub 71, financing | No, not until F1 and F2 are fixed |

The proposed order works. A trial merge of 60, 70 and 71 conflicted only in the three generated `data/claims` files. Once those were regenerated, every check passed.

## Findings

### Real estate transformation
| # | Grade | Section | Problem | Suggested wording |
|---|---|---|---|---|
| R1 | **Must fix** | 4.9 (end of step 3), abstract, conclusion | The $75-100 and $150 a month were tested with payments and costs level for 30 years, and Sections 4.8 and 4.9 do not say so. If incomes rise 2.2% a year and costs 3.0%, $100 leaves 55% of trusts paying someone late, and $150 leaves 30% with downturns | "These tests hold payments and costs level for 30 years. In a later check, with incomes rising 2.2% a year and costs 3.0%, these amounts were not enough: at $100 a month 55% of trusts still paid someone late, and at $150 with downturns 30% did." Abstract: add "if costs rise no faster than incomes" after "$150 if downturns strike" |
| R2 | Should fix | Abstract, conclusion | Two budgets are mixed. The $52,100 grant and $18 of aid assume $40 a month for big repairs. The late-payment results assume $263 and an $80,700 grant | "With big repairs budgeted in full, the grant is $80,700, and the late-payment results use that budget." |
| R3 | Should fix | 4.9, step 4 | "That is the real choice between the two" is too strong. The rental's reserve runs out more often (7%, or 17% with downturns) because its rule pays tenants' accounts first, every month. A rental that refills its reserve first runs out as rarely as the trust (1-2%) | "This follows from the rental's fixed monthly deposit. A rental that refilled its reserve first would be as safe as the trust, and its tenants would save less in bad years." |
| R4 | Should fix | 4.9, step 1 | "Lumpy repairs do most of the damage" is true only under the current rules: reserves earn nothing, and the reserve must be full before anyone is paid | Add: "under these rules. Interest on reserves, a repair fund that starts with money in it, or a smaller loan removes much of the damage." |
| R5 | Should fix | 4.2 or "How to read the figures" | The base budget holds prices level but uses a 7.2% loan, a rate that already includes expected inflation | "Level prices with a 7.2% loan treat the loan as dearer than it would be. Costs that outgrow incomes work the other way." |
| R6 | Should fix | Conclusion | "$75-100 a month more per home would fix it" | "would meet the launch mark in the model, if costs rise no faster than incomes" |
| R7 | Should fix | Conclusion | "A third or more of the transfers were not settled within a year" fits 7 cents (35%) but not 15 cents with aid (about a quarter) | "a quarter to a third" |
| R8 | Should fix (small) | 4.8 | The text says 65% of transfers are settled; its three-trust table row says 64% | Use 64% in both |
| R9 | Pilot | 5.5 | Departures, repairs, arrears and lawfulness are already listed as pilot questions | No change |

### Government integration
| # | Grade | Section | Problem | Suggested wording |
|---|---|---|---|---|
| G1 | Should fix, when 60 merges | 4.5, references | Calls the real estate paper a "draft revision" and "Draft, pull request 60" | Cite the published page |
| G2 | Should fix | 4.5 table | Hardship payments are missing from the order of payment | "... then the trust's reserves, then hardship payments (up to 25% of a household's credits a year, with no wait), then residents who are leaving, in the order they asked." |
| G3 | Should fix | 4.5 table | "Yes, to heirs or another PTH resident" allows trading between residents. The reference charter has no such rule, and its Section 2.5 warns that trading credits, or weighting votes by them, weakens the trust's legal position | "Yes, to heirs. Credits also move with a household to another PTH home. Passing them to another resident would need a charter rule and legal advice." |
| G4 | Should fix | 3.7 | Gives 354 years without saying why the financing paper says 361 | "The financing paper gives 361, because it adds growth once a year and uses a slightly different range of households." |
| G5 | Should fix (small) | 4.6 | Cites "(Census, 2025)" for renter income; the reference list has it as 2026 | "(Census, 2026)" |
| G6 | Should fix (small) | 4.5 table (also financing 5.5) | Votes weighted by credits are offered as an option, which is the charter's choice, but the legal risk above is not mentioned | Add: "Weighting votes by credits may make them look more like securities, so it needs legal advice first." |
| G7 | Pilot | 7.5 | The $8,000 a year of household wealth is flagged as an assumption. The modeled credit grows about $1,900 a year | No change needed; the flag is clear |

### Independent financing
| # | Grade | Section | Problem | Suggested wording |
|---|---|---|---|---|
| F1 | **Must fix** | 5.2, 5.3, 9.1 | Examples count one credit as one dollar, against the decided 15 cents (7 cents funded in cash) | 5.2: "151,200 credits, about $22,700 at 15 cents, of which about $10,600 would be funded in cash." 9.1: "57,600 credits per household, about $8,600 at 15 cents and $4,000 in cash"; for 50 households, "2.88 million credits, about $432,000 at 15 cents", in place of "$2.88M". 5.3: "A $400,000 home would need about 2.7 million credits at 15 cents, so sell-in needs its own rule before it is tested." |
| F2 | **Must fix, when 60 merges** | 3.4, 4.5, 5.5, 6.4, conclusion, references | Calls the real estate paper "pull request 60, not yet merged" and the government paper "a draft". The government paper is already published | Cite both as published papers |
| F3 | Should fix | Date line | Says "revised December 22, 2026", but the text has January 2 changes | "revised January 2, 2027" |
| F4 | Should fix | 9.1 | Compares with "$70,000 over 20 years used as a target in other papers". The real estate paper now calls that one example at the old 40 cents | Delete the sentence, or: "An earlier $70,000 figure used 40 cents a credit and is withdrawn." |
| F5 | Should fix | 5.5 | "Transfer: only to another PTH participant" | Use the wording in G3 |
| F6 | Should fix | 5.5 | "About 65% of such transfers were settled" comes from the simpler charter. Under the complete charter it is 54% at 7 cents | "about 65%, or 54% under the complete charter" |
| F7 | Should fix (small) | 6.4 | "$75 to $100 ... $150 ... roughly 5% to 10% of a $1,426 payment"; $150 is 10.5%. R1's condition applies here too | "roughly 5% to 11% ..., if costs rise no faster than incomes" |
| F8 | Pilot | 5.3, 5.4 | Buy-in and sell-in settings that work have not been found | Already stated |

**What agrees:** the $125,000 home, its $1,426 payment, $746 running costs, loans, grants and reserve; credit values and the older 40 cents; each charter deciding votes; the five-year wait, loss rule and half-the-fund yearly limit; the 3% gap with the rental; the growth timelines. Nothing modeled is presented as evidence from real trusts, and only pay-in is described as tested at this depth.

## What would make the trust work better
Plan written before the runs: `prereg/2027-01-housing-improvement-levers.md`. Results: `audits/s172/results.json`. Same homes, same public money, 200 simulated networks of three 50-home trusts per row, 7 cents a credit. Every row in the two tables of trusts paying late was repeated on fresh random draws; where the two disagreed, the fresh figure is shown.

**Trusts that ever pay a leaver late or short in 30 years** (the papers' launch mark is 10%)
| Money rules, no extra public money | Level prices | Level, with downturns | Costs outgrow incomes | Costs outgrow incomes, with downturns |
|---|---|---|---|---|
| As in the papers | 68% | 84% | 99% | nearly all |
| Five better rules | 12% | 30% | 26% | 47% |
| Better rules, 12 months of reserve kept, 6 used to borrow less | 2% | 6% | 9% | 21% |
| Better rules, 9 months kept, 9 used to borrow less | 0-1% | 2-3% | 6% | 15% |

The last two rows were added after seeing the first results, so they are leads to confirm. They use four of the five rules; sharing surplus sooner added nothing once the others were in place. "Costs outgrow incomes" means incomes and payments rise 2.2% a year and costs 3.0%.

**What each change does** (average contribution in points, without and with downturns)
1. **Let the reserves earn interest: -41 and -39.** Each home has about $23,600 set aside that the papers leave earning nothing. At 2% above inflation it brings in about $39 a month, close to the whole $45 surplus. [Inflation-protected Treasury bonds](https://crowdfundedwealth.com/articles/tips-yields-december-2026-real-yield-curve-5-10-30-year-auctions) paid about 2.8% in December.
2. **Start the repair fund with money in it: -10 and -11.** Six of the 18 reserve months go there on day one.
3. **Share one repair fund across trusts: -3 and -1**, and no gain once the others are in place.
4. **Return unused repair money, and share surplus sooner: -1 to -2 each.**
5. **Use idle reserve to borrow less.** Under the papers' rules, cutting the reserve from 18 months to 6 left late payments unchanged, because the reserve protects the building and not the leavers. Nine months of it in the home instead of the bank lowers the loan payment by about $80 a month. The cost is a thinner cushion: if costs outgrow incomes, 5-16% of trusts run out of reserve at some point, against 26-46% under the present rules.

**If costs outgrow incomes, extra support needed per home each month:** under the papers' rules $150 still leaves about 15% of trusts late, and 30% with downturns. With the five better rules $50 meets the mark in normal times and $75 with downturns. If costs only keep pace with incomes, the better rules need no extra support at 7 cents; at 15 cents about 2% are late, or 14% with downturns.

**What lowers the monthly payment** (from $1,455, the payment that carries the home with repairs budgeted in full and 7 cents set aside)
| Change | Payment |
|---|---|
| Property tax exemption (assumed to cut running costs 25%) | -$207 |
| Big repairs at $150 a month instead of $263 (newer or inspected homes) | -$125 |
| Running costs 10% lower | -$83 |
| $10,000 more grant | -$75 |
| Loan at 5% instead of 7.2% | -$70 |
| Reserves earning 2% above inflation | -$44 |
| Empty homes and missed payments at 3% instead of 5% | -$30 |
| 40-year loan | -$21 |
| All together | $864, or 18% of the median renter's income |
| All but the tax exemption and extra grant | $1,092, or 23% |

Once the loan is repaid after year 30, the same budget needs $1,121 instead of $1,455. The real estate paper does not mention this, and it is a real long-run case for the trust. If costs only keep pace with incomes, reserves earn interest and credits stay at 7 cents, payments could also grow about 1 point a year slower than incomes: a household starting at 30% of income would pay about 25% after 20 years. If costs outgrow incomes by 0.8 points, that room shrinks to 0.2.

**Against market rent.** The $14,500 above assumes rents rise with incomes. Renters who have stayed put since the 2010s pay $931 in Cleveland and would lose about $7,000-10,000 over ten years by moving in. Public cost per household-year is higher than rent help over 30 years ($7,700 against $3,500 if rents outgrow incomes by 0.8 points). From about 45 years on, the trust is cheaper if rents outgrow incomes by 2 points a year. At 0.8 points it is cheaper only over 60 years, with running costs rising no faster than incomes and a 2% discount rate.

**Against a rental with savings on equal terms.** When both earn interest and both refill the reserve first, trust residents end with less in three of four settings (while the trust itself holds more) and with more in one. Neither is better overall. What shared credits do is let the building hold a smaller reserve than a rental that pays a fixed deposit.

## Factors nobody has measured
Each line changes one thing, with the five better rules, downturns and no extra money. The starting point is 30% of trusts paying late.
| Factor | If it moved this far | Trusts paying late | How a pilot would measure it |
|---|---|---|---|
| People stay longer | 5% leave a year, not 10% | 9% | Move-outs in the trust and in the matched rental |
| Running costs | 5% lower / 5% higher | 6% / 64% | Cost per home, by line, in both |
| Care of the homes | Big repairs 20% lower / higher | 5% / 59% | Yearly inspection score and repair spending |
| Missed payments | Half / double | 14% / 69% | Arrears per month |
| Filling homes | Half as fast / half as fast again | 53% / 20% | Days empty |

- **These are where a trust could do better than earlier programs.** If a shared stake made people stay longer or look after homes better, the gain would show here. A saving of about $21 a month per home that the rental does not get is enough to pay leavers 25% more at equal public cost, the paper's own money test.
- **Evidence so far is thin.** Cincinnati's evaluators could not separate the credits from the rest of their program. A search found no study comparing running costs in resident-controlled and ordinary rentals home by home.
- **Not counted in any budget:** fewer evictions and forced moves, shelter and health costs avoided, children staying in one school, group insurance and bulk buying, energy upgrades. They cannot be claimed until measured. The first pilot could record them at little cost.

## Suggested next steps
1. Make the must-fix and should-fix edits, then merge in the proposed order.
2. Write a confirming test of one improved charter (interest on reserves, a funded repair reserve, a 9-12 month reserve, a smaller loan), for the rental as well. If it holds, add it to the real estate paper as a new section.
3. Add two scenes the papers lack: payments after the loan is repaid, and payments that grow slower than incomes.
4. Add move-outs, arrears, days empty and repair condition to the pilot's outcomes, with the $21 a month as the target to detect.

## Checks run
- `build_real_estate.py --check`, the 15 charter cases and `check_claims.py` pass on each branch and on the trial merge. Automatic checks are green on 60, 70, 71 and 323.
- PDFs match their pages word for word. Sampled tables in Sections 4.3, 4.6, 4.8, 4.9 and 5.5 match the data files.
- Links open, apart from sites that block automated readers and pages that go live when these requests merge. Three key outside figures were confirmed by search: the [$3,155 repair need](https://archives.hud.gov/news/2011/PH_Capital_Needs.pdf), [$8,950 running costs](https://www.yardi.com/news/press-releases/multifamily-expenses-increase-above-trend-levels-reports-yardi-matrix/) and the [7.21% loan rate](https://globenewswire.com/news-release/2026/12/24/3427322/0/en/mortgage-rates-average-7-21.html). Renter income ($57,048) matches the saved Census file. Not every reference was read for support.
- The drafts match the branches, except the financing draft, whose main tab is the December 22 text. No owner comment or edit is missing from a branch.
- No personal information beyond the contact email already on the papers.
- The added test code gives output identical to the original with its switches off (185 of 185 runs). Free, on the session machine; Kaggle was not needed.

## Limits
Departures, arrears, repairs and downturns are all assumed. These results show how money rules behave, not what residents do. Interest at 2% above inflation is not guaranteed for 30 years, and a lender or regulator may insist on a larger reserve. [Costs for tax-credit housing](https://www.prweb.com/releases/affordable_housing_rental_income_operating_expenses_jump_sharply_in_2019/prweb17440111.htm) rose about 3.0% a year from 2010 to 2019; other periods differ.

## What was applied (Jan 2, 2027)
The owner chose to have the fixes made and the papers merged in order. Every must-fix and should-fix row above is in the published papers. Merged: research-hub 60 with research-update 323, research-hub 70 with bettertobest.github.io 27, then research-hub 71. The wording differs from the suggestions in these places:
- **R1:** the new paragraph also says that the later check used 7 cents, and that its rows were added after other results had been seen. The same condition was added to the government paper's Section 4.6.
- **R7:** "a quarter to a third, or nearly half at 7 cents under the complete charter". The second test gives 55% settled, which the first wording left out.
- **F1:** the same mistake was also in Section 2.4 ($84,600 a year for the five homeowners is 84,600 credits, about $12,700). The 5.3 table counted 400,000 credits as $400,000, so cash plus credits is now about $460,000 of obligations and not $800,000. It still does not balance.
- **F6:** 55% and not 54%. The financing paper uses the five-year wait, which gives 54.7%; 53.8% is the version where a fifth vests each year.
- **Also:** a corrections entry for the financing paper, which had none for its January changes.

R9, G7 and F8 needed no change.
