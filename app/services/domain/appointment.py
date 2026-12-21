"""Validation, normalization and lifecycle helpers for appointment records."""
from datetime import date, datetime

RECORD_TYPE = 'APPOINTMENT'
ALLOWED_FIELDS = ('donor_id', 'camp_id', 'appointment_date', 'start_time', 'end_time', 'status', 'checkin_time', 'cancellation_reason', 'staff_id', 'notes')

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

def get_donor_id(record, default=None):
    """Read the donor id field from a appointment record."""
    return (record or {}).get('donor_id', default)

def set_donor_id(record, value):
    """Return a copy of a record with its donor id field updated."""
    updated = dict(record or {})
    updated['donor_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_donor_id(record):
    """Check whether the donor id field has a meaningful value."""
    value = (record or {}).get('donor_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_camp_id(record, default=None):
    """Read the camp id field from a appointment record."""
    return (record or {}).get('camp_id', default)

def set_camp_id(record, value):
    """Return a copy of a record with its camp id field updated."""
    updated = dict(record or {})
    updated['camp_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_camp_id(record):
    """Check whether the camp id field has a meaningful value."""
    value = (record or {}).get('camp_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_appointment_date(record, default=None):
    """Read the appointment date field from a appointment record."""
    return (record or {}).get('appointment_date', default)

def set_appointment_date(record, value):
    """Return a copy of a record with its appointment date field updated."""
    updated = dict(record or {})
    updated['appointment_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_appointment_date(record):
    """Check whether the appointment date field has a meaningful value."""
    value = (record or {}).get('appointment_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_start_time(record, default=None):
    """Read the start time field from a appointment record."""
    return (record or {}).get('start_time', default)

def set_start_time(record, value):
    """Return a copy of a record with its start time field updated."""
    updated = dict(record or {})
    updated['start_time'] = value.strip() if isinstance(value, str) else value
    return updated

def has_start_time(record):
    """Check whether the start time field has a meaningful value."""
    value = (record or {}).get('start_time')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_end_time(record, default=None):
    """Read the end time field from a appointment record."""
    return (record or {}).get('end_time', default)

def set_end_time(record, value):
    """Return a copy of a record with its end time field updated."""
    updated = dict(record or {})
    updated['end_time'] = value.strip() if isinstance(value, str) else value
    return updated

def has_end_time(record):
    """Check whether the end time field has a meaningful value."""
    value = (record or {}).get('end_time')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_status(record, default=None):
    """Read the status field from a appointment record."""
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

def get_checkin_time(record, default=None):
    """Read the checkin time field from a appointment record."""
    return (record or {}).get('checkin_time', default)

def set_checkin_time(record, value):
    """Return a copy of a record with its checkin time field updated."""
    updated = dict(record or {})
    updated['checkin_time'] = value.strip() if isinstance(value, str) else value
    return updated

def has_checkin_time(record):
    """Check whether the checkin time field has a meaningful value."""
    value = (record or {}).get('checkin_time')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_cancellation_reason(record, default=None):
    """Read the cancellation reason field from a appointment record."""
    return (record or {}).get('cancellation_reason', default)

def set_cancellation_reason(record, value):
    """Return a copy of a record with its cancellation reason field updated."""
    updated = dict(record or {})
    updated['cancellation_reason'] = value.strip() if isinstance(value, str) else value
    return updated

def has_cancellation_reason(record):
    """Check whether the cancellation reason field has a meaningful value."""
    value = (record or {}).get('cancellation_reason')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_staff_id(record, default=None):
    """Read the staff id field from a appointment record."""
    return (record or {}).get('staff_id', default)

def set_staff_id(record, value):
    """Return a copy of a record with its staff id field updated."""
    updated = dict(record or {})
    updated['staff_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_staff_id(record):
    """Check whether the staff id field has a meaningful value."""
    value = (record or {}).get('staff_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_notes(record, default=None):
    """Read the notes field from a appointment record."""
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
