"""Operational workflows for camp management."""
from datetime import datetime, date

ENTITY_NAME = 'camp'
SUPPORTED_OPERATIONS = ('registration', 'venue', 'capacity', 'schedule', 'coordinator', 'checkin', 'attendance', 'closure', 'feedback', 'certificate')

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

def validate_registration(record):
    """Validate the camp registration workflow input."""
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

def normalize_registration(record):
    """Normalize the camp registration workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_registration(record):
    """Create a concise summary for the camp registration workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'registration'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_registration(record, changes):
    """Apply validated changes to the camp registration record."""
    errors = validate_registration(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_registration(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_registration(before, after):
    """Return field-level changes for the camp registration workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_registration(record, actor_role='user'):
    """Check whether a role can use the camp registration workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_venue(record):
    """Validate the camp venue workflow input."""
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

def normalize_venue(record):
    """Normalize the camp venue workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_venue(record):
    """Create a concise summary for the camp venue workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'venue'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_venue(record, changes):
    """Apply validated changes to the camp venue record."""
    errors = validate_venue(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_venue(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_venue(before, after):
    """Return field-level changes for the camp venue workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_venue(record, actor_role='user'):
    """Check whether a role can use the camp venue workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_capacity(record):
    """Validate the camp capacity workflow input."""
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

def normalize_capacity(record):
    """Normalize the camp capacity workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_capacity(record):
    """Create a concise summary for the camp capacity workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'capacity'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_capacity(record, changes):
    """Apply validated changes to the camp capacity record."""
    errors = validate_capacity(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_capacity(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_capacity(before, after):
    """Return field-level changes for the camp capacity workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_capacity(record, actor_role='user'):
    """Check whether a role can use the camp capacity workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_schedule(record):
    """Validate the camp schedule workflow input."""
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

def normalize_schedule(record):
    """Normalize the camp schedule workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_schedule(record):
    """Create a concise summary for the camp schedule workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'schedule'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_schedule(record, changes):
    """Apply validated changes to the camp schedule record."""
    errors = validate_schedule(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_schedule(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_schedule(before, after):
    """Return field-level changes for the camp schedule workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_schedule(record, actor_role='user'):
    """Check whether a role can use the camp schedule workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_coordinator(record):
    """Validate the camp coordinator workflow input."""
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

def normalize_coordinator(record):
    """Normalize the camp coordinator workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_coordinator(record):
    """Create a concise summary for the camp coordinator workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'coordinator'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_coordinator(record, changes):
    """Apply validated changes to the camp coordinator record."""
    errors = validate_coordinator(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_coordinator(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_coordinator(before, after):
    """Return field-level changes for the camp coordinator workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_coordinator(record, actor_role='user'):
    """Check whether a role can use the camp coordinator workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_checkin(record):
    """Validate the camp checkin workflow input."""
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
    """Normalize the camp checkin workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_checkin(record):
    """Create a concise summary for the camp checkin workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'checkin'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_checkin(record, changes):
    """Apply validated changes to the camp checkin record."""
    errors = validate_checkin(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_checkin(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_checkin(before, after):
    """Return field-level changes for the camp checkin workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_checkin(record, actor_role='user'):
    """Check whether a role can use the camp checkin workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_attendance(record):
    """Validate the camp attendance workflow input."""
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

def normalize_attendance(record):
    """Normalize the camp attendance workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_attendance(record):
    """Create a concise summary for the camp attendance workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'attendance'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_attendance(record, changes):
    """Apply validated changes to the camp attendance record."""
    errors = validate_attendance(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_attendance(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_attendance(before, after):
    """Return field-level changes for the camp attendance workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_attendance(record, actor_role='user'):
    """Check whether a role can use the camp attendance workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_closure(record):
    """Validate the camp closure workflow input."""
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

def normalize_closure(record):
    """Normalize the camp closure workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_closure(record):
    """Create a concise summary for the camp closure workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'closure'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_closure(record, changes):
    """Apply validated changes to the camp closure record."""
    errors = validate_closure(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_closure(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_closure(before, after):
    """Return field-level changes for the camp closure workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_closure(record, actor_role='user'):
    """Check whether a role can use the camp closure workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_feedback(record):
    """Validate the camp feedback workflow input."""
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

def normalize_feedback(record):
    """Normalize the camp feedback workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_feedback(record):
    """Create a concise summary for the camp feedback workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'feedback'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_feedback(record, changes):
    """Apply validated changes to the camp feedback record."""
    errors = validate_feedback(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_feedback(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_feedback(before, after):
    """Return field-level changes for the camp feedback workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_feedback(record, actor_role='user'):
    """Check whether a role can use the camp feedback workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_certificate(record):
    """Validate the camp certificate workflow input."""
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

def normalize_certificate(record):
    """Normalize the camp certificate workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_certificate(record):
    """Create a concise summary for the camp certificate workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'certificate'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_certificate(record, changes):
    """Apply validated changes to the camp certificate record."""
    errors = validate_certificate(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_certificate(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_certificate(before, after):
    """Return field-level changes for the camp certificate workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_certificate(record, actor_role='user'):
    """Check whether a role can use the camp certificate workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}
