"""Validation, normalization and lifecycle helpers for blood bank records."""
from datetime import date, datetime

RECORD_TYPE = 'BLOOD_BANK'
ALLOWED_FIELDS = ('bank_name', 'license_number', 'city', 'contact_phone', 'email', 'opening_time', 'closing_time', 'storage_capacity', 'manager', 'status')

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

def get_bank_name(record, default=None):
    """Read the bank name field from a blood bank record."""
    return (record or {}).get('bank_name', default)

def set_bank_name(record, value):
    """Return a copy of a record with its bank name field updated."""
    updated = dict(record or {})
    updated['bank_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_bank_name(record):
    """Check whether the bank name field has a meaningful value."""
    value = (record or {}).get('bank_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_license_number(record, default=None):
    """Read the license number field from a blood bank record."""
    return (record or {}).get('license_number', default)

def set_license_number(record, value):
    """Return a copy of a record with its license number field updated."""
    updated = dict(record or {})
    updated['license_number'] = value.strip() if isinstance(value, str) else value
    return updated

def has_license_number(record):
    """Check whether the license number field has a meaningful value."""
    value = (record or {}).get('license_number')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_city(record, default=None):
    """Read the city field from a blood bank record."""
    return (record or {}).get('city', default)

def set_city(record, value):
    """Return a copy of a record with its city field updated."""
    updated = dict(record or {})
    updated['city'] = value.strip() if isinstance(value, str) else value
    return updated

def has_city(record):
    """Check whether the city field has a meaningful value."""
    value = (record or {}).get('city')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_contact_phone(record, default=None):
    """Read the contact phone field from a blood bank record."""
    return (record or {}).get('contact_phone', default)

def set_contact_phone(record, value):
    """Return a copy of a record with its contact phone field updated."""
    updated = dict(record or {})
    updated['contact_phone'] = value.strip() if isinstance(value, str) else value
    return updated

def has_contact_phone(record):
    """Check whether the contact phone field has a meaningful value."""
    value = (record or {}).get('contact_phone')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_email(record, default=None):
    """Read the email field from a blood bank record."""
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

def get_opening_time(record, default=None):
    """Read the opening time field from a blood bank record."""
    return (record or {}).get('opening_time', default)

def set_opening_time(record, value):
    """Return a copy of a record with its opening time field updated."""
    updated = dict(record or {})
    updated['opening_time'] = value.strip() if isinstance(value, str) else value
    return updated

def has_opening_time(record):
    """Check whether the opening time field has a meaningful value."""
    value = (record or {}).get('opening_time')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_closing_time(record, default=None):
    """Read the closing time field from a blood bank record."""
    return (record or {}).get('closing_time', default)

def set_closing_time(record, value):
    """Return a copy of a record with its closing time field updated."""
    updated = dict(record or {})
    updated['closing_time'] = value.strip() if isinstance(value, str) else value
    return updated

def has_closing_time(record):
    """Check whether the closing time field has a meaningful value."""
    value = (record or {}).get('closing_time')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_storage_capacity(record, default=None):
    """Read the storage capacity field from a blood bank record."""
    return (record or {}).get('storage_capacity', default)

def set_storage_capacity(record, value):
    """Return a copy of a record with its storage capacity field updated."""
    updated = dict(record or {})
    updated['storage_capacity'] = value.strip() if isinstance(value, str) else value
    return updated

def has_storage_capacity(record):
    """Check whether the storage capacity field has a meaningful value."""
    value = (record or {}).get('storage_capacity')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_manager(record, default=None):
    """Read the manager field from a blood bank record."""
    return (record or {}).get('manager', default)

def set_manager(record, value):
    """Return a copy of a record with its manager field updated."""
    updated = dict(record or {})
    updated['manager'] = value.strip() if isinstance(value, str) else value
    return updated

def has_manager(record):
    """Check whether the manager field has a meaningful value."""
    value = (record or {}).get('manager')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_status(record, default=None):
    """Read the status field from a blood bank record."""
    return (record or {}).get('status', default)

def set_status(record, value):
    """Return a copy of a record with its status field updated."""
    updated = dict(record or {})
    updated['status'] = value.strip() if isinstance(value, str) else value
    return updated

def has_status(record):
    """Check whether the status field has a meaningful value."""
    value = (record or {}).get('status')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
