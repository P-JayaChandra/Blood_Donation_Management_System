"""Audit event helpers. Persist events through a database model in deployment."""
from datetime import datetime, timezone

ALLOWED_EVENTS = {
    "user_registered", "login_succeeded", "login_failed", "donor_created",
    "donor_updated", "donor_verified", "consent_changed", "request_created",
    "request_status_changed", "admin_action",
}

def make_event(event_type, actor_id=None, subject_id=None, metadata=None):
    if event_type not in ALLOWED_EVENTS:
        raise ValueError("Unsupported audit event.")
    return {
        "event_type": event_type,
        "actor_id": actor_id,
        "subject_id": subject_id,
        "metadata": metadata or {},
        "occurred_at": datetime.now(timezone.utc).isoformat(),
    }

def sanitize_metadata(metadata):
    forbidden = {"password", "password_hash", "token", "secret"}
    return {key: value for key, value in (metadata or {}).items()
            if key.casefold() not in forbidden}

def summarize_events(events):
    summary = {}
    for event in events:
        kind = event["event_type"]
        summary[kind] = summary.get(kind, 0) + 1
    return summary
