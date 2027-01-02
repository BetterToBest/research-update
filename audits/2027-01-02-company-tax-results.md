# Company tax options: results of stages 1 and 2 (Jan 2, 2027)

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
