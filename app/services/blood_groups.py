"""Blood group constants and compatibility lookup helpers."""
BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")

# Red-cell compatibility reference for search assistance, not transfusion advice.
RED_CELL_DONOR_GROUPS = {
    "A+": ("A+", "A-", "O+", "O-"),
    "A-": ("A-", "O-"),
    "B+": ("B+", "B-", "O+", "O-"),
    "B-": ("B-", "O-"),
    "AB+": BLOOD_GROUPS,
    "AB-": ("AB-", "A-", "B-", "O-"),
    "O+": ("O+", "O-"),
    "O-": ("O-",),
}

def normalize_group(value: str) -> str:
    group = (value or "").strip().upper().replace(" ", "")
    if group not in BLOOD_GROUPS:
        raise ValueError("Unsupported blood group.")
    return group

def compatible_donor_groups(recipient_group: str) -> tuple[str, ...]:
    return RED_CELL_DONOR_GROUPS[normalize_group(recipient_group)]

def is_group_compatible(donor_group: str, recipient_group: str) -> bool:
    donor = normalize_group(donor_group)
    recipient = normalize_group(recipient_group)
    return donor in RED_CELL_DONOR_GROUPS[recipient]

def group_counts(records) -> dict:
    counts = {group: 0 for group in BLOOD_GROUPS}
    for record in records:
        group = normalize_group(record.blood_group)
        counts[group] += 1
    return counts

def rare_group_priority(group: str) -> int:
    priorities = {"AB-": 8, "B-": 7, "A-": 6, "O-": 5,
                  "AB+": 4, "B+": 3, "A+": 2, "O+": 1}
    return priorities[normalize_group(group)]
