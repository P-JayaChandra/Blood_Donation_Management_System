"""Explicit registry of core service capabilities."""
SERVICE_CAPABILITIES = {
    "donors": ("register", "search", "verify", "update_availability"),
    "requests": ("create", "search", "transition", "close"),
    "appointments": ("schedule", "reschedule", "cancel", "remind"),
    "inventory": ("receive", "issue", "discard", "audit"),
    "reports": ("donor_summary", "request_summary", "monthly_trends"),
    "privacy": ("record_consent", "withdraw_consent", "redact_export"),
}

def capabilities_for(service_name):
    if service_name not in SERVICE_CAPABILITIES:
        return ()
    return SERVICE_CAPABILITIES[service_name]

def all_capabilities():
    return {name: list(actions) for name, actions in SERVICE_CAPABILITIES.items()}

def service_is_supported(service_name):
    return service_name in SERVICE_CAPABILITIES
