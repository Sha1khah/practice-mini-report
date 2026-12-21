# practice-mini-report

A tiny practice project with made-up numbers. Nothing here is real data.

## How a month works

- `inputs/<YYYY-MM>/prices.csv` holds that month's prices (USD per barrel).
- `output/<YYYY-MM>/summary.md` is the finished summary for that month.

## Carryover (moving to the next month)

1. Create `inputs/<next-month>/` and copy last month's `prices.csv` into it.
2. A person types the new month's prices into the copied file. Never invent prices.
3. Write `output/<next-month>/summary.md` in the same format as last month's, with the
   change versus last month for each product (new price minus last month's price).
