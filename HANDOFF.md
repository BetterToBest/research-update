# Handoff (Dec 22, 2026): S112 closed; S113 waits for a Zenodo token

## Step status
**S112 done.** All 158 Kaggle pieces ran; 55.8 million values, none differing from the published ones. One seed reached the ESP defect outside the corrected rows: seed 79 in the 40-year row "wages follow 0.75 of programme inflation, never made up, backed share 0" (row 59), Adverse and Stress. Corrected on all 500 seeds on the session machine; only seed 79 changes (basket poverty by under 0.002 points, median real wealth by at most $39). Dated notes: compassionism-simulation pull request 207. Audit note: `audits/2026-12-22-s112-esp-full-check-result.md`. Rerun files are staged in the project files folder `s112-reruns/` (with `run.txt`, `SHA256SUMS`).

**S113 not started on the deposit.** The session environment can read zenodo.org but has no Zenodo token (cannot create a record); osf.io is not reachable. Needed from Duke: a new Zenodo personal access token (scopes `deposit:write` and `deposit:actions`; the old one is to be revoked, I22) saved as a network secret for zenodo.org on the environment, plus allowing osf.io. The regeneration of S103 part 2's 90 corrected rerun shards (rows 47-51, 30 folders; part F points 116-125, 60 folders) is still to do on the session machine (about 10 minutes per row-folder).

**Conversion fee options (new study, Dec 22).** Plan `prereg/2026-12-conversion-fee-options.md`; runner compassionism-simulation `runner/jobs/fee-options.js` and `runner/kaggle/fee-options/manage.py` (six slices, notebooks named `cfee-`). Nothing has run yet: it waits for a Kaggle slot released by the equal-cost study (about Dec 24) or by the corrected reruns. Write the analysis script before reading any result.

## Next steps
1. **S113** (sonnet, high): after the token, regenerate the 90 shards, check against the corrected tables in git, deposit with the S112 files in the second record linked to 10.5281/zenodo.24636474, then `deposit.py add` to the manifest. Duke publishes the record.
2. **S25** (opus, high; one paper per session, drug policy reform first), then S43, S42, S44, S45, S15-S16, S8, then NEEC steps as its ledger orders.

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
