"""Backup naming and retention planning helpers."""
from datetime import datetime, timedelta, timezone

def backup_filename(prefix="lifedrop", now=None):
    now = now or datetime.now(timezone.utc)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    return f"{prefix}_{stamp}.sql"

def retention_cutoff(days=30, now=None):
    if days < 1:
        raise ValueError("Retention must be at least one day.")
    now = now or datetime.now(timezone.utc)
    return now - timedelta(days=days)

def backups_to_prune(backups, days=30, now=None):
    cutoff = retention_cutoff(days, now)
    return [item for item in backups if item.created_at < cutoff]

def backup_policy_summary():
    return {"frequency": "daily", "retention_days": 30,
            "storage": "restricted backup location",
            "restore_test": "monthly"}
