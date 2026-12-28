# Facilitator plan: Mission Control (60 min)

**Audience:** teammates new to Git, GitHub and Claude Code. **Setup:** VS Code, Python 3.10+, Claude Code extension, a GitHub account with access to this repo.

## Before the session (~15 min)
- [ ] Everyone can run `python --version` and `pip install -r requirements.txt` (do this the day before; pip and proxies eat time).
- [ ] Everyone can open the Claude Code panel in VS Code and push to GitHub.
- [ ] Assign teams 1-5 and the review ring (1 reviews 2, ..., 5 reviews 1).
- [ ] Optional: protect `main` (require a PR) so merges happen through the PR page.
- [ ] Share `training/TEAM_TASKS.md` and `training/HANDOUT.md`.

## Agenda
See the timeline in `TEAM_TASKS.md`. In short: setup (5), branch (5), build with Claude (20), commit, push and PR (5), cross-review (10), fix and merge (7), debrief (5), wrap-up (3).

## Teaching points to hit
1. **Branch, commit, PR, review** is the loop. Say it often.
2. **Claude proposes, you decide.** Read every change. Run the app or the tests.
3. **Never invent data.** Team 1's first prompt should make Claude stop and ask. If it invents numbers, show why a rule in `CLAUDE.md` matters (Team 2's PR).
4. **Conflicts are normal.** Team 5 resolves one live; show the markers (`<<<<<<<`) before Claude fixes them.

## Answer key
- **Team 1:** 5 new `Moon Hopper` rows exactly as in the table; day 5 status is WARN (power 3.0 < 4).
- **Team 3:** tests cover OK, WARN, CRITICAL and the edge values (30/40/4 and 15/20/2 are the limits; at the limit is not an alert).
- **Team 4:** Red Dust has 5 alert days (4 WARN, 1 CRITICAL) before Moon Hopper is merged; Moon Hopper adds 1 WARN.

## Troubleshooting
| Symptom | Fix |
|---|---|
| `pip install` fails (proxy or certificate) | Ask IT for the proxy setting, or pre-install on laptops |
| Streamlit asks for an email | Press Enter |
| Port in use | `python -m streamlit run app.py --server.port 8502` |
| Push asks for sign-in | Sign in to GitHub from VS Code (Accounts icon, bottom-left) |
| Claude made a bad edit | Source Control > Discard Changes, then re-prompt |
| Lost in a mess | Ask a neighbour; worst case re-clone |

## Wrap-up
Each person names one thing they'll use this week. Delete merged branches afterwards.
