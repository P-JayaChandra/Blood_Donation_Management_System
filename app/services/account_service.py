"""Account service operations shared by routes and administrative tasks."""
from werkzeug.security import generate_password_hash, check_password_hash

def create_password_hash(password):
    if len(password or "") < 8:
        raise ValueError("Password must be at least eight characters.")
    return generate_password_hash(password)

def verify_password_hash(stored_hash, candidate):
    return check_password_hash(stored_hash, candidate or "")

def normalize_email(email):
    value = (email or "").strip().lower()
    if "@" not in value or value.startswith("@") or value.endswith("@"):
        raise ValueError("Invalid email address.")
    return value

def account_summary(user):
    return {"id": user.id, "name": user.name, "email": user.email,
            "role": user.role, "created_at": user.created_at.isoformat()}
