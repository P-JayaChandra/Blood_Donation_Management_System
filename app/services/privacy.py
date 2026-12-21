"""Privacy and consent helpers for donor and requester information."""
SENSITIVE_FIELDS = {"password", "password_hash", "phone", "email", "address"}

def has_contact_consent(donor) -> bool:
    return bool(donor and donor.consent_to_contact)

def may_display_contact(donor, viewer_is_admin=False) -> bool:
    if viewer_is_admin:
        return True
    return bool(donor and donor.verified and donor.consent_to_contact)

def redact_record(record: dict, allowed_fields=None) -> dict:
    allowed = set(allowed_fields or ())
    return {key: value for key, value in record.items()
            if key in allowed and key not in {"password", "password_hash"}}

def validate_consent(value) -> bool:
    return value in (True, "yes", "on", 1, "1")

def privacy_notice() -> dict:
    return {
        "purpose": "Connecting people seeking blood with consenting volunteer donors.",
        "sharing": "Contact details are shown only after donor consent and verification.",
        "withdrawal": "Donors should be able to withdraw consent through the application.",
        "warning": "Do not publish patient medical details without authorization.",
    }
