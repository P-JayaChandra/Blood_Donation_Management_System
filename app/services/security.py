"""Security policy helpers for application-level authorization."""
from functools import wraps
from flask import abort
from flask_login import current_user

def require_roles(*roles):
    def decorator(function):
        @wraps(function)
        def wrapped(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401)
            if current_user.role not in roles:
                abort(403)
            return function(*args, **kwargs)
        return wrapped
    return decorator

def password_policy(password):
    issues = []
    if len(password or "") < 8:
        issues.append("Use at least eight characters.")
    if not any(ch.isalpha() for ch in (password or "")):
        issues.append("Include at least one letter.")
    if not any(ch.isdigit() for ch in (password or "")):
        issues.append("Include at least one number.")
    return {"valid": not issues, "issues": issues}

def safe_next_url(candidate):
    # Only local relative paths are accepted; absolute URLs are rejected.
    value = (candidate or "").strip()
    if not value.startswith("/") or value.startswith("//"):
        return "/"
    return value
