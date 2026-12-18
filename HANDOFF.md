# Handoff (Dec 18, 2026): S112 running on Kaggle; new ledger

## Step status
**S112 partly done: job table built, runs started.** Screen (seeds 3-40) is the first study; then supply 40-year, then supply 20-year folders (158 pieces, about 330 Kaggle notebook-hours at the 2.7x first guess; the manager replaces the guess with measured pace). Parity: every piece compares all values with the published folder, so the first piece of each slice is the parity check; any differing value halts everything (`manage.py` exit 3). Local test on the session machine passed (screen F and S seed 3, supply 40-year reference seed 3: every value equal, no ESP year). Block S seed 3 took 677 s on 4 cores, above the sizing's 490 s.

## Dec 18 changes (planning chat)
- **New ledger** (open work only): https://claude.ai/artifact/WzeHQJWsPmY1yksiwPkvHF. The old one is archived in `archive/ledger-2026-12-18/`. research-update is wired (CLAUDE.md, end-session skill); the other repositories are S114.
- **Kaggle check-in recreated** under the new account: scheduled task "ESP check on Kaggle (S112)" (every 3 hours, fresh session, environment "Better To Best research"). It reports "cannot reach Kaggle" until Duke selects that environment in Project settings and saves the Kaggle credential (S115). The old account's task stops with its subscription; disable it if still listed.
- New steps: S114 (wire repositories), S115 (Duke: environment and credential), S116 (slim PLAN and HANDOFF), S117 (table of figures and their basis), S118 (outside-expert review pack). Decision D46: check-in cadence.

## What shipped
- [research-update PR 267](https://github.com/BetterToBest/research-update/pull/267) (squash-merged): `audits/s103/esp-full/s112/` (`run.sh`, `notebook.py`, `make.py`, `manage.py`, `published.txt`) and a README note.

## In flight
- Kaggle notebooks `esp-s112-scr-s-3-26` and `esp-s112-scr-s-27-40` (user bettertobestresearch), pushed Dec 16 about 12:40 UTC, status running. Engines: screen `8b96cdd1...`, supply `aa2a4e0c...`; job scripts at compassionism-simulation `02fe302`.
- Scheduled task "ESP check on Kaggle (S112)" (every 3 hours) runs `s112/manage.py`, which collects and pushes the next slices (two at a time). It disables itself on HALT or ALL DONE.
- Done when `manage.py` prints ALL DONE; then run `python3 audits/s103/esp-full/s112/manage.py --collect DIR`, write the audit note (per folder: values, differing, seeds with an ESP year), deposit results (S106 route), and rerun any seed with an ESP year outside rows 47-51 (supply) or anywhere (screen) with `S103_ESPFIX=1`, with dated notes on the reports.

## Decisions waiting
- D44 and D45 answered Dec 16 (Kaggle first, then Oracle free, then RunPod; paid work needs a cost decision).
- Duke's own items, none blocking: S105, S12, S89, S13 part 3, delete the Oracle API key (fingerprint 6b:48:...).

## Next steps
1. **S114** (sonnet, medium): wire the other repositories to the new ledger. **S112** (sonnet, medium) is checked by the scheduled task; by hand: check `manage.py` progress; collect and write up when ALL DONE.
2. **S113** (sonnet, high) once S112 is ALL DONE: the rerun and regeneration checklist, `audits/2026-12-17-rerun-checklist.md` (GitHub has not reinstated the results repository; every cited folder is already recovered).
3. **S25** (opus, high; one paper per session), then **S43**, **S42**, **S44**, **S45**, **S15-S16**, **S8**, then NEEC steps as its ledger orders.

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
