"""QA checks on the assembled catalog. Every finding lands in the QA sheet.

Checks, roughly in order of how much they matter on a sales call:

- summary_vs_table  a number in the summary paragraph is not in the table
- cross_datasheet   a system's figure disagrees with its module's datasheet
- dgpu_inflated     a TOPS figure that includes a discrete GPU
- metric_not_comparable  AI performance with no stated precision/sparsity
- missing_key_spec  an important spec is blank for a product it applies to
- range / bounds    min > max, Super < base, values outside physical limits
- contradiction     values in one datasheet that contradict each other
"""

from __future__ import annotations

from .models import Issue
from .schema import COLUMNS, MODULE
from .summary_rules import mentions, optional_mentions

BOUNDS = {
    "ai_tops": (0.1, 5000), "ai_tops_super": (0.1, 5000), "fp4_tflops": (1, 20000),
    "fp32_tflops": (0.05, 200), "fp16_tflops": (0.05, 400),
    "cpu_cores": (1, 128), "cuda_cores": (32, 30000), "tensor_cores": (0, 2000),
    "memory_gb": (0.5, 1024), "memory_bw_gbps": (5, 5000),
    "power_min_w": (1, 1000), "power_max_w": (1, 1000), "max_power_consumption_w": (1, 2000),
    "input_voltage_min_v": (3, 60), "input_voltage_max_v": (3, 60),
    "op_temp_min_c": (-60, 40), "op_temp_max_c": (0, 100),
    "module_ttp_max_c": (40, 125), "module_tj_max_c": (60, 150),
    "weight_g": (10, 50000), "length_mm": (10, 1000), "width_mm": (10, 1000), "height_mm": (5, 1000),
    "usb_ports": (0, 20), "ethernet_ports": (0, 32), "ethernet_max_gbps": (0.01, 400),
}
PAIRS = [
    ("power_min_w", "power_max_w"), ("power_super_min_w", "power_super_max_w"),
    ("input_voltage_min_v", "input_voltage_max_v"), ("op_temp_min_c", "op_temp_max_c"),
]
SUPER = [("ai_tops", "ai_tops_super"), ("fp32_tflops", "fp32_tflops_super"),
         ("memory_bw_gbps", "memory_bw_super_gbps"), ("power_max_w", "power_super_max_w")]
MENTION_COLUMNS = {
    "tops": ["ai_tops", "ai_tops_super"], "fp4": ["fp4_tflops"], "memory": ["memory_gb"],
    "bandwidth": ["memory_bw_gbps", "memory_bw_super_gbps"], "cuda": ["cuda_cores"],
    "tensor": ["tensor_cores"], "cpu": ["cpu_cores"],
}
RANGE_MENTIONS = {
    "power": [("power_min_w", "power_max_w"), ("power_super_min_w", "power_super_max_w")],
    "temp": [("op_temp_min_c", "op_temp_max_c")],
    "voltage": [("input_voltage_min_v", "input_voltage_max_v")],
}
CROSS_DOC = ["ai_tops", "fp32_tflops", "memory_gb", "cuda_cores", "gpu_architecture"]


def _eq(a, b) -> bool:
    try:
        return abs(float(a) - float(b)) < 1e-6
    except (TypeError, ValueError):
        return str(a).lower() == str(b).lower()


