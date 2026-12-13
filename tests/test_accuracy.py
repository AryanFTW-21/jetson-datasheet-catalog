"""Regression gate: the catalog must match the independently labelled ground truth."""

from pathlib import Path

import pytest

from jetson_catalog.evaluate import evaluate

ROOT = Path(__file__).resolve().parents[1]
DATASHEETS = ROOT / "datasheets"


@pytest.mark.skipif(not any(DATASHEETS.glob("*.pdf")), reason="datasheet PDFs not present (not committed)")
def test_accuracy_against_ground_truth():
    r = evaluate(DATASHEETS, ROOT / "tests" / "ground_truth.json")
    assert r["errors"] == [], r["errors"][:10]
    assert r["accuracy"] == 1.0
