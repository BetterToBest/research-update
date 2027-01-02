# Handoff (Jan 2, 2027): S172 reviewed the three housing papers

## Step status
**S172 done.** Report: `audits/2027-01-02-housing-papers-review.md`. Steps S163 to S174 live in the ledger only, not in `PLAN.md`; work from the ledger item's text.

## What shipped
- research-update pull request 325: the review, the plan for the added tests, scripts and every row (`audits/s172/`).
- Not touched: research-hub 60, 70 and 71, research-update 323, bettertobest.github.io 27. All are still open drafts and are the owner's to release.

## Findings in three lines
- Must fix before merge: real estate 4.9 (its support figures assume level prices), financing 5.2/5.3/9.1 (one credit counted as one dollar), and "not yet merged" wording once 60 merges.
- With the same public money, better money rules cut late payment from 68% to about 2% of trusts (84% to 6% with downturns) at level prices. If costs outgrow incomes, 9-21% still pay late. The rows with the smaller loan are exploratory.
- Money alone still does not separate a housing trust from a rental with savings. About $21 a month per home of lower running costs would.

## In flight
Nothing from this step.

## Decisions waiting
- D71: apply the review's fixes to the three papers, then merge, or wait for a read first.

## Next steps
1. **S173** (opus, high): apply the fixes on the papers' own branches, rebuild PDFs and claims files, then follow D71.
2. **S174** (opus, high): a confirming test of one improved charter, with the rental given the same rules. Then add it to the real estate paper.
3. Otherwise **S25** and the Order table in `PLAN.md`. Papers in the owner's review (ledger S164 is the guide) land as each is approved.
4. Left from before: the OSF copy and the S112 notebooks' output (`audits/2026-12-17-rerun-checklist.md`, section 3).

## Standing rules (permanent: copy this section word for word on every rewrite)
**Reader text carries no internal labels. Write it right the first time; don't wait for the reader-codes check to catch it.** Fixing each failure afterwards has slowed every step that touches a report.
- Reader text: the pages (HTML outside `<code>`/`<pre>`, plus title/alt/aria-label), prose in `site/*.js`, the JSON text fields the pages show, and Markdown outside code. In compassionism-simulation that includes README, CHANGELOG, REPRODUCE, ODD, ECONOMIST-REVIEW and **every `dev/reports/*.md`**, so a new report is checked like a page. The Hub and the root site are checked too.
- Never in reader text: step and ledger codes (S90, D33, N-S72, H-S29, pairs like S47/S7), "session 12", "part M", job ids (X3), "round 2", "release 1/2", "C2.2" (write "the full-coverage design" and name NEEC's criterion once), and row ids, key or option names in plain prose.
- Name things by subject: "the report on the private price at the sale", not "the S90 report"; "the preregistered rerun", not "S92". A file path, option or command goes in backticks or `<code>`, which is where a reader looks something up, so it is allowed there. Step codes belong in DECISIONS.md, PLAN.md, prereg/, audits/ and commit messages, which readers don't open.
- Before committing an edit to any reader file, run the check on it: `python3 dev/tools/reader_codes.py --list` (compassionism-simulation), or `--root ../research-hub --preset hub` / `--root ../bettertobest.github.io --preset root`. Then `--check`, which is what CI (domtest Phase 17) runs.
- `dev/tools/reader_codes_allow.txt` is only for labels that are not ours (a formula symbol such as D0, a report's own numbering), each with a reason. Never use it to let a step code through.

## Pitfalls
- research-hub 70 and 71 each conflict with 60 in the three `data/claims*` files only. Keep either side and regenerate; never merge by hand.
- `build_real_estate.py` reads `data/pay-in-model.json`, which 70 changes. The trial merge still passed `--check`.
- The monthly housing model earns no interest and holds prices level unless told otherwise. Give tenants' accounts the same interest as the trust before comparing them.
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
