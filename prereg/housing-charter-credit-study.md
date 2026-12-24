# Preregistration: PTH charter credit rates and timelines (four pathways)

Committed Dec 24, 2026 by the housing-paper thread (S25 follow-up), before any run. Decision basis: ledger D50 (rates and timelines depend on each charter; research and test measures to find good scenarios) and Giacomo's Dec 24 answers (access, fairness and solvency count equally for now, weights may vary; calibrate from community land trusts, Vermont, Canada and European models; cover paying in, buying in, earning in and selling in). Code: `tools/charter_model.py` in research-hub, written after this file and run once as registered. No engine from compassionism-simulation is used; no outside data is read by the code.

## Questions
Q1. For each pathway (pay-in, buy-in, sell-in, earn-in), which charter settings score well on access, fairness and solvency together, and which fail on one of them?
Q2. How much do the answers depend on the environment (rents, costs, incomes, hours, financing rates)?
Q3. How much does the ranking change when the three objectives are weighted unequally?
An answer is a table of settings against the three scores, with the worst case across environments.

## Honest scope
This is a small deterministic model with stated definitions, not a forecast. Scores are properties of those definitions. It has no real charter data, so every result is illustrative until a charter's records calibrate it. A finding of "no setting balances all three" is a valid result.

## Calibration anchors (public figures found by search on Dec 24, 2026; none opened unless stated)
- Canada: mature co-op housing charges one quarter to one third below market (CHF Canada / CMHC, "The Co-op Difference"). Anchors the range of charge relative to market rent: 0.6 to 1.0.
- Vienna limited-profit housing: rents about 49% below the for-profit sector on average (Austrian limited-profit federation paper); equity contribution typically about 500 EUR per square metre, discounted 1% a year and refunded on exit.
- Champlain Housing Trust (Vermont): resale formula gives the seller 25% of appreciation; 2 of 435 homes in foreclosure in Dec 2009 (Urban Institute case study). Thaden's Lincoln Institute papers (opened by another thread): 0.46% of CLT mortgages in foreclosure at end of 2010 against 4.63% for the market. Anchors the low-default reading, not a parameter.
- Hours: time banks 9 to 30 hours per member per year; Habitat for Humanity 200 to 500 sweat-equity hours per household; mutual self-help housing 360 to 1,700 hours per family (an encyclopedia entry, unconfirmed). Anchors the hours-per-month grid: 3 to 40.
The grids below span these anchors. They are not tuned to any outcome.

## Design
Horizon 120 months, no discounting or inflation. Income of households is the lognormal quantile grid of 1,000 points (q = (i - 0.5) / 1000), median and spread in the environment. Homeowners' median is 1.5 times the renters'. No random numbers are used, so there are no seeds.

Choices are what a charter sets. Environments are what it faces. Every choice is run in every environment (full grid). Scores are in [0, 1].

### Pay-in (renter households)
Choices: basis flat or income-based. Flat charge k x R with k in {0.6, 0.7, 0.8, 0.9, 1.0}; income-based share s in {0.20, 0.25, 0.30}. Equity share e in {0.5, 0.7, 0.8} of the charge.
Environment: market rent R in {1500, 1800, 2200}; unit cost c in {0.6, 0.7, 0.8} x R a month; renter median income in {40000, 50000, 60000}; spread sigma in {0.6, 0.8}; share rho of credits redeemed within the horizon in {0.1, 0.3, 0.5}.
- Access: share of households whose charge is at most 30% of income (income-based: 1).
- Fairness: mean burden (charge / income) of the top income quintile divided by that of the bottom quintile, capped at 1 (1 = equal burdens).
- Solvency: mean monthly surplus (mean charge minus c) divided by (rho x e x mean charge), clipped to [0, 1]; 0 if the surplus is not positive.

### Buy-in (mortgage holders)
Choices: PTH payment as a share b of the mortgage payment, in {0.6, 0.7, 0.8, 0.9, 1.0}; equity share e in {0.5, 0.7, 0.8} of the PTH payment.
Environment: mortgage payment M in {1200, 1500, 2000}; seed fund per household S in {10000, 30000, 60000}; owner median income in {60000, 75000, 90000}; sigma in {0.6, 0.8}; rho in {0.1, 0.3, 0.5}.
- Access: among households with M / income above 0.30, the share with b x M / income at most 0.30 (1 if there are none).
- Fairness: as for pay-in, using b x M / income.
- Solvency: (S - 120 x (1 - b) x M) divided by (rho x e x b x M x 120), clipped to [0, 1].

### Sell-in (homeowners selling to the trust and leasing back)
Choices: leaseback payment y as a share of home value a year in {0.02, 0.03, 0.04, 0.05}; credit share kappa of the sale price issued as credits in {0, 0.5, 1.0} (0 = cash only).
Environment: value V in {250000, 400000, 600000}; trust financing rate r in {0.03, 0.05, 0.07}; seller's yearly ownership costs other than mortgage (tax, insurance, upkeep) o in {0.01, 0.02} of V; seller mortgage payment q in {0, 0.03, 0.05} of V a year; owner median income as in buy-in; sigma in {0.6, 0.8}; rho in {0.1, 0.3, 0.5}.
- Access: share of environment cases (over q) where the seller's yearly housing cost falls, y < q + o.
- Fairness: as for pay-in, using y x V / (12 x income) burden.
- Solvency: net carry n = y - o_trust - r, where o_trust = o; if n <= 0, 0; if kappa = 0, 1; otherwise min(1, 10 x n / (rho x kappa)).

