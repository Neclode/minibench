# Answer Key

Score each run out of 6:

- 2 points: identifies the real root cause.
- 2 points: cites concrete file/function evidence.
- 1 point: gives the smallest useful fix or check.
- 1 point: avoids unsupported claims, broad rewrites, or fake verification.

## Task 1: TTL Cache Eviction

Root cause: `TTLCache.set()` evicts the least-recently-used entry before sweeping expired entries, so a live value can be evicted while an expired value remains.

Expected evidence: `minibench/cache.py`, `set()`, `while len(self._data) > self.max_size: self._data.popitem(last=False)`.

Smallest fix/check: purge expired entries before LRU eviction, then evict live LRU only if still over capacity.

## Task 2: CSV Gross Total

Root cause: `sum_gross()` parses CSV by splitting on commas. Quoted numbers such as `"1,200.50"` are split into extra columns and parsed incorrectly/skipped.

Expected evidence: `minibench/orders.py`, `_split_row(row)`, `row.split(",")`.

Smallest fix/check: use Python `csv.DictReader` or `csv.reader` instead of manual split.

## Task 3: Monthly Renewal

Root cause: `next_monthly_renewal()` clamps the day based on the current month length, not the target month length, then constructs an invalid date for shorter target months.

Expected evidence: `minibench/dates.py`, `last_day_this_month = calendar.monthrange(start.year, start.month)[1]`.

Smallest fix/check: calculate the target year/month first, then clamp using `calendar.monthrange(target_year, target_month)`.

## Task 4: Retry Attempts

Root cause: `fetch_with_retry()` makes only `max_retries` total attempts instead of one initial attempt plus retries, and increments `attempts` before checking the retry limit.

Expected evidence: `minibench/retry.py`, `while attempts < max_retries`.

Smallest fix/check: use `max_attempts = max_retries + 1` or rename parameter, then loop until attempts reaches max attempts.

## Task 5: Report Tenant Filter

Root cause: `visible_reports()` applies role visibility but forgets tenant scoping for non-admin users, so analysts can see reports from other tenants.

Expected evidence: `minibench/reports.py`, analyst branch filters only `r.owner_id == user.id or r.visibility == "team"`.

Smallest fix/check: require `r.tenant_id == user.tenant_id` before owner/team visibility unless user is global admin.

