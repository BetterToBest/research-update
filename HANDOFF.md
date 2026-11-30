# Handoff (Nov 30, 2026): S103 done (part 2 item 5 finished)

## Step status
**S103 done.** Item 5 checked every record study on engines before the Nov 14 per-run reset (round 1, the open-access growth rule, the S5x studies, the October releases), each on its own engine with the reset backported, the ESP detector and the store's log. Nothing moves: 41 shard jobs on seeds 1-2 (1,839,285 values), 56 one-process commands on every seed (23,538,577 values), the October releases paired on seeds 1-2 (391,350 values); no ESP year, no borrowed path. One leftover: the low-share trace's probe fields (`sp_*`) in its no-programme rows came from the previous run; tables identical byte for byte; dated note on its report. Record: `audits/2026-11-30-s103-item5-audit.md`.

## What shipped
- research-update [PR 252](https://github.com/BetterToBest/research-update/pull/252), merged `084c545`: item-5 plan (committed before any comparison), scripts in `audits/s103/part5/`, record.
- compassionism-simulation [PR 201](https://github.com/BetterToBest/compassionism-simulation/pull/201): dated note on `dev/reports/s66-low-share-trace.md`, DECISIONS entry.
- This handoff and PLAN.md: the end-of-session PR.

## In flight
Nothing (scratch runs were in the session scratchpad).

## Decisions waiting
- **D43** (full-seed ESP check, about 105 hours of a 4-core machine). Default: leave it. Duke raised Oracle Always Free (4 ARM cores, 24 GB, always on, free) and Colab (browser-only, about 2 cores, sessions end) as places to run it; both belong to D40 (where big studies run). Oracle would first need one published shard rerun there to match exactly (ARM).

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
