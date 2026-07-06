def normalize_email(value):
    return value.strip().lower()


def dedupe_contacts(rows):
    """Merge contacts by normalized email, preserving the newest row."""
    merged = {}
    for row in rows:
        email = normalize_email(row["email"])
        existing = merged.get(email)
        if existing is None or row["updated_at"] >= existing["updated_at"]:
            merged[email] = {
                "email": row["email"],
                "name": row.get("name", ""),
                "phone": row.get("phone", ""),
                "updated_at": row["updated_at"],
            }
        else:
            if not existing.get("phone") and row.get("phone"):
                existing["phone"] = row["phone"]
    return list(merged.values())

