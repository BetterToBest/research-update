---
name: end-session
description: End a Research Update session - land the work, rewrite HANDOFF.md, sync the ledger, and print the next session's start lines with model and effort. Use when invoked by name or at the end of a /start-session step.
disable-model-invocation: true
---

# End the session

Do these in order, then stop. Start no new work.

1. **Land the work.** Every repository changed this session has its PR merged (checks green), or HANDOFF.md says why it is open.
   If the session added or changed a file in `prereg/` or `audits/`, run `python3 tools/make_index.py` first and commit the two INDEX.md files with it.

2. **Rewrite `HANDOFF.md`** in this repository, under 45 lines, plain words:
   - Title line: date and the step.
   - **Step status:** done / partly done (what remains) / blocked (by what).
   - **What shipped:** one line per PR (link, merged commit) or result folder.
   - **In flight:** long jobs: where they run, pinned commit, where results land, how to tell they are done (`DONE` file).
   - **Decisions waiting:** ledger decision IDs and one line each.
   - **Next step:** its ID and why it is next (the Order table in PLAN.md, skipping blocked steps).
   - **Standing rules:** copy the existing section word for word (it is permanent; change it only when Duke asks or a rule is added on purpose). It does not count toward the 45 lines.
   - **Pitfalls:** what went wrong or nearly did.
   If the step changed the plan, edit PLAN.md too (its section and the Order table). Commit and merge.

3. **Sync the ledger** (artifact https://claude.ai/artifact/WzeHQJWsPmY1yksiwPkvHF, slug `f2e56472-03b6-43d0-9219-60e53cc4703a`; the old ledger F1hceP6XEfPQ1pf6Sw1Ki8 is archived and no longer written). Load the artifact tools (ToolSearch "db_write db_get"). Projects are `hub` (this plan), `neec`, `portal`, `xcents`; each keeps `<key>-items`, `<key>-meta/state`, `<key>-sessions`.
   - First apply any files in `ledger-sync/` (oldest first), then delete them in the HANDOFF commit.
   - Read the documents you change with `db_get` (`hub-items/<ID>`, `hub-meta/state`), then ONE `db_write` with `ifVersion` on every existing document:
     - the step (`hub-items/<ID>`): `status` "done" / "doing" / "blocked" and `closed` like "2026-12-18"; new steps as full documents (copy an existing one: kind, id, title, detail, owner, phase, model, effort, status, order, links, features, notes, private); a done step stays as it is (the page lists it under Archive).
     - issues: set `status` "resolved" and `closed` for fixed ones; new issues as {kind: "issue", id, title, detail, severity: high|med|low, status: "open", links, private: false, notes, source}. New decisions as {kind: "decision", id, title, detail, options: [{label, detail, by: "claude"}], defaultIndex: 0, choice: null, status: "open", neededBy, links}; the default says what happens if Duke does not answer. Take the next id by reading `hub-items`.
     - `hub-meta/state`: `next` {step, model, effort, why} (the next Code step from the Order table), `handoff` (one paragraph on where things stand), `lastSync` "<ID> · <date>".
     - a log line: `hub-sessions/<date>-<ID>` {date, step, model, effort, where: "Code", outcome, pr, merged, note, usage: ""}.
   - If the tools are missing or the write fails twice, print and commit the same change as a ledger-sync block in `ledger-sync/<YYYY-MM-DD>-<ID>.json`: {"project": "hub", "steps": {"S112": "doing"}, "resolved": ["I24"], "newIssues": [{"title", "detail", "severity", "links": []}], "questions": [{"title", "detail", "options": [{"label", "detail"}]}], "next": {"step", "model", "effort", "why"}, "handoff": "...", "session": "S112", "date": "2026-12-18", "model", "effort", "outcome", "pr": 123, "merged": true, "note": "..."}. Duke pastes it under Sessions, Import from Code; or the next session applies it.

4. **Print, as the last thing in the reply,** exactly this block, filled in:

```
LEDGER NOTE
Done: <one line>
Evidence: <checks run, PR links>
Decide: <decision IDs for Duke, or "nothing">
Ledger: <synced | written to ledger-sync/<file>>

NEXT SESSION (start a new session on research-update, then paste these three lines in order)
/model <model from PLAN.md's Order table>
/effort <effort from the table>
/start-session <next step ID>
```

5. **Chain the next session** (only when `AUTOCHAIN.md` says `status: on`). Skip it, and say why under the block, if any stop condition in AUTOCHAIN.md holds. Otherwise load the scheduling tool (ToolSearch "create_trigger") and create one one-shot scheduled task:
   - `run_once_at`: now plus `delay_minutes`; `name`: "Research update <next ID>"; `initiation`: "human_schedule"; leave `permission_mode` unset; no local device.
   - `prompt`, exactly these lines:
     ```
     /model <model>
     /effort <effort>
     /start-session <next ID>
     This is a chained session started by the previous step's /end-session (research-update AUTOCHAIN.md). First record in HANDOFF.md which model this session is actually running on.
     ```
   Append one line to AUTOCHAIN.md's log (date and time UTC, from, to, model, effort) and commit it. In the reply, add "Chained: <next ID> at <time>" under the block, and say whether the scheduled task's runs ask for approval (if they do, Duke can switch it to "Automatically approve" in the task's settings). If the tool is missing, write "Chain: not available here" and leave the three lines for Duke.

Take model and effort from the Order table row of the next step. If the table says "(or fable, high)", write `/model fable` and `/effort high` only when fable uses no usage credits on this account; otherwise use the first model and effort. When nothing can start until Duke decides, replace the three lines with "Waiting on <decision IDs>".
