# Ledger sync queue

When a session cannot write the ledger (artifact f2e56472-03b6-43d0-9219-60e53cc4703a, https://claude.ai/artifact/WzeHQJWsPmY1yksiwPkvHF), `/end-session` saves the change here as `<YYYY-MM-DD>-<step ID>.json`, in the ledger-sync block format described in `.claude/skills/end-session/SKILL.md` (it starts with `"project": "hub"`). The next session that has the artifact tools applies the files oldest first and deletes them; or Duke pastes one under Sessions, Import from Code.
