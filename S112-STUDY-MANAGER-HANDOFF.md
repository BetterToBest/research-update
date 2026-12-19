# S112 study-manager handoff (written Dec 17, 2026, 04:40 UTC)

For the Claude agent taking over the running Kaggle ESP check. The previous owner's Claude subscription ends in a couple of days, so everything that lived in that account's sessions is listed here. Read this file, then `CLAUDE.md` (already the project's rules) and the `### S112` section of `PLAN.md`. `HANDOFF.md` is the normal session handoff and is current as of the end of the last session.

## 1. What the job is
Two earlier studies had the ESP detector checked on seeds 1-2 only. S112 reruns them on every seed, on Kaggle, with no cost:
- **Round-2 screen** (`s70-screen-{s,f}-8b96cdd`): seeds 3-40, pieces of 2 seeds, 38 pieces.
- **Supply study** (`s82-v6-{ref,adv,str}-{20,40}-aa2a4e0`): seeds 1-500, pieces of 25 seeds, 120 pieces, rows 0-46 and 52-230 (rows 47-51 were already rerun corrected).
- 158 pieces in all. Every piece compares every value with the published folder (OSF project 7v5ur). With no fix switched on, every value must equal the published one. The detector logs each year the ESP pool had no wage weight.
- Order: screen, then supply 40-year, then supply 20-year. Free routes only (Kaggle first, then Oracle free, then RunPod; anything paid needs a ledger decision first, per decisions D44 and D45).

Method and cost: `audits/2026-12-16-s112-sizing.md`. Code: `audits/s103/esp-full/s112/` (`run.sh`, `notebook.py`, `make.py`, `manage.py`, `published.txt`), described in `audits/s103/esp-full/README.md`.

## 2. State at 04:40 UTC, Dec 17
- 7 of 158 pieces done (screen block S, seeds 27-40): 571,200 values compared, 0 differing, 0 seeds with an ESP year.
- Kaggle user `bettertobestresearch`. Notebook `esp-s112-scr-s-3-26` is running (12 pieces, pushed Dec 16 about 12:40 UTC; its own timer stops it at 11.3 hours and Kaggle's limit is 12, so it may end with the last pieces unfinished, which the manager then reissues). `esp-s112-scr-s-27-40` is complete.
- Next push the manager will make: `esp-s112-scr-f-3-30`.
- Measured Kaggle pace so far: block S 1,682 s per seed (27% above the first guess). Other kinds are still first guesses (block F 1,170, supply 20-year 240, 40-year 480 s per seed). Expect the guesses to be 25-35% low.
- Estimate: about 410 notebook-hours left, two at a time, about 8.5 days, plus idle time between checks: about 10 days (7 to 11). Finish around Dec 25-27. The manager prints a revised figure each time it runs.

## 3. What keeps it going (and what will stop with the old account)
1. **The scheduled task "ESP check on Kaggle (S112)"** (id `trig_01247ZJ2zR866ZDY8TtXGojH`, every 3 hours, belongs to the old account). It clones the public repository and runs `python3 audits/s103/esp-full/s112/manage.py`, which reads the Kaggle notebooks named `esp-s112-*`, pushes the next slices (at most two running at a time) and prints progress. It disables itself on HALT or ALL DONE. **It will stop firing when that subscription ends.** The new owner must create an equivalent scheduled task on their account (same prompt, same schedule), or run `manage.py` by hand every few hours. Every notebook finishes by itself, so a gap only leaves a slot idle; nothing is lost.
2. **The Kaggle token** is not in any file. It is added by the session environment's network proxy for `www.kaggle.com`. The new account's environment needs the same credential saved (use `request_credential` for host `www.kaggle.com`, Kaggle username `bettertobestresearch`), or `manage.py` and `make.py` cannot read or push notebooks. The already-pushed notebooks keep running on Kaggle regardless.
3. If the old scheduled task is still listed and the new owner has made their own, disable the old one so two managers do not both push (a duplicate push of the same slice gets an `-r2` name and wastes Kaggle hours).

**Update Dec 18:** the new owner's scheduled task exists (same name, every 3 hours, environment "Better To Best research", which allows www.kaggle.com). It still needs the Kaggle credential saved on that environment and the environment selected in Project settings (step S115). The session environment is the built-in one until then and blocks www.kaggle.com (HTTP 403 from the proxy).

## 4. How to check and drive it
```bash
git clone --depth 1 https://github.com/BetterToBest/research-update
python3 research-update/audits/s103/esp-full/s112/manage.py --dry   # status only, pushes nothing
python3 research-update/audits/s103/esp-full/s112/manage.py         # status, and pushes the next slices if a slot is free
```
- **Status file (S119):** run `python3 audits/s103/esp-full/s112/manage.py | tee /tmp/manage.out`, then `python3 audits/s103/esp-full/s112/status.py /tmp/manage.out audits/s103/esp-full/s112/STATUS.md`. Exit 0 = the pieces-done count changed; commit `STATUS.md` in a pull request (branch `claude/s112-status`) only if the last commit touching it on main is more than 20 hours old. Exit 10 = unchanged; do nothing.
- A 403 from `www.kaggleusercontent.com` (log files) is a network limit of the environment: say so once and carry on with what loaded.
- Exit 3 (a line starting `HALT`): a piece has a differing value, a parity failure, or a range has failed four times with nothing saved. Nothing more is pushed. Do not push around it; read the progress log of the notebook named in the message.
- `ALL DONE`: every piece is done. Then `manage.py --collect DIR` writes every state file, log and result file into `DIR`.
- The script needs only Python 3 and the proxy-added Kaggle token.

## 5. When it finishes: what remains to do
1. `manage.py --collect <dir>`; verify each notebook's `SHA256SUMS`.
2. Write the audit note in `audits/` (per folder: values compared, differing, seeds with an ESP year, hours), then `python3 tools/make_index.py` and commit both `INDEX.md` files with it.
3. Seeds with an ESP year outside rows 47-51 (supply) or anywhere (screen) are rerun with `S103_ESPFIX=1` on the session machine (4 cores), with dated notes on the affected reports. Seeds with no ESP year leave every published figure as published.
4. Deposit the results by the S106 route, with the manifest in compassionism-simulation `data/results-manifest.json`. Never run study computing on GitHub Actions (CLAUDE.md, Nov 27, 2026).
5. Close S112 in `PLAN.md` and the ledger, and rewrite `HANDOFF.md` (`/end-session`).
6. A differing value would mean this Kaggle machine does not reproduce the published numbers. The fallback is Oracle's free machine (`audits/s103/esp-full/README.md`; D45), not RunPod.

## 6. Ledger
The ledger write for S112 was not applied (the ledger tool was missing in the last session). It sits in `ledger-sync/2026-12-16-S112.json`, together with an older `2026-12-16-S109.json`. The first session that has the ledger tool applies both oldest first (artifact F1hceP6XEfPQ1pf6Sw1Ki8, collection `projects`, document `hub`) and deletes the files in its handoff commit.

## 7. Pitfalls
- The session machine pauses when no harness-tracked task is running, and a session container is reclaimed after inactivity. Do not plan a week-long local run (estimated 5 to 7 days on 4 cores); Kaggle does it unattended.
- `manage.py` reads state from Kaggle only; nothing is stored on a session machine. Do not delete the `esp-s112-*` notebooks.
- Commit messages carry no URL and no `Claude-Session:` line (CLAUDE.md); keep the `Co-Authored-By:` line.
- Auto mode refuses `delete_trigger`; disable a scheduled task and leave the delete to Duke.
- The supply check skips rows 47-51 on purpose, so its "seeds with an ESP year" counts exclude them.
- Block S seed 3 took 677 s on the 4-core session machine, above the sizing note's 490 s; sizing figures for block F and the supply study have not been rechecked.
- Duke's own items, none blocking: S105, S12, S89, S13 part 3, delete the Oracle API key.
