# Preregistration: what a company tax does to households, stage 3 (Jan 2, 2027)

Committed Jan 2, 2027, before any study run. Engine: compassionism-simulation, option `ct`, at the commit named in the amendment that starts the runs (the commit holds this study's runner). Owner's request: ledger S171; the order "stage 1 and 2 ... then move on to stage 3" was given Jan 2, 2027.

## What was already known
Stages 1 and 2 (`2027-01-company-tax.md`): about 9% of the profit of every corporation raises what the present company tax raises and is the only option that passed the rules in all five years. Seen while building the option, on four seeds and with made-up sizes (prices up 10%, pay down 10%, owners' holdings down 20%, $1,000 a year returned): each part moves poverty and wealth in the expected direction. No row of this study has been looked at.

## Questions
- **Q1.** Is a switch to 9% of all corporate profit, for the same money, worse for households than the present tax?
- **Q2.** How do value added (3.74%) and revenue (1.13%) compare, for the same money?
- **Q3.** What does raising $850 billion do, with the added money kept by the government and with it returned equally to every adult?
- **Q4.** What does the framework's first idea, 10% of revenue, do?
- **Q5.** Do the answers differ with the Compassionism designs in place?
- **Q6.** Who gains and who loses, by fifth of starting wealth?

## Design
**How the tax reaches households.** The simulation has no companies. The change in the tax (new less present, 2022) is divided outside it by research-hub `tools/build_company_tax_households.py`, and applied from the second year:
- *Buyers:* 26% of a profit tax and 65% of a tax on value added or revenue reach prices (the middle case of the first plan), part by part of the basket, from the BEA price model.
- *Workers:* 25% of every tax is borne by pay (main); none and 50% are the other readings. Buyers come first, so workers never bear more than what is left. Spread over all U.S. pay in 2022 ($13.4 trillion, BEA).
- *Owners:* the rest. A lasting tax that takes x% of owners' after-tax income takes x% off the value of their shares, once. Private business is charged only for its S corporation part (20% of private business income in 2022).
- *Hours* answer pay and returned money at the model's existing elasticities.

These divisions are modelling assumptions informed by the studies named in the first plan. They are not findings of this study.

**Options.** Today's tax (reference); for today's money: profit of every corporation 8.58%, value added 3.74%, revenue 1.13%; for $850 billion: profit 17.0%, value added 7.08%, revenue 2.15%; and revenue 10%. The last four are run twice: added money kept, and returned equally. The tax on taxable income of ordinary corporations (15.59%) changes nothing here, because it falls on the same buyers, workers and owners as today's tax; it is reported as equal to today's by construction and not run. Options that failed the rules of the first plan are run so that their effect is known, not because they are candidates.

**Settings.** No programme, the full-coverage design and the opt-in design, each as in release v5.9.23. Reference, Adverse and Stress. 500 adults, 20 years, seeds 1-500, paired. Part M: all options at 25% (36 rows). Part S: none and 50% for the three same-money options, and for profit 17% and value added 7.08% with the money returned (30 rows).

**Where.** Kaggle, private notebooks, in pieces of 50 seeds: `runner/kaggle/company-tax/manage.py`. Each piece: `node runner/jobs/company-tax.js --part=M|S --env=ref|adv|str --seeds=A-B --out=FILE --procs=4`.

## Outcomes
- **Primary:** basket poverty (`bNAPy`), wealth poverty (`pov`), children in households below the cost of living (`hhCostKidPY`), median wealth (`medWealthReal`) and employment (`emp`).
- **Secondary:** depth of poverty (`fgt1PY`, `fgt2PY`), hours, inequality of income and wealth shares, price level in year 20, real wealth by fifth of starting wealth (`rtE`, `rtV` and `rtS` summed), programme cost and conversion tax.

## Analysis
- Each option less today's tax, in the same design and environment: mean of paired differences with a 95% interval from 10,000 bootstrap resamples of seeds. Holm correction across the five primary outcomes and the options of Part M within each design and environment.
- Whether the designs change the effect: the difference of differences (design less no programme), with its own interval.

## Decision rules
1. An effect is stated only where its corrected 95% interval excludes zero. Otherwise the report says that no effect was found and gives the interval.
2. **"No worse for households"** is said of an option only if, in all three environments, with and without the designs, and at none, 25% and 50% borne by pay, the uncorrected 95% interval lies below +0.5 points for basket poverty, wealth poverty and children, above -0.5 points for employment, and above -1% for median wealth. The margins are design parameters, fixed here.
3. If 9% of profit is no worse for households, the suggestion of stages 1 and 2 stands and is called tested on households under stated assumptions. If not, the suggestion is withdrawn or limited to the settings where it holds, and the reason is given.
4. Raising $850 billion is called helpful to poorer households only if basket poverty and wealth poverty both fall under rule 1 in all three environments with the money returned.
5. A gain is confirmed on basket poverty and wealth poverty, never on the depth measure alone.
6. The rate stays a policy choice, and the report says so.

## Limits, stated with every result
Companies do not invest less, close, move or hire differently, so a tax that lowers investment would look better here than it is. The division between buyers, workers and owners is an input. Money kept by the government does nothing for households here. Retired households are outside the model. 2022 accounts only. The use of added tax money for Basic Units is not tested.

## Checks before the results are read
The release main rows are reproduced by the today's-tax rows; accounts balance and eight draws per adult-year hold in every row (`--selftest`); three pieces are rerun on another machine and match.

## Reporting
Every cell is published, including null and unfavourable results, in compassionism-simulation (tables and a plain-words report), with the per-seed values in the results archive.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1 (Jan 2, 2027, before any study run).** The runs use compassionism-simulation commit `0268eb3cb667343306d86ab9333fd2e36c57afd6` (engine and runner in one commit). With the option off, six 12-seed release panels hold the same values as before the option was added. The tables script (`dev/tools/company_tax_tables.py`) is in the same commit and was tested on made-up numbers.
