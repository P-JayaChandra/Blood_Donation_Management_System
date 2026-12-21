"""Validation, normalization and lifecycle helpers for blood request records."""
from datetime import date, datetime

RECORD_TYPE = 'BLOOD_REQUEST'
ALLOWED_FIELDS = ('patient_name', 'blood_group', 'units', 'hospital', 'city', 'contact_phone', 'urgency', 'needed_by', 'requester', 'notes')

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

def get_patient_name(record, default=None):
    """Read the patient name field from a blood request record."""
    return (record or {}).get('patient_name', default)

def set_patient_name(record, value):
    """Return a copy of a record with its patient name field updated."""
    updated = dict(record or {})
    updated['patient_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_patient_name(record):
    """Check whether the patient name field has a meaningful value."""
    value = (record or {}).get('patient_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_blood_group(record, default=None):
    """Read the blood group field from a blood request record."""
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

def get_units(record, default=None):
    """Read the units field from a blood request record."""
    return (record or {}).get('units', default)

def set_units(record, value):
    """Return a copy of a record with its units field updated."""
    updated = dict(record or {})
    updated['units'] = value.strip() if isinstance(value, str) else value
    return updated

def has_units(record):
    """Check whether the units field has a meaningful value."""
    value = (record or {}).get('units')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_hospital(record, default=None):
    """Read the hospital field from a blood request record."""
    return (record or {}).get('hospital', default)

def set_hospital(record, value):
    """Return a copy of a record with its hospital field updated."""
    updated = dict(record or {})
    updated['hospital'] = value.strip() if isinstance(value, str) else value
    return updated

def has_hospital(record):
    """Check whether the hospital field has a meaningful value."""
    value = (record or {}).get('hospital')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_city(record, default=None):
    """Read the city field from a blood request record."""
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
    """Read the contact phone field from a blood request record."""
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

def get_urgency(record, default=None):
    """Read the urgency field from a blood request record."""
    return (record or {}).get('urgency', default)

def set_urgency(record, value):
    """Return a copy of a record with its urgency field updated."""
    updated = dict(record or {})
    updated['urgency'] = value.strip() if isinstance(value, str) else value
    return updated

def has_urgency(record):
    """Check whether the urgency field has a meaningful value."""
    value = (record or {}).get('urgency')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_needed_by(record, default=None):
    """Read the needed by field from a blood request record."""
    return (record or {}).get('needed_by', default)

def set_needed_by(record, value):
    """Return a copy of a record with its needed by field updated."""
    updated = dict(record or {})
    updated['needed_by'] = value.strip() if isinstance(value, str) else value
    return updated

def has_needed_by(record):
    """Check whether the needed by field has a meaningful value."""
    value = (record or {}).get('needed_by')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_requester(record, default=None):
    """Read the requester field from a blood request record."""
    return (record or {}).get('requester', default)

def set_requester(record, value):
    """Return a copy of a record with its requester field updated."""
    updated = dict(record or {})
    updated['requester'] = value.strip() if isinstance(value, str) else value
    return updated

def has_requester(record):
    """Check whether the requester field has a meaningful value."""
    value = (record or {}).get('requester')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_notes(record, default=None):
    """Read the notes field from a blood request record."""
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
