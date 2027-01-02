# Handoff (Jan 2, 2027): S173 fixed and merged the three housing papers

## Step status
**S173 done**, with D71 followed (fix, then merge in order). Steps S163 to S174 live in the ledger only, not in `PLAN.md`; work from the ledger item's text.

## What shipped (all merged Jan 2)
- Real estate paper: research-hub 60 (`ba0e0e1`) with its test plans, research-update 323 (`3f4c2dc`).
- Government paper: research-hub 70 (`ec670d9`) with the index files, bettertobest.github.io 27 (`e6f825a`).
- Financing paper: research-hub 71 (`5c80539`).
- What was applied, and where the wording differs from the review: `audits/2027-01-02-housing-papers-review.md`, last section.
- The three review drafts each list the last changes and link to the published page. The financing draft's first tab is still the Dec 22 text and says so.

## In flight
Nothing.

## Decisions waiting
Nothing from this step. The other paper drafts still wait for the owner's read (ledger S164 is the guide).

## Next steps
1. **S174** (opus, high): a confirming test of one improved charter, with the rental given the same rules. Write the plan first. Then draft a new section for the real estate paper. `audits/s172/README.md` pins research-hub `f52b2d2` for the model code.
2. Otherwise **S25** and the Order table in `PLAN.md`. Papers in the owner's review land as each is approved.
3. Left from before: the OSF copy and the S112 notebooks' output (`audits/2026-12-17-rerun-checklist.md`, section 3).

## Standing rules (permanent: copy this section word for word on every rewrite)
**Reader text carries no internal labels. Write it right the first time; don't wait for the reader-codes check to catch it.** Fixing each failure afterwards has slowed every step that touches a report.
- Reader text: the pages (HTML outside `<code>`/`<pre>`, plus title/alt/aria-label), prose in `site/*.js`, the JSON text fields the pages show, and Markdown outside code. In compassionism-simulation that includes README, CHANGELOG, REPRODUCE, ODD, ECONOMIST-REVIEW and **every `dev/reports/*.md`**, so a new report is checked like a page. The Hub and the root site are checked too.
- Never in reader text: step and ledger codes (S90, D33, N-S72, H-S29, pairs like S47/S7), "session 12", "part M", job ids (X3), "round 2", "release 1/2", "C2.2" (write "the full-coverage design" and name NEEC's criterion once), and row ids, key or option names in plain prose.
- Name things by subject: "the report on the private price at the sale", not "the S90 report"; "the preregistered rerun", not "S92". A file path, option or command goes in backticks or `<code>`, which is where a reader looks something up, so it is allowed there. Step codes belong in DECISIONS.md, PLAN.md, prereg/, audits/ and commit messages, which readers don't open.
- Before committing an edit to any reader file, run the check on it: `python3 dev/tools/reader_codes.py --list` (compassionism-simulation), or `--root ../research-hub --preset hub` / `--root ../bettertobest.github.io --preset root`. Then `--check`, which is what CI (domtest Phase 17) runs.
- `dev/tools/reader_codes_allow.txt` is only for labels that are not ours (a formula symbol such as D0, a report's own numbering), each with a reason. Never use it to let a step code through.

## Pitfalls
- Paper branches conflict in the three `data/claims*` files after every merge. Keep either side and regenerate (`CONTRIBUTING.md`, last section); never merge by hand.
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
