# Handoff (Dec 16, 2026): the Kaggle ESP check (D43) finished; close it out, then the Hub v2 run-up to NEEC

## Step status
**S103's full-seed ESP check finished.** 240 pieces of 25 seeds ran as 50 private Kaggle notebooks (Nov 30 to about Dec 12) on engine `104691f`, detector on, every other switch off. 0 differing values and 0 parity failures in every folder (about 20.5 million values compared). Round 2's readings: no seed reaches an ESP year (the record's "seeds 1-2 only" becomes "every seed"). Financed rows: seeds with an ESP year at 20 years 175 (Reference), 434 (Adverse), 432 (Strong); at 40 years all 500 in each. Results collected Dec 16 (PR 260, merged `4451c1a`) into `audits/s103/esp-full/results/`; draft note in `audits/2026-11-29-s103-part2-audit.md` section 6 (marked DRAFT).
**Not yet known:** whether those seeds' ESP years lie only on part F's bound points (116-125), already corrected in part 2. The traces give engine call numbers (20 years: calls 44 and 52; 40 years: 44-62 even, varying by scenario); mapping them to points needs part F's point order in `runner/jobs/r2.js` (compassionism-simulation `0d10e44`). Part 2 found only point 116 reached at 20 years, and two calls are reached there, so do not assume confinement.

## What changed today (Dec 16, planning session)
- The "ESP check on Kaggle" scheduled task is **disabled** (it still fired every 3 hours after the check ended); delete it once S103c is recorded.
- PLAN.md: S106 and S111 rows marked done (both were finished Nov 28-29 but still read as waiting); new row S103c.
- The ledger was last synced Nov 30 (the Dec 10 handoff did not sync it); S103c syncs it.

## Decisions waiting
- **D43** (run it on Kaggle; Duke, Nov 30): closes with S103c. **D40** (where big studies run): Kaggle ran this check without incident; Duke may close it (Kaggle for no-cost checks at his risk, RunPod for paid work with a cost decision first) or leave it open.
- Duke's own items, none blocking: S105 (GitHub ticket), S12 (pick visuals), S89 (Reddit posts), S13 part 3 (Grok's prompted reply), delete the Oracle API key (fingerprint 6b:48:...).

## Next steps (research side, then NEEC)
1. **S103c** (opus, high): close D43 as in the PLAN row. If points outside 116-125 are reached: rerun only those with `S103_ESPFIX=1` (part 2's method; about 17 minutes per point per 40-year folder, four at once) and add dated notes to the round-2 robustness and financed reports. Also confirm compassionism-simulation PRs 193 and 201 are merged.
2. **S109** (sonnet, low): GitLab pull mirrors (Duke clicks; Claude writes the steps and checks each mirror's latest commit).
3. **S25** (opus, high; one paper per session): abstracts, then bodies, on the release figures. Nothing blocks it (S24, S46, S7, S65 done).
4. **S43** (sonnet, medium), **S42** (sonnet, medium), **S44** (opus, high: fresh-eyes review; fold in S49's US spelling), **S45** (sonnet, medium), **S15-S16** (sonnet, medium; Duke submits to CoMSES).
5. **S8** (sonnet, low): hand back to NEEC; then N-S70, N-S71, N-S72, N-S42, N-S44, N-S73, N-S43, N-S49, S26 as the NEEC ledger orders them. S19-S22 stay optional.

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
