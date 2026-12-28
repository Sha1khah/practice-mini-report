# Team tasks: Mission Control, working together on GitHub with Claude Code (60 min, VS Code)

**Goal:** by minute 60, five teams have each opened a pull request (PR), reviewed another team's PR, and merged. All data is made up.

**Teams:** 5 teams of 2-3 people. One person "drives" in VS Code, the others read the changes and ask questions. Swap the driver halfway.

## Before you start (everyone)
- Open the repo folder in VS Code (File > Open Folder). Open the Claude Code panel.
- Open a terminal (Terminal > New Terminal) and run `pip install -r requirements.txt`.
- Run the app once: `python -m streamlit run app.py`. Play with the slider. Press Ctrl+C in the terminal to stop it.

## The five tasks

| Team | Task | Files | Done when |
|------|------|-------|-----------|
| **1. New mission** | Add the "Moon Hopper" mission to the data (table below) | `data/telemetry.csv` | Dashboard lists Moon Hopper; day 5 shows **WARN** |
| **2. Rules** | Create `CLAUDE.md` with the project rules | `CLAUDE.md` | Says how to run the app and tests, and "never invent telemetry" |
| **3. Tests** | Write tests for `status()` | `tests/test_health.py` | `python -m pytest` passes |
| **4. Alerts page** | Add a page listing every WARN/CRITICAL day | `pages/1_Alerts.py`, `README.md` | Page shows Red Dust's 5 alert days |
| **5. Glossary** | Add a "Glossary" section to the README right after "Run it" | `README.md` | Explains telemetry, OK/WARN/CRITICAL, mission day |

Teams 4 and 5 both edit `README.md` on purpose. You will meet a merge conflict and fix it together.

**Moon Hopper data for Team 1** (type it in, never invent numbers):

| mission | day | fuel_pct | oxygen_pct | power_kw |
|---------|-----|----------|------------|----------|
| Moon Hopper | 1 | 100 | 100 | 8.0 |
| Moon Hopper | 2 | 92 | 95 | 7.5 |
| Moon Hopper | 3 | 81 | 88 | 6.0 |
| Moon Hopper | 4 | 66 | 80 | 4.5 |
| Moon Hopper | 5 | 48 | 71 | 3.0 |

## Timeline

| Min | Step |
|-----|------|
| 0-5 | Check setup (app runs). Pick a team number. |
| 5-10 | **Make a branch:** click the branch name at the bottom-left of VS Code > Create new branch > `team<N>-<topic>` |
| 10-30 | **Ask Claude to do your task** (prompts below). Run the app or tests to check. Read every change before accepting. |
| 30-35 | **Commit and push:** Source Control panel > type a message > Commit > Publish Branch. Then open a PR (click the GitHub link VS Code offers). |
| 35-45 | **Review another team's PR** on GitHub (ring: 1 reviews 2, 2 reviews 3, 3 reviews 4, 4 reviews 5, 5 reviews 1). Leave one comment and one Approve or Request changes. |
| 45-52 | **Fix review comments:** ask Claude to make the fix, commit, push. Then merge in the order below. |
| 52-57 | Debrief: look at the Pull requests page and commit history together. |
| 57-60 | Wrap-up. |

## Prompts to paste into Claude

- **Everyone first:** "Explain this project. Do not change any files."
- **Team 1:** "Add the Moon Hopper mission to data/telemetry.csv. Ask me for the numbers; do not invent them." (Claude should stop and ask. Then paste the table.)
- **Team 2:** "Create CLAUDE.md for this repo: how to run the app and the tests, the folder layout, and a rule to never invent telemetry data."
- **Team 3:** "Write tests/test_health.py for status() in mission/health.py. Cover OK, WARN, CRITICAL and the edge values. Run pytest."
- **Team 4:** "Add pages/1_Alerts.py: a Streamlit page that lists every WARN or CRITICAL day for all missions, with a mission filter. Then add a Pages section to README.md right after the Run it section."
- **Team 5:** "Add a Glossary section to README.md right after the Run it section."

## Merge order (45-52)

1. Team 2, then Team 1, then Team 3.
2. Team 4.
3. **Team 5 last.** Their PR will say "This branch has conflicts." Fix it like this:
   - In VS Code, run Git: Merge Branch... and choose `origin/main`.
   - Ask Claude: "Resolve the merge conflict in README.md. Keep both sections, Pages first, then Glossary."
   - Read the result, commit, push, then merge.

## Review checklist
- Did the PR only touch the files in the task?
- Did you run it? (Team 4: does the page load? Team 3: does pytest pass?)
- Any invented numbers? (Team 1: does the CSV match the table exactly?)
- Leave one specific comment ("line 12: what if there are no alerts?"), not just "looks good".

## What you should see at the end
- Five PRs with review comments, one conflict fixed, everything merged, and a dashboard with a new mission and a new page.