def validate(products, links) -> list[Issue]:
    issues: list[Issue] = []
    by_id = {p.product_id: p for p in products}

    for p in products:
        pid, cat = p.product_id, p.get("product_category")

        def cite(col: str) -> str:
            f = p.cells.get(col)
            return f"{f.citation()}: {f.raw_attribute} = {f.raw_value}" if f else ""

        # Bounds
        for col, (lo, hi) in BOUNDS.items():
            v = p.get(col)
            if isinstance(v, (int, float)) and not lo <= v <= hi:
                issues.append(Issue("error", pid, "out_of_bounds",
                                    f"{col} = {v} is outside the plausible range {lo}–{hi}",
                                    column=col, evidence=cite(col)))
        # Range order
        for a, b in PAIRS:
            if p.get(a) is not None and p.get(b) is not None and p.get(a) > p.get(b):
                issues.append(Issue("error", pid, "range_order", f"{a} ({p.get(a)}) > {b} ({p.get(b)})",
                                    column=a, evidence=cite(a)))
        # Super mode should not be lower than base
        for base, sup in SUPER:
            if p.get(base) is not None and p.get(sup) is not None and p.get(sup) < p.get(base):
                issues.append(Issue("warning", pid, "super_below_base",
                                    f"{sup} ({p.get(sup)}) < {base} ({p.get(base)})", column=sup,
                                    evidence=cite(sup)))

        # Summary paragraph vs table
        for m in mentions(p.doc):
            if m.kind in MENTION_COLUMNS:
                table_vals = [p.get(c) for c in MENTION_COLUMNS[m.kind] if p.get(c) is not None]
                if table_vals and not any(_eq(m.values[0], v) for v in table_vals):
                    issues.append(Issue("warning", pid, "summary_vs_table",
                                        f"Summary says '{m.text}', table has "
                                        f"{', '.join(f'{c}={p.get(c)}' for c in MENTION_COLUMNS[m.kind] if p.get(c) is not None)}",
                                        column=MENTION_COLUMNS[m.kind][0], evidence=f"{p.doc.file}, p.1"))
            elif m.kind in RANGE_MENTIONS:
                ranges = [(p.get(a), p.get(b)) for a, b in RANGE_MENTIONS[m.kind]
                          if p.get(a) is not None or p.get(b) is not None]
                if ranges and not any(_eq(m.values[0], lo) and _eq(m.values[1], hi) for lo, hi in ranges):
                    issues.append(Issue("warning", pid, "summary_vs_table",
                                        f"Summary says '{m.text}', table range(s) {ranges}",
                                        column=RANGE_MENTIONS[m.kind][0][0], evidence=f"{p.doc.file}, p.1"))

        # Summary calls a feature optional while the table states it as present
        for column, text in optional_mentions(p.doc):
            if p.get(column) not in (None, False, ""):
                issues.append(Issue("warning", pid, "summary_optional",
                                    f"Summary says '{text}' (optional), but the table lists {column} = "
                                    f"{p.get(column)}; it may not be standard on every unit.",
                                    column=column, evidence=cite(column)))

        # dGPU-inflated TOPS
        if p.get("dgpu_support") is True and p.get("ai_tops"):
            issues.append(Issue("warning", pid, "dgpu_inflated",
                                f"ai_tops = {p.get('ai_tops')} while the summary mentions dGPU support; the figure "
                                f"likely includes a discrete GPU and is not comparable with module-only TOPS.",
                                column="ai_tops", evidence=cite("ai_tops")))

        # Comparability of AI performance
        basis = p.get("ai_perf_basis") or ""
        if p.get("ai_tops") is not None and (not basis or "not stated" in basis):
            what = "precision or sparsity" if not basis else "sparsity"
            issues.append(Issue("info", pid, "metric_not_comparable",
                                f"ai_tops has no stated {what}; compare across products with care.",
                                column="ai_tops", evidence=cite("ai_tops")))
        if p.get("ai_tops") is None and p.get("ai_tops_super") is None:
            alt = [c for c in ("fp4_tflops", "fp16_tflops", "fp32_tflops") if p.get(c) is not None]
            issues.append(Issue("info", pid, "no_tops_figure",
                                f"No TOPS figure; only {', '.join(alt) or 'no AI metric'} available.",
                                column="ai_tops"))

        # Gaps in key specs, category-aware
        for col in COLUMNS:
            if col.key_spec and cat in col.applies_to and p.get(col.key) in (None, ""):
                issues.append(Issue("warning", pid, "missing_key_spec",
                                    f"{col.key} ({col.label}) is blank; it applies to a {cat}.", column=col.key))

        # Contradictions inside one datasheet
        shock, vib = p.get("shock_rating"), p.get("vibration_rating")
        if shock and vib and shock.strip().lower() == vib.strip().lower():
            issues.append(Issue("warning", pid, "contradiction",
                                f"Shock rating is identical to vibration rating ('{shock}'); likely a copy error.",
                                column="shock_rating", evidence=cite("shock_rating")))
        cooling, cond = (p.get("cooling") or "").lower(), (p.get("op_temp_condition") or "").lower()
        if "fanless" in cooling and "fan/" not in cooling and "airflow" in cond:
            issues.append(Issue("warning", pid, "contradiction",
                                f"Cooling is '{p.get('cooling')}' but operating condition says '{p.get('op_temp_condition')}'.",
                                column="op_temp_condition", evidence=cite("op_temp_condition")))
        if cat != MODULE and p.get("form_factor"):
            issues.append(Issue("info", pid, "module_value_on_kit",
                                f"form_factor '{p.get('form_factor')}' describes the module, not the {cat}.",
                                column="form_factor", evidence=cite("form_factor")))
        if (p.get("lifecycle_status") or "").upper() == "EOL":
            issues.append(Issue("info", pid, "eol", "Product is EOL; the agent should not recommend it for new designs.",
                                column="lifecycle_status", evidence=cite("lifecycle_status")))

    # Cross-datasheet: system vs the module datasheet it names exactly
    for link in links:
        if not link["match_type"].startswith(("exact module", "same family")) or not link["linked_module_ids"]:
            continue
        if "," in link["linked_module_ids"]:
            continue
        sys_p, mod_p = by_id[link["product_id"]], by_id[link["linked_module_ids"]]
        cols = CROSS_DOC if link["match_type"] == "exact module" else ["gpu_architecture"]
        for col in cols:
            a, b = sys_p.get(col), mod_p.get(col)
            if a is not None and b is not None and not _eq(a, b):
                basis = sys_p.get("ai_perf_basis") or "not stated"
                extra = f" (system basis: {basis}; module basis: {mod_p.get('ai_perf_basis') or 'not stated'})" if col == "ai_tops" else ""
                issues.append(Issue("warning", sys_p.product_id, "cross_datasheet",
                                    f"{col}: {sys_p.get('product_name')} says {a}, but the "
                                    f"{mod_p.get('product_name')} datasheet says {b}{extra}.",
                                    column=col,
                                    evidence=f"{sys_p.cells[col].citation()} vs {mod_p.cells[col].citation()}"))
        # Max system power above the module's own envelope
        sys_w = sys_p.get("max_power_consumption_w")
        mod_w = mod_p.get("power_super_max_w") or mod_p.get("power_max_w")
        if sys_w and mod_w and sys_w > mod_w:
            issues.append(Issue("info", sys_p.product_id, "system_power_above_module",
                                f"Max system power {sys_w} W > module envelope {mod_w} W; it likely includes "
                                f"PoE/peripherals (PoE budget: {sys_p.get('poe_budget_w') or 'n/a'} W).",
                                column="max_power_consumption_w"))
    return issues
