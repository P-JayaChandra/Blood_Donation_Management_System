"""Validation, normalization and lifecycle helpers for audit record records."""
from datetime import date, datetime

RECORD_TYPE = 'AUDIT_RECORD'
ALLOWED_FIELDS = ('actor_id', 'action', 'resource_type', 'resource_id', 'ip_address', 'user_agent', 'created_at', 'result', 'reason', 'metadata')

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

def get_actor_id(record, default=None):
    """Read the actor id field from a audit record record."""
    return (record or {}).get('actor_id', default)

def set_actor_id(record, value):
    """Return a copy of a record with its actor id field updated."""
    updated = dict(record or {})
    updated['actor_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_actor_id(record):
    """Check whether the actor id field has a meaningful value."""
    value = (record or {}).get('actor_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_action(record, default=None):
    """Read the action field from a audit record record."""
    return (record or {}).get('action', default)

def set_action(record, value):
    """Return a copy of a record with its action field updated."""
    updated = dict(record or {})
    updated['action'] = value.strip() if isinstance(value, str) else value
    return updated

def has_action(record):
    """Check whether the action field has a meaningful value."""
    value = (record or {}).get('action')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_resource_type(record, default=None):
    """Read the resource type field from a audit record record."""
    return (record or {}).get('resource_type', default)

def set_resource_type(record, value):
    """Return a copy of a record with its resource type field updated."""
    updated = dict(record or {})
    updated['resource_type'] = value.strip() if isinstance(value, str) else value
    return updated

def has_resource_type(record):
    """Check whether the resource type field has a meaningful value."""
    value = (record or {}).get('resource_type')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_resource_id(record, default=None):
    """Read the resource id field from a audit record record."""
    return (record or {}).get('resource_id', default)

def set_resource_id(record, value):
    """Return a copy of a record with its resource id field updated."""
    updated = dict(record or {})
    updated['resource_id'] = value.strip() if isinstance(value, str) else value
    return updated

def has_resource_id(record):
    """Check whether the resource id field has a meaningful value."""
    value = (record or {}).get('resource_id')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_ip_address(record, default=None):
    """Read the ip address field from a audit record record."""
    return (record or {}).get('ip_address', default)

def set_ip_address(record, value):
    """Return a copy of a record with its ip address field updated."""
    updated = dict(record or {})
    updated['ip_address'] = value.strip() if isinstance(value, str) else value
    return updated

def has_ip_address(record):
    """Check whether the ip address field has a meaningful value."""
    value = (record or {}).get('ip_address')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_user_agent(record, default=None):
    """Read the user agent field from a audit record record."""
    return (record or {}).get('user_agent', default)

def set_user_agent(record, value):
    """Return a copy of a record with its user agent field updated."""
    updated = dict(record or {})
    updated['user_agent'] = value.strip() if isinstance(value, str) else value
    return updated

def has_user_agent(record):
    """Check whether the user agent field has a meaningful value."""
    value = (record or {}).get('user_agent')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_created_at(record, default=None):
    """Read the created at field from a audit record record."""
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

def get_result(record, default=None):
    """Read the result field from a audit record record."""
    return (record or {}).get('result', default)

def set_result(record, value):
    """Return a copy of a record with its result field updated."""
    updated = dict(record or {})
    updated['result'] = value.strip() if isinstance(value, str) else value
    return updated

def has_result(record):
    """Check whether the result field has a meaningful value."""
    value = (record or {}).get('result')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_reason(record, default=None):
    """Read the reason field from a audit record record."""
    return (record or {}).get('reason', default)

def set_reason(record, value):
    """Return a copy of a record with its reason field updated."""
    updated = dict(record or {})
    updated['reason'] = value.strip() if isinstance(value, str) else value
    return updated

def has_reason(record):
    """Check whether the reason field has a meaningful value."""
    value = (record or {}).get('reason')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_metadata(record, default=None):
    """Read the metadata field from a audit record record."""
    return (record or {}).get('metadata', default)

def set_metadata(record, value):
    """Return a copy of a record with its metadata field updated."""
    updated = dict(record or {})
    updated['metadata'] = value.strip() if isinstance(value, str) else value
    return updated

def has_metadata(record):
    """Check whether the metadata field has a meaningful value."""
    value = (record or {}).get('metadata')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
