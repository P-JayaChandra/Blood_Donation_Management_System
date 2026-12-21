"""Blood request lifecycle and validation helpers."""
from datetime import datetime, timedelta

VALID_STATUSES = {"Open", "InProgress", "Fulfilled", "Closed", "Rejected"}
VALID_URGENCY = {"Normal", "Urgent", "Emergency"}

def validate_request(payload: dict) -> list[str]:
    errors = []
    required = ("patient_name", "blood_group", "hospital", "city", "contact_phone")
    for field in required:
        if not str(payload.get(field, "")).strip():
            errors.append(f"{field.replace('_', ' ').title()} is required.")
    try:
        units = int(payload.get("units", 1))
        if not 1 <= units <= 10:
            errors.append("Units must be between 1 and 10.")
    except (TypeError, ValueError):
        errors.append("Units must be a whole number.")
    if payload.get("urgency", "Normal") not in VALID_URGENCY:
        errors.append("Unknown urgency level.")
    return errors

def can_transition(current: str, target: str) -> bool:
    transitions = {
        "Open": {"InProgress", "Fulfilled", "Closed", "Rejected"},
        "InProgress": {"Fulfilled", "Closed", "Rejected"},
        "Fulfilled": set(),
        "Closed": set(),
        "Rejected": set(),
    }
    return target in transitions.get(current, set())

def transition_request(request, target: str):
    if target not in VALID_STATUSES:
        raise ValueError("Unknown request status.")
    if not can_transition(request.status, target):
        raise ValueError(f"Cannot change request from {request.status} to {target}.")
    request.status = target
    return request

def request_is_stale(created_at: datetime, now: datetime | None = None, hours: int = 48) -> bool:
    now = now or datetime.utcnow()
    return now - created_at > timedelta(hours=hours)

def sort_requests(requests):
    urgency_order = {"Emergency": 0, "Urgent": 1, "Normal": 2}
    return sorted(requests, key=lambda item: (
        urgency_order.get(item.urgency, 9), item.created_at
    ))
