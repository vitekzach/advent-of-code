import pytest

from year_2026.day_03.functions import ForestAnalyzer


@pytest.mark.parametrize(
    "forest,expected_squares",
    (
        (
            """#...#
.....
.....
.....
#...#""",
            1,
        ),
        (
            """.#..#
.....
.....
.#..#
.....""",
            1,
        ),
        (
            """.....
.....
.##..
.##..
.....""",
            1,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            1,
        ),
        (
            """#..#
.##.
.##.
#..#""",
            2,
        ),
        (
            """#...#
.....
..#.#
.....
#.#.#""",
            2,
        ),
        (
            """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
            2,
        ),
        (
            """.##..
.##.#
.....
#.##.
..##.""",
            2,
        ),
        (
            """#.#.#
.....
#.#.#
.....
#.#.#""",
            5,
        ),
        (
            """#####
#####
#####
#####
#####""",
            30,
        ),
    ),
)
def test_example(
    forest: str,
    expected_squares: int,
):
    f = ForestAnalyzer(forest)
    squares = f.find_squares(include_rotation=False)
    assert squares == expected_squares


@pytest.mark.parametrize(
    "forest,expected_squares",
    (
        (
            """#...#
.....
.....
.....
#...#""",
            1,
        ),
        (
            """.#...
....#
.....
#....
...#.""",
            1,
        ),
        (
            """..#..
.....
#...#
.....
..#..""",
            1,
        ),
        (
            """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
            6,
        ),
        (
            """....#..
.......
#......
.......
......#
.......
..#....""",
            1,
        ),
        (
            """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
            6,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            5,
        ),
        (
            """#######
#######
#######
#######
#######
#######
#######""",
            196,
        ),
    ),
)
def test_example_rotated(
    forest: str,
    expected_squares: int,
):
    f = ForestAnalyzer(forest)
    squares = f.find_squares(include_rotation=True)
    assert squares == expected_squares
