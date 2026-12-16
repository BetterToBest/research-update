# Handoff (Dec 16, 2026): S103c done; the full-seed ESP check (D43) is closed

## Step status
**S103c done.** The Kaggle check's reached engine calls are part F's least-favourable bound points 116-125 only, already corrected in part 2. Three checks: the reached call set in each folder equals the bound points part 2 found reached; the seeds reached per call equal part 2's 500-seed counts at the matching point in all six folders; and points 116-125 rerun alone here (seeds 1-50, every folder) match the Kaggle log line for line (9,947 lines, pool to full precision, none unexplained). No rerun was needed and no figure moves. Readings: no ESP year on any seed. 63.2 million values compared, 0 differing (the earlier "20.5 million" was one environment's share). Record: `audits/2026-11-29-s103-part2-audit.md` section 6 (Dec 16 note, no longer a draft); tools and outputs `audits/s103/esp-full/map/`.
Still unchecked on every seed (stated in their reports' notes): the supply study's rows other than 47-51, and the round-2 screen's seeds 3-40.

## What shipped
- compassionism-simulation PR 202: dated note on the round-2 robustness report (its "seeds 1 and 2" sentence superseded). Checks were running at handoff; see the PR for its merge.
- research-update (this branch's PR): the audit note, PLAN row S103c done, the mapping tools.
- PRs 193 and 201 in compassionism-simulation confirmed merged (`7d4048c`, `0d10e44`); 199 and 200 too.

## In flight
Nothing. The "ESP check on Kaggle" scheduled task is disabled but not deleted: auto mode refused the delete. Duke can delete it in Claude Code's scheduled tasks list.

## Decisions waiting
- **D43** closed (Kaggle ran it; logged in the ledger). **D40** (where big studies run): still open; Kaggle ran this no-cost check without incident, so Duke may close it (Kaggle for no-cost checks at his risk, RunPod for paid work with a cost decision first) or leave it open.
- Duke's own items, none blocking: S105 (GitHub ticket), S12 (pick visuals), S89 (Reddit posts), S13 part 3 (Grok's prompted reply), delete the Oracle API key (fingerprint 6b:48:...).

## Next steps (research side, then NEEC)
1. **S109** (sonnet, low): GitLab pull mirrors (Duke clicks; Claude writes the steps and checks each mirror's latest commit). The ledger shows S109 "done Nov 28" while PLAN.md shows it open; the S109 session checks the mirrors and sets both right.
2. **S25** (opus, high; one paper per session): abstracts, then bodies, on the release figures. Nothing blocks it.
3. **S43**, **S42** (sonnet, medium), **S44** (opus, high: fresh-eyes review; fold in S49's US spelling), **S45**, **S15-S16** (sonnet, medium; Duke submits to CoMSES).
4. **S8** (sonnet, low): hand back to NEEC; then N-S70, N-S71, N-S72, N-S42, N-S44, N-S73, N-S43, N-S49, S26 as the NEEC ledger orders them. S19-S22 stay optional.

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
