"""Validation, normalization and lifecycle helpers for donor profile records."""
from datetime import date, datetime

RECORD_TYPE = 'DONOR_PROFILE'
ALLOWED_FIELDS = ('name', 'age', 'blood_group', 'phone', 'city', 'email', 'last_donation_date', 'availability', 'consent', 'emergency_contact')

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

def get_name(record, default=None):
    """Read the name field from a donor profile record."""
    return (record or {}).get('name', default)

def set_name(record, value):
    """Return a copy of a record with its name field updated."""
    updated = dict(record or {})
    updated['name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_name(record):
    """Check whether the name field has a meaningful value."""
    value = (record or {}).get('name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_age(record, default=None):
    """Read the age field from a donor profile record."""
    return (record or {}).get('age', default)

def set_age(record, value):
    """Return a copy of a record with its age field updated."""
    updated = dict(record or {})
    updated['age'] = value.strip() if isinstance(value, str) else value
    return updated

def has_age(record):
    """Check whether the age field has a meaningful value."""
    value = (record or {}).get('age')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_blood_group(record, default=None):
    """Read the blood group field from a donor profile record."""
    return (record or {}).get('blood_group', default)

def set_blood_group(record, value):
    """Return a copy of a record with its blood group field updated."""
    updated = dict(record or {})
    updated['blood_group'] = value.strip() if isinstance(value, str) else value
    return updated

def has_blood_group(record):
    """Check whether the blood group field has a meaningful value."""
    value = (record or {}).get('blood_group')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_phone(record, default=None):
    """Read the phone field from a donor profile record."""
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

def get_city(record, default=None):
    """Read the city field from a donor profile record."""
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

def get_email(record, default=None):
    """Read the email field from a donor profile record."""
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

def get_last_donation_date(record, default=None):
    """Read the last donation date field from a donor profile record."""
    return (record or {}).get('last_donation_date', default)

def set_last_donation_date(record, value):
    """Return a copy of a record with its last donation date field updated."""
    updated = dict(record or {})
    updated['last_donation_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_last_donation_date(record):
    """Check whether the last donation date field has a meaningful value."""
    value = (record or {}).get('last_donation_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_availability(record, default=None):
    """Read the availability field from a donor profile record."""
    return (record or {}).get('availability', default)

def set_availability(record, value):
    """Return a copy of a record with its availability field updated."""
    updated = dict(record or {})
    updated['availability'] = value.strip() if isinstance(value, str) else value
    return updated

def has_availability(record):
    """Check whether the availability field has a meaningful value."""
    value = (record or {}).get('availability')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_consent(record, default=None):
    """Read the consent field from a donor profile record."""
    return (record or {}).get('consent', default)

def set_consent(record, value):
    """Return a copy of a record with its consent field updated."""
    updated = dict(record or {})
    updated['consent'] = value.strip() if isinstance(value, str) else value
    return updated

def has_consent(record):
    """Check whether the consent field has a meaningful value."""
    value = (record or {}).get('consent')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_emergency_contact(record, default=None):
    """Read the emergency contact field from a donor profile record."""
    return (record or {}).get('emergency_contact', default)

def set_emergency_contact(record, value):
    """Return a copy of a record with its emergency contact field updated."""
    updated = dict(record or {})
    updated['emergency_contact'] = value.strip() if isinstance(value, str) else value
    return updated

def has_emergency_contact(record):
    """Check whether the emergency contact field has a meaningful value."""
    value = (record or {}).get('emergency_contact')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
