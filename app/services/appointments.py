"""Donation camp and appointment scheduling utilities."""
from datetime import datetime, timedelta

def validate_slot(start: datetime, end: datetime):
    if end <= start:
        raise ValueError("Appointment end must be after start.")
    if start < datetime.now():
        raise ValueError("Appointment cannot be scheduled in the past.")
    return True

def overlaps(first_start, first_end, second_start, second_end):
    return first_start < second_end and second_start < first_end

def find_available_slots(slots, booked):
    available = []
    for start, end in slots:
        if any(overlaps(start, end, b_start, b_end) for b_start, b_end in booked):
            continue
        available.append((start, end))
    return available

def reminder_time(appointment_start, hours_before=24):
    if hours_before < 0:
        raise ValueError("Reminder lead time cannot be negative.")
    return appointment_start - timedelta(hours=hours_before)

def cancel_appointment(appointment, reason):
    if appointment.status in {"Completed", "Cancelled"}:
        raise ValueError("Appointment can no longer be cancelled.")
    appointment.status = "Cancelled"
    appointment.cancellation_reason = reason.strip()
    return appointment
