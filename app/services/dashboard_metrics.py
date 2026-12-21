"""Dashboard metric calculations kept separate from route handlers."""
def percentage(part, whole):
    if whole <= 0:
        return 0.0
    return round((part / whole) * 100, 2)

def donor_metrics(donors):
    items = list(donors)
    total = len(items)
    verified = sum(bool(item.verified) for item in items)
    available = sum(bool(item.available) for item in items)
    return {"total": total, "verified": verified, "available": available,
            "verification_rate": percentage(verified, total),
            "availability_rate": percentage(available, total)}

def request_metrics(requests):
    items = list(requests)
    total = len(items)
    open_count = sum(item.status == "Open" for item in items)
    fulfilled = sum(item.status == "Fulfilled" for item in items)
    return {"total": total, "open": open_count, "fulfilled": fulfilled,
            "fulfilment_rate": percentage(fulfilled, total)}

def combine_metrics(donors, requests):
    return {"donors": donor_metrics(donors), "requests": request_metrics(requests)}
