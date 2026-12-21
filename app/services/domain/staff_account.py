"""Validation, normalization and lifecycle helpers for staff account records."""
from datetime import date, datetime

RECORD_TYPE = 'STAFF_ACCOUNT'
ALLOWED_FIELDS = ('full_name', 'email', 'phone', 'role', 'department', 'employee_code', 'active', 'created_by', 'last_login', 'remarks')

def normalize_record(payload):
    """Return a normalized dictionary containing supported fields only."""
    source = payload or {}; result = {}
    for field in ALLOWED_FIELDS:
        value = source.get(field)
        result[field] = value.strip() if isinstance(value, str) else value
    return result

def missing_required_fields(payload, required=None):
    """List required fields that are missing or blank."""
    required = tuple(required or ALLOWED_FIELDS[:3]); source = payload or {}
    return [field for field in required if source.get(field) is None or str(source.get(field)).strip() == '']

def changed_fields(before, after):
    """Describe fields whose values changed between two snapshots."""
    before = before or {}; after = after or {}
    return {field: {'old': before.get(field), 'new': after.get(field)} for field in ALLOWED_FIELDS if before.get(field) != after.get(field)}

def record_summary(record):
    """Create a safe summary without credential-like fields."""
    record = record or {}; hidden = {'password', 'password_hash', 'secret', 'token'}
    return {field: record.get(field) for field in ALLOWED_FIELDS if field not in hidden and field in record}

def validate_required_text(value, field_name, minimum=2, maximum=160):
    """Validate a human-readable text field."""
    text = str(value or '').strip()
    if len(text) < minimum: return False, f'{field_name} is too short.'
    if len(text) > maximum: return False, f'{field_name} is too long.'
    return True, ''

def validate_non_negative_number(value, field_name):
    """Validate a numeric quantity without accepting negative values."""
    try: number = float(value)
    except (TypeError, ValueError): return False, f'{field_name} must be numeric.'
    if number < 0: return False, f'{field_name} cannot be negative.'
    return True, number

def validate_date_order(start, end, start_name='start', end_name='end'):
    """Ensure a date range is ordered correctly."""
    if start is None or end is None: return False, 'Both dates are required.'
    if end < start: return False, f'{end_name} cannot be earlier than {start_name}.'
    return True, ''

def lifecycle_transition(current, target, transitions):
    """Apply a transition only when explicitly allowed by the policy map."""
    if target not in transitions.get(current, set()): raise ValueError(f'Invalid lifecycle transition: {current} -> {target}')
    return target

def filter_records(records, criteria):
    """Filter dictionaries by exact criteria, ignoring empty filters."""
    criteria = {key: value for key, value in (criteria or {}).items() if value not in (None, '')}
    return [record for record in records if all(record.get(key) == value for key, value in criteria.items())]

def sort_records(records, field, descending=False):
    """Sort records consistently with missing values placed last."""
    return sorted(records, key=lambda item: (item.get(field) is None, item.get(field)), reverse=descending)

def get_full_name(record, default=None):
    """Read the full name field from a staff account record."""
    return (record or {}).get('full_name', default)

def set_full_name(record, value):
    """Return a copy of a record with its full name field updated."""
    updated = dict(record or {})
    updated['full_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_full_name(record):
    """Check whether the full name field has a meaningful value."""
    value = (record or {}).get('full_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_email(record, default=None):
    """Read the email field from a staff account record."""
    return (record or {}).get('email', default)

def set_email(record, value):
    """Return a copy of a record with its email field updated."""
    updated = dict(record or {})
    updated['email'] = value.strip() if isinstance(value, str) else value
    return updated

def has_email(record):
    """Check whether the email field has a meaningful value."""
    value = (record or {}).get('email')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_phone(record, default=None):
    """Read the phone field from a staff account record."""
    return (record or {}).get('phone', default)

def set_phone(record, value):
    """Return a copy of a record with its phone field updated."""
    updated = dict(record or {})
    updated['phone'] = value.strip() if isinstance(value, str) else value
    return updated

def has_phone(record):
    """Check whether the phone field has a meaningful value."""
    value = (record or {}).get('phone')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_role(record, default=None):
    """Read the role field from a staff account record."""
    return (record or {}).get('role', default)

def set_role(record, value):
    """Return a copy of a record with its role field updated."""
    updated = dict(record or {})
    updated['role'] = value.strip() if isinstance(value, str) else value
    return updated

def has_role(record):
    """Check whether the role field has a meaningful value."""
    value = (record or {}).get('role')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_department(record, default=None):
    """Read the department field from a staff account record."""
    return (record or {}).get('department', default)

def set_department(record, value):
    """Return a copy of a record with its department field updated."""
    updated = dict(record or {})
    updated['department'] = value.strip() if isinstance(value, str) else value
    return updated

def has_department(record):
    """Check whether the department field has a meaningful value."""
    value = (record or {}).get('department')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_employee_code(record, default=None):
    """Read the employee code field from a staff account record."""
    return (record or {}).get('employee_code', default)

def set_employee_code(record, value):
    """Return a copy of a record with its employee code field updated."""
    updated = dict(record or {})
    updated['employee_code'] = value.strip() if isinstance(value, str) else value
    return updated

def has_employee_code(record):
    """Check whether the employee code field has a meaningful value."""
    value = (record or {}).get('employee_code')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_active(record, default=None):
    """Read the active field from a staff account record."""
    return (record or {}).get('active', default)

def set_active(record, value):
    """Return a copy of a record with its active field updated."""
    updated = dict(record or {})
    updated['active'] = value.strip() if isinstance(value, str) else value
    return updated

def has_active(record):
    """Check whether the active field has a meaningful value."""
    value = (record or {}).get('active')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_created_by(record, default=None):
    """Read the created by field from a staff account record."""
    return (record or {}).get('created_by', default)

def set_created_by(record, value):
    """Return a copy of a record with its created by field updated."""
    updated = dict(record or {})
    updated['created_by'] = value.strip() if isinstance(value, str) else value
    return updated

def has_created_by(record):
    """Check whether the created by field has a meaningful value."""
    value = (record or {}).get('created_by')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_last_login(record, default=None):
    """Read the last login field from a staff account record."""
    return (record or {}).get('last_login', default)

def set_last_login(record, value):
    """Return a copy of a record with its last login field updated."""
    updated = dict(record or {})
    updated['last_login'] = value.strip() if isinstance(value, str) else value
    return updated

def has_last_login(record):
    """Check whether the last login field has a meaningful value."""
    value = (record or {}).get('last_login')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_remarks(record, default=None):
    """Read the remarks field from a staff account record."""
    return (record or {}).get('remarks', default)

def set_remarks(record, value):
    """Return a copy of a record with its remarks field updated."""
    updated = dict(record or {})
    updated['remarks'] = value.strip() if isinstance(value, str) else value
    return updated

def has_remarks(record):
    """Check whether the remarks field has a meaningful value."""
    value = (record or {}).get('remarks')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
