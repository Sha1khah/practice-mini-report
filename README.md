# Snack Wars

A tiny practice project: every month the office rates its favourite snacks, and we publish a leaderboard. All ratings are made up. Nothing here is real data.

## How a month works

- `inputs/<YYYY-MM>/ratings.csv` holds that month's average rating (out of 10) for each snack.
- `output/<YYYY-MM>/summary.md` is the leaderboard for that month, with the change versus last month and the month's champion (highest rating).

## Carryover (moving to the next month)

1. Create `inputs/<next-month>/` and copy last month's `ratings.csv` into it.
2. A person types the new month's ratings into the copied file. Never invent ratings.
3. Write `output/<next-month>/summary.md` in the same format as last month's. For each snack, the change is the new rating minus last month's rating (for example `+1.5` or `-1.5`). Name the champion at the bottom.

## Training

- `training/FACILITATOR.md`: the 60-minute session plan.
- `training/HANDOUT.md`: the participant checklist and cheat sheet.
- `training/TEAM_TASKS.md`: the five team tasks for working together on GitHub.
