from collections.abc import Callable
from pathlib import Path

import pytest

from advent_of_code_2025 import (
    day01,
    day02,
    day03,
    day04,
    day05,
    day06,
    day07,
    day08,
    day09,
    day10,
)
from advent_of_code_2025.fetch import fetch

cases = [
    (1, "part_one", "example", 3, day01.part_one),
    (1, "part_one", "input", 1102, day01.part_one),
    (1, "part_two", "example", 6, day01.part_two),
    (1, "part_two", "input", 6175, day01.part_two),
    (2, "part_one", "example", 1227775554, day02.part_one),
    (2, "part_one", "input", 26255179562, day02.part_one),
    (2, "part_two", "example", 4174379265, day02.part_two),
    (2, "part_two", "input", 31680313976, day02.part_two),
    (3, "part_one", "example", 357, day03.part_one),
    (3, "part_one", "input", 17107, day03.part_one),
    (3, "part_two", "example", 3121910778619, day03.part_two),
    (3, "part_two", "input", 169349762274117, day03.part_two),
    (4, "part_one", "example", 13, day04.part_one),
    (4, "part_one", "input", 1474, day04.part_one),
    (4, "part_two", "example", 43, day04.part_two),
    (4, "part_two", "input", 8910, day04.part_two),
    (5, "part_one", "example", 3, day05.part_one),
    (5, "part_one", "input", 737, day05.part_one),
    (5, "part_two", "example", 14, day05.part_two),
    (5, "part_two", "input", 357485433193284, day05.part_two),
    (6, "part_one", "example", 4277556, day06.part_one),
    (6, "part_one", "input", 3968933219902, day06.part_one),
    (6, "part_two", "example", 3263827, day06.part_two),
    (6, "part_two", "input", 6019576291014, day06.part_two),
    (7, "part_one", "example", 21, day07.part_one),
    (7, "part_one", "input", 1541, day07.part_one),
    (7, "part_two", "example", 40, day07.part_two),
    (7, "part_two", "input", 80158285728929, day07.part_two),
    (8, "part_one", "example", 40, day08.part_one_outer(10)),
    (8, "part_one", "input", 140008, day08.part_one_outer(1000)),
    (8, "part_two", "example", 25272, day08.part_two),
    (8, "part_two", "input", 9253260633, day08.part_two),
    (9, "part_one", "example", 50, day09.part_one),
    (9, "part_one", "input", 4771508457, day09.part_one),
    (9, "part_two", "example", 24, day09.part_two),
    (9, "part_two", "input", 1539809693, day09.part_two),
    (10, "part_one", "example", 7, day10.part_one),
    (10, "part_one", "input", 447, day10.part_one),
    # (10, "part_two", "example", 33, day10.part_two),
    # (10, "part_two", "input", 0, day10.part_two),
]


@pytest.mark.parametrize(
    "day, _part, prefix, expected, testfn",
    cases,
    ids=[f"day{day:02}.{part}.{prefix}" for day, part, prefix, _, _ in cases],
)
def test_solve(
    day: int,
    _part: str,
    prefix: str,
    expected: int,
    testfn: Callable[[Path], int],
):

    if prefix == "input":
        fetch(day)

    file = Path(f"data/{prefix}/day{day:02}.txt")
    actual = testfn(file)
    assert expected == actual, f"{expected=} {actual=}"
