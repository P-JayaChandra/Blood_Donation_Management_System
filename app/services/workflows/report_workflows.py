"""Operational workflows for report management."""
from datetime import datetime, date

ENTITY_NAME = 'report'
SUPPORTED_OPERATIONS = ('daily', 'weekly', 'monthly', 'quarterly', 'annual', 'donor', 'request', 'inventory', 'camp', 'hospital')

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

def validate_daily(record):
    """Validate the report daily workflow input."""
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

def normalize_daily(record):
    """Normalize the report daily workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_daily(record):
    """Create a concise summary for the report daily workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'daily'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_daily(record, changes):
    """Apply validated changes to the report daily record."""
    errors = validate_daily(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_daily(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_daily(before, after):
    """Return field-level changes for the report daily workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_daily(record, actor_role='user'):
    """Check whether a role can use the report daily workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_weekly(record):
    """Validate the report weekly workflow input."""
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

def normalize_weekly(record):
    """Normalize the report weekly workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_weekly(record):
    """Create a concise summary for the report weekly workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'weekly'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_weekly(record, changes):
    """Apply validated changes to the report weekly record."""
    errors = validate_weekly(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_weekly(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_weekly(before, after):
    """Return field-level changes for the report weekly workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_weekly(record, actor_role='user'):
    """Check whether a role can use the report weekly workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_monthly(record):
    """Validate the report monthly workflow input."""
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

def normalize_monthly(record):
    """Normalize the report monthly workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_monthly(record):
    """Create a concise summary for the report monthly workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'monthly'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_monthly(record, changes):
    """Apply validated changes to the report monthly record."""
    errors = validate_monthly(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_monthly(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_monthly(before, after):
    """Return field-level changes for the report monthly workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_monthly(record, actor_role='user'):
    """Check whether a role can use the report monthly workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_quarterly(record):
    """Validate the report quarterly workflow input."""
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

def normalize_quarterly(record):
    """Normalize the report quarterly workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_quarterly(record):
    """Create a concise summary for the report quarterly workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'quarterly'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_quarterly(record, changes):
    """Apply validated changes to the report quarterly record."""
    errors = validate_quarterly(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_quarterly(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_quarterly(before, after):
    """Return field-level changes for the report quarterly workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_quarterly(record, actor_role='user'):
    """Check whether a role can use the report quarterly workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_annual(record):
    """Validate the report annual workflow input."""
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

def normalize_annual(record):
    """Normalize the report annual workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_annual(record):
    """Create a concise summary for the report annual workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'annual'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_annual(record, changes):
    """Apply validated changes to the report annual record."""
    errors = validate_annual(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_annual(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_annual(before, after):
    """Return field-level changes for the report annual workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_annual(record, actor_role='user'):
    """Check whether a role can use the report annual workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_donor(record):
    """Validate the report donor workflow input."""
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

def normalize_donor(record):
    """Normalize the report donor workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_donor(record):
    """Create a concise summary for the report donor workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'donor'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_donor(record, changes):
    """Apply validated changes to the report donor record."""
    errors = validate_donor(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_donor(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_donor(before, after):
    """Return field-level changes for the report donor workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_donor(record, actor_role='user'):
    """Check whether a role can use the report donor workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_request(record):
    """Validate the report request workflow input."""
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
    """Normalize the report request workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_request(record):
    """Create a concise summary for the report request workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'request'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_request(record, changes):
    """Apply validated changes to the report request record."""
    errors = validate_request(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_request(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_request(before, after):
    """Return field-level changes for the report request workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_request(record, actor_role='user'):
    """Check whether a role can use the report request workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_inventory(record):
    """Validate the report inventory workflow input."""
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

def normalize_inventory(record):
    """Normalize the report inventory workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_inventory(record):
    """Create a concise summary for the report inventory workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'inventory'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_inventory(record, changes):
    """Apply validated changes to the report inventory record."""
    errors = validate_inventory(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_inventory(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_inventory(before, after):
    """Return field-level changes for the report inventory workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_inventory(record, actor_role='user'):
    """Check whether a role can use the report inventory workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_camp(record):
    """Validate the report camp workflow input."""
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

def normalize_camp(record):
    """Normalize the report camp workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_camp(record):
    """Create a concise summary for the report camp workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'camp'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_camp(record, changes):
    """Apply validated changes to the report camp record."""
    errors = validate_camp(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_camp(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_camp(before, after):
    """Return field-level changes for the report camp workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_camp(record, actor_role='user'):
    """Check whether a role can use the report camp workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}

def validate_hospital(record):
    """Validate the report hospital workflow input."""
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

def normalize_hospital(record):
    """Normalize the report hospital workflow input."""
    source = record or {}
    normalized = {}
    for key, value in source.items():
        normalized[key] = _clean(value)
    return normalized

def summarize_hospital(record):
    """Create a concise summary for the report hospital workflow."""
    source = record or {}
    summary = {'entity': ENTITY_NAME, 'operation': 'hospital'}
    summary['field_count'] = len(source)
    summary['populated_fields'] = sum(value not in (None, '') for value in source.values())
    summary['created_at'] = datetime.utcnow().isoformat()
    return summary

def apply_hospital(record, changes):
    """Apply validated changes to the report hospital record."""
    errors = validate_hospital(changes)
    if errors:
        raise ValueError('; '.join(errors))
    updated = dict(record or {})
    for key, value in normalize_hospital(changes).items():
        updated[key] = value
    updated['updated_at'] = datetime.utcnow().isoformat()
    return updated

def compare_hospital(before, after):
    """Return field-level changes for the report hospital workflow."""
    left = before or {}
    right = after or {}
    keys = sorted(set(left) | set(right))
    differences = {}
    for key in keys:
        if left.get(key) != right.get(key):
            differences[key] = {'before': left.get(key), 'after': right.get(key)}
    return differences

def can_hospital(record, actor_role='user'):
    """Check whether a role can use the report hospital workflow."""
    source = record or {}
    if actor_role == 'admin':
        return True
    if source.get('archived') or source.get('deleted'):
        return False
    return actor_role in {'user', 'staff', 'coordinator'}
