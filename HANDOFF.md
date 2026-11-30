# Handoff (Nov 30, 2026): S103 part 2, items 1-4 done; item 5 left; D43 open

## Step status
**S103 partly done.** Part 2's items 1-4 are done: round 2's readings, the supply study, round 2's financed rows and the round-2 screen. Left: item 5, the round-1 and v5.x studies (engines before Nov 10 cannot meet the stored-path defect; check the ESP year and the per-run state before `df9cfbe`; the S59 asset and tail folders on `1d2cf29` and `62a189b` also need the stored-path check). Record: `audits/2026-11-29-s103-part2-audit.md` (section 6 lists what is left).
- Stored path (fixed in 5.9.22): 123,600 borrowed lookups compared (readings seeds 1-100; financed rows and screen seeds 1-10), every one exactly equal to the row's own path. No value moves on those seeds.
- ESP pool (fixed in 5.9.23): round 2's main rows never reach it on any of 500 seeds. The reached rows were rerun on all 500 seeds with the later rule: the supply study's 40-year wage rows (basket poverty at most 0.05 points) and the financed curves' bound points (only programme inflation's top end on eight curves, at most 3.2 points a year on 155-1,033). No quoted figure, sign, robustness class or rule verdict changes; the Hub and pages are untouched.
- Away from the main rows and the rerun points, the ESP year was checked on seeds 1-2 only (some points are reached on a few other seeds): D43.

## What shipped
- compassionism-simulation [PR 199](https://github.com/BetterToBest/compassionism-simulation/pull/199), merged `14eece8`: supply-study note and corrected table.
- compassionism-simulation [PR 200](https://github.com/BetterToBest/compassionism-simulation/pull/200), merged `1b7b16f`: round-2 and screen notes, corrected financed curve table.
- research-update [PR 249](https://github.com/BetterToBest/research-update/pull/249), merged `b5f51d0`, and [PR 250](https://github.com/BetterToBest/research-update/pull/250), merged `1fac816`: plan, patches, scripts, record. This handoff: the end-of-session PR.

## In flight
Nothing. (The scratch runs lived in the session's scratchpad; every script is in `audits/s103/part2/`.)

## Decisions waiting
- **D43** (full-seed ESP check, about 105 hours of a 4-core machine; RunPod would need a quote). Default: leave it; the notes say which seeds were checked.

## Next step
**S103 part 2, item 5** (opus, high): the round-1 and v5.x studies, on the session machine with `audits/s103/` (`patch_esp.py`, `patch_reset.py`), as the part-2 plan says.

## Standing rules (permanent: copy this section word for word on every rewrite)
**Reader text carries no internal labels. Write it right the first time; don't wait for the reader-codes check to catch it.** Fixing each failure afterwards has slowed every step that touches a report.
- Reader text: the pages (HTML outside `<code>`/`<pre>`, plus title/alt/aria-label), prose in `site/*.js`, the JSON text fields the pages show, and Markdown outside code. In compassionism-simulation that includes README, CHANGELOG, REPRODUCE, ODD, ECONOMIST-REVIEW and **every `dev/reports/*.md`**, so a new report is checked like a page. The Hub and the root site are checked too.
- Never in reader text: step and ledger codes (S90, D33, N-S72, H-S29, pairs like S47/S7), "session 12", "part M", job ids (X3), "round 2", "release 1/2", "C2.2" (write "the full-coverage design" and name NEEC's criterion once), and row ids, key or option names in plain prose.
- Name things by subject: "the report on the private price at the sale", not "the S90 report"; "the preregistered rerun", not "S92". A file path, option or command goes in backticks or `<code>`, which is where a reader looks something up, so it is allowed there. Step codes belong in DECISIONS.md, PLAN.md, prereg/, audits/ and commit messages, which readers don't open.
- Before committing an edit to any reader file, run the check on it: `python3 dev/tools/reader_codes.py --list` (compassionism-simulation), or `--root ../research-hub --preset hub` / `--root ../bettertobest.github.io --preset root`. Then `--check`, which is what CI (domtest Phase 17) runs.
- `dev/tools/reader_codes_allow.txt` is only for labels that are not ours (a formula symbol such as D0, a report's own numbering), each with a reason. Never use it to let a step code through.

## Pitfalls
- **The session machine pauses when no harness-tracked task is running** (lost about 4.5 hours of runs, Nov 29). Start long runs detached (`setsid nohup`) and keep a tracked background waiter (`while pgrep -f SCRIPT; do sleep 60; done`, timeout 7,200,000 ms), restarting the waiter before its two-hour limit; a run started directly as the tracked task dies at that limit.
- An ESP check on seeds 1-2 cannot show a point is never reached; check every seed where a table rests on it (the main rows were done this way).
- Count changed rows from the diff before writing a note (a first draft said six curves; it was eight).
- compassionism-simulation's clone fetches `main` only; a new branch needs its fetch refspec added for tracking to show.
- GitHub code search returned nothing even for known text; clone and grep instead.
