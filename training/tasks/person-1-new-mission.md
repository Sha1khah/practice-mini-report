# Person 1: Add the Moon Hopper mission

**Branch:** `person1-new-mission`  **File:** `data/telemetry.csv`  **Reviewed by:** Person 5

## Goal
The dashboard lists a second mission, Moon Hopper.

## Prompt for Claude
> Add the Moon Hopper mission to data/telemetry.csv. Ask me for the numbers; do not invent them.

Claude should stop and ask. If it invents numbers, say so and paste the table below.

## Data (type it in exactly)
| mission | day | fuel_pct | oxygen_pct | power_kw |
|---------|-----|----------|------------|----------|
| Moon Hopper | 1 | 100 | 100 | 8.0 |
| Moon Hopper | 2 | 92 | 95 | 7.5 |
| Moon Hopper | 3 | 81 | 88 | 6.0 |
| Moon Hopper | 4 | 66 | 80 | 4.5 |
| Moon Hopper | 5 | 48 | 71 | 3.0 |

## Done when
- The sidebar lists Moon Hopper.
- Day 5 shows **WARN** (power 3.0 is below 4).

## Review checklist (for your reviewer)
- Does the CSV match the table exactly? Any invented numbers?
- Did the PR touch only `data/telemetry.csv`?
