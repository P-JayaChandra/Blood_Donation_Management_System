"""Donor eligibility rules and safe screening workflow helpers.

These rules are operational reminders only. Final donor eligibility must be
determined by qualified blood-bank staff under local medical guidelines.
"""
from datetime import date, timedelta

MIN_DONOR_AGE = 18
MAX_DONOR_AGE = 65
DEFAULT_DONATION_GAP_DAYS = 90

def validate_age(age: int) -> tuple[bool, str]:
    if isinstance(age, bool) or not isinstance(age, int):
        return False, "Age must be a whole number."
    if age < MIN_DONOR_AGE:
        return False, "Donor must be at least 18 years old."
    if age > MAX_DONOR_AGE:
        return False, "Please refer the donor to blood-bank staff for assessment."
    return True, "Age is within the application's registration range."

def days_since_donation(last_date: date, today: date | None = None) -> int:
    today = today or date.today()
    if last_date > today:
        raise ValueError("Last donation date cannot be in the future.")
    return (today - last_date).days

def suggested_next_contact_date(last_date: date, gap_days: int = DEFAULT_DONATION_GAP_DAYS) -> date:
    if gap_days <= 0:
        raise ValueError("Donation interval must be positive.")
    return last_date + timedelta(days=gap_days)

def check_registration_fields(age: int, phone: str, city: str) -> dict:
    valid_age, age_message = validate_age(age)
    errors = []
    if not valid_age:
        errors.append(age_message)
    if not phone or len(phone.strip()) < 7:
        errors.append("A valid contact number is required.")
    if not city or len(city.strip()) < 2:
        errors.append("City must contain at least two characters.")
    return {"valid": not errors, "errors": errors}

def screening_disclaimer() -> str:
    return ("Registration does not establish medical eligibility. A licensed "
            "blood-bank professional must complete the required screening.")
