# Person 5: Add a README glossary

**Branch:** `person5-glossary`  **File:** `README.md`  **Reviewed by:** Person 4

## Goal
A Glossary section in the README, right after "Run it".

## Prompt for Claude
> Add a Glossary section to README.md right after the Run it section.

It should explain telemetry, OK / WARN / CRITICAL, and mission day.

## Done when
- The README has a Glossary section after "Run it" explaining those terms.

## Expect a merge conflict
Person 4 edits the same lines, so merge your PR **last**. It will say "This branch has conflicts." Fix it like this:
1. In VS Code, run **Git: Merge Branch...** and choose `origin/main`.
2. Look at the markers (`<<<<<<<`, `=======`, `>>>>>>>`) before touching anything.
3. Ask Claude: "Resolve the merge conflict in README.md. Keep both sections, Pages first, then Glossary."
4. Read the result, commit, push, then merge.

## Review checklist (for your reviewer)
- Are the explanations correct (limits, what telemetry means)?
- Did the PR touch only `README.md`?
