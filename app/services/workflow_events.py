"""Small event payload builders for workflow integration."""
def donor_registered(donor_id, user_id):
    return {"type": "donor.registered", "donor_id": donor_id, "user_id": user_id}

def donor_verified(donor_id, admin_id, verified):
    return {"type": "donor.verification_changed", "donor_id": donor_id,
            "admin_id": admin_id, "verified": bool(verified)}

def blood_request_created(request_id, group, city, urgency):
    return {"type": "blood_request.created", "request_id": request_id,
            "blood_group": group, "city": city, "urgency": urgency}

def blood_request_closed(request_id, actor_id):
    return {"type": "blood_request.closed", "request_id": request_id, "actor_id": actor_id}

def event_name(payload):
    return str(payload.get("type", "unknown"))
