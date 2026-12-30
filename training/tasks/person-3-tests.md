# Person 3: Test status()

**Branch:** `person3-tests`  **File:** `tests/test_health.py`  **Reviewed by:** Person 2

## Goal
Tests that pin down how `status()` in `mission/health.py` behaves.

## Limits to cover
| | Fuel % | Oxygen % | Power kW |
|---|---|---|---|
| WARN below | 30 | 40 | 4 |
| CRITICAL below | 15 | 20 | 2 |

At the limit is **not** an alert.

## Prompt for Claude
> Write tests/test_health.py for status() in mission/health.py. Cover OK, WARN, CRITICAL and the edge values. Run pytest.

## Done when
- `python -m pytest` passes.
- Tests cover OK, WARN, CRITICAL and the exact edge values.

## Review checklist (for your reviewer)
- Run `python -m pytest`. Does it pass?
- Is at least one test exactly on each limit?
- Did the PR touch only `tests/test_health.py`?
