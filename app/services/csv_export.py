"""CSV export formatting helpers for authorized administrative reports."""
import csv
from io import StringIO

def export_rows(fieldnames, rows):
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return output.getvalue()

def donor_export_rows(donors, include_phone=False):
    result = []
    for donor in donors:
        row = {"name": donor.user.name, "blood_group": donor.blood_group,
               "city": donor.city, "verified": donor.verified,
               "available": donor.available}
        if include_phone and donor.consent_to_contact:
            row["phone"] = donor.phone
        result.append(row)
    return result

def request_export_rows(requests):
    return [{"id": item.id, "blood_group": item.blood_group,
             "city": item.city, "units": item.units, "status": item.status,
             "urgency": item.urgency} for item in requests]
