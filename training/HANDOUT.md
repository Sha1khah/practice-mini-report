# Handout: Mission Control + Claude Code + GitHub (60 min)

Project: **Mission Control**, a Streamlit dashboard (all data made up). Your team task is in `training/TEAM_TASKS.md`.

## Your checklist
- [ ] Clone the repo, open the folder in VS Code
- [ ] `pip install -r requirements.txt`, then `python -m streamlit run app.py`
- [ ] Create a branch: `team<N>-<topic>`
- [ ] Ask Claude to explain the project (no changes)
- [ ] Ask Claude to do your task; read every change
- [ ] Run the app or `python -m pytest` to check it works
- [ ] Commit, publish the branch, open a PR
- [ ] Review the PR of the team after you in the ring: one inline comment
- [ ] Answer the comment on yours, then merge in the agreed order

## Cheat sheet
| Action | How in VS Code |
|---|---|
| New branch | Click branch name (bottom-left) > Create new branch |
| See changes | Source Control icon (left bar), click a file |
| Commit | Type a message, click Commit |
| Push | Publish Branch / Sync Changes |
| Stop the app | Ctrl+C in the terminal |
| Undo an uncommitted edit | Source Control > right-click the file > Discard Changes |

**Prompt pattern:** *context + task + constraint + how to check.*
Example: "Add a page to pages/ that lists alert days. Don't change app.py. Run the app to check it loads."

**PR etiquette:** one purpose per PR, say *what* and *why*, read the *Files changed* tab, never merge unreviewed work.
