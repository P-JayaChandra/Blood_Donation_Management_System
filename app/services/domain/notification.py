"""Validation, normalization and lifecycle helpers for notification records."""
from datetime import date, datetime

RECORD_TYPE = 'NOTIFICATION'
ALLOWED_FIELDS = ('recipient_id', 'channel', 'template', 'subject', 'body', 'priority', 'delivery_status', 'created_at', 'sent_at', 'failure_reason')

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

def get_recipient_id(record, default=None):
    """Read the recipient id field from a notification record."""
    return (record or {}).get('recipient_id', default)

def set_recipient_id(record, value):
    """Return a copy of a record with its recipient id field updated."""
    updated = dict(record or {})
    updated['recipient_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_recipient_id(record):
    """Check whether the recipient id field has a meaningful value."""
    value = (record or {}).get('recipient_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_channel(record, default=None):
    """Read the channel field from a notification record."""
    return (record or {}).get('channel', default)

def set_channel(record, value):
    """Return a copy of a record with its channel field updated."""
    updated = dict(record or {})
    updated['channel'] = value.strip() if isinstance(value, str) else value
    return updated

def has_channel(record):
    """Check whether the channel field has a meaningful value."""
    value = (record or {}).get('channel')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_template(record, default=None):
    """Read the template field from a notification record."""
    return (record or {}).get('template', default)

def set_template(record, value):
    """Return a copy of a record with its template field updated."""
    updated = dict(record or {})
    updated['template'] = value.strip() if isinstance(value, str) else value
    return updated

def has_template(record):
    """Check whether the template field has a meaningful value."""
    value = (record or {}).get('template')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_subject(record, default=None):
    """Read the subject field from a notification record."""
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

def get_body(record, default=None):
    """Read the body field from a notification record."""
    return (record or {}).get('body', default)

def set_body(record, value):
    """Return a copy of a record with its body field updated."""
    updated = dict(record or {})
    updated['body'] = value.strip() if isinstance(value, str) else value
    return updated

def has_body(record):
    """Check whether the body field has a meaningful value."""
    value = (record or {}).get('body')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_priority(record, default=None):
    """Read the priority field from a notification record."""
    return (record or {}).get('priority', default)

def set_priority(record, value):
    """Return a copy of a record with its priority field updated."""
    updated = dict(record or {})
    updated['priority'] = value.strip() if isinstance(value, str) else value
    return updated

def has_priority(record):
    """Check whether the priority field has a meaningful value."""
    value = (record or {}).get('priority')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_delivery_status(record, default=None):
    """Read the delivery status field from a notification record."""
    return (record or {}).get('delivery_status', default)

def set_delivery_status(record, value):
    """Return a copy of a record with its delivery status field updated."""
    updated = dict(record or {})
    updated['delivery_status'] = value.strip() if isinstance(value, str) else value
    return updated

def has_delivery_status(record):
    """Check whether the delivery status field has a meaningful value."""
    value = (record or {}).get('delivery_status')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_created_at(record, default=None):
    """Read the created at field from a notification record."""
    return (record or {}).get('created_at', default)

def set_created_at(record, value):
    """Return a copy of a record with its created at field updated."""
    updated = dict(record or {})
    updated['created_at'] = value.strip() if isinstance(value, str) else value
    return updated

def has_created_at(record):
    """Check whether the created at field has a meaningful value."""
    value = (record or {}).get('created_at')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_sent_at(record, default=None):
    """Read the sent at field from a notification record."""
    return (record or {}).get('sent_at', default)

def set_sent_at(record, value):
    """Return a copy of a record with its sent at field updated."""
    updated = dict(record or {})
    updated['sent_at'] = value.strip() if isinstance(value, str) else value
    return updated

def has_sent_at(record):
    """Check whether the sent at field has a meaningful value."""
    value = (record or {}).get('sent_at')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_failure_reason(record, default=None):
    """Read the failure reason field from a notification record."""
    return (record or {}).get('failure_reason', default)

def set_failure_reason(record, value):
    """Return a copy of a record with its failure reason field updated."""
    updated = dict(record or {})
    updated['failure_reason'] = value.strip() if isinstance(value, str) else value
    return updated

def has_failure_reason(record):
    """Check whether the failure reason field has a meaningful value."""
    value = (record or {}).get('failure_reason')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
