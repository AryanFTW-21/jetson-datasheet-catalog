"""Score the pipeline against independently labelled ground truth.

``tests/ground_truth.json`` (52 fields) and ``tests/ground_truth_extra.json``
(39 more: booleans, I/O counts, text fields, summary-only flags) were labelled directly from the PDFs by a separate AI
session that never saw this code, reading them with PyMuPDF rather than
pdfplumber, and spot-checked against the PDFs.
Every field is scored for every product, including fields that should be
blank, so the score penalizes invented values as well as missed ones.

Values the pipeline *inherits* or *derives* (e.g. a system's GPU architecture
taken from its module's datasheet) are not printed on that PDF, so the
labeller marks them null. They are reported as "enrichment" and not scored
as errors.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from .pipeline import build


def _norm_str(v) -> str:
    return re.sub(r"\s+", " ", str(v)).strip().lower()


def _equal(pred, truth) -> bool:
    if isinstance(truth, bool) or isinstance(pred, bool):
        return pred == truth
    if isinstance(truth, (int, float)):
        try:
            return abs(float(pred) - float(truth)) <= max(1e-6, abs(truth) * 1e-6)
        except (TypeError, ValueError):
            return False
    return _norm_str(pred) == _norm_str(truth)


def load_truth(truth_path: Path) -> dict:
    """Load ground_truth.json plus any ground_truth_*.json labelled later."""
    truth = json.loads(truth_path.read_text())
    for extra in sorted(truth_path.parent.glob(truth_path.stem + "_*.json")):
        for pid, fields in json.loads(extra.read_text()).items():
            truth.setdefault(pid, {}).update(fields)
    return truth


def evaluate(input_dir: Path, truth_path: Path) -> dict:
    truth = load_truth(truth_path)
    catalog = build(input_dir)
    products = {p.product_id: p for p in catalog.products}
    outcome = Counter()
    per_field: dict[str, Counter] = defaultdict(Counter)
    errors, enrichment = [], []

    for pid, fields in truth.items():
        p = products.get(pid)
        if p is None:
            errors.append((pid, "*", "product missing from catalog", None))
            outcome["missed"] += len(fields)
            continue
        for field, expected in fields.items():
            fact = p.cells.get(field)
            got = None if fact is None else fact.value
            if expected is None and got is None:
                kind = "correct_blank"
            elif expected is None and fact.method in ("inherited", "derived"):
                kind = "enrichment"
                enrichment.append((pid, field, got, fact.raw_attribute))
            elif expected is None:
                kind = "invented"
            elif got is None:
                kind = "missed"
            elif _equal(got, expected):
                kind = "correct"
            else:
                kind = "wrong"
            outcome[kind] += 1
            per_field[field][kind] += 1
            if kind in ("invented", "missed", "wrong"):
                errors.append((pid, field, f"expected {expected!r}, got {got!r}",
                               fact.citation() if fact else ""))

    scored = sum(v for k, v in outcome.items() if k != "enrichment")
    right = outcome["correct"] + outcome["correct_blank"]
    stated = outcome["correct"] + outcome["missed"] + outcome["wrong"]
    return {
        "products": len(truth),
        "fields_per_product": len(next(iter(truth.values()))),
        "scored_cells": scored,
        "accuracy": right / scored if scored else 0.0,
        "value_recall": outcome["correct"] / stated if stated else 0.0,
        "value_precision": outcome["correct"] / (outcome["correct"] + outcome["wrong"] + outcome["invented"])
        if (outcome["correct"] + outcome["wrong"] + outcome["invented"]) else 0.0,
        "outcome": dict(outcome),
        "per_field": {k: dict(v) for k, v in sorted(per_field.items())},
        "errors": errors,
        "enrichment": enrichment,
    }


def report_markdown(r: dict) -> str:
    o = r["outcome"]
    lines = [
        "# Extraction accuracy vs. independently labelled ground truth",
        "",
        f"- Products: **{r['products']}**, fields per product: **{r['fields_per_product']}**, "
        f"scored cells: **{r['scored_cells']}**",
        f"- **Cell accuracy: {r['accuracy']:.1%}** (value correct, or correctly left blank)",
        f"- Value recall: {r['value_recall']:.1%} (stated values the pipeline found and got right)",
        f"- Value precision: {r['value_precision']:.1%} (values the pipeline wrote that are right)",
        f"- Outcomes: {o.get('correct', 0)} correct, {o.get('correct_blank', 0)} correctly blank, "
        f"{o.get('wrong', 0)} wrong, {o.get('missed', 0)} missed, {o.get('invented', 0)} invented, "
        f"{o.get('enrichment', 0)} enrichment (inherited/derived, not scored)",
        "",
        "## Errors",
        "",
    ]
    if r["errors"]:
        lines += ["| product | field | detail | source |", "|---|---|---|---|"]
        lines += [f"| {a} | {b} | {c} | {d or ''} |" for a, b, c, d in r["errors"]]
    else:
        lines.append("None.")
    lines += ["", "## Enrichment (not printed on that datasheet; filled from a linked datasheet)", ""]
    lines += [f"- {pid}: `{field}` = {val!r} ({src})" for pid, field, val, src in r["enrichment"]] or ["None."]
    lines += ["", "## Per field", "", "| field | correct | correct blank | wrong | missed | invented |",
              "|---|---|---|---|---|---|"]
    for f, c in r["per_field"].items():
        lines.append(f"| {f} | {c.get('correct', 0)} | {c.get('correct_blank', 0)} | {c.get('wrong', 0)} | "
                     f"{c.get('missed', 0)} | {c.get('invented', 0)} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="jetson-catalog-eval")
    ap.add_argument("--input", type=Path, default=Path("datasheets"))
    ap.add_argument("--truth", type=Path, default=Path("tests/ground_truth.json"))
    ap.add_argument("--report", type=Path, default=Path("out/eval_report.md"))
    args = ap.parse_args(argv)
    r = evaluate(args.input, args.truth)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(report_markdown(r))
    print(f"Cell accuracy {r['accuracy']:.1%} on {r['scored_cells']} cells "
          f"({r['outcome']}) → {args.report}")
    for e in r["errors"][:40]:
        print("  ", *e)
