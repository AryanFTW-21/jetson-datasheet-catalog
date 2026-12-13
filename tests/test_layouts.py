"""What happens when a datasheet arrives in a different layout?

These tests generate small PDFs in layouts the real set does not use and check
which values survive. They document the pipeline's limits honestly: the
assertions cover what works today, and comments note what does not.
"""

from pathlib import Path

import pymupdf
import pytest

from jetson_catalog.pipeline import build


def _pdf(path: Path, title: str, lines: list[tuple[float, str]], rule_lines: bool = False) -> None:
    """Write a one-page PDF. ``lines`` = (x, text) rows; x positions make columns."""
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((60, 70), title, fontsize=20)
    page.insert_text((60, 100), "Rugged fanless edge AI box PC on Jetson Orin NX 16GB.", fontsize=10)
    y = 140
    for row in lines:
        for x, text in row:
            page.insert_text((x, y), text, fontsize=9.5)
        if rule_lines:
            page.draw_line((55, y + 4), (540, y + 4))
        y += 16
    doc.save(path)


def test_two_column_table_without_rules(tmp_path):
    """Vendor B: 'Parameter | Value', no ruling lines, different labels and units."""
    rows = [
        [(60, "Parameter"), (300, "Value")],
        [(60, "Manufacturer"), (300, "ExampleCo")],
        [(60, "AI Performance"), (300, "100 TOPS")],
        [(60, "System Memory"), (300, "16 GB")],
        [(60, "Operating Temperature"), (300, "-40 °F to 158 °F")],
        [(60, "DC Input"), (300, "9-36 VDC")],
        [(60, "LAN Ports"), (300, "4")],
        [(60, "Ethernet Speed"), (300, "10/100/1000")],
        [(60, "Net Weight"), (300, "1.2 kg")],
        [(60, "Compute Module"), (300, "Jetson Orin NX 16GB")],
    ]
    _pdf(tmp_path / "ExampleCo_BoxPC_100_datasheet.pdf", "BoxPC 100", rows)
    cat = build(tmp_path)
    p = cat.products[0]
    assert p.get("product_name") == "BoxPC 100"
    assert p.get("manufacturer") == "ExampleCo"
    assert p.get("ai_tops") == 100
    assert p.get("memory_gb") == 16
    assert (p.get("op_temp_min_c"), p.get("op_temp_max_c")) == (-40, 70)  # °F converted
    assert (p.get("input_voltage_min_v"), p.get("input_voltage_max_v")) == (9, 36)
    assert p.get("ethernet_ports") == 4
    assert p.get("ethernet_max_gbps") == 1
    assert p.get("weight_g") == 1200
    assert p.get("product_category") == "Edge System"
    assert p.cells["ai_tops"].method == "text-layout"  # no ruling lines → layout strategy


def test_label_colon_value_prose(tmp_path):
    """Vendor C: no table at all, just 'Label: value' lines."""
    rows = [[(60, "Memory: 8 GB")], [(60, "USB Ports: 4")], [(60, "Power Input: 12-24 V")],
            [(60, "AI Performance: 67 TOPS")], [(60, "Cooling: Fanless")]]
    _pdf(tmp_path / "ExampleCo_Mini_datasheet.pdf", "Mini", rows)
    p = build(tmp_path).products[0]
    assert p.get("memory_gb") == 8
    assert p.get("usb_ports") == 4
    assert p.get("ai_tops") == 67
    assert p.cells["memory_gb"].method == "free-text"
    assert any("free-text" in i.message for i in build(tmp_path).issues)


def test_unknown_labels_are_kept_not_dropped(tmp_path):
    rows = [[(60, "Attribute"), (300, "Value")],
            [(60, "Memory"), (300, "8 GB")],
            [(60, "Isolated Ignition Control"), (300, "Yes")]]
    _pdf(tmp_path / "ExampleCo_Car_datasheet.pdf", "Car", rows, rule_lines=True)
    cat = build(tmp_path)
    unmapped = [f for f in cat.facts if f.column is None]
    assert [f.raw_attribute for f in unmapped] == ["Isolated Ignition Control"]
    assert any(i.check == "unmapped_attribute" for i in cat.issues)


