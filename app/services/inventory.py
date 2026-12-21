"""Blood-bank inventory calculations and stock movement validation."""
from datetime import date

def validate_units(units):
    try:
        amount = int(units)
    except (TypeError, ValueError):
        raise ValueError("Units must be an integer.")
    if amount < 0:
        raise ValueError("Units cannot be negative.")
    return amount

def available_units(stock_record):
    return max(0, stock_record.received_units - stock_record.issued_units - stock_record.discarded_units)

def can_issue(stock_record, units):
    amount = validate_units(units)
    return amount > 0 and available_units(stock_record) >= amount

def record_issue(stock_record, units):
    amount = validate_units(units)
    if not can_issue(stock_record, amount):
        raise ValueError("Insufficient available stock.")
    stock_record.issued_units += amount
    return stock_record

def stock_alert_level(stock_record, threshold=2):
    count = available_units(stock_record)
    if count == 0:
        return "OutOfStock"
    if count <= threshold:
        return "LowStock"
    return "Healthy"

def expired_on_or_before(expiry_date: date, today: date | None = None):
    return expiry_date <= (today or date.today())
