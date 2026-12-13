"""Read a datasheet PDF into a title, a summary and raw spec rows.

Three strategies, tried in order of reliability:

1. ``table``: pdfplumber's ruled-table detection.
2. ``text-layout``: rebuild the table from word positions, using the x position
   of the header words as column boundaries. This works when a table has no
   ruling lines, and it is used to cross-check strategy 1.
3. ``free-text``: ``Label: value`` lines anywhere in the text, for datasheets
   that have no table at all.

No LLM or ML model is involved: the output is fully deterministic.
"""

from __future__ import annotations

import re
from pathlib import Path

import pdfplumber

from .models import Document, RawRow

HEADER_CATEGORY = {"spec type", "category", "section", "group", "type"}
HEADER_ATTRIBUTE = {"attribute", "parameter", "feature", "item", "specification", "spec"}
HEADER_VALUE = {"value", "values", "details", "spec value", "rating"}
SECTION_HEADINGS = {"specifications", "specification", "technical specifications"}


def clean(text: str | None) -> str:
    """Join wrapped lines and normalize whitespace and minus signs."""
    if text is None:
        return ""
    text = text.replace("\u2212", "-").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", text).strip()


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", clean(text).lower()).strip()


# --------------------------------------------------------------------------
# Strategy 1: ruled tables
# --------------------------------------------------------------------------

def _header_map(row: list[str]) -> dict[str, int] | None:
    """Return column indexes if ``row`` looks like a spec-table header."""
    cells = [norm(c) for c in row]
    found: dict[str, int] = {}
    for i, c in enumerate(cells):
        if c in HEADER_CATEGORY and "category" not in found:
            found["category"] = i
        elif c in HEADER_ATTRIBUTE and "attribute" not in found:
            found["attribute"] = i
        elif c in HEADER_VALUE and "value" not in found:
            found["value"] = i
    if "attribute" in found and "value" in found:
        return found
    return None


def _rows_from_tables(pdf: pdfplumber.PDF) -> list[RawRow]:
    rows: list[RawRow] = []
    carry_map: dict[str, int] | None = None  # header seen on a previous page
    for pno, page in enumerate(pdf.pages, start=1):
        for table in page.extract_tables():
            table = [[c if c is not None else "" for c in r] for r in table if r]
            if not table:
                continue
            header = _header_map(table[0])
            if header:
                carry_map, body = header, table[1:]
            elif carry_map and len(table[0]) > max(carry_map.values()):
                body = table  # continuation table without a repeated header
            else:
                continue
            cmap = header or carry_map
            for r in body:
                cat = clean(r[cmap["category"]]) if "category" in cmap else ""
                attr = clean(r[cmap["attribute"]])
                val = clean(r[cmap["value"]])
                if not attr and not val:
                    continue
                if not attr and rows and rows[-1].page == pno:
                    # Wrapped value continued in a new physical row.
                    rows[-1].value = clean(f"{rows[-1].value} {val}")
                    continue
                if not cat and rows and "category" in cmap:
                    cat = rows[-1].spec_type  # category printed once per group
                rows.append(RawRow(cat, attr, val, pno, "table"))
    return rows


# --------------------------------------------------------------------------
# Strategy 2: word positions
# --------------------------------------------------------------------------

def _lines(words: list[dict], tol: float = 2.5) -> list[list[dict]]:
    """Group words into visual lines by their top coordinate."""
    lines: list[list[dict]] = []
    for w in sorted(words, key=lambda w: (round(w["top"]), w["x0"])):
        if lines and abs(lines[-1][0]["top"] - w["top"]) <= tol:
            lines[-1].append(w)
        else:
            lines.append([w])
    return [sorted(line, key=lambda w: w["x0"]) for line in lines]


def _line_text(line: list[dict]) -> str:
    return " ".join(w["text"] for w in line)


_PAGE_FURNITURE = re.compile(r"^(page\s*\d+(\s*(of|/)\s*\d+)?|\d+\s*/\s*\d+)$", re.I)


def _is_furniture(line: list[dict]) -> bool:
    """Page numbers and similar headers/footers that are not spec content."""
    return bool(_PAGE_FURNITURE.match(_line_text(line).strip()))


def _find_header_line(lines: list[list[dict]]) -> tuple[int, dict[str, float]] | None:
    """Find a header line such as 'Spec type  Attribute  Value' or 'Parameter  Value'."""
    for i, line in enumerate(lines):
        texts = [norm(w["text"]) for w in line]
        v = next((j for j, t in enumerate(texts) if t in HEADER_VALUE), None)
        # The attribute column is the closest attribute-like header word left of 'Value'
        # ('Spec type | Attribute | Value' → 'Attribute', not 'Spec').
        a = next((j for j in range(v - 1, -1, -1) if texts[j] in HEADER_ATTRIBUTE), None) if v else None
        if a is not None and v is not None and len(line) <= 6:
            xs = {"attribute": line[a]["x0"], "value": line[v]["x0"]}
            xs["category"] = line[0]["x0"] if line[0]["x0"] < xs["attribute"] - 5 else None
            return i, xs
    return None


