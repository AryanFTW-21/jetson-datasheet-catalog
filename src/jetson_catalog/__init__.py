"""Datasheet PDFs → Excel product catalog. Rule-based, no LLM."""

from __future__ import annotations

import argparse
import time
from collections import Counter
from pathlib import Path


def main(argv: list[str] | None = None) -> None:
    from .pipeline import build
    from .writer import write_all

    ap = argparse.ArgumentParser(prog="jetson-catalog", description=__doc__)
    ap.add_argument("--input", type=Path, default=Path("datasheets"), help="folder of datasheet PDFs")
    ap.add_argument("--output", type=Path, default=Path("out/jetson_catalog.xlsx"), help="Excel file to write")
    args = ap.parse_args(argv)

    t0 = time.perf_counter()
    catalog = build(args.input)
    paths = write_all(catalog, args.output, args.input)
    sev = Counter(i.severity for i in catalog.issues)
    cats = Counter(p.get("product_category") for p in catalog.products)
    sourced = [f for f in catalog.facts if f.column not in ("summary", "product_id")]
    unmapped = sum(1 for f in sourced if f.column is None)
    print(f"Read {len(catalog.products)} datasheets → {len(sourced)} sourced values "
          f"({unmapped} unmapped) in {time.perf_counter() - t0:.1f}s")
    print("Products: " + ", ".join(f"{n} {c}" for c, n in cats.most_common()))
    print(f"QA: {sev['error']} errors, {sev['warning']} warnings, {sev['info']} info")
    for name, path in paths.items():
        print(f"  wrote {path}")
