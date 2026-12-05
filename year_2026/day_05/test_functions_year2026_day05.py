import pytest

from year_2026.day_05.functions import Microwave


@pytest.mark.parametrize(
    "initial_display_value, buttons, expected_outcome",
    (
        ("0", "[3]", "3"),
        ("9", "[3]", "93"),
        ("0", "[*11]", "0"),
        ("123", "[*11]", "1353"),
        ("0", "[/7]", "0"),
        ("118", "[/7]", "16"),
        ("16", "[/7]", "2"),
        ("101", "[1->8]", "808"),
        ("0", "[0->8]", "8"),
        ("123", "[oct]", "173"),
        ("173", "[oct]", "255"),
        ("26", "[bksp]", "2"),
        ("2", "[bksp]", "0"),
    ),
)
def test_individual(
    initial_display_value: str,
    buttons: str,
    expected_outcome: str,
):
    m = Microwave(buttons)
    m.display = initial_display_value
    m.press_button(m.buttons[0])
    assert m.display == expected_outcome

def test_comprehensive():
    buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    m = Microwave(buttons)
    _, sum_of_all = m.get_obtainable_values(max_iteration=3)
    assert sum_of_all == 4268

# def test_overall(
# ):
#     codes = ["rgbrgbrgbr","?rv","o??v???y","??bg?v??","??b?????","???",]
#     b = BarcodeAnalyzer()
#     for barcode in codes:
#         b.analyze_barcode(barcode)
#     assert b.instructions == 16