def _rows_from_layout(pdf: pdfplumber.PDF, notes: list[str] | None = None) -> list[RawRow]:
    rows: list[RawRow] = []
    carry: dict[str, float] | None = None  # column positions from an earlier page
    for pno, page in enumerate(pdf.pages, start=1):
        lines = _lines(page.extract_words(keep_blank_chars=False))
        hit = _find_header_line(lines)
        if hit:
            start, xs = hit
            carry = xs
        elif carry is not None:
            # Table continues on this page without repeating its header: reuse the
            # previous page's column positions.
            start, xs = -1, carry
            if notes is not None:
                notes.append(f"p.{pno}: no table header; columns carried over from the previous page")
        else:
            continue
        attr_x, val_x = xs["attribute"] - 3, xs["value"] - 3
        for line in lines[start + 1:]:
            if _is_furniture(line):
                continue
            cols = ["", "", ""]
            for w in line:
                idx = 0 if w["x0"] < attr_x else (1 if w["x0"] < val_x else 2)
                if xs["category"] is None and idx == 0:
                    idx = 1
                cols[idx] = f"{cols[idx]} {w['text']}".strip()
            cat, attr, val = cols
            # A wrapped cell continues the previous row: the line has no category and is
            # missing either its attribute or its value. A line with both an attribute
            # and a value but no category is a new row whose category is printed once
            # per group, so it inherits the previous row's category.
            wrapped = not cat and (not attr or not val)
            if wrapped and rows and rows[-1].page == pno:
                rows[-1].attribute = clean(f"{rows[-1].attribute} {attr}")
                rows[-1].value = clean(f"{rows[-1].value} {val}")
                continue
            if attr or val:
                if not cat and rows and xs["category"] is not None:
                    cat = rows[-1].spec_type
                rows.append(RawRow(clean(cat), clean(attr), clean(val), pno, "text-layout"))
    return rows


# --------------------------------------------------------------------------
# Strategy 3: free text "Label: value"
# --------------------------------------------------------------------------

_KV = re.compile(r"^\s*([A-Za-z][A-Za-z0-9 /().,+-]{1,60}?)\s*[:=]\s*(.+?)\s*$")


def _rows_from_free_text(pdf: pdfplumber.PDF) -> list[RawRow]:
    rows: list[RawRow] = []
    for pno, page in enumerate(pdf.pages, start=1):
        for line in (page.extract_text() or "").splitlines():
            m = _KV.match(line)
            if m:
                rows.append(RawRow("", clean(m.group(1)), clean(m.group(2)), pno, "free-text"))
    return rows


# --------------------------------------------------------------------------
# Title and summary
# --------------------------------------------------------------------------

def _title_and_summary(page: pdfplumber.page.Page) -> tuple[str, str]:
    """Title = largest text on page 1; summary = prose between it and the table."""
    words = page.extract_words(extra_attrs=["size"])
    if not words:
        return "", ""
    max_size = max(w["size"] for w in words)
    title_words = [w for w in words if abs(w["size"] - max_size) < 0.5]
    title = clean(" ".join(w["text"] for w in sorted(title_words, key=lambda w: (round(w["top"]), w["x0"]))))
    title_bottom = max(w["bottom"] for w in title_words)

    lines = _lines(words)
    stop = page.height
    for line in lines:
        text = norm(_line_text(line))
        if line[0]["top"] > title_bottom and (text in SECTION_HEADINGS or _find_header_line([line])):
            stop = line[0]["top"]
            break
    summary_lines = [
        _line_text(line) for line in lines
        if line[0]["top"] > title_bottom and line[0]["top"] < stop
        and abs(line[0]["size"] - max_size) >= 0.5
    ]
    return title, clean(" ".join(summary_lines))


# --------------------------------------------------------------------------
# Public API
# --------------------------------------------------------------------------

def _key(r: RawRow) -> tuple:
    return (r.page, norm(r.attribute), norm(r.value))


def read_pdf(path: Path) -> Document:
    notes: list[str] = []
    with pdfplumber.open(path) as pdf:
        title, summary = _title_and_summary(pdf.pages[0])
        table_rows = _rows_from_tables(pdf)
        layout_rows = _rows_from_layout(pdf, notes)

        # Cross-check the two independent strategies.
        a, b = {_key(r) for r in table_rows}, {_key(r) for r in layout_rows}
        if table_rows and layout_rows and a != b:
            only_t, only_l = a - b, b - a
            notes.append(
                f"table vs text-layout disagree: {len(only_t)} rows only in table, "
                f"{len(only_l)} only in layout; e.g. {sorted(only_t)[:2]} / {sorted(only_l)[:2]}"
            )

        # Use the ruled table for each page where it found rows, layout otherwise.
        table_pages = {r.page for r in table_rows}
        rows = table_rows + [r for r in layout_rows if r.page not in table_pages]
        if not rows:
            rows = _rows_from_free_text(pdf)
            notes.append("no spec table found; fell back to free-text 'Label: value' parsing")
        page_count = len(pdf.pages)

    if not title or len(title.split()) > 12:
        fallback = re.sub(r"_datasheet$", "", path.stem, flags=re.I).replace("_", " ")
        notes.append(f"title '{title[:60]}' missing or implausible; used file name '{fallback}'")
        title = fallback
    return Document(
        path=path, title=title, title_page=1, summary=summary, summary_page=1,
        rows=rows, page_count=page_count, reader_notes=notes,
    )
