# Handoff (Dec 16, 2026): S112 sizing done, runs not started

## Step status
**S112 partly done.** Sized both open full-seed ESP checks on the session machine (`audits/2026-12-16-s112-sizing.md`): the round-2 screen's seeds 3-40 are about 39 core-hours (one Kaggle batch); the supply study's other rows, six folders, seeds 1-500, about 440 core-hours (about 110 hours on 4 cores, ten or eleven 12-hour batches; the 40-year half is an estimate). Engines are fetched by full commit id: supply `aa2a4e0c5b4a2b425596f4728051bd2d3cbcbdde`, screen `8b96cdd1c6c14c0bef834ccc8a0144cf86036098`. Nothing has run yet. Remaining: extend the Kaggle slice manager (`audits/s103/esp-full/kaggle/`) with a job table for these two studies, parity first, then run screen, supply 40-year, supply 20-year.

## What shipped
- research-update PR for the sizing note, PLAN row 25ze and the S112 section (see the merge below).

## In flight
Nothing. The "ESP check on Kaggle" scheduled task is disabled but not deleted (auto mode refuses the delete; Duke can delete it).

## Decisions waiting
- D44 and D45 answered Dec 16 (Kaggle first, then Oracle free, then RunPod; paid work needs a cost decision). D40 is superseded by them.
- Duke's own items, none blocking: S105, S12, S89, S13 part 3, delete the Oracle API key (fingerprint 6b:48:...).

## Next steps
1. **S112** again (sonnet, medium): build the job table and start the screen batch.
2. **S25** (opus, high; one paper per session), then **S43**, **S42**, **S44**, **S45**, **S15-S16**, **S8**, then NEEC steps as its ledger orders.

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
- The Dec 16 results commit (`958f6e4`) put literal `\n` and the session-URL trailer in its message, against CLAUDE.md; it is merged and stays (no history rewrites). Write messages with real line breaks (a heredoc or `-F file`) and no URL.
- Part F's `--procs=4` processes each number their engine calls from 1, and the ESP log does not name the process: a call number alone does not identify a point. Map with the process split (0-31, 32-63, 64-94, 95-125) and confirm with counts or a rerun (`audits/s103/esp-full/map/`).
- Auto mode refuses `delete_trigger`; disable a scheduled task instead and leave the delete to Duke.
