from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: str
    tenant_id: str
    role: str


@dataclass(frozen=True)
class Report:
    id: str
    tenant_id: str
    owner_id: str
    visibility: str


def visible_reports(user, reports):
    if user.role == "admin":
        return list(reports)
    if user.role == "analyst":
        return [
            r for r in reports
            if r.owner_id == user.id or r.visibility == "team"
        ]
    return [r for r in reports if r.owner_id == user.id]

