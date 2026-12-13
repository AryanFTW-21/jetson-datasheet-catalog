"""Write the catalog workbook (plus CSV/JSON copies for agents)."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import zipfile
from datetime import datetime
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from .pipeline import Catalog
from .schema import CATEGORIES, COLUMNS, RULES

GROUP_FILL = {
    "Identity": "DCE6F1", "Performance": "E2EFDA", "Compute": "FFF2CC", "Memory": "FCE4D6",
    "Power": "E4DFEC", "Thermal": "F8CBAD", "I/O": "DDEBF7", "Connectivity": "D9E1F2",
    "Storage": "EDEDED", "Mechanical": "E2F0D9", "Compliance & software": "FFF9E5",
    "Commercial": "E8F5E9", "Provenance": "EDEDED",
}
NA_FILL = PatternFill("solid", fgColor="F3F3F3")      # spec does not apply to this category
GAP_FILL = PatternFill("solid", fgColor="FFF4CC")     # key spec applies but is blank
DERIVED_FONT = Font(italic=True, color="1F4E79")
SUMMARY_FONT = Font(color="7F6000")
HEAD_FONT = Font(bold=True, color="1A1A1A")
THIN = Side(style="thin", color="BFBFBF")
SEVERITY_FILL = {"error": "F8CBAD", "warning": "FFE699", "info": "DDEBF7"}


def _fill(hex_: str) -> PatternFill:
    return PatternFill("solid", fgColor=hex_)


def _header(ws, row: int, values: list[str], fill: str = "D9D9D9") -> None:
    for i, v in enumerate(values, start=1):
        c = ws.cell(row=row, column=i, value=v)
        c.font, c.fill = HEAD_FONT, _fill(fill)
        c.alignment = Alignment(vertical="center", wrap_text=True)
        c.border = Border(bottom=THIN)


def _autosize(ws, min_w: int = 8, max_w: int = 60, start_row: int = 1) -> None:
    widths: dict[int, int] = {}
    for row in ws.iter_rows(min_row=start_row):
        for c in row:
            if c.value is not None:
                widths[c.column] = max(widths.get(c.column, 0), min(len(str(c.value)), max_w))
    for col, w in widths.items():
        ws.column_dimensions[get_column_letter(col)].width = max(min_w, w + 2)


def _cell_value(v):
    """Values are written as their real type: numbers as numbers, yes/no as TRUE/FALSE."""
    return v


def _fingerprint(cat: Catalog) -> str:
    h = hashlib.sha256()
    for p in sorted(cat.products, key=lambda p: p.doc.file):
        h.update(p.doc.file.encode())
        h.update(p.doc.path.read_bytes())
    return h.hexdigest()[:16]


# --------------------------------------------------------------------------

def _about(wb: Workbook, cat: Catalog, input_dir: Path) -> None:
    ws = wb.active
    ws.title = "About"
    counts = Counter(p.get("product_category") for p in cat.products)
    sev = Counter(i.severity for i in cat.issues)
    sourced = [f for f in cat.facts if f.column not in ("summary", "product_id")]
    unmapped = sum(1 for f in sourced if f.column is None)
    lines = [
        ("NVIDIA Marketplace: Jetson & partner product catalog", None),
        ("Input fingerprint", "SHA-256 of the input PDFs: " + _fingerprint(cat) +
         " (same inputs → byte-identical catalog)"),
        ("Source", f"{len(cat.products)} datasheet PDFs in '{input_dir.name}/'"),
        ("Products", ", ".join(f"{counts[c]} {c}" for c in CATEGORIES if counts[c])),
        ("Values extracted", f"{len(sourced)} values, each with datasheet + page ({unmapped} unmapped attributes)"),
        ("QA findings", f"{sev['error']} errors, {sev['warning']} warnings, {sev['info']} info"),
        ("Extraction", "Rule-based: pdfplumber tables + word-layout cross-check + summary regex. No LLM."),
        ("", None),
        ("Sheet", "What it is"),
        ("Catalog", "One row per product; typed values with units in the column name. Filter/compare here. "
                    "Hover any cell for its source datasheet, page and the raw printed text."),
        ("Specs", "Long format: one row per extracted value, with datasheet, page, raw text, method and "
                  "confidence. Use it to cite sources, and for specs that have no Catalog column."),
        ("Compatibility", "Which module each kit/system runs, linked to that module's own row."),
        ("Dictionary", "Every Catalog column: meaning, unit, which product categories it applies to, coverage."),
        ("QA", "Everything the checks flagged: conflicts between datasheets, summary vs table, gaps, caveats."),
        ("", None),
        ("Legend", "Cell style in the Catalog sheet"),
        ("Grey cell", "Spec does not apply to this product category (e.g. USB ports on a module)."),
        ("Yellow cell", "Key spec applies but the datasheet does not state it (unknown, not 'No')."),
        ("Blue italic", "Derived or inherited value: computed from other cells, or taken from the module's own datasheet (the comment cites which)."),
        ("Brown text", "Taken from the summary paragraph rather than the spec table."),
        ("Blank", "Not stated in the datasheet. Never means 'No'."),
    ]
    for r, (a, b) in enumerate(lines, start=1):
        ws.cell(row=r, column=1, value=a)
        if b is not None:
            ws.cell(row=r, column=2, value=b)
    ws["A1"].font = Font(bold=True, size=14)
    row_of = {a: r for r, (a, _) in enumerate(lines, start=1) if a}
    for label in ("Sheet", "Legend"):
        ws.cell(row=row_of[label], column=1).font = HEAD_FONT
        ws.cell(row=row_of[label], column=2).font = HEAD_FONT
    ws.cell(row=row_of["Grey cell"], column=1).fill = NA_FILL
    ws.cell(row=row_of["Yellow cell"], column=1).fill = GAP_FILL
    ws.cell(row=row_of["Blue italic"], column=1).font = DERIVED_FONT
    ws.cell(row=row_of["Brown text"], column=1).font = SUMMARY_FONT
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 120
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")


def _catalog(wb: Workbook, cat: Catalog) -> None:
    ws = wb.create_sheet("Catalog")
    # Row 1: group bands. Row 2: column keys (units in the key). Data from row 3.
    start = 1
    for i, col in enumerate(COLUMNS + [None], start=1):
        if col is None or (i > 1 and col.group != COLUMNS[i - 2].group):
            prev = COLUMNS[i - 2]
            ws.merge_cells(start_row=1, start_column=start, end_row=1, end_column=i - 1)
            c = ws.cell(row=1, column=start, value=prev.group)
            c.font, c.fill = HEAD_FONT, _fill(GROUP_FILL[prev.group])
            c.alignment = Alignment(horizontal="center")
            start = i
    for i, col in enumerate(COLUMNS, start=1):
        c = ws.cell(row=2, column=i, value=col.key)
        c.font, c.fill = HEAD_FONT, _fill(GROUP_FILL[col.group])
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = Border(bottom=THIN)
        c.comment = Comment(f"{col.label}" + (f" [{col.unit}]" if col.unit else "") +
                            (f"\n{col.description}" if col.description else ""), "catalog")

    order = {c: i for i, c in enumerate(CATEGORIES)}
    products = sorted(cat.products, key=lambda p: (order.get(p.get("product_category"), 9),
                                                   p.get("manufacturer") or "", -(p.get("ai_tops_peak") or 0)))
    for r, p in enumerate(products, start=3):
        pcat = p.get("product_category")
        for i, col in enumerate(COLUMNS, start=1):
            fact = p.cells.get(col.key)
            cell = ws.cell(row=r, column=i, value=_cell_value(fact.value) if fact else None)
            if fact is None:
                if pcat not in col.applies_to:
                    cell.fill = NA_FILL
                elif col.key_spec:
                    cell.fill = GAP_FILL
                continue
            if col.dtype == "float":
                cell.number_format = "#,##0.###"
            elif col.dtype == "int":
                cell.number_format = "#,##0"
            if fact.method in ("derived", "inherited"):
                cell.font = DERIVED_FONT
            elif fact.method == "summary" and col.key != "summary":
                cell.font = SUMMARY_FONT
            if col.key not in ("product_id", "source_file", "source_pages", "summary"):
                text = (f"Source: {fact.citation()}\nPrinted: {fact.raw_attribute} = {fact.raw_value}\n"
                        f"Method: {fact.method} ({fact.confidence})" + (f"\nNote: {fact.note}" if fact.note else ""))
                cm = Comment(text[:600], "pipeline")
                cm.width, cm.height = 320, 110
                cell.comment = cm
    ws.freeze_panes = "C3"
    ws.auto_filter.ref = f"A2:{get_column_letter(len(COLUMNS))}{len(products) + 2}"
    _autosize(ws, max_w=28, start_row=2)
    ws.column_dimensions[get_column_letter([c.key for c in COLUMNS].index("summary") + 1)].width = 60
    ws.row_dimensions[2].height = 30


SPEC_HEADERS = ["product_id", "product_name", "catalog_column", "value", "unit", "spec_type",
                "printed_attribute", "printed_value", "source_file", "page", "method", "confidence", "note"]


def _spec_rows(cat: Catalog) -> list[list]:
    names = {p.product_id: p.get("product_name") for p in cat.products}
    rows = []
    for f in cat.facts:
        if f.column in ("summary", "product_id"):
            continue
        rows.append([f.product_id, names.get(f.product_id), f.column or "(unmapped)", _cell_value(f.value),
                     f.unit, f.spec_type, f.raw_attribute, f.raw_value, f.file, f.pages, f.method,
                     f.confidence, f.note])
    return rows


def _specs(wb: Workbook, cat: Catalog) -> None:
    ws = wb.create_sheet("Specs")
    _header(ws, 1, SPEC_HEADERS)
    for r, row in enumerate(_spec_rows(cat), start=2):
        for i, v in enumerate(row, start=1):
            ws.cell(row=r, column=i, value=v)
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(SPEC_HEADERS))}{ws.max_row}"
    _autosize(ws, max_w=45)


LINK_HEADERS = ["product_id", "product_name", "product_category", "compute_module_stated", "module_family",
                "linked_module_ids", "linked_module_names", "match_type", "evidence"]


def _compat(wb: Workbook, cat: Catalog) -> None:
    ws = wb.create_sheet("Compatibility")
    _header(ws, 1, LINK_HEADERS)
    for r, link in enumerate(cat.links, start=2):
        for i, k in enumerate(LINK_HEADERS, start=1):
            ws.cell(row=r, column=i, value=link[k])
    ws.freeze_panes = "B2"
    _autosize(ws, max_w=50)


def _dictionary(wb: Workbook, cat: Catalog) -> list[list]:
    ws = wb.create_sheet("Dictionary")
    headers = ["column", "label", "group", "type", "unit", "applies_to", "filled", "applicable_products",
               "coverage", "source", "description"]
    _header(ws, 1, headers)
    aliases: dict[str, list[str]] = {}
    for rule in RULES:
        for c in rule.columns:
            aliases.setdefault(c, []).append(rule.aliases[0])
    rows = []
    for col in COLUMNS:
        applicable = [p for p in cat.products if p.get("product_category") in col.applies_to]
        filled = sum(1 for p in applicable if p.get(col.key) not in (None, ""))
        methods = Counter(p.cells[col.key].method for p in cat.products if col.key in p.cells)
        source = (f"table: {' / '.join(aliases[col.key])}" if col.key in aliases else "")
        extra = ", ".join(m for m in methods if m not in ("table", "text-layout"))
        source = "; ".join(x for x in (source, extra) if x)
        cov = f"{filled}/{len(applicable)}" if applicable else "n/a"
        rows.append([col.key, col.label, col.group, col.dtype, col.unit,
                     "all" if col.applies_to == CATEGORIES else ", ".join(col.applies_to),
                     filled, len(applicable), cov, source, col.description])
    for r, row in enumerate(rows, start=2):
        for i, v in enumerate(row, start=1):
            ws.cell(row=r, column=i, value=v)
        ws.cell(row=r, column=1).fill = _fill(GROUP_FILL[row[2]])
    ws.freeze_panes = "B2"
    _autosize(ws, max_w=70)
    return rows


QA_HEADERS = ["severity", "check", "product_id", "product_name", "column", "message", "evidence"]


def _qa_rows(cat: Catalog) -> list[list]:
    names = {p.product_id: p.get("product_name") for p in cat.products}
    order = {"error": 0, "warning": 1, "info": 2}
    issues = sorted(cat.issues, key=lambda i: (order[i.severity], i.check, i.product_id))
    return [[i.severity, i.check, i.product_id, names.get(i.product_id), i.column, i.message, i.evidence]
            for i in issues]


def _qa(wb: Workbook, cat: Catalog) -> None:
    ws = wb.create_sheet("QA")
    _header(ws, 1, QA_HEADERS)
    for r, row in enumerate(_qa_rows(cat), start=2):
        for i, v in enumerate(row, start=1):
            ws.cell(row=r, column=i, value=v)
        ws.cell(row=r, column=1).fill = _fill(SEVERITY_FILL[row[0]])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:G{ws.max_row}"
    _autosize(ws, max_w=90)


# --------------------------------------------------------------------------

def _normalize_zip(path: Path) -> None:
    with zipfile.ZipFile(path) as zin:
        items = [(i.filename, zin.read(i.filename)) for i in zin.infolist()]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for name, data in items:
            if name == "docProps/core.xml":  # openpyxl stamps 'modified' with the current time
                data = re.sub(rb"(<dcterms:modified[^>]*>)[^<]*", rb"\g<1>2026-01-01T00:00:00Z", data)
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(info, data)


def catalog_records(cat: Catalog) -> list[dict]:
    return [{c.key: p.get(c.key) for c in COLUMNS} for p in cat.products]


def write_all(cat: Catalog, xlsx_path: Path, input_dir: Path) -> dict[str, Path]:
    xlsx_path.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    _about(wb, cat, input_dir)
    _catalog(wb, cat)
    _specs(wb, cat)
    _compat(wb, cat)
    _dictionary(wb, cat)
    _qa(wb, cat)
    # Pin metadata and zip timestamps so the same PDFs give a byte-identical file.
    wb.properties.creator = "jetson-catalog"
    wb.properties.created = wb.properties.modified = datetime(2026, 1, 1)
    wb.save(xlsx_path)
    _normalize_zip(xlsx_path)

    out = xlsx_path.parent
    paths = {"xlsx": xlsx_path}
    records = catalog_records(cat)
    with open(out / "catalog.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=[c.key for c in COLUMNS])
        w.writeheader()
        w.writerows([{k: _cell_value(v) for k, v in r.items()} for r in records])
    paths["catalog_csv"] = out / "catalog.csv"
    for name, headers, rows in (("specs.csv", SPEC_HEADERS, _spec_rows(cat)),
                                ("qa.csv", QA_HEADERS, _qa_rows(cat))):
        with open(out / name, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(headers)
            w.writerows(rows)
        paths[name] = out / name
    with open(out / "catalog.json", "w") as fh:
        json.dump({"products": records, "compatibility": cat.links}, fh, indent=2, default=str)
    paths["json"] = out / "catalog.json"
    return paths
