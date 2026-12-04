import pytest

from year_2026.day_04.functions import BarcodeAnalyzer


@pytest.mark.parametrize(
    "barcode,expected_length",
    (
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ),
)
def test_individual(
    barcode: str,
    expected_length: int,
):
    b = BarcodeAnalyzer()
    length = b.analyze_barcode(barcode)
    assert length == expected_length

def test_overall(
):
    codes = ["rgbrgbrgbr","?rv","o??v???y","??bg?v??","??b?????","???",]
    b = BarcodeAnalyzer()
    for barcode in codes:
        b.analyze_barcode(barcode)
    assert b.instructions == 16
