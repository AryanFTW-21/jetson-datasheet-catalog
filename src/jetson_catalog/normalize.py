"""Turn printed values ("12–24 V", "2,700 g", "25GbE") into typed values.

Each parser returns ``(values, note)``. ``values`` holds one entry per target
column (``None`` where nothing could be parsed). ``note`` explains anything
unusual. A note that starts with ``CHECK:`` means the value may be wrong or
lossy, and the pipeline raises it as a QA warning. Other notes, such as unit
conversions, are informational and only go in the Specs sheet.
"""

from __future__ import annotations

import re

# A number not glued to a preceding letter or dot ("M.2", "Gen2" are not numbers).
# "x" is allowed before a number so "100x87" still splits into 100 and 87.
NUM = r"(?<![A-WYZa-wyz.\d])(?:[-+]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|[-+]?\.\d+)"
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

TRUE_WORDS = {"yes", "y", "true", "supported", "available", "included", "standard", "✓"}
FALSE_WORDS = {"no", "n", "false", "none", "not supported", "unsupported", "not available", "✗"}
UNKNOWN_WORDS = {"n/a", "na", "-", "—", "–", "tbd", "tba", "?", ""}
NEGATIVE = re.compile(r"\b(no|not|none|unsupported|without|n/a)\b", re.I)


def check(note: str) -> str:
    return f"CHECK: {note}"


def is_check(note: str) -> bool:
    return "CHECK:" in note


def join(*notes: str) -> str:
    return "; ".join(n for n in notes if n)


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
        return value, check(f"unexpected unit '{unit}' (expected {target}); value kept as printed")
    return round(value * factor, 6), f"converted {unit}→{target}"


def _tidy(v: float) -> float | int:
    return int(v) if float(v).is_integer() else v


def _quantities(raw: str) -> list[tuple[float, str | None]]:
    out = []
    for m in re.finditer(rf"({NUM})\s*(°\s?[CF]\b|[A-Za-z/]+)?", raw):
        out.append((to_float(m.group(1)), _unit((m.group(2) or "").replace(" ", ""))))
    return out


def parse_quantity(raw: str, target: str) -> tuple[list, str]:
    found = _quantities(raw)
    if not found:
        return [None], check(f"no number in '{raw}'")
    value, unit = found[0]
    value, note = convert(value, unit, target)
    if unit is None and target and re.search(r"[A-Za-z]", raw):
        # Text present but no recognised unit after the number: e.g. "M.2 2280 NVMe".
        note = join(note, check(f"no {target} unit next to the number in '{raw}'"))
    if len(found) > 1 and not re.search(r"\(|@|per|each", raw):
        note = join(note, check(f"several numbers in '{raw}'; first kept"))
    return [_tidy(value)], note


def parse_int(raw: str, _target: str = "") -> tuple[list, str]:
    s = raw.strip()
    m = re.fullmatch(r"(\d{1,3}(?:,\d{3})+|\d+)\s*(?:x|×)?\s*(?:ports?|channels?|slots?|lanes?|inputs?)?", s, re.I) \
        or re.match(r"(\d+)\s*(?:x|×)\s", s, re.I)
    if m:
        return [int(m.group(1).replace(",", ""))], ""
    if re.search(r"\d\s*(?:g|m)(?:b|bps|bit)", s, re.I):
        return [None], check(f"'{raw}' looks like a speed, not a count")
    nums = NUM_RE.findall(s)
    if not nums:
        return [None], check(f"no number in '{raw}'")
    v = to_float(nums[0])
    if not v.is_integer():
        return [None], check(f"expected a count, got '{raw}'")
    return [int(v)], check(f"count read from free text '{raw}'")


def parse_range(raw: str, target: str) -> tuple[list, str]:
    """'12–24 V' → [12, 24]; '-25 to +80 °C' → [-25, 80]; 'up to 30 W' → [None, 30];
    '15W / 30W / 50W' (a list of modes) → [15, 50]."""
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
            note = join(note, "range printed high-to-low, reordered")
        return [_tidy(lo), _tidy(hi)], note
    found = _quantities(s)
    if len(found) > 1 and re.search(r"[/,;|]", s):
        vals = [convert(v, u, target)[0] for v, u in found]
        return [_tidy(min(vals)), _tidy(max(vals))], f"list of {len(vals)} values; min and max kept"
    single, note = parse_quantity(raw, target)
    if single[0] is None:
        return [None, None], note
    if re.search(r"\b(up to|max|≤|<=)", raw, re.I):
        return [None, single[0]], join(note, "single 'up to' value stored as max")
    return [single[0], single[0]], join(note, "single value stored as min and max")


def parse_bool(raw: str, _target: str = "") -> tuple[list, str]:
    s = raw.strip().lower()
    if s in UNKNOWN_WORDS:
        return [None], f"'{raw}' read as not stated"
    if s in TRUE_WORDS:
        return [True], ""
    if s in FALSE_WORDS or NEGATIVE.search(s):
        return [False], ""
    if s.startswith("opt"):
        return [None], check(f"'{raw}': optional, not standard")
    # A count or a description ("2x HDMI 2.0") implies the feature exists.
    if NUM_RE.search(s) or len(s) > 3:
        return [True], check(f"'{raw}' read as present")
    return [None], check(f"cannot read '{raw}' as yes/no")


def parse_speed(raw: str, _target: str = "Gbps") -> tuple[list, str]:
    """'1GbE' → 1, '25GbE' → 25, '10/100/1000' → 1, '100 Mbps' → 0.1, '4x 1GbE' → 1."""
    s = re.sub(r"\b\d+\s*[x×]\s*", "", raw)  # drop port multipliers like "4x "
    with_unit = re.findall(r"(\d+(?:\.\d+)?)\s*(G|M)(?:b|bps|bE|bit|igE)", s, re.I)
    if with_unit:
        vals = [float(n) / (1000 if u.upper() == "M" else 1) for n, u in with_unit]
        return [_tidy(max(vals))], ""
    bare = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", s)]
    if bare and "/" in s and max(bare) >= 10:
        return [_tidy(max(bare) / 1000)], "read as Mbps list (e.g. 10/100/1000)"
    return [None], check(f"cannot read speed '{raw}'")


def parse_dims(raw: str, target: str = "mm") -> tuple[list, str]:
    nums = NUM_RE.findall(raw)
    unit_m = re.search(r"(mm|cm|in)\b", raw)
    unit = _unit(unit_m.group(1)) if unit_m else "mm"
    if len(nums) < 2:
        return [None, None, None], check(f"cannot read dimensions '{raw}'")
    vals, note = [], "" if unit_m else "no unit printed; assumed mm"
    for n in nums[:3]:
        v, conv = convert(to_float(n), unit, target)
        note = join(note, conv) if conv and conv not in note else note
        vals.append(_tidy(v))
    while len(vals) < 3:
        vals.append(None)
    if len(nums) > 3:
        note = join(note, check("more than 3 numbers; first 3 kept"))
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


# "7,5 W" or "1,5": a comma followed by 1–2 digits is a decimal comma, not a
# thousands separator. Converting it safely needs the document's locale, so flag it.
DECIMAL_COMMA = re.compile(r"\d,\d{1,2}(?!\d)")


def parse(parser: str, raw: str, unit: str) -> tuple[list, str]:
    values, note = PARSERS[parser](raw, unit)
    if parser != "text" and DECIMAL_COMMA.search(raw):
        note = join(note, check(f"'{raw}' looks like it uses a decimal comma; value may be wrong"))
    return values, note
