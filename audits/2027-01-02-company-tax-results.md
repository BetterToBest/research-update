# Company tax options: results of stages 1 and 2 (Jan 2, 2027)

**Updated the same day with four more years (plan amendments 2 and 3). The 2022-only ranges below did not hold in other years.**

## Five years, 2018 to 2022
Every cell: research-hub `tools/build_company_tax_years.py`, `data/company-tax-years.json`. Rates that pass in the middle case for the amount the present tax raised that year:

| Base | 2018 | 2019 | 2020 | 2021 | 2022 | All years |
|---|---|---|---|---|---|---|
| Revenue (also fails on repeated tax) | 0.8-0.9% | 0.8-1.0% | 1.0% | none | 1.1-1.5% | none |
| Value added | 2.6-2.9% | none | none | none | 3.7-4.1% | none |
| Profit, all corporations | 6.5-14.6% | 7.7-14.4% | 8.2-9.2% | 8.1-15.1% | 8.6-27.0% | **8.6-9.2%** |
| Profit, ordinary corporations | 8.9-9.5% | none | none | none | 11.7-17.1% | none |
| Taxable income, ordinary corporations | 12.5-18.4% | none | none | none | none | none |

- Profit of all corporations is the only base with a rate that passes in all five years; 9.0-9.2% also passes in the low and high cases. Nothing raises the larger amount ($850 billion, scaled) in every year.
- The ordinary-corporation bases fail only the rule that an industry may lose at most half its net profit. They fail it in small industries whose losses cancel most of the profit. The present tax fails the same rule in all five years.
- A first run read figures withheld by the IRS as zero. It was discarded before use (amendment 3); withheld industries are now left unscored.

# The first results, 2022 only

Plan: `prereg/2027-01-company-tax.md` (committed before the run; amendment 1 before the response cases were applied). Calculation, data and every cell: research-hub `tools/build_company_tax.py`, `data/company-tax.json`. In the paper: `corporate-transformation.html`, Sections 5.3 and 5.4.

## Answer
A rate passes if it raises the target after companies respond, takes at most half of net profit in each of 19 industries, raises consumer prices by at most 2%, and does not tax the same product repeatedly.

| Base | Today's $448.7 billion | $850 billion |
|---|---|---|
| Revenue | 1.13-1.49%, fails the repeated-tax rule (58% of the tax in prices) | none |
| Value added | 3.74-4.09% | none |
| Profit | 8.58-26.98% | 17.00-26.98% |

Under the plan's third rule, profit does best in the middle case: it passes under every limit tried where another base passes. The framework's 10-15% of revenue fails every rule except raising the money.

## What the answer depends on
- **Price pass-through.** The middle case passes 26% of a profit tax into prices and 65% of a tax on sales. Fully passed on, the same money raises prices 2.2-2.7% on any base. At 65% for a profit tax, the range for today's amount narrows to 8.6-11.2% and $850 billion has no passing rate. This check was added after the verdicts were read.
- **A wide profit base.** $1,667 billion of the $5,511 billion belongs to S corporations, funds and real estate trusts, whose owners are taxed instead. On ordinary corporations alone the lowest rates are 11.7% and 23.2%, before past losses are deducted.
- **Response size.** In the high case revenue and value added have no passing rate, and profit passes at 9.0-14.0% for today's amount only.
- **The profit cap.** At one third of net profit, revenue fails, value added narrows to 3.74-3.77% and profit to 8.58-17.81%.

## Limits
Industry averages; 2022 only; corporations only; foreign subsidiary income is inside net income; quantities do not respond in the price model; housing is untaxed; most studies were read as abstracts, which do not state funding. The 9.1% response in Coles and others was read literally, as a change in the tax rate; if it refers to the after-tax share, the response is smaller and the profit ranges are a little wider.

## Next
Stage 3, households in the simulation, needs companies, prices and pay to be built in, and its own preregistration. It starts after the outside review of the paper.
