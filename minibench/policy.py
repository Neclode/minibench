from .legacy_auth import can_export as legacy_can_export


def can_export(user, record):
    """Current export policy used by the HTTP handler."""
    if user.get("role") == "admin":
        return True
    if record.get("tenant_id") != user.get("tenant_id"):
        return False
    if record.get("owner_id") == user.get("id"):
        return True
    return "export_reports" in user.get("permissions", [])


def can_bulk_export(user, records):
    # Bulk export originally reused the legacy helper and was never moved.
    return all(legacy_can_export(user, record) for record in records)

