# Handout: Claude Code + Git + GitHub (60 min)

Practice project: `practice-mini-report` (all numbers are made up). Your goal: finish the **2026-11 carryover** and open a PR.

## Nov 2026 prices (type these in, never invent them)
| Product | Price (USD/bbl) |
|---------|-----------------|
| Crude A | 84.0 |
| Crude B | 80.5 |
| Crude C | 74.0 |

## Your checklist
- [ ] Clone the repo, `cd` into it
- [ ] `git switch -c <yourname>/nov-2026`
- [ ] Start `claude`; ask it to explain the project (no changes)
- [ ] Create `CLAUDE.md` with the carryover rules, including **never invent prices**
- [ ] Ask for the carryover **without** prices: Claude should stop and ask
- [ ] Give the prices; let Claude finish
- [ ] `git diff`: do the changes read **+1.5, +1.5, -1.5**?
- [ ] Commit, push, open a PR
- [ ] Review your partner's PR: leave one inline comment
- [ ] Answer the comment on yours

## Cheat sheet
**Git**
| Command | What it does |
|---|---|
| `git status` | What changed? Run it often |
| `git diff` | Show unsaved changes |
| `git switch -c name` | New branch |
| `git add -A` | Stage everything |
| `git commit -m "msg"` | Save a snapshot (local) |
| `git push -u origin name` | Send branch to GitHub |
| `git log --oneline` | History |
| `git restore file` | Discard uncommitted edits to a file |

**Claude Code**
| Action | How |
|---|---|
| Start | `claude` in the project folder |
| Plan before editing | Shift+Tab to Plan mode |
| Fresh context | `/clear` |
| Stop it | Esc |
| Shared rules | Put them in `CLAUDE.md` |

**Prompt pattern:** *context + task + constraint + how to check.*
Example: "Do the 2026-11 carryover using these prices: ... Don't change other months. Show me the diff when done."

**GitHub PR etiquette:** one purpose per PR, say *what* and *why*, review the *Files changed* tab, never merge your own unreviewed work.
