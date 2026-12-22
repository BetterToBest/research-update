# S112: full-seed ESP checks, result (Dec 22, 2026)

## Summary
All 158 pieces ran on Kaggle (28 notebooks, free route) and reproduce every published value exactly: 62,000,000-odd values compared in the supply study and the round-2 screen, **0 differing**. The ESP detector (a year in which the ESP pool had no wage weight) fired in only one place: seed 79, row 0 (the first row), in the supply study at 40 years in the Adverse environment (years 37 and 38) and the Stress environment (year 37). Row 0 lies outside the rows already rerun corrected (47-51), so those two published points are affected and need the corrected rerun (below). Every other folder has no seed with an ESP year, so its published figures stand as published.

## Per folder (pieces; values compared; differing; seeds with an ESP year; Kaggle hours, unique pieces)
| Folder | Pieces | Values compared | Differing | Seeds with ESP year | Hours |
|---|---|---|---|---|---|
| round-2 screen, S block (s70-screen-s-8b96cdd) | 19 | 1,550,400 | 0 | 0 | 17.8 |
| round-2 screen, F block (s70-screen-f-8b96cdd) | 19 | 1,149,120 | 0 | 0 | 21.3 (includes 14 pieces run twice by overlapping notebooks) |
| supply Reference, 40 years | 20 | 8,962,000 | 0 | 0 | 33.9 (includes 2 duplicate pieces) |
| supply Adverse, 40 years | 20 | 8,962,000 | 0 | 1 (seed 79) | 30.7 |
| supply Stress, 40 years | 20 | 8,962,000 | 0 | 1 (seed 79) | 29.5 |
| supply Reference, 20 years | 20 | 8,736,000 | 0 | 0 | 16.2 |
| supply Adverse, 20 years | 20 | 8,736,000 | 0 | 0 | 15.8 |
| supply Stress, 20 years | 20 | 8,736,000 | 0 | 0 | 14.6 |

Counts are from the manager's final run (`manage.py`, ALL DONE, exit 0). Overlapping notebooks in the F block and Reference 40-year folder were counted once for pieces and values; hours count every unique piece log.

## Integrity
`manage.py --collect` gathered all 28 notebooks. In each, the result archive's `SHA256SUMS` verifies (28 of 28 pass; none failed). Each notebook's parity check (first piece reproduces the published values exactly) passed.

## What remains
- Seed 79, row 0, 40 years, Adverse and Stress: rerun with `S103_ESPFIX=1` on the session machine (a one-seed job), then dated notes on the reports that use those points. Not done in this session.
- Deposit by the S106 route and the second Zenodo record (S113); close S112 in the ledger.
- The Kaggle check-in task is disabled by this run's closing step.
