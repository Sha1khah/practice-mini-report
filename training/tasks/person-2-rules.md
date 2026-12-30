# Person 2: Write CLAUDE.md

**Branch:** `person2-rules`  **File:** `CLAUDE.md`  **Reviewed by:** Person 1

## Goal
Give Claude permanent project rules so every session starts with them.

## Prompt for Claude
> Create CLAUDE.md for this repo: how to run the app and the tests, the folder layout, and a rule to never invent telemetry data.

## Done when
- `CLAUDE.md` says how to run the app (`python -m streamlit run app.py`) and the tests (`python -m pytest`).
- It describes the folder layout.
- It says "never invent telemetry".

## Review checklist (for your reviewer)
- Are the commands correct? Try them.
- Is the rule about invented data clear and unambiguous?
- Did the PR touch only `CLAUDE.md`?
