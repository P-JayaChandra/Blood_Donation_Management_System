"""Validation, normalization and lifecycle helpers for inventory unit records."""
from datetime import date, datetime

RECORD_TYPE = 'INVENTORY_UNIT'
ALLOWED_FIELDS = ('component', 'blood_group', 'collection_date', 'expiry_date', 'volume_ml', 'storage_location', 'batch_number', 'quality_status', 'received_by', 'remarks')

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

def get_component(record, default=None):
    """Read the component field from a inventory unit record."""
    return (record or {}).get('component', default)

def set_component(record, value):
    """Return a copy of a record with its component field updated."""
    updated = dict(record or {})
    updated['component'] = value.strip() if isinstance(value, str) else value
    return updated

def has_component(record):
    """Check whether the component field has a meaningful value."""
    value = (record or {}).get('component')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_blood_group(record, default=None):
    """Read the blood group field from a inventory unit record."""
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

def get_collection_date(record, default=None):
    """Read the collection date field from a inventory unit record."""
    return (record or {}).get('collection_date', default)

def set_collection_date(record, value):
    """Return a copy of a record with its collection date field updated."""
    updated = dict(record or {})
    updated['collection_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_collection_date(record):
    """Check whether the collection date field has a meaningful value."""
    value = (record or {}).get('collection_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_expiry_date(record, default=None):
    """Read the expiry date field from a inventory unit record."""
    return (record or {}).get('expiry_date', default)

def set_expiry_date(record, value):
    """Return a copy of a record with its expiry date field updated."""
    updated = dict(record or {})
    updated['expiry_date'] = value.strip() if isinstance(value, str) else value
    return updated

def has_expiry_date(record):
    """Check whether the expiry date field has a meaningful value."""
    value = (record or {}).get('expiry_date')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_volume_ml(record, default=None):
    """Read the volume ml field from a inventory unit record."""
    return (record or {}).get('volume_ml', default)

def set_volume_ml(record, value):
    """Return a copy of a record with its volume ml field updated."""
    updated = dict(record or {})
    updated['volume_ml'] = value.strip() if isinstance(value, str) else value
    return updated

def has_volume_ml(record):
    """Check whether the volume ml field has a meaningful value."""
    value = (record or {}).get('volume_ml')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_storage_location(record, default=None):
    """Read the storage location field from a inventory unit record."""
    return (record or {}).get('storage_location', default)

def set_storage_location(record, value):
    """Return a copy of a record with its storage location field updated."""
    updated = dict(record or {})
    updated['storage_location'] = value.strip() if isinstance(value, str) else value
    return updated

def has_storage_location(record):
    """Check whether the storage location field has a meaningful value."""
    value = (record or {}).get('storage_location')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_batch_number(record, default=None):
    """Read the batch number field from a inventory unit record."""
    return (record or {}).get('batch_number', default)

def set_batch_number(record, value):
    """Return a copy of a record with its batch number field updated."""
    updated = dict(record or {})
    updated['batch_number'] = value.strip() if isinstance(value, str) else value
    return updated

def has_batch_number(record):
    """Check whether the batch number field has a meaningful value."""
    value = (record or {}).get('batch_number')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_quality_status(record, default=None):
    """Read the quality status field from a inventory unit record."""
    return (record or {}).get('quality_status', default)

def set_quality_status(record, value):
    """Return a copy of a record with its quality status field updated."""
    updated = dict(record or {})
    updated['quality_status'] = value.strip() if isinstance(value, str) else value
    return updated

def has_quality_status(record):
    """Check whether the quality status field has a meaningful value."""
    value = (record or {}).get('quality_status')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_received_by(record, default=None):
    """Read the received by field from a inventory unit record."""
    return (record or {}).get('received_by', default)

def set_received_by(record, value):
    """Return a copy of a record with its received by field updated."""
    updated = dict(record or {})
    updated['received_by'] = value.strip() if isinstance(value, str) else value
    return updated

def has_received_by(record):
    """Check whether the received by field has a meaningful value."""
    value = (record or {}).get('received_by')
    return value is not None and (not isinstance(value, str) or bool(value.strip()))

def get_remarks(record, default=None):
    """Read the remarks field from a inventory unit record."""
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
