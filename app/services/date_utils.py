"""Date parsing and formatting helpers used by workflows and reports."""
from datetime import date, datetime

def parse_iso_date(value):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError("Date must use YYYY-MM-DD format.")

def format_date(value, pattern="%d-%m-%Y"):
    if isinstance(value, datetime):
        value = value.date()
    if not isinstance(value, date):
        raise TypeError("Expected a date value.")
    return value.strftime(pattern)

def date_range(start, end):
    first = parse_iso_date(start) if isinstance(start, str) else start
    last = parse_iso_date(end) if isinstance(end, str) else end
    if last < first:
        raise ValueError("End date must not be before start date.")
    return first, last

def is_future(value, today=None):
    return value > (today or date.today())
