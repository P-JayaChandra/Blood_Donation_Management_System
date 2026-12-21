"""Composable search filter normalization."""
def normalize_search_term(value, maximum=100):
    return (str(value or "").strip())[:maximum]

def apply_text_filter(query, column, value):
    term = normalize_search_term(value)
    if not term:
        return query
    return query.filter(column.ilike(f"%{term}%"))

def apply_exact_filter(query, column, value):
    term = normalize_search_term(value)
    if not term:
        return query
    return query.filter(column == term)

def sort_key_for_name(item):
    return str(getattr(item, "name", "")).casefold()

def stable_sort(items, key=sort_key_for_name, reverse=False):
    return sorted(items, key=key, reverse=reverse)
