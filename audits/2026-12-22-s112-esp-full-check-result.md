# S112: full-seed ESP checks, result (Dec 22, 2026)

## Summary
All 158 pieces ran on Kaggle (28 notebooks, free route) and reproduce every published value exactly: 55,793,520 values compared in the supply study and the round-2 screen, **0 differing**. The ESP detector (a year in which the ESP pool had no wage weight) fired in only one place: seed 79, row 0 (the first row), in the supply study at 40 years in the Adverse environment (years 37 and 38) and the Stress environment (year 37). Row 0 lies outside the rows already rerun corrected (47-51), so those two published points are affected and need the corrected rerun (below). Every other folder has no seed with an ESP year, so its published figures stand as published.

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

## The corrected rerun (Dec 22, 2026, session machine)
The detector's "row 0" is the first row of the second sub-run (rows 52-230), not row 0 of the study: the row reached is **row 59, "wages follow 0.75 of programme inflation, never made up, backed share 0"** (`B.w0.75.c0.a0`), at 40 years, seed 79, in Adverse (years 37 and 38) and Stress (year 37). It is a different row from the already corrected rows 47-51 (wages following 0.5).
- Reproduced on the study's engine (`aa2a4e0`, S103 patches, Node 22.22.0): seed 79 over rows 52-230 logs the same years; row 0 alone and rows 0-46 do not reach it.
- Rerun on all 500 seeds, with and without `S103_ESPFIX=1`, 40 years, `--rows=59-59`, both environments: exactly one seed (79) differs in each. Largest shifts in the 500-seed means: Adverse basket poverty -0.0001 points, median real wealth +$0.5, wage-based median wealth +$2.4; Stress basket poverty +0.0012 points, median real wealth -$38.5, wage-based median wealth -$30.6, programme inflation share +0.0067 points. No sign or reading changes.
- Dated notes added in compassionism-simulation (pull request 207): the supply report, `s82-q2-wages-40y.md` and its corrected table. The published tables stay as the record.
- Rerun outputs (with `run.txt` and `SHA256SUMS`) are kept for the second Zenodo record, not in git.
- Not reachable from the session machine at the time: osf.io (the control run compared fix-off against fix-on on the same machine, and the Kaggle parity pieces already proved fix-off equals the published values).

## What remains
- Deposit by the second Zenodo record (S113) with the OSF copy; close S112 in the ledger.
- The Kaggle check-in task is disabled by this run's closing step.

## S113: regenerated corrected reruns, checked (Dec 23, 2026, Kaggle)
The 90 corrected reruns of the earlier audit (the supply study's rows 47-51 and round 2's financed points 116-125, 500 seeds, with the later ESP rule) were regenerated on Kaggle in six notebooks (`audits/s103/regen/`; each folder runs `--rows=47-51` or `--points=116-125` once, as the audit established that a row alone computes what it computed in its process). Each was compared value by value with the published folder (Zenodo 10.5281/zenodo.24636474, `bundle-older-engine-variants.tar.gz`) by `audits/s103/regen/compare.py`: 2.7 million values in 12 folders, **0 differing values on any seed the detector did not log**; every logged seed's differences are the correction. Seeds with a logged year: supply at 40 years 323 (Reference), 367 (Adverse), 389 (Stress), none at 20 years; part F at 20 years 175, 434, 432, at 40 years 500 in each. These match the earlier audit's counts. The two row-59 control files (fix off) equal the published values on all 500 seeds and 65 keys in Adverse and Stress at 40 years.
Deposit: 14 folders and a README in the draft Zenodo record 10.5281/zenodo.25543790 (unpublished, linked to 24636474); manifest entries in compassionism-simulation (pull request 214). Not yet done: the OSF copy (osf.io's download host is not reachable from the session; upload untested) and the collected Kaggle output of the 28 S112 check notebooks (the first collection hit Kaggle's rate limit).
