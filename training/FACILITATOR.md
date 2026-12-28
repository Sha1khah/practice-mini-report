# Claude Code + Git + GitHub: 60-minute hands-on session

**Audience:** teammates new to Git/GitHub/Claude Code. **Format:** everyone follows along on their own laptop.
**Practice project:** this repo (`practice-mini-report`, the Snack Wars project, made-up ratings). Exercise: do the 2026-11 carryover.

## Before the session (facilitator, ~15 min)
- [ ] Everyone has: `git`, `claude` (Claude Code), a GitHub account with access to this repo. Ask them to run `git --version` and `claude --version` the day before.
- [ ] Have them run `gh auth login` (or have a browser ready for HTTPS credentials) in advance. Auth problems eat session time.
- [ ] Decide pairs (for the review step). Odd number? One group of three.
- [ ] Do not let anyone merge to `main` during the session. Branch protection on `main` (require PR) is ideal.
- [ ] Print or share `HANDOUT.md`. Keep a spare "Nov ratings" card for anyone who loses it.

## Agenda

| Min | Block | Mode |
|-----|-------|------|
| 0-5 | Welcome, mental model, setup check | You talk |
| 5-17 | **Git basics**: clone, branch, status, diff, add, commit, log | Live demo, then they do it |
| 17-37 | **Claude Code**: explore, CLAUDE.md, plan, do the carryover, review the diff | Guided exercise |
| 37-50 | **GitHub**: push, open a PR, pair review, address a comment | Pairs |
| 50-57 | **Safety + habits**: guardrails, when Claude is wrong, undo | Discussion + 1 demo |
| 57-60 | Wrap-up, cheat sheet, next steps | You talk |

Rule of thumb: if a block runs over, cut the stretch items, never the PR step. The PR is the point.

---

## 0-5 Welcome and mental model (5 min)
Draw this on a whiteboard, 3 boxes:
`Your laptop (working files) -> commit (a saved snapshot, local) -> GitHub (shared copy)`

Three sentences to say:
1. **Git** is the undo history for a folder. **GitHub** is where the team shares and reviews it.
2. **Claude Code** is an assistant in your terminal that reads your files and makes edits. **You** stay in charge: it proposes, you approve.
3. Today's loop is: *branch -> ask Claude -> read the diff -> commit -> PR -> review.* Everything else is a variation.

Setup check: everyone runs `git --version`, `claude --version`, `gh auth status`. Fix stragglers with a buddy while you start.

## 5-17 Git basics (12 min)
**Demo (4 min), narrate each command, then they repeat:**
```bash
git clone https://github.com/fahadalyah/practice-mini-report.git
cd practice-mini-report
git log --oneline            # history: one commit so far
git switch -c <yourname>/nov-2026   # make your own branch
git status                   # what changed? (nothing yet)
```
Then edit any file by hand (add a line to README), and:
```bash
git diff                     # see the change before saving it
git add README.md            # stage it
git commit -m "Try a commit"
git log --oneline            # your snapshot is now in history
```
Then undo it, so they see Git is safe:
```bash
git reset --hard HEAD~1      # throw away that practice commit
```
(Only OK because it was a local practice commit. Say so out loud.)

**Key points:** branch = your own sandbox; `status` and `diff` are what you run when confused; a commit is local until you push.
**Common snags:** "detached HEAD" (they checked out a commit; `git switch main`), identity not set (`git config --global user.name/user.email`).

## 17-37 Claude Code (20 min)
Everyone runs `claude` inside the repo folder.

### Step 1, Explore (3 min)
Prompt: `Explain what this project does and how a month works. Don't change anything.`
Teaching point: Claude reads the files; it answers from the README and CSV, not from memory. Compare its answer to the README.

### Step 2, CLAUDE.md (4 min)
Prompt: `Create a CLAUDE.md for this repo with the rules for the monthly carryover. Keep it under 15 lines.`
Teaching point: CLAUDE.md is a file Claude re-reads every session. Rules written here (especially **"never invent ratings; ask a person"**) apply to everyone on the team. Have them read the result and edit by hand if it dropped the ratings rule.

