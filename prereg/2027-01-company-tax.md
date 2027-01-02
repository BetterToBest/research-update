# Preregistration: testing company tax options, stages 1 and 2 (Jan 2, 2027)

Committed Jan 2, 2027, before any calculation below was run. This is accounting on published industry tables plus a reading of published studies. It does not use the simulation engine. Owner's request: ledger S171, after D59 ("this is a policy-lever ... research and test for the best outcome, then report a suggested rate based on what we found"). Stage 3 (households, in the simulation) gets its own preregistration.

## What was already known
From `corporate-transformation.html` (draft): all-company receipts of $45.3 trillion and net income of 10.6% of receipts in 2022; current tax of $448.7 billion; margins for nine industries (2.5% in food stores to 19.6% in information); 10-15% of receipts would raise $4.5-6.8 trillion and take about all average profit or more; $800-900 billion needs about 1.8-2.0% of receipts. Abstracts of some studies for stage 2 had been read. Nothing else was calculated. It follows that a 10-15% revenue tax was already expected to fail rule C2, and that a revenue tax is taxed repeatedly by construction (C4).

## Questions
- **Q1.** What does each base (revenue, value added, profit) raise at each rate, and which rate raises the same money on each?
- **Q2.** How much of each industry's profit does it take, and how much falls on companies that lose money, and on small companies?
- **Q3.** If passed on, how much do consumer prices rise, and how much of a revenue tax is tax on tax?
- **Q4.** Can the paper's behavior adjustments (-7 to +15 points) be used at the rates that pass?
- **Q5.** With company responses taken from published studies, which rates still pass?

## Data
- IRS, Corporation Income Tax Returns, tax year 2022: tables 5.1 and 5.2 (industry; all returns, returns with net income), 12 (cost of goods sold), 2.1 and 2.2 (size of assets).
- BEA input-output accounts, 2022, summary level: use table and consumer spending. If they cannot be obtained, Q3 is reported as not answered.

## Design
**Bases.** *Revenue:* business receipts. *Value added:* two estimates, because the IRS tables do not separate every purchase. Low: labor cost (officers, salaries, cost of labor, pensions, benefits), net interest paid, depreciation, depletion, amortization, taxes and licenses, and net income. High: business receipts less purchases, repairs, rents, advertising, bad debts and other deductions. All results use the low estimate (it raises less); the high one is shown beside it. *Profit:* net income of returns that have net income. Finance is shown separately, since value added is hard to define there.

**Rates.** Revenue 0.25, 0.5, 1, 1.5, 2, 3, 5, 10, 15%. Value added 1, 2, 2.5, 3, 4, 5, 7.5, 10, 12.5, 15, 20%. Profit 5, 10, 15, 21, 25, 30, 35, 40%.

**Setting.** The new tax replaces the present federal company tax (main), or is added to it (secondary).

**Money targets.** T1: the present $448.7 billion. T2: $850 billion, the middle of the paper's first expectation.

**Industries.** The 19 IRS sectors, and food and beverage stores.

