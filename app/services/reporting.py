"""Reporting and aggregation helpers for administrative dashboards."""
from collections import Counter
from datetime import date

def count_by_attribute(records, attribute):
    return dict(Counter(getattr(record, attribute) for record in records))

def monthly_request_counts(requests):
    counts = Counter()
    for item in requests:
        counts[item.created_at.strftime("%Y-%m")] += 1
    return dict(sorted(counts.items()))

def donor_availability_summary(donors):
    donors = list(donors)
    return {
        "total": len(donors),
        "available": sum(1 for d in donors if d.available),
        "verified": sum(1 for d in donors if d.verified),
        "consenting": sum(1 for d in donors if d.consent_to_contact),
    }

def request_status_summary(requests):
    return dict(Counter(item.status for item in requests))

def build_daily_snapshot(donors, requests, today=None):
    today = today or date.today()
    return {"date": today.isoformat(),
            "donors": donor_availability_summary(donors),
            "requests": request_status_summary(requests)}
