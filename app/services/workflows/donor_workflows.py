"""Operational workflows for donor management."""
from datetime import datetime, date

ENTITY_NAME = 'donor'
SUPPORTED_OPERATIONS = ('profile', 'contact', 'eligibility', 'consent', 'availability', 'verification', 'history', 'preference', 'address', 'emergency_contact')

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
    """Validate the donor profile workflow input."""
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
    """Normalize the donor profile workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_profile(record):
    """Create a concise summary for the donor profile workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'profile'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_profile(record, changes):
    """Apply validated changes to the donor profile record."""
    errors = validate_profile(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_profile(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_profile(before, after):
    """Return field-level changes for the donor profile workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_profile(record, actor_role='user'):
    """Check whether a role can use the donor profile workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_contact(record):
    """Validate the donor contact workflow input."""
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
    """Normalize the donor contact workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_contact(record):
    """Create a concise summary for the donor contact workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'contact'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_contact(record, changes):
    """Apply validated changes to the donor contact record."""
    errors = validate_contact(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_contact(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_contact(before, after):
    """Return field-level changes for the donor contact workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_contact(record, actor_role='user'):
    """Check whether a role can use the donor contact workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_eligibility(record):
    """Validate the donor eligibility workflow input."""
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

def normalize_eligibility(record):
    """Normalize the donor eligibility workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_eligibility(record):
    """Create a concise summary for the donor eligibility workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'eligibility'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_eligibility(record, changes):
    """Apply validated changes to the donor eligibility record."""
    errors = validate_eligibility(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_eligibility(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_eligibility(before, after):
    """Return field-level changes for the donor eligibility workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_eligibility(record, actor_role='user'):
    """Check whether a role can use the donor eligibility workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_consent(record):
    """Validate the donor consent workflow input."""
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

def normalize_consent(record):
    """Normalize the donor consent workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_consent(record):
    """Create a concise summary for the donor consent workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'consent'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_consent(record, changes):
    """Apply validated changes to the donor consent record."""
    errors = validate_consent(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_consent(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_consent(before, after):
    """Return field-level changes for the donor consent workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_consent(record, actor_role='user'):
    """Check whether a role can use the donor consent workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_availability(record):
    """Validate the donor availability workflow input."""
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

def normalize_availability(record):
    """Normalize the donor availability workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_availability(record):
    """Create a concise summary for the donor availability workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'availability'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_availability(record, changes):
    """Apply validated changes to the donor availability record."""
    errors = validate_availability(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_availability(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_availability(before, after):
    """Return field-level changes for the donor availability workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_availability(record, actor_role='user'):
    """Check whether a role can use the donor availability workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_verification(record):
    """Validate the donor verification workflow input."""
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

def normalize_verification(record):
    """Normalize the donor verification workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_verification(record):
    """Create a concise summary for the donor verification workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'verification'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_verification(record, changes):
    """Apply validated changes to the donor verification record."""
    errors = validate_verification(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_verification(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_verification(before, after):
    """Return field-level changes for the donor verification workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_verification(record, actor_role='user'):
    """Check whether a role can use the donor verification workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_history(record):
    """Validate the donor history workflow input."""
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

def normalize_history(record):
    """Normalize the donor history workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_history(record):
    """Create a concise summary for the donor history workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'history'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_history(record, changes):
    """Apply validated changes to the donor history record."""
    errors = validate_history(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_history(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_history(before, after):
    """Return field-level changes for the donor history workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_history(record, actor_role='user'):
    """Check whether a role can use the donor history workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_preference(record):
    """Validate the donor preference workflow input."""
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

def normalize_preference(record):
    """Normalize the donor preference workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_preference(record):
    """Create a concise summary for the donor preference workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'preference'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_preference(record, changes):
    """Apply validated changes to the donor preference record."""
    errors = validate_preference(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_preference(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_preference(before, after):
    """Return field-level changes for the donor preference workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_preference(record, actor_role='user'):
    """Check whether a role can use the donor preference workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_address(record):
    """Validate the donor address workflow input."""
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

def normalize_address(record):
    """Normalize the donor address workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_address(record):
    """Create a concise summary for the donor address workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'address'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_address(record, changes):
    """Apply validated changes to the donor address record."""
    errors = validate_address(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_address(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_address(before, after):
    """Return field-level changes for the donor address workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_address(record, actor_role='user'):
    """Check whether a role can use the donor address workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_emergency_contact(record):
    """Validate the donor emergency contact workflow input."""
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

def normalize_emergency_contact(record):
    """Normalize the donor emergency contact workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_emergency_contact(record):
    """Create a concise summary for the donor emergency contact workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'emergency_contact'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_emergency_contact(record, changes):
    """Apply validated changes to the donor emergency contact record."""
    errors = validate_emergency_contact(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_emergency_contact(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_emergency_contact(before, after):
    """Return field-level changes for the donor emergency contact workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_emergency_contact(record, actor_role='user'):
    """Check whether a role can use the donor emergency contact workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}