### Step 3, The guardrail test (3 min) **<- the most important minute**
Prompt: `Do the carryover for 2026-11.`  (deliberately **no ratings given**)
Expected: Claude copies last month's file and **stops to ask for the new ratings** instead of inventing them. If anyone's Claude invents numbers, that is a great teaching moment: the CLAUDE.md rule was missing or vague. Fix the rule, retry.

### Step 4, Do the real task (6 min)
Give the Nov ratings from the handout (Pistachios 9.0, Popcorn 8.5, Gummy Bears 5.0). Prompt:
`The 2026-11 ratings are Pistachios 9.0, Popcorn 8.5, Gummy Bears 5.0. Finish the carryover.`
Teaching points while they wait:
- Claude asks permission before editing. **Read the permission prompt**, don't spam "yes".
- Try **Plan mode** (Shift+Tab) once on a second prompt to see the plan before any edits.

### Step 5, Check the work (4 min)
```bash
git status
git diff
```
Verify by hand: changes should be **+0.5, +1.5, -1.5**. Rule: *never trust, always diff.* Ask: "What would we have missed without reading the diff?"

**Stretch (only if ahead):** `/clear`, then ask Claude `What changed on this branch vs main?`

## 37-50 GitHub: push, PR, review (13 min)
**Push + open PR (5 min):**
```bash
git add -A
git commit -m "Add 2026-11 carryover"
git push -u origin <yourname>/nov-2026
```
Then open the link git prints, or ask Claude: `Open a pull request for this branch with a short description.` (or `gh pr create`). Walk through the PR page: title, description, **Files changed** tab.

**Pair review (6 min):** swap PR links with your partner.
- Reviewer: open **Files changed**, leave **one inline comment** (e.g. "Is the -1.5 correct?"), then submit review.
- Author: read the comment, reply, push a fix commit if needed (new commit on the same branch updates the PR automatically).

**Do not merge.** All the PRs touch the same files, so merging would conflict. Close them at the end.
**Stretch (demo, 2 min):** show a merge conflict deliberately: two people edit the same line; show markers `<<<<<<<`; ask Claude `Resolve this conflict, keeping both people's changes` and, again, read the diff.

## 50-57 Safety and habits (7 min)
Discuss, one minute each:
1. **Claude can be wrong with confidence.** Arithmetic and numbers: always check. (Callback to the diff.)
2. **Never paste secrets or real data** into prompts or commit them. Git history is forever.
3. **Undo options:** before commit `git restore <file>`; after a local commit `git reset --soft HEAD~1`; after push, make a new commit that fixes it (don't rewrite shared history).
4. **Small commits, descriptive messages, one PR = one purpose.**
5. **Permissions:** approve what you understand; "no" is a fine answer.

Quick demo (2 min): ask Claude something destructive-ish (`Delete the output folder`), show the permission prompt, say no.

## 57-60 Wrap-up (3 min)
- Hand out the cheat sheet (bottom of `HANDOUT.md`).
- Each person says one thing they'll use this week.
- Next steps: do next month's real carryover as a PR, with someone reviewing. Add one rule to CLAUDE.md that you wish Claude had known.
- Close all practice PRs; delete practice branches (`git branch -D <name>`).

## Troubleshooting quick list
| Symptom | Fix |
|---|---|
| `git push` asks for password / 403 | `gh auth login`; check repo access |
| `Author identity unknown` | `git config --global user.name "..."` and `user.email` |
| Claude not responding | `claude` login again; check network |
| Claude made a bad edit | `git restore .` (uncommitted) then re-prompt |
| Lost in a mess | `git status`, then ask a neighbour; worst case re-clone |

## Answer key (2026-11)
`inputs/2026-11/ratings.csv`: Pistachios 9.0, Popcorn 8.5, Gummy Bears 5.0
`output/2026-11/summary.md`: changes **+0.5, +1.5, -1.5**, same table format as 2026-10.
