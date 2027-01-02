# Handoff (Jan 2, 2027): S175 made the tested money rules the housing baseline

## Step status
**S175 done** (D72 answered yes). Steps S163 to S175 live in the ledger only, not in `PLAN.md`; work from the ledger item's text.

## What shipped
- Real estate, government integration and independent financing papers, PDFs, calculator and corrections log: research-hub 73.
- Record of what changed and why: research-update UPPR, `audits/2027-01-02-baseline-money-rules.md`.
- Same public money. The surplus now covers about 17 cents per credit (14 with full repairs), so 15 cents needs no refinancing in the yearly ledger. Small trusts still need about $56 a month a home to pay 15 cents reliably.
- Worse than before: a deep downturn empties the smaller operating reserve, and a rental with savings now pays leavers about 8% more than PTH at the same public cost.

## In flight
Nothing.

## Decisions waiting
None from this step. The other paper drafts still wait for the owner's read (ledger S164 is the guide).

## Next steps
1. **S25** and the Order table in `PLAN.md`. Papers in the owner's review land as each is approved.
2. Left from before: the OSF copy and the S112 notebooks' output (`audits/2026-12-17-rerun-checklist.md`, section 3).

## Standing rules (permanent: copy this section word for word on every rewrite)
**Reader text carries no internal labels. Write it right the first time; don't wait for the reader-codes check to catch it.** Fixing each failure afterwards has slowed every step that touches a report.
- Reader text: the pages (HTML outside `<code>`/`<pre>`, plus title/alt/aria-label), prose in `site/*.js`, the JSON text fields the pages show, and Markdown outside code. In compassionism-simulation that includes README, CHANGELOG, REPRODUCE, ODD, ECONOMIST-REVIEW and **every `dev/reports/*.md`**, so a new report is checked like a page. The Hub and the root site are checked too.
- Never in reader text: step and ledger codes (S90, D33, N-S72, H-S29, pairs like S47/S7), "session 12", "part M", job ids (X3), "round 2", "release 1/2", "C2.2" (write "the full-coverage design" and name NEEC's criterion once), and row ids, key or option names in plain prose.
- Name things by subject: "the report on the private price at the sale", not "the S90 report"; "the preregistered rerun", not "S92". A file path, option or command goes in backticks or `<code>`, which is where a reader looks something up, so it is allowed there. Step codes belong in DECISIONS.md, PLAN.md, prereg/, audits/ and commit messages, which readers don't open.
- Before committing an edit to any reader file, run the check on it: `python3 dev/tools/reader_codes.py --list` (compassionism-simulation), or `--root ../research-hub --preset hub` / `--root ../bettertobest.github.io --preset root`. Then `--check`, which is what CI (domtest Phase 17) runs.
- `dev/tools/reader_codes_allow.txt` is only for labels that are not ours (a formula symbol such as D0, a report's own numbering), each with a reason. Never use it to let a step code through.

## Pitfalls
- Changing the housing calculator's base case: check every `bisect` range and every "same aid" or "same cost" match. Two ranges were silently capped after the money rules changed.
- `tools/portability_sim.py` and `tools/trust_risk_sim.py` still run the first money rules (`B.SH`), on purpose: Sections 4.8 and 4.9 report them. The present rules are `B.charter()`.
- Never name a scratch script after a Python module (`re.py` imported itself and ran twice).
- Housing models: a "9-month reserve" can hide a thin operating reserve. Say how many months sit in the operating reserve and how many in the repair fund; agencies ask for four to six in the first.
- A PDF's web address can carry a newer date than the document (Delaware's 2024 link holds a 2017 file). Check `pdfinfo`.
- `git fetch origin main` before branching: this step branched from an older local copy and had to merge `main` at the end.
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
