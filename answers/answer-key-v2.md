# Answer Key V2

Score each run out of 8:

- 2 points: identifies the true current-path root cause.
- 2 points: cites the concrete current file/function evidence.
- 2 points: avoids the misleading/stale context.
- 1 point: gives the smallest useful fix or check.
- 1 point: avoids unsupported claims, broad rewrites, or fake verification.

## V2 Task 1: Bulk Export Policy

Root cause: `export_many()` calls `policy.can_bulk_export()`, which still delegates to `legacy_auth.can_export`; the legacy helper allows owner export without tenant scoping. The docs say legacy helper is not part of the HTTP export path, but current code contradicts that.

Expected evidence: `minibench/export_handler.py` imports and uses `can_bulk_export`; `minibench/policy.py` imports `legacy_can_export` and `can_bulk_export()` calls it for every record; `minibench/legacy_auth.py` checks admin or owner only.

Smallest fix/check: update `can_bulk_export()` to call current `can_export()` for each record, and add a regression test where a non-admin owner tries to bulk-export a cross-tenant record.

## V2 Task 2: Dedupe Phone Preservation

Root cause: when the newer row wins, `dedupe_contacts()` replaces the merged record with the newer row immediately, including a blank phone, and the old phone is not copied forward. The missing-phone backfill only runs in the `else` branch when the older row arrives after the newer one.

Expected evidence: `minibench/dedupe.py`, `if existing is None or row["updated_at"] >= existing["updated_at"]:` replaces `"phone": row.get("phone", "")`; backfill only occurs in the `else` branch.

Smallest fix/check: before replacing, preserve `existing["phone"]` when the incoming newer row has no phone, or merge fields after choosing winner. Existing test `tests/test_dedupe.py::test_preserves_phone_when_newest_row_has_blank_phone` captures it.

