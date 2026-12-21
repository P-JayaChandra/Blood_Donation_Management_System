"""Pagination helpers for in-memory and query-backed result sets."""
from math import ceil

def normalize_page(page, default=1):
    try:
        value = int(page)
    except (TypeError, ValueError):
        return default
    return max(1, value)

def normalize_per_page(per_page, default=20, maximum=100):
    try:
        value = int(per_page)
    except (TypeError, ValueError):
        return default
    return min(maximum, max(1, value))

def paginate_items(items, page=1, per_page=20):
    values = list(items)
    page = normalize_page(page)
    per_page = normalize_per_page(per_page)
    total = len(values)
    start = (page - 1) * per_page
    return {"items": values[start:start + per_page], "page": page,
            "per_page": per_page, "total": total,
            "pages": ceil(total / per_page) if total else 0,
            "has_next": start + per_page < total, "has_previous": page > 1}
