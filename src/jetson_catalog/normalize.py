"""Turn printed values ("12–24 V", "2,700 g", "25GbE") into typed values.

Each parser returns ``(values, note)``: ``values`` holds one entry per target
column (``None`` where nothing could be parsed), and ``note`` explains anything
unusual, such as a unit conversion or an unparseable value.
"""

from __future__ import annotations

import re

NUM = r"[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|[-+]?\.\d+"
NUM_RE = re.compile(NUM)
RANGE_RE = re.compile(
    rf"(?P<a>{NUM})\s*(?P<ua>[A-Za-z°/]+)?\s*(?:to|~|–|—|-)\s*(?P<b>{NUM})\s*(?P<ub>[A-Za-z°/]+)?",
    re.I,
)

UNIT_ALIASES = {
    "w": "W", "watt": "W", "watts": "W", "mw": "mW",
    "v": "V", "vdc": "V", "vac": "V",
    "gb": "GB", "gib": "GB", "mb": "MB", "mib": "MB", "tb": "TB",
    "g": "g", "kg": "kg", "lb": "lb", "lbs": "lb",
    "°c": "C", "c": "C", "°f": "F", "f": "F",
    "tops": "TOPS", "tflops": "TFLOPS", "gflops": "GFLOPS",
    "mm": "mm", "cm": "cm", "in": "in",
    "gb/s": "GB/s", "gbps": "Gbps",
}
FACTORS = {
    ("mW", "W"): 1e-3,
    ("MB", "GB"): 1 / 1024,
    ("TB", "GB"): 1024,
    ("kg", "g"): 1000,
    ("lb", "g"): 453.592,
    ("GFLOPS", "TFLOPS"): 1e-3,
    ("cm", "mm"): 10,
    ("in", "mm"): 25.4,
}

TRUE_WORDS = {"yes", "y", "true", "supported", "available", "included", "✓", "x"}
FALSE_WORDS = {"no", "n", "false", "none", "not supported", "n/a", "-", "—", "✗"}


def to_float(token: str) -> float:
    return float(token.replace(",", ""))


def _unit(token: str | None) -> str | None:
    if not token:
        return None
    return UNIT_ALIASES.get(token.strip().lower())


def convert(value: float, unit: str | None, target: str) -> tuple[float, str]:
    """Convert ``value`` from ``unit`` to ``target``; note any conversion."""
    if not unit or not target or unit == target:
        return value, ""
    if unit == "F" and target == "C":
        return round((value - 32) * 5 / 9, 2), "converted °F→°C"
    factor = FACTORS.get((unit, target))
    if factor is None:
        return value, f"unexpected unit '{unit}' (expected {target}); value kept as printed"
    return round(value * factor, 6), f"converted {unit}→{target}"


def _tidy(v: float) -> float | int:
    return int(v) if float(v).is_integer() else v


def parse_quantity(raw: str, target: str) -> tuple[list, str]:
    m = re.search(rf"({NUM})\s*(°\s?[CF]|[A-Za-z/]+)?", raw)
    if not m:
        return [None], f"no number in '{raw}'"
    value = to_float(m.group(1))
    value, note = convert(value, _unit((m.group(2) or "").replace(" ", "")), target)
    return [_tidy(value)], note


def parse_int(raw: str, _target: str = "") -> tuple[list, str]:
    m = NUM_RE.search(raw)
    if not m:
        return [None], f"no number in '{raw}'"
    v = to_float(m.group(0))
    if not v.is_integer():
        return [v], f"expected an integer, got '{raw}'"
    return [int(v)], ""


def parse_range(raw: str, target: str) -> tuple[list, str]:
    """'12–24 V' → [12, 24]; '-25 to +80 °C' → [-25, 80]; '30 W' → [None, 30]."""
    s = raw
    m = RANGE_RE.search(s)
    if m:
        unit = _unit(m.group("ub")) or _unit(m.group("ua"))
        if unit is None:
            tail = s[m.end():].strip().split(" ")[0] if s[m.end():].strip() else ""
            unit = _unit(tail)
        a, note_a = convert(to_float(m.group("a")), unit, target)
        b, note_b = convert(to_float(m.group("b")), unit, target)
        lo, hi = sorted((a, b))
        note = note_a or note_b
        if (a, b) != (lo, hi):
            note = (note + "; " if note else "") + "range printed high-to-low, reordered"
        return [_tidy(lo), _tidy(hi)], note
    single, note = parse_quantity(raw, target)
    if single[0] is None:
        return [None, None], note
    upto = re.search(r"\b(up to|max|≤|<=)\b", raw, re.I)
    if upto:
        return [None, single[0]], (note + "; " if note else "") + "single 'up to' value stored as max"
    return [single[0], single[0]], (note + "; " if note else "") + "single value stored as min and max"


def parse_bool(raw: str, _target: str = "") -> tuple[list, str]:
    s = raw.strip().lower()
    if s in TRUE_WORDS or s.startswith("yes"):
        return [True], ""
    if s in FALSE_WORDS or s.startswith("no "):
        return [False], ""
    if s.startswith("opt"):
        return [None], f"'{raw}': optional, not standard"
    # A count or a description ("2x HDMI 2.0") implies the feature exists.
    if NUM_RE.search(s) or len(s) > 3:
        return [True], f"'{raw}' read as present"
    return [None], f"cannot read '{raw}' as yes/no"


def parse_speed(raw: str, _target: str = "Gbps") -> tuple[list, str]:
    """'1GbE' → 1, '25GbE' → 25, '10/100/1000' → 1, '100Mbps' → 0.1."""
    s = raw.replace(" ", "")
    best: float | None = None
    for num, unit in re.findall(r"(\d+(?:\.\d+)?)(G|M)?(?:b|bps|bE|bit)?", s, re.I):
        v = float(num)
        if unit.upper() == "M" or (not unit and v >= 10 and "/" in s):
            v = v / 1000
        best = v if best is None else max(best, v)
    if best is None:
        return [None], f"cannot read speed '{raw}'"
    return [_tidy(best)], ""


def parse_dims(raw: str, target: str = "mm") -> tuple[list, str]:
    nums = NUM_RE.findall(raw)
    unit_m = re.search(r"(mm|cm|in)\b", raw)
    unit = _unit(unit_m.group(1)) if unit_m else "mm"
    if len(nums) < 2:
        return [None, None, None], f"cannot read dimensions '{raw}'"
    vals, note = [], ""
    for n in nums[:3]:
        v, note = convert(to_float(n), unit, target)
        vals.append(_tidy(v))
    while len(vals) < 3:
        vals.append(None)
    if len(nums) > 3:
        note = (note + "; " if note else "") + "more than 3 numbers; first 3 kept"
    return vals, note


def parse_text(raw: str, _target: str = "") -> tuple[list, str]:
    return [raw.strip() or None], ""


PARSERS = {
    "quantity": parse_quantity,
    "int": parse_int,
    "range": parse_range,
    "bool": parse_bool,
    "speed": parse_speed,
    "dims": parse_dims,
    "text": parse_text,
}


def parse(parser: str, raw: str, unit: str) -> tuple[list, str]:
    return PARSERS[parser](raw, unit)
