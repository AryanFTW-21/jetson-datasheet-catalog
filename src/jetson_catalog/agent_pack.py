"""Export the catalog as a knowledge file an LLM agent can read.

This runs *after* the ingestion pipeline and is not part of it. It only
reformats the catalog (no LLM). Most chat UIs read Markdown more reliably than
.xlsx, so each product becomes a card, with a citation on every value.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from .pipeline import build
from .schema import CATEGORIES, COLUMNS

SKIP = {"product_id", "product_name", "summary", "source_file", "source_pages", "caveats"}
KEY_TABLE = [
    ("product_name", "Product"), ("manufacturer", "Maker"), ("product_category", "Category"),
    ("module_family", "Module family"), ("gpu_architecture", "GPU arch"), ("lifecycle_status", "Lifecycle"),
    ("ai_tops", "TOPS"), ("ai_tops_super", "TOPS Super"), ("ai_perf_basis", "TOPS basis"),
    ("fp4_tflops", "FP4 TFLOPS"), ("fp32_tflops", "FP32 TFLOPS"), ("memory_gb", "Mem GB"),
    ("power_min_w", "Pmin W"), ("power_max_w", "Pmax W"), ("power_super_max_w", "Pmax Super W"),
    ("input_voltage_min_v", "Vin min"), ("input_voltage_max_v", "Vin max"),
    ("op_temp_min_c", "Tmin °C"), ("op_temp_max_c", "Tmax °C"),
]


def _fmt(v) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "Yes" if v else "No"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def render(catalog) -> str:
    order = {c: i for i, c in enumerate(CATEGORIES)}
    products = sorted(catalog.products, key=lambda p: (order[p.get("product_category")],
                                                       -(p.get("ai_tops_peak") or 0)))
    out = [
        "# NVIDIA Marketplace product catalog (agent knowledge file)",
        "",
        f"{len(products)} products, extracted from {len(products)} manufacturer datasheets by a rule-based "
        "pipeline (no LLM). Every value below carries its source as [file, page].",
        "A value that is not listed is NOT STATED in the datasheet. It does not mean 'No'.",
        "",
        "## Reading rules",
        "- `ai_tops` figures use different bases (INT8 sparse vs dense, FP4 for Thor). Always say which basis "
        "you are comparing, and say when it is not stated.",
        "- Module rows give module thermal limits (TTP/junction). System rows give ambient operating "
        "temperature. Never answer an ambient-temperature question from a junction limit.",
        "- `[derived]` values are computed from other values; `[summary]` values come from the datasheet's "
        "summary paragraph rather than its spec table; `[inherited]` values come from the module's own datasheet.",
        "",
        "## Overview table (key specs; see product cards for sources)",
        "",
        "| " + " | ".join(h for _, h in KEY_TABLE) + " |",
        "|" + "---|" * len(KEY_TABLE),
    ]
    for p in products:
        out.append("| " + " | ".join(_fmt(p.get(k)) for k, _ in KEY_TABLE) + " |")

    out += ["", "## Which module each system or kit runs", "",
            "| System / kit | Stated module | Linked module datasheet(s) | Match |", "|---|---|---|---|"]
    for link in catalog.links:
        out.append(f"| {link['product_name']} | {link['compute_module_stated'] or '(not stated)'} | "
                   f"{link['linked_module_names'] or '(none in catalog)'} | {link['match_type']} |")

    out += ["", "## Product cards", ""]
    for p in products:
        out.append(f"### {p.get('product_name')}  ({p.get('product_category')}, {p.get('manufacturer')})")
        out.append(f"Source datasheet: `{p.doc.file}` (pages {p.get('source_pages')})")
        if p.get("summary"):
            out.append(f"Datasheet summary: \"{p.get('summary')}\" [{p.doc.file}, p.1]")
        if p.get("caveats"):
            out.append(f"**Caveats (mention these when quoting this product):** {p.get('caveats')}")
        group = None
        for col in COLUMNS:
            if col.key in SKIP or p.get(col.key) is None:
                continue
            if col.group != group:
                group = col.group
                out.append(f"- *{group}*")
            f = p.cells[col.key]
            unit = f" {col.unit}" if col.unit else ""
            tag = f" [{f.method}]" if f.method in ("derived", "summary", "inherited", "filename") else ""
            out.append(f"  - {col.label}: **{_fmt(f.value)}{unit}** [{f.file}, p.{f.pages}]{tag}")
        unmapped = [f for f in catalog.facts if f.product_id == p.product_id and f.column is None]
        for f in unmapped:
            out.append(f"  - {f.raw_attribute}: **{f.raw_value}** [{f.file}, p.{f.pages}]")
        out.append("")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="jetson-catalog-agent-pack")
    ap.add_argument("--input", type=Path, default=Path("datasheets"))
    ap.add_argument("--output", type=Path, default=Path("agent/knowledge.md"))
    args = ap.parse_args(argv)
    text = render(build(args.input))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(f"wrote {args.output} ({len(text):,} chars)")
