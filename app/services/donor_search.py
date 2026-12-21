"""Donor discovery filters, ranking and safe result shaping."""
from .blood_groups import normalize_group

def filter_donors(donors, blood_group=None, city=None, available_only=True):
    selected = []
    group = normalize_group(blood_group) if blood_group else None
    city_term = (city or "").strip().casefold()
    for donor in donors:
        if group and donor.blood_group != group:
            continue
        if city_term and city_term not in donor.city.casefold():
            continue
        if available_only and not donor.available:
            continue
        if not donor.verified or not donor.consent_to_contact:
            continue
        selected.append(donor)
    return selected

def rank_donors(donors, preferred_city=None):
    city = (preferred_city or "").casefold()
    return sorted(donors, key=lambda donor: (
        0 if city and donor.city.casefold() == city else 1,
        donor.city.casefold(),
        donor.user.name.casefold()
    ))

def public_donor_record(donor):
    if not donor.verified or not donor.consent_to_contact:
        raise PermissionError("Donor has not approved public contact sharing.")
    return {
        "name": donor.user.name,
        "blood_group": donor.blood_group,
        "city": donor.city,
        "phone": donor.phone,
        "availability": "Self-reported available" if donor.available else "Unavailable",
    }

def search_summary(donors):
    rows = list(donors)
    return {"matches": len(rows), "cities": sorted({d.city for d in rows}),
            "groups": sorted({d.blood_group for d in rows})}
