# Handoff (Dec 10, 2026): S103 done; its full-seed ESP check (D43) running on Kaggle, 180 of 240 pieces done

## Step status
**S103 done.** Item 5 checked every record study on engines before the Nov 14 per-run reset (round 1, the open-access growth rule, the S5x studies, the October releases), each on its own engine with the reset backported, the ESP detector and the store's log. Nothing moves: 41 shard jobs on seeds 1-2 (1,839,285 values), 56 one-process commands on every seed (23,538,577 values), the October releases paired on seeds 1-2 (391,350 values); no ESP year, no borrowed path. One leftover: the low-share trace's probe fields (`sp_*`) in its no-programme rows came from the previous run; tables identical byte for byte; dated note on its report. Record: `audits/2026-11-30-s103-item5-audit.md`.

## What shipped
- research-update [PR 252](https://github.com/BetterToBest/research-update/pull/252), merged `084c545`: item-5 plan (committed before any comparison), scripts in `audits/s103/part5/`, record.
- compassionism-simulation [PR 201](https://github.com/BetterToBest/compassionism-simulation/pull/201): dated note on `dev/reports/s66-low-share-trace.md`, DECISIONS entry.
- This handoff and PLAN.md: the end-of-session PR.

## In flight
- **D43, the full-seed ESP check, runs on Kaggle (Duke's choice, Nov 30).** Kaggle support answered without ruling on the use; Duke chose to try it ("if they suspend the account, nothing is lost"). Slices of round 2's readings and financed rows (12 folders x 20 pieces of 25 seeds) run as private Kaggle CPU notebooks, at most two at a time, each stopping at 11.3 hours; Kaggle holds the state. A scheduled task ("ESP check on Kaggle", every 3 hours at :27, fresh session) runs `audits/s103/esp-full/kaggle/manage.py`, which collects finished slices, halts on any differing value or parity failure, and pushes the next. Test notebook: parity passed, every value equal; Kaggle is about 2.7 times slower than the session machine, so about 380 notebook-hours, roughly 8 to 9 days (started Nov 30, 18:27 UTC). That is about 42 notebooks, more than the "about 15" Duke's question to Kaggle described.
  **Progress, Dec 10 (15:27 UTC run, confirmed by a manual run):** 180 of 240 pieces done, 0 differing values and 0 parity failures (11 parity pieces checked). Finished groups: all six `s` groups (20 and 40 years) show 0 seeds with an ESP year; the `f-20` groups show 175 (ref), 434 (adv) and 432 (str) seeds with an ESP year, with 0 differing values. Not yet confirmed that these lie only on part F's already-corrected bound points (116-125); the call traces in the collected result say (README line 33). The three `f-*-40` groups are at 0/20; `esp-check-f-ref-40-1-100` and `esp-check-f-ref-40-101-200` were pushed at 15:27 UTC (4 pieces, about 9.2 h each). Pace in seconds per seed: s-20 119, s-40 256, f-20 157, f-40 330. About 138 notebook-hours left, about 2.9 days at two at a time, so finishing around Dec 13. The scheduled task is still enabled and its last run succeeded. PR 258 (download retries after two slices failed in setup on an HTTP 500) is merged. When it prints ALL DONE (or HALT): `python3 audits/s103/esp-full/kaggle/manage.py --collect audits/s103/esp-full/results`, write the record (dated note on the part-2 audit, section 6), delete the scheduled task, and close D43.
- **Oracle (fallback, idle).** Duke's Oracle account (home region Chicago) has an `esp-check` network and an `esp-check` storage bucket with a write link and a read link (expire Jan 14, 2027); no machine: ARM capacity was out in all three Chicago domains for two hours (Nov 30). `audits/s103/esp-full/run.sh` and its README run the whole check on one always-on machine. The API key Duke pasted was held only in that session's scratch folder; Duke is asked to delete it (fingerprint 6b:48:...).

## Decisions waiting
- **D43** answered by Duke (Nov 30): run it, on Kaggle (see In flight). **D40** (where big studies run): Kaggle in use for this check; Oracle set up but out of capacity.

## Next step
**S109** (sonnet, low): mirror the repositories into GitLab; nothing blocks it. S111 (old-session survey) follows.

## Standing rules (permanent: copy this section word for word on every rewrite)
**Reader text carries no internal labels. Write it right the first time; don't wait for the reader-codes check to catch it.** Fixing each failure afterwards has slowed every step that touches a report.
- Reader text: the pages (HTML outside `<code>`/`<pre>`, plus title/alt/aria-label), prose in `site/*.js`, the JSON text fields the pages show, and Markdown outside code. In compassionism-simulation that includes README, CHANGELOG, REPRODUCE, ODD, ECONOMIST-REVIEW and **every `dev/reports/*.md`**, so a new report is checked like a page. The Hub and the root site are checked too.
- Never in reader text: step and ledger codes (S90, D33, N-S72, H-S29, pairs like S47/S7), "session 12", "part M", job ids (X3), "round 2", "release 1/2", "C2.2" (write "the full-coverage design" and name NEEC's criterion once), and row ids, key or option names in plain prose.
- Name things by subject: "the report on the private price at the sale", not "the S90 report"; "the preregistered rerun", not "S92". A file path, option or command goes in backticks or `<code>`, which is where a reader looks something up, so it is allowed there. Step codes belong in DECISIONS.md, PLAN.md, prereg/, audits/ and commit messages, which readers don't open.
- Before committing an edit to any reader file, run the check on it: `python3 dev/tools/reader_codes.py --list` (compassionism-simulation), or `--root ../research-hub --preset hub` / `--root ../bettertobest.github.io --preset root`. Then `--check`, which is what CI (domtest Phase 17) runs.
- `dev/tools/reader_codes_allow.txt` is only for labels that are not ours (a formula symbol such as D0, a report's own numbering), each with a reason. Never use it to let a step code through.

## Pitfalls
- **The session machine pauses when no harness-tracked task is running.** Start long runs detached (`setsid nohup`) and keep a tracked waiter or Monitor; a waiter dies at two hours, restart it.
- Some published folders keep one seed per shard: compare a 2-seed rerun with the first two shards (`part5/cmp_shards.sh` now does).
- Old runner jobs with `--gzip` write plain JSON under a `.gz` name; the old runner compressed afterwards.
- Old engines lack the logging hooks `patch.py`/`patch_esp.py` used; both now skip them when absent.
- A pgrep waiter whose pattern appears in its own command line never ends.
- compassionism-simulation's clone fetches `main` only; commits from unmerged PR branches (e.g. `4e9d841`) need `git fetch origin refs/pull/N/head`.
