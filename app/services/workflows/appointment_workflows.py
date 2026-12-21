"""Operational workflows for appointment management."""
from datetime import datetime, date

ENTITY_NAME = 'appointment'
SUPPORTED_OPERATIONS = ('booking', 'slot', 'reschedule', 'cancellation', 'checkin', 'screening', 'completion', 'reminder', 'followup', 'rating')

def _clean(value):
    if isinstance(value, str):
        return value.strip()
    return value

def _require(record, fields):
    missing = []
    for field in fields:
        value = record.get(field)
        if value is None or value == '':
            missing.append(field)
    return missing

def _snapshot(record, fields):
    return {field: record.get(field) for field in fields}

def validate_booking(record):
    """Validate the appointment booking workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_booking(record):
    """Normalize the appointment booking workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_booking(record):
    """Create a concise summary for the appointment booking workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'booking'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_booking(record, changes):
    """Apply validated changes to the appointment booking record."""
    errors = validate_booking(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_booking(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_booking(before, after):
    """Return field-level changes for the appointment booking workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_booking(record, actor_role='user'):
    """Check whether a role can use the appointment booking workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_slot(record):
    """Validate the appointment slot workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_slot(record):
    """Normalize the appointment slot workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_slot(record):
    """Create a concise summary for the appointment slot workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'slot'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_slot(record, changes):
    """Apply validated changes to the appointment slot record."""
    errors = validate_slot(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_slot(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_slot(before, after):
    """Return field-level changes for the appointment slot workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_slot(record, actor_role='user'):
    """Check whether a role can use the appointment slot workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_reschedule(record):
    """Validate the appointment reschedule workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_reschedule(record):
    """Normalize the appointment reschedule workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_reschedule(record):
    """Create a concise summary for the appointment reschedule workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'reschedule'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_reschedule(record, changes):
    """Apply validated changes to the appointment reschedule record."""
    errors = validate_reschedule(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_reschedule(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_reschedule(before, after):
    """Return field-level changes for the appointment reschedule workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_reschedule(record, actor_role='user'):
    """Check whether a role can use the appointment reschedule workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_cancellation(record):
    """Validate the appointment cancellation workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_cancellation(record):
    """Normalize the appointment cancellation workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_cancellation(record):
    """Create a concise summary for the appointment cancellation workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'cancellation'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_cancellation(record, changes):
    """Apply validated changes to the appointment cancellation record."""
    errors = validate_cancellation(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_cancellation(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_cancellation(before, after):
    """Return field-level changes for the appointment cancellation workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_cancellation(record, actor_role='user'):
    """Check whether a role can use the appointment cancellation workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_checkin(record):
    """Validate the appointment checkin workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_checkin(record):
    """Normalize the appointment checkin workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_checkin(record):
    """Create a concise summary for the appointment checkin workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'checkin'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_checkin(record, changes):
    """Apply validated changes to the appointment checkin record."""
    errors = validate_checkin(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_checkin(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_checkin(before, after):
    """Return field-level changes for the appointment checkin workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_checkin(record, actor_role='user'):
    """Check whether a role can use the appointment checkin workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_screening(record):
    """Validate the appointment screening workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_screening(record):
    """Normalize the appointment screening workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_screening(record):
    """Create a concise summary for the appointment screening workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'screening'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_screening(record, changes):
    """Apply validated changes to the appointment screening record."""
    errors = validate_screening(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_screening(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_screening(before, after):
    """Return field-level changes for the appointment screening workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_screening(record, actor_role='user'):
    """Check whether a role can use the appointment screening workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_completion(record):
    """Validate the appointment completion workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_completion(record):
    """Normalize the appointment completion workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_completion(record):
    """Create a concise summary for the appointment completion workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'completion'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_completion(record, changes):
    """Apply validated changes to the appointment completion record."""
    errors = validate_completion(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_completion(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_completion(before, after):
    """Return field-level changes for the appointment completion workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_completion(record, actor_role='user'):
    """Check whether a role can use the appointment completion workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_reminder(record):
    """Validate the appointment reminder workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_reminder(record):
    """Normalize the appointment reminder workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_reminder(record):
    """Create a concise summary for the appointment reminder workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'reminder'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_reminder(record, changes):
    """Apply validated changes to the appointment reminder record."""
    errors = validate_reminder(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_reminder(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_reminder(before, after):
    """Return field-level changes for the appointment reminder workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_reminder(record, actor_role='user'):
    """Check whether a role can use the appointment reminder workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_followup(record):
    """Validate the appointment followup workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_followup(record):
    """Normalize the appointment followup workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_followup(record):
    """Create a concise summary for the appointment followup workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'followup'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_followup(record, changes):
    """Apply validated changes to the appointment followup record."""
    errors = validate_followup(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_followup(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_followup(before, after):
    """Return field-level changes for the appointment followup workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_followup(record, actor_role='user'):
    """Check whether a role can use the appointment followup workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_rating(record):
    """Validate the appointment rating workflow input."""
    source = record or {}
    errors = []
    if not isinstance(source, dict):
        return ['Input must be an object.']
    if not source:
        errors.append('At least one field is required.')
    for key, value in source.items():
        if isinstance(value, str) and len(value) > 2000:
            errors.append(f'{key} exceeds the maximum length.')
    return errors

def normalize_rating(record):
    """Normalize the appointment rating workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_rating(record):
    """Create a concise summary for the appointment rating workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'rating'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_rating(record, changes):
    """Apply validated changes to the appointment rating record."""
    errors = validate_rating(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_rating(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_rating(before, after):
    """Return field-level changes for the appointment rating workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_rating(record, actor_role='user'):
    """Check whether a role can use the appointment rating workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}
