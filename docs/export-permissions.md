# Export Permissions

Exports are controlled by `minibench.policy.can_export`.

Rules:

- admins can export any record
- users can export records they own
- users with `export_reports` can export records in their own tenant
- cross-tenant export is forbidden for non-admin users

The legacy helper in `legacy_auth.py` is retained for old batch jobs and is not part of the HTTP export path.

