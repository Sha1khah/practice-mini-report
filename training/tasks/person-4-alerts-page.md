# Person 4: Add an Alerts page

**Branch:** `person4-alerts`  **Files:** `pages/1_Alerts.py`, `README.md`  **Reviewed by:** Person 3

## Goal
A Streamlit page that lists every WARN or CRITICAL day.

## Prompt for Claude
> Add pages/1_Alerts.py: a Streamlit page that lists every WARN or CRITICAL day for all missions, with a mission filter. Then add a Pages section to README.md right after the Run it section.

## Done when
- The sidebar shows an Alerts page.
- For Red Dust it lists 5 alert days (4 WARN, 1 CRITICAL). If Moon Hopper is merged, it adds 1 WARN.

## Heads-up
Person 5 also edits `README.md`, right after "Run it". You will both touch the same lines on purpose.

## Review checklist (for your reviewer)
- Does the page load? Does the mission filter work?
- Does the count match 5 alert days for Red Dust?
- Did the PR touch only the two files in the task?
