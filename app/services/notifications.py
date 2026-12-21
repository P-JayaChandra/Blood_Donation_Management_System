"""Notification message composition without external API dependencies."""
def donor_match_message(name, blood_group, city):
    return (f"Hello {name}, a blood request matching {blood_group} "
            f"has been posted in {city}. Please respond only if willing and eligible.")

def request_created_message(patient_name, blood_group, request_id):
    return (f"Blood request #{request_id} for {patient_name} ({blood_group}) "
            "has been recorded. Contact the hospital to confirm details.")

def appointment_reminder_message(donor_name, appointment_time):
    return f"Hello {donor_name}, reminder: your donation appointment is {appointment_time}."

def admin_verification_message(donor_name, verified):
    state = "verified" if verified else "needs additional review"
    return f"Your donor profile for {donor_name} is {state}."

def notification_preferences(defaults=None, supplied=None):
    result = {"email": False, "sms": False, "in_app": True}
    result.update(defaults or {})
    result.update(supplied or {})
    return {key: bool(value) for key, value in result.items()}