@pytest.mark.xfail(reason="Known limit: spec matrices with one column per SKU are not supported", strict=True)
def test_multi_sku_matrix(tmp_path):
    """Vendor D: one table, one column per SKU. The pipeline assumes one product per PDF."""
    rows = [[(60, "Attribute"), (250, "8GB"), (400, "16GB")],
            [(60, "Memory"), (250, "8 GB"), (400, "16 GB")],
            [(60, "AI Performance"), (250, "70 TOPS"), (400, "100 TOPS")]]
    _pdf(tmp_path / "ExampleCo_Family_datasheet.pdf", "Family", rows)
    assert len(build(tmp_path).products) == 2


def test_category_printed_once_per_group(tmp_path):
    """Vendor E: 'Spec type' only on the first row of each group (no ruling lines)."""
    rows = [[(60, "Spec type"), (150, "Attribute"), (330, "Value")],
            [(60, "Memory"), (150, "Memory"), (330, "32 GB")],
            [(150, "Memory Type"), (330, "LPDDR5")],
            [(60, "Power"), (150, "Power Envelope"), (330, "15-40 W")],
            [(150, "Max AI Performance, Super mode"), (330, "241 TOPS")],
            [(150, "(TOPS)")]]
    _pdf(tmp_path / "ExampleCo_Grouped_datasheet.pdf", "Grouped", rows)
    p = build(tmp_path).products[0]
    assert p.get("memory_gb") == 32
    assert p.get("memory_type") == "LPDDR5"
    assert p.cells["memory_type"].spec_type == "Memory"          # inherited category
    assert (p.get("power_min_w"), p.get("power_max_w")) == (15, 40)
    assert p.get("ai_tops_super") == 241                         # wrapped label joined


def test_continuation_page_without_header(tmp_path):
    """Vendor F: the table runs onto page 2 with no repeated header."""
    doc = pymupdf.open()
    p1 = doc.new_page(width=595, height=842)
    p1.insert_text((60, 70), "Box 2", fontsize=20)
    p1.insert_text((60, 100), "Rugged edge AI system.", fontsize=10)
    for y, row in ((140, ("Spec type", "Attribute", "Value")), (156, ("Memory", "Memory", "16 GB"))):
        for x, t in zip((60, 150, 330), row):
            p1.insert_text((x, y), t, fontsize=9.5)
    p2 = doc.new_page(width=595, height=842)
    for x, t in zip((60, 150, 330), ("I/O", "USB Ports", "4")):
        p2.insert_text((x, 80), t, fontsize=9.5)
    doc.save(tmp_path / "ExampleCo_Box_2_datasheet.pdf")
    cat = build(tmp_path)
    p = cat.products[0]
    assert p.get("memory_gb") == 16
    assert p.get("usb_ports") == 4 and p.cells["usb_ports"].pages == "2"
    assert any("carried over" in i.message for i in cat.issues)


def test_system_on_module_is_a_module(tmp_path):
    """No Device Type row: 'system-on-module' in the summary must not read as 'system'."""
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    page.insert_text((60, 70), "Orin X", fontsize=20)
    page.insert_text((60, 100), "Compact system-on-module for robots.", fontsize=10)
    page.insert_text((60, 140), "Attribute", fontsize=9.5)
    page.insert_text((300, 140), "Value", fontsize=9.5)
    page.insert_text((60, 156), "Memory", fontsize=9.5)
    page.insert_text((300, 156), "8 GB", fontsize=9.5)
    doc.save(tmp_path / "ExampleCo_Orin_X_datasheet.pdf")
    assert build(tmp_path).products[0].get("product_category") == "Module"
