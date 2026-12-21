"""Validation, normalization and lifecycle helpers for feedback records."""
from datetime import date, datetime

RECORD_TYPE = 'FEEDBACK'
ALLOWED_FIELDS = ('user_id', 'category', 'subject', 'message', 'rating', 'submitted_at', 'status', 'assigned_to', 'resolution', 'internal_note')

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

def get_user_id(record, default=None):
    """Read the user id field from a feedback record."""
    return (record or {}).get('user_id', default)

def set_user_id(record, value):
    """Return a copy of a record with its user id field updated."""
    updated = dict(record or {})
    updated['user_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_user_id(record):
    """Check whether the user id field has a meaningful value."""
    value = (record or {}).get('user_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_category(record, default=None):
    """Read the category field from a feedback record."""
    return (record or {}).get('category', default)

def set_category(record, value):
    """Return a copy of a record with its category field updated."""
    updated = dict(record or {})
    updated['category'] = value.strip() if isinstance(value, str) else value
    return updated

def has_category(record):
    """Check whether the category field has a meaningful value."""
    value = (record or {}).get('category')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_subject(record, default=None):
    """Read the subject field from a feedback record."""
    return (record or {}).get('subject', default)

def set_subject(record, value):
    """Return a copy of a record with its subject field updated."""
    updated = dict(record or {})
    updated['subject'] = value.strip() if isinstance(value, str) else value
    return updated

def has_subject(record):
    """Check whether the subject field has a meaningful value."""
    value = (record or {}).get('subject')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_message(record, default=None):
    """Read the message field from a feedback record."""
    return (record or {}).get('message', default)

def set_message(record, value):
    """Return a copy of a record with its message field updated."""
    updated = dict(record or {})
    updated['message'] = value.strip() if isinstance(value, str) else value
    return updated

def has_message(record):
    """Check whether the message field has a meaningful value."""
    value = (record or {}).get('message')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_rating(record, default=None):
    """Read the rating field from a feedback record."""
    return (record or {}).get('rating', default)

def set_rating(record, value):
    """Return a copy of a record with its rating field updated."""
    updated = dict(record or {})
    updated['rating'] = value.strip() if isinstance(value, str) else value
    return updated

def has_rating(record):
    """Check whether the rating field has a meaningful value."""
    value = (record or {}).get('rating')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_submitted_at(record, default=None):
    """Read the submitted at field from a feedback record."""
    return (record or {}).get('submitted_at', default)

def set_submitted_at(record, value):
    """Return a copy of a record with its submitted at field updated."""
    updated = dict(record or {})
    updated['submitted_at'] = value.strip() if isinstance(value, str) else value
    return updated

def has_submitted_at(record):
    """Check whether the submitted at field has a meaningful value."""
    value = (record or {}).get('submitted_at')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_status(record, default=None):
    """Read the status field from a feedback record."""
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

def get_assigned_to(record, default=None):
    """Read the assigned to field from a feedback record."""
    return (record or {}).get('assigned_to', default)

def set_assigned_to(record, value):
    """Return a copy of a record with its assigned to field updated."""
    updated = dict(record or {})
    updated['assigned_to'] = value.strip() if isinstance(value, str) else value
    return updated

def has_assigned_to(record):
    """Check whether the assigned to field has a meaningful value."""
    value = (record or {}).get('assigned_to')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_resolution(record, default=None):
    """Read the resolution field from a feedback record."""
    return (record or {}).get('resolution', default)

def set_resolution(record, value):
    """Return a copy of a record with its resolution field updated."""
    updated = dict(record or {})
    updated['resolution'] = value.strip() if isinstance(value, str) else value
    return updated

def has_resolution(record):
    """Check whether the resolution field has a meaningful value."""
    value = (record or {}).get('resolution')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_internal_note(record, default=None):
    """Read the internal note field from a feedback record."""
    return (record or {}).get('internal_note', default)

def set_internal_note(record, value):
    """Return a copy of a record with its internal note field updated."""
    updated = dict(record or {})
    updated['internal_note'] = value.strip() if isinstance(value, str) else value
    return updated

def has_internal_note(record):
    """Check whether the internal note field has a meaningful value."""
    value = (record or {}).get('internal_note')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
