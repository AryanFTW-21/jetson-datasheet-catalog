"""Rules for the summary paragraph above each spec table.

The paragraph has facts the table lacks (price, part number, lifecycle,
dGPU support), so a few narrow regexes pull them out. These facts are tagged
``method="summary"`` (medium confidence) and only fill gaps: a table value
always wins.

The same paragraph also repeats many table values, which gives a free cross-check:
``mentions()`` returns the quantities it states so ``validate`` can flag any
the table contradicts.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .models import Document, Fact
from .normalize import NUM, convert, to_float


@dataclass
class Mention:
    kind: str  # tops | fp4 | memory | bandwidth | cuda | tensor | cpu | power | temp | voltage
    values: tuple[float, ...]
    text: str


def _fact(doc: Document, column: str, value, raw: str, note: str = "") -> Fact:
    return Fact(
        product_id=doc.product_id, column=column, value=value, file=doc.file,
        pages=str(doc.summary_page), method="summary", raw_attribute="(summary text)",
        raw_value=raw, note=note,
    )


def summary_facts(doc: Document) -> list[Fact]:
    s = doc.summary
    out: list[Fact] = []

    if m := re.search(r"\$\s?(\d[\d,]*(?:\.\d+)?)", s):
        out.append(_fact(doc, "price_usd", to_float(m.group(1)), m.group(0)))

    if m := re.search(r"P/N\s*([0-9A-Z][0-9A-Z-]{6,}[0-9A-Z])", s):
        others = re.findall(r"P/N\s*([0-9A-Z][0-9A-Z-]{6,}[0-9A-Z])", s)[1:]
        note = f"summary also mentions P/N {', '.join(others)} (another product)" if others else ""
        out.append(_fact(doc, "part_number", m.group(1), m.group(0), note))

    if m := re.search(r"(\d+)-year lifecycle\s*\(until\s+(\d{4})\)|until\s+(\d{4})", s):
        year = int(m.group(2) or m.group(3))
        out.append(_fact(doc, "lifecycle_until_year", year, m.group(0)))

    if m := re.search(rf"({NUM})\s*(GFLOPS|TFLOPS)\s*FP16", s):
        unit = "GFLOPS" if m.group(2).upper() == "GFLOPS" else "TFLOPS"
        v, note = convert(to_float(m.group(1)), unit, "TFLOPS")
        out.append(_fact(doc, "fp16_tflops", v, m.group(0), note))

    if m := re.search(r"\bno dGPU support\b[^;,.]*", s, re.I):
        out.append(_fact(doc, "dgpu_support", False, m.group(0)))
    elif m := re.search(r"\bdGPU support\b", s, re.I):
        out.append(_fact(doc, "dgpu_support", True, m.group(0)))

    if m := re.search(r"(optional\s+)?functional safety", s, re.I):
        out.append(_fact(doc, "functional_safety", "Optional" if m.group(1) else "Yes", m.group(0)))

    if m := re.search(r"built on the ((?:Jetson|IGX)\s[\w ]+?) module", s):
        out.append(_fact(doc, "compute_module", m.group(1), m.group(0)))

    if m := re.search(r"up to (\d+(?:\.\d+)?)\s?W\b(\s+without dGPU|\s+with dGPU)?", s, re.I):
        qual = (m.group(2) or "").strip()
        out.append(_fact(doc, "power_max_w", to_float(m.group(1)), m.group(0),
                         f"summary only; {qual}" if qual else "summary only"))
    return out


_PERF = re.compile(rf"({NUM})\s+(INT8|FP4|FP8|FP16)\s+(TOPS|TFLOPS)(?:\s*\(([^)]*)\))?", re.I)


def perf_basis_mentions(doc: Document) -> list[tuple[float, str, str]]:
    """'275 INT8 TOPS (sparse)' → (275, 'INT8 TOPS (sparse)', raw)."""
    out = []
    for m in _PERF.finditer(doc.summary):
        qual = (m.group(4) or "").lower()
        sparsity = "sparse" if "sparse" in qual else ("dense" if "dense" in qual else "sparsity not stated")
        basis = f"{m.group(2).upper()} {m.group(3).upper()} ({sparsity})"
        out.append((to_float(m.group(1)), basis, m.group(0)))
    return out


OPTIONAL_FEATURES = {"poe": "poe", "wi-fi": "wifi_bt", "wifi": "wifi_bt", "5g": "cellular", "lte": "cellular",
                     "can": "can_bus", "nvme": "storage_gb"}


def optional_mentions(doc: Document) -> list[tuple[str, str]]:
    """'(PoE opt)', 'optional Wi-Fi' → [('poe', 'PoE opt')]: features the summary calls optional."""
    out = []
    for m in re.finditer(r"\b(PoE|Wi-?Fi|5G|LTE|CAN|NVMe)\s+(?:opt|optional)\b|\boptional\s+(PoE|Wi-?Fi|5G|LTE|CAN|NVMe)\b",
                         doc.summary, re.I):
        word = (m.group(1) or m.group(2)).lower()
        out.append((OPTIONAL_FEATURES[word], m.group(0)))
    return out


def mentions(doc: Document) -> list[Mention]:
    s = doc.summary
    out: list[Mention] = []

    def add(kind: str, pattern: str, n: int = 1, flags: int = 0):
        for m in re.finditer(pattern, s, flags):
            vals = tuple(to_float(m.group(i)) for i in range(1, n + 1))
            out.append(Mention(kind, vals, m.group(0)))

    add("tops", rf"({NUM})\s+(?:INT8\s+)?TOPS\b")
    add("tops", rf"\(({NUM})\s+TOPS\b")
    add("fp4", rf"({NUM})\s+FP4\s+TFLOPS")
    add("memory", rf"(\d+)\s?GB\s+(?:LPDDR\w*|memory)")
    add("bandwidth", rf"({NUM})\s?GB/s")
    add("cuda", r"(\d+)(?:-core)?\s+(?:Blackwell\s+GPU|CUDA)")
    add("tensor", r"(\d+)\s+Tensor")
    add("power", rf"({NUM})\s*[–-]\s*({NUM})\s?W\b", 2)
    add("temp", rf"([-+]?\d+)\s*(?:to|~)\s*\+?([-+]?\d+)\s*°?\s?C\b", 2)
    add("voltage", rf"({NUM})\s*[–-]\s*({NUM})\s?V(?:DC)?\b", 2)

    # CPU cores: "8-core Cortex", "dual-Denver + 4-core" (dual = 2).
    cores = [int(x) for x in re.findall(r"(\d+)-core\s+(?:Cortex|Carmel|Neoverse)", s)]
    cores += [2 for _ in re.findall(r"\bdual-(?:Denver|core)", s, re.I)]
    if cores:
        out.append(Mention("cpu", (float(sum(cores)),), "CPU cores in summary"))

    # De-duplicate (two TOPS patterns can hit the same text).
    seen, uniq = set(), []
    for mention in out:
        key = (mention.kind, mention.values)
        if key not in seen:
            seen.add(key)
            uniq.append(mention)
    return uniq
