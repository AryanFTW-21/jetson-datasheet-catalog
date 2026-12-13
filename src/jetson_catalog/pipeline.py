"""Orchestrate the run: PDFs → facts → one catalog row per product.

Stages, all deterministic (no LLM):

1. ``reader.read_pdf``        title, summary, raw spec rows (+ page numbers)
2. ``extract_facts``          map rows to catalog columns and normalize values
3. ``summary_rules``          fill gaps the table leaves, from summary prose
4. ``assemble``               pick one value per cell; record conflicts
5. ``enrich``                 category, platform, derived metrics, module links
6. ``validate``               QA checks (see validate.py)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .models import Document, Fact, Issue
from .normalize import parse
from .reader import read_pdf
from .schema import (BOARDKIT, COLUMN_BY_KEY, DEVKIT, MODULE, SYSTEM, rule_for)
from .summary_rules import perf_basis_mentions, summary_facts


@dataclass
class Product:
    product_id: str
    doc: Document
    cells: dict[str, Fact] = field(default_factory=dict)

    def get(self, column: str):
        fact = self.cells.get(column)
        return None if fact is None else fact.value


@dataclass
class Catalog:
    products: list[Product]
    facts: list[Fact]  # every value found, including unmapped ones
    issues: list[Issue]
    links: list[dict]


# --------------------------------------------------------------------------
# Stage 2: table rows → facts
# --------------------------------------------------------------------------

def extract_facts(doc: Document) -> tuple[list[Fact], list[Issue]]:
    facts: list[Fact] = []
    issues: list[Issue] = []
    pid = doc.product_id
    facts.append(Fact(pid, "product_id", pid, doc.file, "1", "filename", raw_attribute="(file name)",
                      raw_value=doc.file))
    facts.append(Fact(pid, "product_name", doc.title, doc.file, str(doc.title_page), "title",
                      raw_attribute="(title)", raw_value=doc.title))
    if doc.summary:
        facts.append(Fact(pid, "summary", doc.summary, doc.file, str(doc.summary_page), "summary",
                          raw_attribute="(summary text)", raw_value=doc.summary))

    for row in doc.rows:
        rule = rule_for(row.attribute)
        if rule is None:
            facts.append(Fact(pid, None, row.value, doc.file, str(row.page), row.method,
                              raw_attribute=row.attribute, raw_value=row.value, spec_type=row.spec_type))
            issues.append(Issue("info", pid, "unmapped_attribute",
                                f"Attribute '{row.attribute}' has no catalog column; kept in Specs sheet only.",
                                evidence=f"{doc.file}, p.{row.page}: {row.attribute} = {row.value}"))
            continue
        values, note = parse(rule.parser, row.value, rule.unit)
        for column, value in zip(rule.columns, values):
            if value is None:
                continue
            col = COLUMN_BY_KEY[column]
            facts.append(Fact(pid, column, value, doc.file, str(row.page), row.method,
                              raw_attribute=row.attribute, raw_value=row.value,
                              spec_type=row.spec_type, unit=col.unit, note=note))
        if note and ("unexpected" in note or "cannot" in note or "no number" in note):
            issues.append(Issue("warning", pid, "parse_problem", note, column=",".join(rule.columns),
                                evidence=f"{doc.file}, p.{row.page}: {row.attribute} = {row.value}"))
    for n in doc.reader_notes:
        issues.append(Issue("warning", pid, "reader", n, evidence=doc.file))
    return facts, issues


# --------------------------------------------------------------------------
# Stage 4: one value per cell
# --------------------------------------------------------------------------

def _same(a, b) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(float(a) - float(b)) < 1e-6
    return str(a).strip().lower() == str(b).strip().lower()


def assemble(pid: str, doc: Document, facts: list[Fact]) -> tuple[Product, list[Issue]]:
    product = Product(pid, doc)
    issues: list[Issue] = []
    for fact in sorted((f for f in facts if f.column), key=lambda f: f.priority):
        current = product.cells.get(fact.column)
        if current is None:
            product.cells[fact.column] = fact
        elif not _same(current.value, fact.value) and fact.method != "summary":
            issues.append(Issue("warning", pid, "conflicting_values",
                                f"{fact.column}: kept '{current.value}' ({current.raw_attribute}), "
                                f"ignored '{fact.value}' ({fact.raw_attribute})",
                                column=fact.column, evidence=f"{current.citation()} / {fact.citation()}"))
    return product, issues


# --------------------------------------------------------------------------
# Stage 5: enrichment
# --------------------------------------------------------------------------

def _derived(product: Product, column: str, value, sources: list[str], note: str) -> None:
    facts = [product.cells[s] for s in sources if s in product.cells]
    pages = ", ".join(sorted({p.strip() for f in facts for p in f.pages.split(",")}))
    product.cells[column] = Fact(
        product.product_id, column, value, product.doc.file, pages or "1", "derived",
        raw_attribute="derived from " + " + ".join(sources),
        raw_value=", ".join(f"{f.column}={f.value}" for f in facts), note=note,
    )


def _category(product: Product) -> tuple[str, str]:
    dt = (product.get("device_type") or "").lower()
    if "module" in dt or dt in {"som", "sodimm"}:
        return MODULE, "Device Type"
    if "developer kit" in dt or "dev kit" in dt:
        return DEVKIT, "Device Type"
    if "board kit" in dt or "board" in dt:
        return BOARDKIT, "Device Type"
    text = f"{product.get('summary') or ''} {product.get('product_name') or ''}".lower()
    if re.search(r"\b(dev(elopment|eloper)? kit)\b", text):
        return DEVKIT, "summary keywords"
    if re.search(r"\b(system|computer|box pc|carrier board|platform)\b", text) or product.get("ethernet_ports"):
        return SYSTEM, "summary keywords / system I/O present"
    if re.search(r"\b(som|system-on-module|module)\b", text):
        return MODULE, "summary keywords"
    return SYSTEM, "default"


def _vendor_from_filename(doc: Document) -> str | None:
    """'NVIDIA_Jetson_Nano' with title 'Jetson Nano' → 'NVIDIA'."""
    stem_tokens = doc.product_id.split("_")
    title_tokens = re.sub(r"[^A-Za-z0-9]+", " ", doc.title).split()
    if not title_tokens:
        return None
    first = title_tokens[0].lower()
    for i, tok in enumerate(stem_tokens):
        if tok.lower() == first and i > 0:
            return " ".join(stem_tokens[:i])
    return None


def enrich(products: list[Product]) -> tuple[list[dict], list[Issue]]:
    issues: list[Issue] = []
    for p in products:
        pid = p.product_id
        # Manufacturer: NVIDIA datasheets have no Manufacturer row.
        if not p.get("manufacturer"):
            vendor = _vendor_from_filename(p.doc)
            if vendor:
                p.cells["manufacturer"] = Fact(pid, "manufacturer", vendor, p.doc.file, "1", "filename",
                                               raw_attribute="(file name prefix)", raw_value=p.doc.file,
                                               note="no Manufacturer row; taken from file name")
        # Category
        cat, basis = _category(p)
        _derived(p, "product_category", cat, ["device_type"], f"from {basis}")
        # Platform: "NVIDIA Jetson" → "Jetson"
        if (plat := p.get("platform")) and plat.lower().startswith("nvidia "):
            fact = p.cells["platform"]
            fact.value, fact.note = plat[7:], "'NVIDIA ' prefix removed"
        # AI performance basis from summary, when its number matches a table figure.
        if not p.get("ai_perf_basis"):
            for value, basis, raw in perf_basis_mentions(p.doc):
                for col in ("ai_tops", "ai_tops_super"):
                    if p.get(col) is not None and abs(float(p.get(col)) - value) < 1e-6:
                        p.cells["ai_perf_basis"] = Fact(
                            pid, "ai_perf_basis", basis, p.doc.file, str(p.doc.summary_page), "summary",
                            raw_attribute="(summary text)", raw_value=raw,
                            note=f"summary figure {value:g} matches {col}")
                        break
                if p.get("ai_perf_basis"):
                    break
        # Derived metrics
        peak = max((v for v in (p.get("ai_tops"), p.get("ai_tops_super")) if v is not None), default=None)
        if peak is not None:
            _derived(p, "ai_tops_peak", peak, ["ai_tops", "ai_tops_super"], "max of base and Super mode")
        if (p.get("ai_tops") and p.get("power_max_w") and cat in (MODULE, DEVKIT, BOARDKIT)
                and p.get("dgpu_support") is not True):  # dGPU TOPS / no-dGPU watts is meaningless
            _derived(p, "tops_per_watt", round(p.get("ai_tops") / p.get("power_max_w"), 2),
                     ["ai_tops", "power_max_w"], "ai_tops / power_max_w (base mode)")
        # Source columns
        pages = sorted({int(x) for f in p.cells.values() for x in f.pages.split(",") if x.strip().isdigit()})
        p.cells["source_file"] = Fact(pid, "source_file", p.doc.file, p.doc.file, "1", "derived",
                                      raw_attribute="(file)")
        p.cells["source_pages"] = Fact(pid, "source_pages", ", ".join(map(str, pages)), p.doc.file,
                                       ", ".join(map(str, pages)), "derived", raw_attribute="(pages)")

    # Module links: which module does each system/kit run?
    modules = [p for p in products if p.get("product_category") == MODULE]
    by_name = {(m.get("product_name") or "").lower(): m for m in modules}
    links: list[dict] = []
    for p in products:
        if p.get("product_category") == MODULE:
            continue
        stated, family = p.get("compute_module"), p.get("module_family")
        linked, match = [], "none"
        if stated and stated.lower() in by_name:
            linked, match = [by_name[stated.lower()]], "exact module"
        elif family:
            linked = [m for m in modules if (m.get("module_family") or "").lower() == family.lower()]
            match = "same family" if linked else "family not in catalog"
            if linked and stated:
                match = "same family (stated module has no datasheet in set)"
        # Family-level facts are safe to inherit (same family = same GPU architecture).
        if linked and not p.get("gpu_architecture"):
            archs = {m.get("gpu_architecture") for m in linked if m.get("gpu_architecture")}
            if len(archs) == 1:
                src_fact = linked[0].cells["gpu_architecture"]
                p.cells["gpu_architecture"] = Fact(
                    p.product_id, "gpu_architecture", archs.pop(), src_fact.file, src_fact.pages, "inherited",
                    raw_attribute=f"inherited from {linked[0].get('product_name')}",
                    raw_value=src_fact.raw_value, note=f"module family '{family}' → {src_fact.file}")
        src = p.cells.get("compute_module") or p.cells.get("module_family")
        links.append({
            "product_id": p.product_id,
            "product_name": p.get("product_name"),
            "product_category": p.get("product_category"),
            "compute_module_stated": stated,
            "module_family": family,
            "linked_module_ids": ", ".join(m.product_id for m in linked),
            "linked_module_names": ", ".join(m.get("product_name") for m in linked),
            "match_type": match,
            "evidence": src.citation() if src else "",
        })
        if match == "same family" and len(linked) == 1 and stated is None:
            issues.append(Issue("info", p.product_id, "module_link_by_family",
                                f"No exact module stated; linked by family '{family}' to "
                                f"{linked[0].get('product_name')}. Memory/SKU may differ.",
                                evidence=src.citation() if src else ""))
    return links, issues


CAVEAT_CHECKS = {"cross_datasheet", "dgpu_inflated", "contradiction", "eol", "summary_vs_table",
                 "conflicting_values", "module_value_on_kit", "system_power_above_module"}


def _caveats(products: list[Product], issues: list[Issue]) -> None:
    """Copy the QA findings an agent must mention onto the product row itself."""
    for p in products:
        msgs = [i.message for i in issues if i.product_id == p.product_id and i.check in CAVEAT_CHECKS]
        if p.get("ai_tops") is not None and not p.get("ai_perf_basis"):
            msgs.append("TOPS precision/sparsity not stated")
        if msgs:
            p.cells["caveats"] = Fact(p.product_id, "caveats", " | ".join(msgs), p.doc.file, "1", "derived",
                                      raw_attribute="QA checks", raw_value=f"{len(msgs)} finding(s)")


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------

def build(input_dir: Path) -> Catalog:
    from .validate import validate  # local import keeps stages readable

    pdfs = sorted(input_dir.glob("*.pdf"))
    if not pdfs:
        raise SystemExit(f"No PDFs found in {input_dir}")
    products, all_facts, issues = [], [], []
    for path in pdfs:
        doc = read_pdf(path)
        facts, found = extract_facts(doc)
        facts += summary_facts(doc)
        product, conflicts = assemble(doc.product_id, doc, facts)
        products.append(product)
        all_facts += facts
        issues += found + conflicts
    links, link_issues = enrich(products)
    issues += link_issues
    issues += validate(products, links)
    _caveats(products, issues)
    # Specs sheet: every fact, plus derived/filename facts that live only on products.
    seen = {id(f) for f in all_facts}
    for p in products:
        for f in p.cells.values():
            if id(f) not in seen and f.method in ("derived", "filename", "summary", "inherited"):
                if f.column not in ("source_file", "source_pages"):
                    all_facts.append(f)
    return Catalog(products, all_facts, issues, links)
