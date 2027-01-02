# Preregistration: moves between housing trusts and small-trust risk

Committed Jan 2, 2027 by S137, before any run. Engine: none of the Compassionism Simulation. The script is `tools/portability_sim.py` in BetterToBest/research-hub, which takes its budget from `tools/build_real_estate.py` and its charter rules from Section 2.4 of `us-real-estate-transformation.html`.

## Why
An outside review found that the real estate paper's ledger follows shares of one home in one trust. It cannot say how often a household could really move between trusts, whether the sending trust could pay, or how a small trust copes with a few costly months.

## Questions
- Q1. When a household asks to move inside the network, how often does a suitable home open within three months?
- Q2. When it moves, is the receiving trust paid in full within 12 months?
- Q3. Are vested households that leave the network paid in full within 12 months?
- Q4. How often does a 50-home trust miss its payment target at least once in 30 years?

## Design
- Discrete households, monthly steps, 30 years, 50 homes a trust. 200 random networks per row, seeds 1-200, the same seeds in every row.
- Rows: 7 cents per credit with no outside aid, and 15 cents with the monthly aid that the yearly ledger says is needed (fixed before the run by `best aid` in the script, not by these results). Each with 1, 3 and 10 trusts. No refinancing. Repairs budgeted at $263 a month, with the loan sized to match.
- Random parts, all assumptions: each trust's running costs differ by a fixed factor (normal, standard deviation 5%); a big repair strikes a home once in 36 months on average, with an exponential cost averaging $9,465; a household loses its ability to pay with probability 0.65% a month, for 4 months on average, and then pays nothing and earns no credits; households leave at 10% a year, three times as often while unable to pay; an empty home needs one month of work and is then filled with probability 50% a month.
- Moves: 30% of leavers want another home in the network. A vacancy elsewhere suits them with probability 50%. They wait up to three months in their present home and come before outside applicants. If nothing suits, they leave the network with a cash claim if vested.
- Money: on a move, the household's credits become a dollar claim on the sending trust at its last published value, in the same queue as leavers. When paid, the receiving trust adds the cash to its payout fund and opens credits at its own published value. Each January values are set by the charter's rule, and all claims, queued or current, are cut by the same share if assets fall short, before anyone is paid that month. At most half of the fund may be paid out in a year.

## Outcomes
- Primary: (P1) share of move requests met within three months; (P2) share of transfer claims, by number, paid uncut within 12 months; (P3) share of vested leaving households paid uncut within 12 months; (P4) share of trusts with at least one claim unpaid after 12 months, or cut, in 30 years.
- Secondary: share of original claim dollars paid within 12 months; longest wait; share of claims cut and average cut; share of leavers with no vested claim; the highest 12-month total of claims per home (95th percentile across trusts); the gap between trusts' published values; share of trusts whose operating reserve runs out.
- Claims made in the last 12 months are left out of the 12-month shares.

## Analysis
Means over the 200 networks with 95% intervals from the spread between networks. One-at-a-time changes, at 3 trusts and 7 cents: share wanting to move 10% and 50%; every vacancy suitable; cost spread 0 and 10%; inability to pay lasting 2 and 8 months; homes filled at 25% a month; 25, 100 and 200 homes a trust. No row is dropped.

## Decision rules
- Moves are called **usable** in a row only if P1 is at least 50% and P2 at least 90%. Otherwise the paper says portability is mostly a right on paper in that row.
- Payment is called **reliable for a small trust** only if P4 is at most 10%. Otherwise the paper says the yearly ledger understates the risk, and gives P4.
- No setting is changed to reach either mark. A defect is fixed by a dated amendment and a full rerun.

## Reporting
Every row goes to `data/portability-sim.json` in research-hub and is summarized in the paper, including unfavourable ones. These are results of a model with assumed moving behaviour, not evidence about residents.

## Amendments
Dated, with the reason, below this line. Nothing above changes after the first run.

**Amendment 1, Jan 2, 2027, after the full run.** The preregistered rows are finished and unchanged. Payment failed the small-trust mark in every row (P4 from 43% to 82%, against a mark of 10%), and moves failed the 90% settlement mark in every row. Added to help the design, and labelled exploratory because it was chosen after seeing those results: the 7-cent, 3-trust row again with (a) outside aid of $25, $50, $75, $100 and $150 a month per home and (b) a payout fund of $1,000, $2,000 and $4,000 per home raised at the start; and a count of how much income each row loses to empty homes and missed payments, to check that the monthly model is not simply harsher than the 5% in the yearly ledger. The decision rules are unchanged.
