"""Data structures passed between pipeline stages."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class RawRow:
    """One row of a datasheet spec table, exactly as printed."""

    spec_type: str
    attribute: str
    value: str
    page: int
    method: str  # "table" | "text-layout" | "free-text"


@dataclass
class Document:
    """Everything read from one PDF before any interpretation."""

    path: Path
    title: str
    title_page: int
    summary: str
    summary_page: int
    rows: list[RawRow]
    page_count: int
    reader_notes: list[str] = field(default_factory=list)

    @property
    def file(self) -> str:
        return self.path.name

    @property
    def product_id(self) -> str:
        stem = self.path.stem
        if stem.lower().endswith("_datasheet"):
            stem = stem[: -len("_datasheet")]
        return stem


# Confidence by extraction method. Table cells are the datasheet's own
# structured data; summary prose and derived values are one step removed.
METHOD_CONFIDENCE = {
    "table": "high",
    "text-layout": "high",
    "title": "high",
    "free-text": "medium",
    "summary": "medium",
    "filename": "medium",
    "derived": "derived",
    "inherited": "medium",
}

# When two facts target the same catalog cell, the lower number wins.
METHOD_PRIORITY = {
    "table": 0,
    "text-layout": 1,
    "title": 1,
    "free-text": 2,
    "summary": 3,
    "filename": 4,
    "derived": 5,
    "inherited": 6,
}


@dataclass
class Fact:
    """One normalized value with the evidence it came from."""

    product_id: str
    column: str | None  # catalog column, or None if the attribute is unmapped
    value: Any
    file: str
    pages: str  # "1" or "1, 2"
    method: str
    raw_attribute: str = ""
    raw_value: str = ""
    spec_type: str = ""
    unit: str = ""
    note: str = ""

    @property
    def confidence(self) -> str:
        return METHOD_CONFIDENCE.get(self.method, "medium")

    @property
    def priority(self) -> int:
        return METHOD_PRIORITY.get(self.method, 9)

    def citation(self) -> str:
        return f"{self.file}, p.{self.pages}"


@dataclass
class Issue:
    """A QA finding written to the QA sheet."""

    severity: str  # "error" | "warning" | "info"
    product_id: str
    check: str
    message: str
    column: str = ""
    evidence: str = ""
