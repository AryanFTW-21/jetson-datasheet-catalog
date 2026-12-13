import pytest

from jetson_catalog.normalize import (parse_bool, parse_dims, parse_int, parse_quantity,
                                      parse_range, parse_speed)


@pytest.mark.parametrize("raw,unit,expected", [
    ("1,705 TOPS", "TOPS", 1705),
    ("0.236 TFLOPS", "TFLOPS", 0.236),
    ("472 GFLOPS", "TFLOPS", 0.472),
    ("2,700 g", "g", 2700),
    ("2.7 kg", "g", 2700),
    ("16 GB", "GB", 16),
    ("512 MB", "GB", 0.5),
    ("1 TB", "GB", 1024),
    ("-25 °C", "C", -25),
    ("176 °F", "C", 80),
    ("204.8", "GB/s", 204.8),
    ("15000 mW", "W", 15),
])
def test_quantity(raw, unit, expected):
    assert parse_quantity(raw, unit)[0] == [expected]


def test_quantity_flags_unexpected_unit():
    values, note = parse_quantity("40 TOPS", "TFLOPS")
    assert values == [40] and "unexpected unit" in note


@pytest.mark.parametrize("raw,unit,expected", [
    ("12–24 V", "V", [12, 24]),
    ("7.5–15 W", "W", [7.5, 15]),
    ("9-50V", "V", [9, 50]),
    ("-25 to +80 °C", "C", [-25, 80]),
    ("-20~60C", "C", [-20, 60]),
    ("-40 °F to 185 °F", "C", [-40, 85]),
    ("up to 30 W", "W", [None, 30]),
    ("40 W", "W", [40, 40]),
    ("24–12 V", "V", [12, 24]),
])
def test_range(raw, unit, expected):
    assert parse_range(raw, unit)[0] == expected


@pytest.mark.parametrize("raw,expected", [
    ("1GbE", 1), ("25GbE", 25), ("2.5GbE", 2.5), ("10/100/1000", 1), ("100 Mbps", 0.1),
])
def test_speed(raw, expected):
    assert parse_speed(raw)[0] == [expected]


def test_dims():
    assert parse_dims("115 × 41 × 227.2 mm")[0] == [115, 41, 227.2]
    assert parse_dims("10 x 5 x 2 cm")[0] == [100, 50, 20]
    assert parse_dims("243.19 × 112.4 × 56.88 mm")[0] == [243.19, 112.4, 56.88]


@pytest.mark.parametrize("raw,expected", [
    ("Yes", True), ("No", False), ("Supported", True), ("2x HDMI 2.0", True), ("Optional", None),
])
def test_bool(raw, expected):
    assert parse_bool(raw)[0] == [expected]


def test_int():
    assert parse_int("2,048")[0] == [2048]
    assert parse_int("n/a")[0] == [None]


# --- Values from other vendors' wording: parse correctly or raise a CHECK note ---

from jetson_catalog.normalize import is_check  # noqa: E402


def test_list_of_power_modes():
    assert parse_range("15W / 30W / 50W", "W")[0] == [15, 50]


def test_speed_with_port_multiplier():
    assert parse_speed("4x 1GbE")[0] == [1]
    assert parse_speed("1 GigE")[0] == [1]


@pytest.mark.parametrize("raw", ["10GbE", "USB 3.2 Gen 2 x4"])
def test_count_that_is_not_a_count_is_flagged(raw):
    values, note = parse_int(raw)
    assert values == [None] and is_check(note)


def test_counts():
    assert parse_int("4x")[0] == [4]
    assert parse_int("2 ports")[0] == [2]
    assert parse_int("2,560")[0] == [2560]


def test_storage_without_unit_is_flagged():
    values, note = parse_quantity("M.2 2280 NVMe", "GB")
    assert is_check(note)
    assert values != [0.2]


@pytest.mark.parametrize("raw,expected", [
    ("Not available", False), ("Unsupported", False), ("N/A", None), ("-", None), ("—", None),
])
def test_bool_negatives_and_unknowns(raw, expected):
    assert parse_bool(raw)[0] == [expected]


def test_dims_with_x_and_no_spaces():
    assert parse_dims("100x87mm")[0] == [100, 87, None]


@pytest.mark.parametrize("raw,parser,unit", [("7,5–15 W", "range", "W"), ("1,5 W", "quantity", "W")])
def test_decimal_comma_is_flagged(raw, parser, unit):
    from jetson_catalog.normalize import parse
    assert is_check(parse(parser, raw, unit)[1])


def test_thousands_separator_is_not_flagged():
    from jetson_catalog.normalize import parse
    values, note = parse("quantity", "2,700 g", "g")
    assert values == [2700] and not is_check(note)
