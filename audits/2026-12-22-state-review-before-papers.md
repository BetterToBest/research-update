# State of the research before the papers are corrected (Dec 22, 2026)

A review at Duke's request: what needs attention before the paper bodies are corrected (S25), and what else can be measured. It read the plan, ledger, preregistrations and audits, the Hub's claims ledger and paper texts, and the simulation's reports, code and release data. **No study was run and no page was changed.** The only engine runs were seed 1-3 checks of whether designs run on the release engine (accounting, random draws, finite output) and how long they take; no outcome was read.

## In short
The simulation's own release is in good order: one engine (v5.9.23, `50bc51d`), 500 seeds, preregistered, deposited. The gaps are where the papers claim things that release never tested. Four measurements would settle most of them, all free on the session machine. Two further problems need no measurement: the reference lists, and claims made in words.

## A. Worth measuring before the papers that depend on it

### 1. The programme against other designs at equal cost (most important)
- The release compares the programme only with *no programme*. The last equal-cost comparison is on the v5.6 engine (`compare.html`), and it is unfavourable on its main measure: paid for with new money, Reference, 20 years, Compassionism lowers poverty severity by 6.80, a basic income of the same cost by 7.85 and a negative income tax by 8.05. It is favourable on prices: 41.8 points a year against 62.4 and 75.4.
- The papers claim the opposite or more. `cco-ptf-integrated-framework.html`, conclusion: "producing superior poverty reduction outcomes compared to existing benchmark programs". `economic-modeling-simulation.html`, section 11.3, tabulates a $1,200 basic income, a larger EITC and a job guarantee with poverty and work figures that no run produced. `dual-currency-inflation.html` and `wiki/faq.html` say the design avoids a basic income's inflation.
- The v5.6 result cannot be carried over. The release assumes full backing (every dollar matched by new output), holds wealth by asset class and has a different safety net and pay. Which design comes out ahead on the release is unknown.
- Feasible with no engine change: basic income, negative income tax and asset endowment rows each ran beside the release's no-programme row and passed the accounting, draw and finiteness checks (seed 1, Reference), under three ways of paying.
- Suggested design: each comparator sized to the cost of the full-coverage design and of the opt-in design; backed shares 0, 0.5 and 1, applied equally to every arm (fairness), and the wage contribution; three environments; 20 and 40 years; seeds 1-500. About 5 hours on 4 cores (1.42 s per row and seed at 40 years, measured with 4 processes running).

### 2. What each part of the design adds, on the release engine
- The only measurement (study `s36-synergy`, engine `ce8d030`, before the round-2 rebuild) found that the Basic Unit accounts for 96-98% of the gain on basic living and the cost of living in the headline cell, and that the parts **overlap** rather than reinforce each other. Material synergies on those two outcomes appeared only in one corner (Adverse, 40 years, the other wage yardstick).
- The Hub does not state this. `cco-ptf-integrated-framework.html` says "we demonstrate synergistic effects ... that amplify poverty reduction"; similar sentences are in `economic-modeling-simulation.html`, `integrated-digital-governance.html`, `universal-implementation-framework.html` and `research-summary.html`. Research rule 4 allows a synergy claim only where the interaction's interval excludes zero.
- The release engine has since gained open access to the community businesses, their running costs, wealth by asset class and full backing, which are the places where the other parts could matter more. So the old shares should not be quoted as today's, in either direction.
- Feasible: the release row runs and passes the same checks with each part, and all four parts beside the Basic Unit, switched off (seed 1, Reference and Stress). The full factorial is 32 combinations for each design (48 distinct), about 7 hours on 4 cores.

### 3. A check against real events
- The history check (2008-2012 and 2020; `dev/reports/v5-34-history-check.md`) was last run on the v5.6 engine in October. Direction matched, but the poverty rise was 2.6 times the official one, and the model's safety net absorbed 0.5% of it against 73% in the data. The findings page does not mention this check or its miss. Rule 2 (publish every result) asks for it.
- Rerun it on the release engine (minutes), and add one new test the model was not built on: the 2021 child tax credit. Census's supplemental child poverty rate was 5.2% in 2021, and 9.2% is the figure with no child credit at all; without the 2021 expansion alone it would have been about 8% (corrected Dec 22: this note first read 9.2% as the rate without the expansion). The model already has the credit's 2025 rules and counts children below the official line; it needs the 2021 amounts behind a switch. Census is revising its 2019-2024 supplemental rates after a threshold error, so the benchmark must be the revised figure. The model has no supplemental measure, so only the size and direction of the change can be compared.
- This matters to a reviewer: the model has many internal checks and few external ones.

### 4. Children
- The release engine records children below the cost of living, below 30 days of basic living and with too little household wealth. The findings page's release section reports none of them; the last published child figures are from v5.6.
- The main rows were stored with every key, so this should need only the deposited files (`r2-m-*-50bc51d`), not a run. To confirm when they are opened.

## B. Needs attention, no measurement

