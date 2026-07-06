from .policy import can_bulk_export, can_export


def export_one(user, record):
    if not can_export(user, record):
        raise PermissionError("not allowed")
    return {"id": record["id"], "payload": record["payload"]}


def export_many(user, records):
    if not can_bulk_export(user, records):
        raise PermissionError("not allowed")
    return [{"id": r["id"], "payload": r["payload"]} for r in records]

