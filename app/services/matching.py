"""Matching utilities to shortlist suitable donor profiles for requests."""
from .blood_groups import compatible_donor_groups

def match_request_to_donors(request, donors):
    compatible = set(compatible_donor_groups(request.blood_group))
    matches = []
    for donor in donors:
        if donor.blood_group not in compatible:
            continue
        if not donor.available or not donor.verified or not donor.consent_to_contact:
            continue
        matches.append(donor)
    return matches

def match_quality(donor, request):
    score = 0
    if donor.city.casefold() == request.city.casefold():
        score += 50
    if donor.blood_group == request.blood_group:
        score += 30
    if donor.available:
        score += 10
    if donor.verified:
        score += 10
    return score

def ranked_matches(request, donors):
    return sorted(match_request_to_donors(request, donors),
                  key=lambda donor: match_quality(donor, request), reverse=True)
