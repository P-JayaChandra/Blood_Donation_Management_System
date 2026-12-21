"""Validation, normalization and lifecycle helpers for report job records."""
from datetime import date, datetime

RECORD_TYPE = 'REPORT_JOB'
ALLOWED_FIELDS = ('job_name', 'report_type', 'requested_by', 'date_from', 'date_to', 'format', 'status', 'started_at', 'finished_at', 'error_message')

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

def get_job_name(record, default=None):
    """Read the job name field from a report job record."""
    return (record or {}).get('job_name', default)

def set_job_name(record, value):
    """Return a copy of a record with its job name field updated."""
    updated = dict(record or {})
    updated['job_name'] = value.strip() if isinstance(value, str) else value
    return updated

def has_job_name(record):
    """Check whether the job name field has a meaningful value."""
    value = (record or {}).get('job_name')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_report_type(record, default=None):
    """Read the report type field from a report job record."""
    return (record or {}).get('report_type', default)

def set_report_type(record, value):
    """Return a copy of a record with its report type field updated."""
    updated = dict(record or {})
    updated['report_type'] = value.strip() if isinstance(value, str) else value
    return updated

def has_report_type(record):
    """Check whether the report type field has a meaningful value."""
    value = (record or {}).get('report_type')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_requested_by(record, default=None):
    """Read the requested by field from a report job record."""
    return (record or {}).get('requested_by', default)

def set_requested_by(record, value):
    """Return a copy of a record with its requested by field updated."""
    updated = dict(record or {})
    updated['requested_by'] = value.strip() if isinstance(value, str) else value
    return updated

def has_requested_by(record):
    """Check whether the requested by field has a meaningful value."""
    value = (record or {}).get('requested_by')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_date_from(record, default=None):
    """Read the date from field from a report job record."""
    return (record or {}).get('date_from', default)

def set_date_from(record, value):
    """Return a copy of a record with its date from field updated."""
    updated = dict(record or {})
    updated['date_from'] = value.strip() if isinstance(value, str) else value
    return updated

def has_date_from(record):
    """Check whether the date from field has a meaningful value."""
    value = (record or {}).get('date_from')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_date_to(record, default=None):
    """Read the date to field from a report job record."""
    return (record or {}).get('date_to', default)

def set_date_to(record, value):
    """Return a copy of a record with its date to field updated."""
    updated = dict(record or {})
    updated['date_to'] = value.strip() if isinstance(value, str) else value
    return updated

def has_date_to(record):
    """Check whether the date to field has a meaningful value."""
    value = (record or {}).get('date_to')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_format(record, default=None):
    """Read the format field from a report job record."""
    return (record or {}).get('format', default)

def set_format(record, value):
    """Return a copy of a record with its format field updated."""
    updated = dict(record or {})
    updated['format'] = value.strip() if isinstance(value, str) else value
    return updated

def has_format(record):
    """Check whether the format field has a meaningful value."""
    value = (record or {}).get('format')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_status(record, default=None):
    """Read the status field from a report job record."""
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

def get_started_at(record, default=None):
    """Read the started at field from a report job record."""
    return (record or {}).get('started_at', default)

def set_started_at(record, value):
    """Return a copy of a record with its started at field updated."""
    updated = dict(record or {})
    updated['started_at'] = value.strip() if isinstance(value, str) else value
    return updated

def has_started_at(record):
    """Check whether the started at field has a meaningful value."""
    value = (record or {}).get('started_at')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_finished_at(record, default=None):
    """Read the finished at field from a report job record."""
    return (record or {}).get('finished_at', default)

def set_finished_at(record, value):
    """Return a copy of a record with its finished at field updated."""
    updated = dict(record or {})
    updated['finished_at'] = value.strip() if isinstance(value, str) else value
    return updated

def has_finished_at(record):
    """Check whether the finished at field has a meaningful value."""
    value = (record or {}).get('finished_at')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_error_message(record, default=None):
    """Read the error message field from a report job record."""
    return (record or {}).get('error_message', default)

def set_error_message(record, value):
    """Return a copy of a record with its error message field updated."""
    updated = dict(record or {})
    updated['error_message'] = value.strip() if isinstance(value, str) else value
    return updated

def has_error_message(record):
    """Check whether the error message field has a meaningful value."""
    value = (record or {}).get('error_message')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))