**Prices.** Open input-output price model, full pass-through, all private industries taxed: for revenue p = (A'p + v)/(1 - t); for value added p = A'p + v/(1 - t). Consumer prices are weighted by consumer spending. BEA counts only the margin of wholesalers and retailers, so their revenue tax is scaled by IRS receipts over receipts less purchases. Owner-occupied housing and government are not taxed. Tax on tax is the share of the tax in consumer prices above what one charge at the final sale would give.

**Behavior adjustments.** Shown as points, as the paper has them, and scaled in proportion to the base rate. Tax data do not show which companies would qualify, so only the bounds are reported.

**Stage 2.** Studies are read for price, pay, investment or reported-profit, and evasion or merger responses to each base. Each reading records version, who funded it where stated, and whether the full text or only the abstract was read. Low, middle and high cases are then written below as an amendment, before the cases are applied.

## Measures of a good outcome (fixed here)
Thresholds are design parameters, chosen in advance and swept.
- **C1, enough money:** raises the target (T1 and T2 apart) after the middle response.
- **C2, no industry taxed beyond what it can bear:** the tax is at most 50% of net profit (net income less deficit) in every one of the 19 sectors, before prices change. Sweep 33%, 50%, 75%.
- **C3, little added cost for households:** consumer prices rise by at most 2% in the middle case. Sweep 1, 2, 3, 5%. Removing the present tax earns no credit.
- **C4, no advantage for size alone:** tax on tax is at most 10% of the tax in consumer prices.

## Decision rules
1. The *suggested range* for a base and target is the set of rates passing C1 to C4. If no rate passes, the report says so and names the rule that fails.
2. Results are given with and without C4, because a revenue tax is expected to fail it at any rate.
3. If more than one base passes, all are reported with their trade-offs. None is called best unless it passes under every swept threshold where another fails.
4. A suggested range from stages 1 and 2 is called a *first* range. It may change with stage 3.
5. The rate remains a policy choice.

## Limits, stated with every result
Industry averages hide differences between companies. Corporations only; partnerships and sole owners are not in the IRS tables. One year, 2022, when profits were high. Prices respond in full in the price model, and quantities do not change. Money raised by other taxes is not followed.

## Reporting
Every cell is published, including results against the proposal: calculation file and data in research-hub (`tools/build_company_tax.py`, `data/company-tax.json`), a plain-words report, and the paper.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1 (Jan 2, 2027, after the stage 1 tables were run and before any response case was applied).** The stage 1 results had been seen: for example, a full pass-through price rise of 2.02% at 1% of revenue, 3.79% at 5% of value added and 5.76% at 21% of profit, and the rates that raise T1 (1.12%, 3.61%, 8.14%) and T2 (2.13%, 6.83%, 15.42%) with no response. To keep those results from steering the cases, each case is set by one rule: low and high are the lowest and highest estimates found, and the middle is their midpoint.

| Response | Low | Middle | High | Source |
|---|---|---|---|---|
| Share of a revenue or value-added tax passed to prices | 30% | 65% | 100% | Benedek, de Mooij and Wingender (2015): reduced rates and standard rate. No economy-wide U.S. estimate for a revenue tax was found, so the same range is used |
| Share of a profit tax passed to prices | 0% | 26% | 52% | Zero is the usual official assumption (as reported by Cato, 2020); "approximately half" in Baker, Sun and Yannelis (2020), 41% in the 2024 version, 31% in an early one |
| Profit-tax base lost per point of rate | 0% | 2.15% | 4.3% | Coles and others (2022): a 10% rise in the tax rate lowers taxable income 9.1%, read at a 21% rate. Beer, de Mooij and Liu (2018) find 1%, Heckemeyer and Overesch (2017) 0.8%, both for multinationals |
| Revenue-tax base lost per point of rate | 0% | 0.46% | 0.92% | Hansen, Miller and Weber (2021): output rose 23% when a 25% tax ended, one industry in one state |
| Value-added tax not collected | 0% | 3.5% | 7% | European Commission, compliance gap for 2022 |
| Share of a profit tax borne by workers (reported, not a rule) | 0% | 25% | 50% | Knaisch and Poschel (2024); Fuest, Peichl and Siegloch (2018) |

Losses are compounded: base x exp(-loss x points). For the profit tax, ordinary corporations respond to the change from today's 21%, and no credit is taken for a gain when the rate is lower. Corporations whose owners are taxed instead (S corporations, funds and real estate trusts) respond to the whole rate.

Clarifications, no change of rule: (a) passing rates are solved exactly, not only at the listed rates; (b) the BEA tables are those dated September 2024, and they put rented and owner-occupied housing in one industry, so both are untaxed; (c) IRS net income includes income from foreign subsidiaries, so C2 is also shown without it; (d) the low, middle and high cases apply together, and the verdict uses the middle; (e) goods bought by parts of retail trade are estimated from the sector's share, because Table 12 stops at sectors. Most sources were read as abstracts.

**Amendment 2 (Jan 2, 2027, before any result for another year or another profit base was computed; prompted by an outside review of the paper).** The review asks whether the ranges hold in other years and on ordinary taxable corporations, with losses and deductions. Seen before this amendment: the all-company totals of receipts, net income, income subject to tax and tax for 2018 to 2022, and the 2022 rates on ordinary corporations' net income (11.7% and 23.2%). Added, with rules C1 to C4, the cases and the thresholds unchanged:

- **Years:** 2018, 2019, 2020, 2021 and 2022, every year since the present 21% rate began for which the IRS industry tables are published, each with its own IRS tables and its own BEA make and use tables.
- **Targets:** T1 is each year's own tax after credits. T2 is $850 billion scaled by each year's business receipts relative to 2022.
- **Profit bases:** (P1) net income of every corporation with a profit, as before; (P2) net income of ordinary corporations with a profit (not S corporations, funds or real estate trusts); (P3) income subject to tax of ordinary corporations, which is after past losses, investment deductions and the other present deductions. Foreign income stays as the IRS tables have it. All are without credits. On P2 and P3 C2 compares the tax with the net profit of ordinary corporations in the sector.
- **Sectors with a net loss** in a year cannot be scored by C2. They are listed, and the verdict is given on the other sectors.
- **Prices:** the main figure stays the gross effect of the new tax. A net figure is added, which takes off the price effect of removing the present tax at the same pass-through.
- **Wording:** a rate *holds across years* if it passes in the middle case in all five years, and *holds across cases* if it also passes in the low and high cases in all five. Only the second is described as robust. If no rate does, the report says so.

**Amendment 3 (Jan 2, 2027, after a first run of amendment 2; a data defect).** The IRS withholds some industry cells, marked "d", to protect individual companies. The first run read them as zero, which gave false results for ordinary corporations (for example a 0.57% limit for educational services in 2019). That run is discarded; its figures are not used. Fix: income subject to tax by industry is read from Table 5.1, where no sector is withheld (almost all of it belongs to ordinary corporations). For net income, the withheld sectors share the difference between the published total and the published sectors, in proportion to the same item for all corporations; this is used only for prices. C2 is scored only on sectors whose figures are published, and the unscored ones are listed. The 2022 results published earlier use no withheld cell.
Also added, because the review asks what the present system does: whether the present tax itself passes C2, and for a profit tax the share of profit taken from companies that have a profit, which is the rate itself. Both are descriptive and change no verdict.
