# Person tasks: Mission Control (30-minute session)

Five people, one small task each. All data is made up.

| Person | Task | File | Reviewed by |
|--------|------|------|-------------|
| [1](person-1-new-mission.md) | Add the Moon Hopper mission | `data/telemetry.csv` | Person 5 |
| [2](person-2-rules.md) | Write `CLAUDE.md` | `CLAUDE.md` | Person 1 |
| [3](person-3-tests.md) | Test `status()` | `tests/test_health.py` | Person 2 |
| [4](person-4-alerts-page.md) | Add an Alerts page | `pages/1_Alerts.py`, `README.md` | Person 3 |
| [5](person-5-glossary.md) | Add a README glossary | `README.md` | Person 4 |

Each person reviews the next one: 1 reviews 2, 2 reviews 3, 3 reviews 4, 4 reviews 5, 5 reviews 1. (The "Reviewed by" column shows who reviews you.)

## Setup (before the session)
- Python 3.10+, VS Code with the Claude Code extension, GitHub access to the repo.
- `pip install -r requirements.txt`
- `python -m streamlit run app.py` opens the dashboard. Press Ctrl+C to stop it.

## The loop every task follows
1. **Branch:** click the branch name at the bottom-left of VS Code, Create new branch, `person<N>-<topic>`.
2. **Ask Claude** with the prompt in your task file. Read every change. Run the app or the tests.
3. **Commit and push:** Source Control panel, write a message, Commit, Publish Branch.
4. **Open a pull request** (click the GitHub link VS Code offers).
5. **Review** the next person's PR: leave one specific comment and Approve or Request changes.

## Timing in the 30-minute session
The 10-minute sprint covers steps 1 to 4. Reviews and merging happen after the session, or in a follow-up.

## Merge order
Person 2, then 1, then 3, then 4. **Person 5 last**: persons 4 and 5 both edit `README.md` on purpose, so Person 5's PR will have a conflict (see [person-5-glossary.md](person-5-glossary.md)).

## Ground rules
- Claude proposes, you decide: read every change.
- Never invent telemetry. If Claude needs numbers, it must ask.