### 5. The reference lists have not been verified, and some entries look wrong
- 15 papers carry 285 reference entries (248 distinct). None has a DOI or link. The claims ledger checks figures, not references, and no audit has checked whether the references exist.
- Eight entries that looked doubtful were searched by title. None was found as cited:

| Paper | Entry as cited | What the search found |
|---|---|---|
| CCO-PTF framework | Thomas & Chrystal (2022), "Relative utility pricing and the golden ratio", *Journal of Consumer Economics* 45(4) | Two 2013 papers by P. Thomas and A. Chrystal in the *American Journal of Industrial and Business Management* 3(8). This is the paper's stated basis for the phi multiplier |
| CCO-PTF framework | Berman & Reamy (2021), *Alaska Public Policy Review* | Berman & Reamey (2016), "Permanent Fund Dividends and Poverty in Alaska", ISER |
| Digital governance | Zhang, Li & Wang (2025), *Information Systems Research* 36(1) | Not found |
| Cultural value | Zhang, Wang & Liu (2025), "Innovation or reinvention? Digital currencies and cultural value systems" | Not found. A 2025 paper by Lusi, Lorenz & Pappel, on public sector digital infrastructure, has the same opening title |
| Drug policy | Wilson, Martinez & Chen (2024), *Annual Review of Public Health* 45 | Not found |
| Drug policy | Substance Abuse Policy Research Group (2024), *Addiction Policy Review* 12(4) | Not found |
| Drug policy | Harm Reduction International Coalition (2023), *International Journal of Drug Policy* 89 | Not found |
| Drug policy | Recovery Community Organization Institute (2024), *Journal of Addiction Medicine* 18(3) | Not found |

- These eight were picked because they looked doubtful, so they say nothing about the share of the 285 that is wrong. Many others are well-known works. A web search that finds nothing is not proof that a paper does not exist; a DOI registry check (Crossref) is the right test. This session's network does not allow Crossref.
- For an outside reviewer, a reference that does not exist is worse than an unsourced figure. Check every entry of a paper in the session that corrects it, and remove or replace what cannot be found.

### 6. Claims made in words are in no work list
- `data/claims.csv` holds figures, so a sentence with no number is not in it. The "superior poverty reduction" and "synergistic effects" sentences above have no row. Others: "outperforms existing benchmark systems across multiple effectiveness metrics" (CCO-PTF framework); "integrates four proven systems" (universal framework); "The framework demonstrates superior performance compared to alternative poverty reduction approaches" (economic modeling).
- A paper could therefore reach "every figure kept" and still claim what the evidence contradicts. In S25, read each paper's claims as well as its figures.
- Several papers also keep a withdrawn claim in place with a note beside it saying that no run produced it. The rewrite should remove the claim and leave the history to the corrections page.

### 7. The drug policy paper needs a decision about its basis
- 287 of its 367 figures have no basis found, including both cost tables and the headline net benefits. It cites no simulation figure, so nothing in part A holds it up.
- It is also out of date. It gives 107,543 overdose deaths for 2024; that is the provisional 2023 count, and CDC's final 2024 count is 79,384. It treats Oregon's Measure 110 as current; Oregon made possession a crime again on Sept 1, 2024.
- The regulatory scenario's savings appear shifted by one row: "enforcement savings" ($1,897B) equals the prohibition table's *incarceration* total, and "incarceration savings" ($1,539B) equals its *social and health* total.
- Recommendation: rebuild the cost side from public series (federal drug budget, prisoner counts, CDC deaths) with ranges, and remove the integrated scenario's added benefits ($890B, $340B, $280B, $450B), which nothing measures.

### 8. Two reviewer-facing pages describe the earlier release
`ECONOMIST-REVIEW.md` and `model-card.html` describe v5.9 (`104691f`) and call the supply limit and partial wage indexation "planned". Both were studied in November and are on the findings page. Update them before the expert review pack (S118).

## C. Looked at and not recommended now
- **Results by race, region or disability beyond what exists.** 500 adults and national inputs do not support them.
- **Crime, health and social cohesion benefits.** The model has no channel for them; the papers should not put figures on them.
- **Corruption** ("85-97% reduction", internet portal paper). Nothing here can measure it; already marked for removal.
- **Seed 79 of the 40-year supply study.** It affects two points of the archived November record. The findings page uses the release rerun, on the engine where that defect is fixed.

## Suggested order
1. Preregister and run items 1 and 2 together; do items 3 and 4 beside them. About 12 hours of computing for 1 and 2, no cost.
2. Meanwhile correct the papers that cite none of this: drug policy first, then the housing papers and democratic governance.
3. Then the papers that depend on the results: CCO-PTF framework, economic modeling, dual-currency inflation, optimal transfer design, digital governance, and the summary pages.
4. In every paper session, check the references and the claims in words along with the figures.

## Sources opened or searched
CDC: NCHS Data Brief 549 and press releases of May 14, 2025 and Jan 29, 2026 (search extracts; cdc.gov is blocked in this session). Census: "Expansions to Child Tax Credit Contributed to 46% Decline in Child Poverty Since 2020" (search extract). Oregon House Bill 4002 (2024) (news extracts). Each needs opening before its figure goes on a page.
