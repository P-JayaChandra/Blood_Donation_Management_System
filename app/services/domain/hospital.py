"""Validation, normalization and lifecycle helpers for hospital records."""
from datetime import date, datetime

RECORD_TYPE = 'HOSPITAL'
ALLOWED_FIELDS = ('hospital_name', 'registration_number', 'address', 'city', 'phone', 'email', 'contact_person', 'service_level', 'status', 'remarks')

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

def get_hospital_name(record, default=None):
    """Read the hospital name field from a hospital record."""
    return (record or {}).get('hospital_name', default)

def set_hospital_name(record, value):
    """Return a copy of a record with its hospital name field updated."""
    updated = dict(record or {})
    updated['hospital_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_hospital_name(record):
    """Check whether the hospital name field has a meaningful value."""
    value = (record or {}).get('hospital_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_registration_number(record, default=None):
    """Read the registration number field from a hospital record."""
    return (record or {}).get('registration_number', default)

def set_registration_number(record, value):
    """Return a copy of a record with its registration number field updated."""
    updated = dict(record or {})
    updated['registration_number'] = value.strip() if isinstance(value, str) else value
    return updated

def has_registration_number(record):
    """Check whether the registration number field has a meaningful value."""
    value = (record or {}).get('registration_number')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_address(record, default=None):
    """Read the address field from a hospital record."""
    return (record or {}).get('address', default)

def set_address(record, value):
    """Return a copy of a record with its address field updated."""
    updated = dict(record or {})
    updated['address'] = value.strip() if isinstance(value, str) else value
    return updated

def has_address(record):
    """Check whether the address field has a meaningful value."""
    value = (record or {}).get('address')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_city(record, default=None):
    """Read the city field from a hospital record."""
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

def get_phone(record, default=None):
    """Read the phone field from a hospital record."""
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

def get_email(record, default=None):
    """Read the email field from a hospital record."""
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

def get_contact_person(record, default=None):
    """Read the contact person field from a hospital record."""
    return (record or {}).get('contact_person', default)

def set_contact_person(record, value):
    """Return a copy of a record with its contact person field updated."""
    updated = dict(record or {})
    updated['contact_person'] = value.strip() if isinstance(value, str) else value
    return updated

def has_contact_person(record):
    """Check whether the contact person field has a meaningful value."""
    value = (record or {}).get('contact_person')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_service_level(record, default=None):
    """Read the service level field from a hospital record."""
    return (record or {}).get('service_level', default)

def set_service_level(record, value):
    """Return a copy of a record with its service level field updated."""
    updated = dict(record or {})
    updated['service_level'] = value.strip() if isinstance(value, str) else value
    return updated

def has_service_level(record):
    """Check whether the service level field has a meaningful value."""
    value = (record or {}).get('service_level')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_status(record, default=None):
    """Read the status field from a hospital record."""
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

def get_remarks(record, default=None):
    """Read the remarks field from a hospital record."""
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