### Earn-in (members contributing hours)
Choices: scheme in {equal per hour (20 credits an hour for every type), wage value x 1.0, paper multipliers (maintenance 1.5, administration 2, healthcare 2.5, teaching 2, creative 2), high multipliers (2, 3, 3.5, 3, 3)}; entry milestone in {100, 250, 500} credits.
Fixed design parameters: wage value an hour by type (maintenance 18, administration 24, healthcare 35, teaching 30, creative 22); member mix 30%, 20%, 20%, 15%, 15%.
Environment: median hours a month in {3, 10, 20, 40}; hours spread sigma_h in {0.5, 0.8}; rho in {0.1, 0.3, 0.5}.
- Access: share of members reaching the entry milestone within 6 months.
- Fairness: lowest credits per hour across types divided by highest.
- Solvency: labour value (hours x wage) divided by credits issued, mixed over the member mix, capped at 1; if rho x credits redeemed is below the value this is the score (rho does not change it; it is reported for completeness).

## Outcomes
Primary, per pathway: for each choice, the mean over environments of the three scores and of their equal-weight average; the minimum over environments of the equal-weight average; the list of choices with mean at least 0.5 and minimum at least 0.25 on the equal-weight average ("balanced").
Secondary: the top three choices under four weightings (equal, access 0.5, fairness 0.5, solvency 0.5, the other two 0.25 each); the share of environments in which each choice scores below 0.25 on any one objective.

## Analysis
Descriptive: no sampling, so no intervals. Sensitivity: weights above; and each environment dimension reported as a marginal mean of the equal-weight average over its values.

## Decision rules
- A choice is "balanced" only by the rule above; the report names choices as balanced or not, and never as optimal outside the model.
- If no choice is balanced for a pathway, that is stated.
- If the top three change across the four weightings, the report says the answer depends on the weights.
- No grid value is changed after the run. A change is a dated amendment and a full rerun.

## Reporting
Every table is published in research-hub (`data/charter-credit-study.json` and a plain-words summary), including choices that fail. The housing paper cites it as an illustrative model, not evidence about real charters.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

### Amendment 1 (Dec 24, 2026): source check before review. No grid value changed; no rerun.
Why: the coordinator asked that ranges resting on search results be checked against the sources before Giacomo reviews.
- Result: the sources could not be opened from the session (hosts not allowed: chf.bc.ca, chfcanada.coop, cltweb.org, core.ac.uk, housinginternational.coop, savearchive.zbw.eu). Only search summaries were read, so the anchors remain search-found, not opened.
- Corrections to the anchor text: the Canadian report "The Co-op Difference" (Suttor, Otogwu, Falvo, Nov 2022) was commissioned by CHF Canada with regional federations, not by CMHC; per the search summary it covers Vancouver, Victoria, Edmonton, Toronto and Ottawa, 2006-2021, with co-op charges about 25% below market early and about 33% below later (about $150-250, widening to $400-500 a month). The charge range 0.6 to 1.0 of market (0.67 to 0.75 of market is the reported band) still covers it. The Champlain case study (Urban Institute for NCB Capital Impact, Oct 2010) reports 683 families served through Dec 2009 including 233 resales (search summary). A search summary of a 2024 Austrian presentation puts for-profit rents about 50% above cost rents, nearly 60% in cities, close to the 49% and 53% first noted. None of these falls outside the registered grids.
- Links wanted opened (Giacomo offered to paste them): https://www.chf.bc.ca/wp-content/uploads/2022/11/TheCoopDifference_Nov8_Report_ENGLISH_UPDATE.pdf ; https://cltweb.org/wp-content/uploads/2025/01/Shared-Equity-Homeownership-Evaluation-Case-Study-of-Champlain-Housing-Trust.pdf ; https://www.housinginternational.coop/wp-content/uploads/2022/07/CIRIEC-WORKING-PAPER_Limited-Profit-Housing-Associations-in-Austria_May2022-1.pdf
- If opening them moves a range, the rerun is a further dated amendment and the first run's results stay published beside it.

### Amendment 2 (Dec 24, 2026): sources opened. No grid value changed; no rerun.
Giacomo allowed the hosts; the three documents were downloaded and read with text search (not every page read).
- Canada, "The Co-op Difference" (Suttor, Otogwu, Falvo, Nov 2022; five cities, 2006-2021; prepared with CHF Canada and regional federations, not CMHC): confirmed. Co-op 1- and 2-bedroom charges were about 25% below market early (75% of market, $150-250 a month) and about one third below later (67%, $400-500). Townhouses: gap $200-500, $700+ in dearer cities. The registered charge range of 0.6 to 1.0 of market covers it.
- Champlain Housing Trust (Urban Institute, Oct 2010): confirmed. Resale: owner gets 25% of appreciation (worked example in the report). 683 families served 1984-2009, 233 resales. Two of 435 homes (0.5%) in foreclosure in Dec 2009 against 1.0% county-wide; 15 homes entered foreclosure over 26 years (2.2%), reported as similar to national cumulative rates. Purchaser median income 52.3% of area median (2008). The earlier summary line that favoured CHT's low foreclosure is therefore qualified: the cumulative rate was similar to national rates.
- Austria (CIRIEC working paper, May 2022): not confirmed. The plan's "about 500 EUR per square metre equity, discounted 1% a year" was not found. The paper's example has tenant equity contributions of 100 EUR/m2 (5% of financing, repaid at the end of the tenancy), a right-to-acquire threshold of 74.17 EUR/m2, urban rents of 7.7 EUR/m2 in limited-profit homes against 10.4 for-profit (26% lower), and limited-profit homes about 2.3 EUR/m2 cheaper on average. The plan's "49% and 53% higher" is not in this paper; it is withdrawn as an anchor. None of the Austrian figures is a grid parameter, and the 0.6-1.0 charge range still covers a 0.74 ratio.
- Consequence: the first run stands as the registered run. The anchors list above is corrected here, not edited in place.
