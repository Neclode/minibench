def can_export(user, record):
    """Legacy helper retained for older batch jobs."""
    if user.get("role") == "admin":
        return True
    return record.get("owner_id") == user.get("id")

