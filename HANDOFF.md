# Handoff (Dec 23, 2026): S113 record is a draft awaiting publication

## Step status
**S112 done** (Dec 22): see `audits/2026-12-22-s112-esp-full-check-result.md`.

**S113 deposit ready to publish.** The 90 corrected reruns were regenerated on Kaggle (six notebooks, `audits/s103/regen/`) and every one matches the published folders on every seed the detector did not log (2.7 million values, 0 differing). Draft Zenodo record 10.5281/zenodo.25543790 ("Compassionism Simulation: audit reruns and checks", linked to 24636474) holds 14 folders, a README and the manifest, all checksums verified; **Duke publishes it** (publishing is permanent). compassionism-simulation pull request 214 adds the manifest entries (merge after publishing, then set the record's status to published and its date).

Still open: (1) the OSF copy (osf.io's download host is blocked from the session; uploads are untested); (2) the 28 S112 check notebooks' collected output was never deposited (`manage.py --collect` hit Kaggle's output rate limit; space calls by Retry-After, one listing per notebook); (3) optional clean-up in `audits/2026-12-17-rerun-checklist.md` section 3.

**S123 done** (Dec 24): the four measurements before the papers. Results in compassionism-simulation `dev/reports/equal-cost-and-parts.md` and `dev/reports/history-and-child-credit.md`; what the papers may and may not say: `audits/2026-12-24-equal-cost-results-for-papers.md`. Draft Zenodo record 10.5281/zenodo.25592678 (12 folders, checksums verified); **Duke publishes it**, then set its status in the manifest. The papers that waited on these results can start.

## Next steps
1. **S25** (opus, high; one paper per session, drug policy reform first), then S43, S42, S44, S45, S15-S16, S8, then NEEC steps as its ledger orders.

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
- The supply check skips rows 47-51 on purpose (already rerun corrected), so its "seeds with an ESP year" counts exclude them.
- Kaggle's output endpoint refuses calls for hours after a burst (HTTP 429, Retry-After in the header); one listing per finished notebook, spaced, and never retry quickly. Status and push calls are not limited.
