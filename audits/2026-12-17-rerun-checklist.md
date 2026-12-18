# Without the old results repository: what to rerun on Kaggle and what to regenerate (Dec 17, 2026)

GitHub has not reinstated `BetterToBest/compassionism-sim-results` (disabled Nov 26) and is not expected to. This is the working checklist from here. It supersedes the "If GitHub does not reinstate it" section of `audits/2026-11-29-recovery-what-is-left.md`, whose survey work is finished.

## The short answer
Every results folder that a page, report or specification cites is recovered and published: 311 folders in Zenodo 10.5281/zenodo.24636474 (version 2; version 1 is 10.5281/zenodo.24615619), with per-folder copies on OSF project 7v5ur (`data/results-manifest.json`: `cited_not_deposited` is empty). The old repository's whole tree up to Nov 23 12:41 PST is accounted for. **So no published study has to be rerun to replace lost data.** What is left is the open ESP check that is running now, depositing the results made since the recovery, and some optional clean-up.

## 1. Running now on Kaggle: S112 (the ESP check on every seed)
- [ ] **Round-2 screen**, seeds 3-40: `s70-screen-s-8b96cdd`, `s70-screen-f-8b96cdd` (engine `8b96cdd1...`). Started Dec 16 (`esp-s112-scr-s-3-26`, `esp-s112-scr-s-27-40`).
- [ ] **Supply study, 40-year folders**, seeds 1-500, every row except 47-51: `s82-v6-{ref,adv,str}-40-aa2a4e0` (engine `aa2a4e0c...`).
- [ ] **Supply study, 20-year folders**, the same: `s82-v6-{ref,adv,str}-20-aa2a4e0`.
- About 158 pieces and about 330 Kaggle notebook-hours at the first guess. The manager replaces the guess with the measured pace. Every piece compares all its values with the published folder, and any differing value halts the run (`manage.py` exit 3).
- The scheduled task "ESP check on Kaggle (S112)" runs `audits/s103/esp-full/s112/manage.py` every 3 hours and disables itself on HALT or ALL DONE. The state lives on Kaggle, so only a session with the Kaggle credentials can see progress.
- [ ] When ALL DONE: `manage.py --collect DIR`; write the audit note (per folder: values compared, values differing, seeds with an ESP year).
- [ ] **Conditional rerun:** any seed with an ESP year outside rows 47-51 (supply) or anywhere (screen) is rerun with `S103_ESPFIX=1` on its own engine (session machine or Kaggle), with dated notes on the affected reports. Expected from earlier checks: few or none, and no quoted figure moves.

## 2. Deposit the results made since the recovery (nothing to rerun; one new record)
Zenodo version 2 holds 100 files, the limit. **Decision for the session (no cost): open a second Zenodo record**, "Compassionism Simulation: audit reruns and checks", linked to 10.5281/zenodo.24636474 as a related work, with an OSF copy, rather than bundling into version 3.
- [ ] **S112 results** (state files, progress logs, any corrected reruns from step 1).
- [ ] **D43's full-seed check (Dec 12)**: the collected state files and notebook logs in `audits/s103/esp-full/results/` (already in git; deposit a copy so the record holds the check beside the folders it checked).
- [ ] **S103 part 2's corrected reruns** (Nov 29-30): the supply study's rows 47-51 at 40 years (30 row-folder reruns) and round 2's financed bound points 116-125 in all six part F folders (60 reruns), each 500 seeds with `S103_ESPFIX=1`. Their corrected tables are in git (`dev/runs/s82-*`, `dev/runs/s64-round2/curves-esp-corrected/`), but the raw rerun shards were never deposited and the session machines that made them are gone. **Regenerate** them on the session machine or Kaggle (deterministic: same engine, command and seeds; the audit gives each), check them against the corrected tables in git, then deposit. This is the only real rerun on this list besides step 1's conditional one. About the size of the part 2 runs: tens of core-hours.
- [ ] Add every new folder to `data/results-manifest.json` (`deposit.py add`), so `deposit.py check` covers them.

## 3. Optional clean-up (session machine, minutes each; deposit with step 2)
- [ ] Eleven small table folders (`r2-tables`, `r2-erosion`, `s82-tables`, `s85-tables`, `s93-c3`, `s93-release-tables`, `s94-tables`, `s100-tables`, `x2`, `x3`, `x4`, all `-50bc51d`) lack `run.txt`, `DONE` and `analysis.txt`. Regenerate them with their table tools (in compassionism-simulation), confirm the data files are byte-identical, and write the missing files.
- [ ] `s171-cfc3322`: `status.txt` differs from its listed hash (written after the sums), and its `SHA256SUMS` lists 51 of 103 files. Write a complete checksum list and note why.
- [ ] `neec-outside-review`, `v54-fe88599`, `s165-5bf5bcc` have no `SHA256SUMS` of their own; the bundle's list covers them. Add per-folder lists.

## 4. Probably nothing, but worth one look
- [ ] **Pushed to the old repository after Nov 23 12:41 PST and read by no session** (Nov 23 afternoon to Nov 26). No page cites anything missing, so nothing published depends on it. The S93 part 5 work of Nov 26 (the history page rerun, `s75-eras-50bc51d`) is already deposited. A session can compare the S93 part 4-5 handoffs and results PR numbers with the manifest. If nothing named there is missing, close this.
- [ ] **Stored-path comparison beyond the seeds compared** (readings 101-500; financed rows and screen beyond seed 10). All 123,600 lookups checked so far were exactly equal, so this is low value: about 3.3 session-machine hours per 90 seeds. Do it only if a reviewer asks.

## 5. Not recovery work: future runs
Nothing in the remaining Hub v2 and NEEC path (S25, S43, S42, S44, S45, S15-S16, S8, NEEC v2/v2.1) needs a new study batch. The optional comparison items S21 (robustness of the Adverse and Stress advantage) and S22 (figures and tour video) would. Any new batch follows D44/D45: Kaggle first, then Oracle free, RunPod last with a cost decision; never GitHub Actions. New results go to the second Zenodo record (step 2), never into git.

## 6. Duke's items
- [ ] Record whether Kaggle answered the written question about its Acceptable Use Policy (asked Nov 29). D44/D45 put Kaggle first, and the Dec 12 check ran without incident.
- [ ] Close S105: GitHub has not reinstated the repository. If it ever does, follow "If GitHub reinstates the repository" in `audits/2026-11-29-recovery-what-is-left.md` (one read-only copy, compare with the manifest, never run anything there).
- [ ] Delete the Oracle API key (fingerprint 6b:48:...) if it is no longer needed; revoke tokens no session uses.
