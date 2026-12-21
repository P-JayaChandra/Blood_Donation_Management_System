"""Blood donation camp planning and capacity helpers."""
from datetime import datetime

def validate_camp(name, city, capacity, starts_at, ends_at):
    errors = []
    if not name or len(name.strip()) < 3:
        errors.append("Camp name must contain at least three characters.")
    if not city or not city.strip():
        errors.append("Camp city is required.")
    if int(capacity) <= 0:
        errors.append("Camp capacity must be positive.")
    if ends_at <= starts_at:
        errors.append("Camp end time must follow start time.")
    return errors

def remaining_capacity(camp):
    return max(0, camp.capacity - camp.registered_count)

def can_register_for_camp(camp):
    return camp.status == "Open" and remaining_capacity(camp) > 0

def close_camp(camp, reason=""):
    if camp.status == "Completed":
        raise ValueError("Completed camps cannot be closed.")
    camp.status = "Closed"
    camp.closure_reason = reason.strip()
    return camp

def camp_is_active(camp, now=None):
    now = now or datetime.now()
    return camp.status == "Open" and camp.starts_at <= now <= camp.ends_at
