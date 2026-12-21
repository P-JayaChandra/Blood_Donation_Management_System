"""Operational workflows for hospital management."""
from datetime import datetime, date

ENTITY_NAME = 'hospital'
SUPPORTED_OPERATIONS = ('profile', 'contact', 'license', 'department', 'staff', 'service', 'request', 'agreement', 'status', 'feedback')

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

def validate_profile(record):
    """Validate the hospital profile workflow input."""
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

def normalize_profile(record):
    """Normalize the hospital profile workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_profile(record):
    """Create a concise summary for the hospital profile workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'profile'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_profile(record, changes):
    """Apply validated changes to the hospital profile record."""
    errors = validate_profile(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_profile(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_profile(before, after):
    """Return field-level changes for the hospital profile workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_profile(record, actor_role='user'):
    """Check whether a role can use the hospital profile workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_contact(record):
    """Validate the hospital contact workflow input."""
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

def normalize_contact(record):
    """Normalize the hospital contact workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_contact(record):
    """Create a concise summary for the hospital contact workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'contact'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_contact(record, changes):
    """Apply validated changes to the hospital contact record."""
    errors = validate_contact(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_contact(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_contact(before, after):
    """Return field-level changes for the hospital contact workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_contact(record, actor_role='user'):
    """Check whether a role can use the hospital contact workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_license(record):
    """Validate the hospital license workflow input."""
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

def normalize_license(record):
    """Normalize the hospital license workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_license(record):
    """Create a concise summary for the hospital license workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'license'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_license(record, changes):
    """Apply validated changes to the hospital license record."""
    errors = validate_license(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_license(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_license(before, after):
    """Return field-level changes for the hospital license workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_license(record, actor_role='user'):
    """Check whether a role can use the hospital license workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_department(record):
    """Validate the hospital department workflow input."""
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

def normalize_department(record):
    """Normalize the hospital department workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_department(record):
    """Create a concise summary for the hospital department workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'department'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_department(record, changes):
    """Apply validated changes to the hospital department record."""
    errors = validate_department(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_department(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_department(before, after):
    """Return field-level changes for the hospital department workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_department(record, actor_role='user'):
    """Check whether a role can use the hospital department workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_staff(record):
    """Validate the hospital staff workflow input."""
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

def normalize_staff(record):
    """Normalize the hospital staff workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_staff(record):
    """Create a concise summary for the hospital staff workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'staff'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_staff(record, changes):
    """Apply validated changes to the hospital staff record."""
    errors = validate_staff(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_staff(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_staff(before, after):
    """Return field-level changes for the hospital staff workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_staff(record, actor_role='user'):
    """Check whether a role can use the hospital staff workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_service(record):
    """Validate the hospital service workflow input."""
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

def normalize_service(record):
    """Normalize the hospital service workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_service(record):
    """Create a concise summary for the hospital service workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'service'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_service(record, changes):
    """Apply validated changes to the hospital service record."""
    errors = validate_service(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_service(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_service(before, after):
    """Return field-level changes for the hospital service workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_service(record, actor_role='user'):
    """Check whether a role can use the hospital service workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_request(record):
    """Validate the hospital request workflow input."""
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

def normalize_request(record):
    """Normalize the hospital request workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_request(record):
    """Create a concise summary for the hospital request workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'request'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_request(record, changes):
    """Apply validated changes to the hospital request record."""
    errors = validate_request(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_request(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_request(before, after):
    """Return field-level changes for the hospital request workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_request(record, actor_role='user'):
    """Check whether a role can use the hospital request workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_agreement(record):
    """Validate the hospital agreement workflow input."""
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

def normalize_agreement(record):
    """Normalize the hospital agreement workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_agreement(record):
    """Create a concise summary for the hospital agreement workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'agreement'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_agreement(record, changes):
    """Apply validated changes to the hospital agreement record."""
    errors = validate_agreement(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_agreement(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_agreement(before, after):
    """Return field-level changes for the hospital agreement workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_agreement(record, actor_role='user'):
    """Check whether a role can use the hospital agreement workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_status(record):
    """Validate the hospital status workflow input."""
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

def normalize_status(record):
    """Normalize the hospital status workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_status(record):
    """Create a concise summary for the hospital status workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'status'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_status(record, changes):
    """Apply validated changes to the hospital status record."""
    errors = validate_status(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_status(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_status(before, after):
    """Return field-level changes for the hospital status workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_status(record, actor_role='user'):
    """Check whether a role can use the hospital status workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_feedback(record):
    """Validate the hospital feedback workflow input."""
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
    """Normalize the hospital feedback workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_feedback(record):
    """Create a concise summary for the hospital feedback workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'feedback'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_feedback(record, changes):
    """Apply validated changes to the hospital feedback record."""
    errors = validate_feedback(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_feedback(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_feedback(before, after):
    """Return field-level changes for the hospital feedback workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_feedback(record, actor_role='user'):
    """Check whether a role can use the hospital feedback workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}
