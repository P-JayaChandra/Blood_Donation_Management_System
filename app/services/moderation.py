"""Moderation decisions for donor profiles and blood requests."""
VALID_REVIEW_ACTIONS = {"approve", "reject", "needs_information"}

def review_donor(donor, action, reviewer_id, note=""):
    if action not in VALID_REVIEW_ACTIONS:
        raise ValueError("Unknown review action.")
    if action == "approve":
        donor.verified = True
    elif action == "reject":
        donor.verified = False
        donor.available = False
    donor.reviewed_by = reviewer_id
    donor.review_note = note.strip()
    return donor

def flag_request(request, reason):
    request.status = "UnderReview"
    request.moderation_note = reason.strip()
    return request

def is_publicly_listable(donor):
    return bool(donor.verified and donor.available and donor.consent_to_contact)
