from year_2026.day_01.functions import Inventory


def test_most_common(
    ids: list[int] = [  # noqa: B006
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ],
):

    inv = Inventory(ids)

    most_common = inv.get_top_n(3)
    most_common_values = [x[0] for x in most_common]

    assert 76 in most_common_values
    assert 57 in most_common_values
    assert 43 in most_common_values
    
def test_most_common_mult(
    ids: list[int] = [  # noqa: B006
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ],
):

    inv = Inventory(ids)

    most_common_mult = inv.get_top_n_multiplied(3)

    assert most_common_mult == 186276
    
def test_least_common_mult(
    ids: list[int] = [  # noqa: B006
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ],
):

    inv = Inventory(ids)

    least_common_mult = inv.get_bottom_n_multiplied(3)

    assert least_common_mult == 193050