from collections.abc import Callable
from pathlib import Path

import pytest
from pytest import param

from advent_of_code_2025 import day01, day02
from advent_of_code_2025.fetch import fetch


@pytest.mark.parametrize(
    "day, prefix, expected, testfn",
    [
        param(1, "example", 3, day01.part_one, id="day01_part1_example"),
        param(1, "input", 1102, day01.part_one, id="day01_part1_input"),
        param(1, "example", 6, day01.part_two, id="day01_part2_example"),
        param(1, "input", 6175, day01.part_two, id="day01_part2_input"),
        param(2, "example", 1227775554, day02.part_one, id="day02_part1_example"),
        param(2, "input", 26255179562, day02.part_one, id="day02_part1_input"),
        param(2, "example", 4174379265, day02.part_two, id="day02_part2_example"),
        param(2, "input", 31680313976, day02.part_two, id="day02_part2_input"),
    ],
)
def test_solve(day: int, prefix: str, expected: int, testfn: Callable[[Path], int]):

    if prefix == "input":
        fetch(day)

    file = Path(f"data/{prefix}/day{day:02}.txt")
    actual = testfn(file)
    assert expected == actual, f"{expected=} {actual=}"
