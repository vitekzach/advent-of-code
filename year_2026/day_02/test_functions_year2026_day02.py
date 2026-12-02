import pytest

from year_2026.day_02.functions import Robot


@pytest.mark.parametrize(
    "program, steps,overall_steps",
    (("obbvb", (1, 3, 6, 1, 5), 16),),
)
def test_example(
    program: str,
    steps: tuple[int, ...],
    overall_steps: int,
):
    robot = Robot()
    for target, steps_expected in zip(program, steps):
        steps_taken = robot.move_robot(target)
        assert steps_taken == steps_expected

    assert robot.distance_traveled == overall_steps


@pytest.mark.parametrize(
    "program, overall_steps",
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vvvvvv", 35),
    ),
)
def test_distance(
    program: str,
    overall_steps: int,
):
    robot = Robot()
    for target in program:
        robot.move_robot(target)

    assert robot.distance_traveled == overall_steps


@pytest.mark.parametrize(
    "target,distance",
    (
        ("r", 6),
        ("y", 2),
        ("b", 4),
    ),
)
def test_distance_calculation(target: str, distance: int):
    robot = Robot()

    distance_calculated, _ = robot.calculate_target_distance(target)

    assert distance_calculated == distance


@pytest.mark.parametrize(
    "targets,new_path,expected_distance",
    (
        ("rybryb", "rrbbyy", 32),
        ("vrvbvg", "rvvvbg", 33),
        ("groovyyoyo", None, 55),
        ("roygbvroygbvroygbv", None, 103),
    ),
)
def test_maximized_path(
    targets: str,
    new_path: str | None,
    expected_distance: int,
):
    robot = Robot()
    new_maxed_path = robot.maximize_travel(targets)
    if new_path is not None:
        assert new_maxed_path == new_path
    assert robot.distance_traveled == expected_distance
