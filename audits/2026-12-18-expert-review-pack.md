# Outside-expert review pack: what exists, what is missing, where to send it (S118)

Written Dec 18, 2026. Nothing here has been sent to anyone; the shortlist at the end needs Duke's approval first.

## What already exists
`ECONOMIST-REVIEW.md` in compassionism-simulation is a 16-row checklist for an independent economist (four load-bearing assumptions first, then the rest of the model). `REPRODUCE.md` gives every v5.9 command and fingerprint. `ODD.md` and `MODEL_SPEC.md` describe the model. Preregistrations are in `prereg/`. The recovered results are deposited in Zenodo 10.5281/zenodo.24636474.

## What is missing for a reviewer who has never seen the project
1. **A one-page cover note** on top of the checklist: what the model claims and does not claim (no target results, null results published, Adverse and Stress environments published), who wrote what (concepts by Duke Johnson, math and code by Claude), and that no independent economist has yet reviewed it.
2. **An audit trail table**: study, preregistration file, engine commit, result deposit, parity check. It must include the full-seed ESP check (step S112) result once the Kaggle run finishes: how many values were compared and how many differ.
3. **A one-command replication** for one small, fast row (so a reviewer can see numbers equal the published ones in minutes, not hours).
4. **A single place to send comments** (the existing "Economist review" issue template) and a stated reply time.
5. **A statement of what was not checked**, taken from `audits/` triage notes, so a reviewer does not assume more than was done.

## Where such a model can be reviewed (to approve before anything is sent)
- CoMSES Net's Computational Model Library runs a peer review of deposited models: https://comses.net/reviews (how to request one: https://forum.comses.net/t/request-a-peer-review-for-your-computational-model/10235). Step S15 already packages the model for CoMSES; requesting the review fits there.
- The ODD protocol (Grimm et al., updated 2020) is the standard description format agent-based journals expect: https://jasss.soc.surrey.ac.uk/23/2/7.html. `ODD.md` already follows it; JASSS is the natural journal for a methods paper.
- Basic income and poverty research groups, for the economic assumptions: Duke or the next session picks two or three named people or groups; none is contacted without approval.

## How to do it (order)
1. After S112 and S44: write the cover note, audit table and one-command replication into compassionism-simulation (`ECONOMIST-REVIEW.md` top) and the Hub's review page.
2. Ask Duke to approve the shortlist (ledger decision).
3. Request the CoMSES review through S15.
