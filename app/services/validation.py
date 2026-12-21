"""Reusable input validation for application forms."""
import re

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_PATTERN = re.compile(r"^[0-9+()\-\s]{7,20}$")

def clean_text(value, max_length=150):
    text = str(value or "").strip()
    if len(text) > max_length:
        raise ValueError(f"Text cannot exceed {max_length} characters.")
    return text

def validate_email(value):
    email = clean_text(value, 150).lower()
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Enter a valid email address.")
    return email

def validate_phone(value):
    phone = clean_text(value, 20)
    if not PHONE_PATTERN.fullmatch(phone):
        raise ValueError("Enter a valid phone number.")
    return phone

def validate_positive_integer(value, field_name="Value", maximum=100):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} must be a whole number.")
    if not 1 <= number <= maximum:
        raise ValueError(f"{field_name} must be between 1 and {maximum}.")
    return number

def validate_city(value):
    city = clean_text(value, 100)
    if len(city) < 2:
        raise ValueError("City name is too short.")
    return city
