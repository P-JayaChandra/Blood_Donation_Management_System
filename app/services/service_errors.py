"""Domain exceptions used by service-layer operations."""
class LifeDropError(Exception):
    """Base class for expected application-domain errors."""

class ValidationError(LifeDropError):
    """Raised when submitted data fails domain validation."""

class PermissionDenied(LifeDropError):
    """Raised when a user lacks permission for an operation."""

class ResourceConflict(LifeDropError):
    """Raised when an operation conflicts with current resource state."""

class NotFound(LifeDropError):
    """Raised when a requested resource cannot be found."""

def error_payload(error):
    return {"success": False, "error": type(error).__name__, "message": str(error)}
