"""Centralized option lists for forms and filters."""
GENDER_OPTIONS = ("Female", "Male", "Non-binary", "Prefer not to say")
URGENCY_OPTIONS = ("Normal", "Urgent", "Emergency")
REQUEST_STATUS_OPTIONS = ("Open", "InProgress", "Fulfilled", "Closed", "Rejected")
DONOR_STATUS_OPTIONS = ("Available", "Unavailable", "PendingReview", "Verified")

def choices_for(field):
    choices = {"gender": GENDER_OPTIONS, "urgency": URGENCY_OPTIONS,
               "request_status": REQUEST_STATUS_OPTIONS,
               "donor_status": DONOR_STATUS_OPTIONS}
    if field not in choices:
        raise KeyError(f"No choices configured for {field}.")
    return choices[field]

def validate_choice(field, value):
    return value in choices_for(field)
