"""Locale-neutral display helpers; translation dictionaries can be added later."""
MESSAGES = {
    "en": {
        "donor_saved": "Donor profile saved.",
        "request_saved": "Blood request submitted.",
        "login_failed": "Invalid email or password.",
    },
    "te": {
        "donor_saved": "Donor profile save ayyindi.",
        "request_saved": "Blood request submit ayyindi.",
        "login_failed": "Email leda password tappu.",
    },
}

def translate(key, language="en"):
    selected = MESSAGES.get(language, MESSAGES["en"])
    return selected.get(key, MESSAGES["en"].get(key, key))

def supported_languages():
    return tuple(sorted(MESSAGES))
