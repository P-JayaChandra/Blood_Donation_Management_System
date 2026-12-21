"""Load and evaluate domain rule catalogues without external dependencies."""
from importlib import import_module
from pathlib import Path
from typing import Any, Iterable

PACKAGE = __name__

def available_catalogues() -> tuple[str, ...]:
    folder = Path(__file__).parent
    return tuple(sorted(path.stem for path in folder.glob("*_rules.py")))

def load_catalogue(name: str) -> tuple[tuple, ...]:
    if not name.endswith("_rules") or "/" in name or "\\" in name:
        raise ValueError("Invalid catalogue name")
    module = import_module(f"{PACKAGE}.{name}")
    rules = getattr(module, "RULES", None)
    if not isinstance(rules, tuple):
        raise TypeError("Catalogue does not expose an immutable RULES tuple")
    return rules

def evaluate_rule(rule: tuple, context: dict[str, Any]) -> dict[str, Any]:
    code, metric, comparator, threshold, severity, action, description = rule
    actual = context.get(metric)
    if actual is None:
        return {"code": code, "matched": False, "reason": "missing_metric"}
    operations = {
        "<": lambda a, b: a < b,
        "<=": lambda a, b: a <= b,
        ">": lambda a, b: a > b,
        ">=": lambda a, b: a >= b,
        "==": lambda a, b: a == b,
    }
    try:
        matched = operations[comparator](float(actual), float(threshold))
    except (TypeError, ValueError):
        return {"code": code, "matched": False, "reason": "invalid_metric"}
    return {"code": code, "matched": bool(matched), "severity": severity,
            "action": action, "description": description}

def evaluate_catalogue(name: str, context: dict[str, Any]) -> list[dict[str, Any]]:
    return [result for rule in load_catalogue(name)
            if (result := evaluate_rule(rule, context))["matched"]]

def catalogue_summary(name: str) -> dict[str, Any]:
    rules = load_catalogue(name)
    severities = {}
    actions = {}
    for rule in rules:
        severities[rule[4]] = severities.get(rule[4], 0) + 1
        actions[rule[5]] = actions.get(rule[5], 0) + 1
    return {"name": name, "rule_count": len(rules),
            "severity_counts": severities, "action_counts": actions}
