"""Validation, normalization and lifecycle helpers for donation camp records."""
from datetime import date, datetime

RECORD_TYPE = 'DONATION_CAMP'
ALLOWED_FIELDS = ('camp_name', 'venue', 'city', 'start_date', 'end_date', 'capacity', 'coordinator', 'contact_phone', 'registration_status', 'notes')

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

def get_camp_name(record, default=None):
    """Read the camp name field from a donation camp record."""
    return (record or {}).get('camp_name', default)

def set_camp_name(record, value):
    """Return a copy of a record with its camp name field updated."""
    updated = dict(record or {})
    updated['camp_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_camp_name(record):
    """Check whether the camp name field has a meaningful value."""
    value = (record or {}).get('camp_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_venue(record, default=None):
    """Read the venue field from a donation camp record."""
    return (record or {}).get('venue', default)

def set_venue(record, value):
    """Return a copy of a record with its venue field updated."""
    updated = dict(record or {})
    updated['venue'] = value.strip() if isinstance(value, str) else value
    return updated

def has_venue(record):
    """Check whether the venue field has a meaningful value."""
    value = (record or {}).get('venue')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_city(record, default=None):
    """Read the city field from a donation camp record."""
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

def get_start_date(record, default=None):
    """Read the start date field from a donation camp record."""
    return (record or {}).get('start_date', default)

def set_start_date(record, value):
    """Return a copy of a record with its start date field updated."""
    updated = dict(record or {})
    updated['start_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_start_date(record):
    """Check whether the start date field has a meaningful value."""
    value = (record or {}).get('start_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_end_date(record, default=None):
    """Read the end date field from a donation camp record."""
    return (record or {}).get('end_date', default)

def set_end_date(record, value):
    """Return a copy of a record with its end date field updated."""
    updated = dict(record or {})
    updated['end_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_end_date(record):
    """Check whether the end date field has a meaningful value."""
    value = (record or {}).get('end_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_capacity(record, default=None):
    """Read the capacity field from a donation camp record."""
    return (record or {}).get('capacity', default)

def set_capacity(record, value):
    """Return a copy of a record with its capacity field updated."""
    updated = dict(record or {})
    updated['capacity'] = value.strip() if isinstance(value, str) else value
    return updated

def has_capacity(record):
    """Check whether the capacity field has a meaningful value."""
    value = (record or {}).get('capacity')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_coordinator(record, default=None):
    """Read the coordinator field from a donation camp record."""
    return (record or {}).get('coordinator', default)

def set_coordinator(record, value):
    """Return a copy of a record with its coordinator field updated."""
    updated = dict(record or {})
    updated['coordinator'] = value.strip() if isinstance(value, str) else value
    return updated

def has_coordinator(record):
    """Check whether the coordinator field has a meaningful value."""
    value = (record or {}).get('coordinator')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_contact_phone(record, default=None):
    """Read the contact phone field from a donation camp record."""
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

def get_registration_status(record, default=None):
    """Read the registration status field from a donation camp record."""
    return (record or {}).get('registration_status', default)

def set_registration_status(record, value):
    """Return a copy of a record with its registration status field updated."""
    updated = dict(record or {})
    updated['registration_status'] = value.strip() if isinstance(value, str) else value
    return updated

def has_registration_status(record):
    """Check whether the registration status field has a meaningful value."""
    value = (record or {}).get('registration_status')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_notes(record, default=None):
    """Read the notes field from a donation camp record."""
    return (record or {}).get('notes', default)

def set_notes(record, value):
    """Return a copy of a record with its notes field updated."""
    updated = dict(record or {})
    updated['notes'] = value.strip() if isinstance(value, str) else value
    return updated

def has_notes(record):
    """Check whether the notes field has a meaningful value."""
    value = (record or {}).get('notes')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
