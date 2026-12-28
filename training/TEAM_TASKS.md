# Team tasks: working together on GitHub with Claude Code (60 min, VS Code)

**Goal:** by minute 60, five teams have each opened a pull request (PR), reviewed another team's PR, and merged. The numbers in this repo are made up.

**Teams:** 5 teams of 2-3 people. One person "drives" in VS Code, the others read the changes and ask questions. Swap the driver halfway.

## Before you start (everyone)
- Open the repo folder in VS Code (File > Open Folder).
- Open the Claude Code panel (Claude icon in the sidebar).
- Source Control is the branch icon in the left bar. You will use it for branch, commit, and push.

## The five tasks

| Team | Task | Files | Done when |
|------|------|-------|-----------|
| **1** | Do the 2026-11 carryover (see README) | `inputs/2026-11/ratings.csv`, `output/2026-11/summary.md` | Changes read **+0.5, +1.5, -1.5** |
| **2** | Create `CLAUDE.md` with the project rules | `CLAUDE.md` | Includes "never invent ratings" |
| **3** | Write a small rating checker and its test | `scripts/check_ratings.py`, `scripts/test_check_ratings.py` | Test passes |
| **4** | Add a "How to contribute" section to the README | `README.md` | Explains branch, commit, PR, review |
| **5** | Add a "Glossary" section to the README, right after "Carryover" | `README.md` | Explains rating, carryover, champion |

Teams 4 and 5 both edit `README.md` on purpose. You will meet a merge conflict and fix it together.

Nov ratings for Team 1 (type them in, never invent them): Pistachios 9.0, Popcorn 8.5, Gummy Bears 5.0.

## Timeline

| Min | Step |
|-----|------|
| 0-5 | Check setup. Pick a team number. |
| 5-10 | **Make a branch:** click the branch name at the bottom-left of VS Code > Create new branch > `team<N>-<topic>` |
| 10-30 | **Ask Claude to do your task** (prompts below). Read every change before accepting it. |
| 30-35 | **Commit and push:** Source Control panel > type a message > Commit > Publish Branch. Then open a PR (click the GitHub link VS Code offers, or use the Pull Requests icon). |
| 35-45 | **Review another team's PR** on GitHub (ring: 1 reviews 2, 2 reviews 3, 3 reviews 4, 4 reviews 5, 5 reviews 1). Leave one comment and one Approve or Request changes. |
| 45-52 | **Fix review comments:** ask Claude to make the fix, commit, push. Then merge in the order below. |
| 52-57 | Debrief: look at the Pull requests page and the commit history together. |
| 57-60 | Wrap-up. |

## Prompts to paste into Claude

- **Everyone first:** "Explain this project. Do not change any files."
- **Team 1:** "Do the 2026-11 carryover from the README. Ask me for the ratings." (Claude should stop and ask. Then give the ratings.)
- **Team 2:** "Create CLAUDE.md with the carryover rules from README.md and a rule to never invent ratings."
- **Team 3:** "Write scripts/check_ratings.py that checks a ratings CSV has 3 snacks with ratings between 0 and 10, plus a test. Run the test."
- **Team 4:** "Add a How to contribute section to README.md: branch, commit, PR, review."
- **Team 5:** "Add a Glossary section to README.md right after the Carryover section."

## Merge order (45-52)

1. Team 2, then Team 1, then Team 3.
2. Team 4.
3. **Team 5 last.** Their PR will say "This branch has conflicts." Fix it like this:
   - In VS Code, run Git: Merge Branch... and choose `origin/main`.
   - Ask Claude: "Resolve the merge conflict in README.md. Keep both sections, Contributing first, then Glossary."
   - Read the result, commit, push, then merge.

## Review checklist
- Did the PR only touch the files in the task?
- Are any numbers invented? (Team 1: are the changes exactly +0.5, +1.5, -1.5?)
- Would a newcomer understand it?
- Leave one specific comment ("line 12: what if the file is missing?"), not just "looks good".

## What you should see at the end
- Five PRs, review comments on each, one conflict fixed, and everything merged.
- Claude did the typing. People decided what went in.

## Facilitator tips
- Keep a spare "Nov ratings" card handy.
- Early finishers: ask Claude to review another team's PR, then compare with the human review.
- If time runs short, cut anything except the cross-review and the conflict.
