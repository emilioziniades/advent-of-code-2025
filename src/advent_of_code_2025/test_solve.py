from collections.abc import Callable
from pathlib import Path

import pytest

from advent_of_code_2025 import day01, day02, day03, day04, day05, day06, day07, day08
from advent_of_code_2025.fetch import fetch

cases = [
    (1, "example", 3, day01.part_one),
    (1, "input", 1102, day01.part_one),
    (1, "example", 6, day01.part_two),
    (1, "input", 6175, day01.part_two),
    (2, "example", 1227775554, day02.part_one),
    (2, "input", 26255179562, day02.part_one),
    (2, "example", 4174379265, day02.part_two),
    (2, "input", 31680313976, day02.part_two),
    (3, "example", 357, day03.part_one),
    (3, "input", 17107, day03.part_one),
    (3, "example", 3121910778619, day03.part_two),
    (3, "input", 169349762274117, day03.part_two),
    (4, "example", 13, day04.part_one),
    (4, "input", 1474, day04.part_one),
    (4, "example", 43, day04.part_two),
    (4, "input", 8910, day04.part_two),
    (5, "example", 3, day05.part_one),
    (5, "input", 737, day05.part_one),
    (5, "example", 14, day05.part_two),
    (5, "input", 357485433193284, day05.part_two),
    (6, "example", 4277556, day06.part_one),
    (6, "input", 3968933219902, day06.part_one),
    (6, "example", 3263827, day06.part_two),
    (6, "input", 6019576291014, day06.part_two),
    (7, "example", 21, day07.part_one),
    (7, "input", 1541, day07.part_one),
    (7, "example", 40, day07.part_two),
    (7, "input", 80158285728929, day07.part_two),
    (8, "example", 40, day08.part_one_outer(10)),
    (8, "input", 140008, day08.part_one_outer(1000)),
]


@pytest.mark.parametrize(
    "day, prefix, expected, testfn",
    cases,
    ids=[f"day{day:02}.{testfn.__name__}.{prefix}" for day, prefix, _, testfn in cases],
)
def test_solve(day: int, prefix: str, expected: int, testfn: Callable[[Path], int]):

    if prefix == "input":
        fetch(day)

    file = Path(f"data/{prefix}/day{day:02}.txt")
    actual = testfn(file)
    assert expected == actual, f"{expected=} {actual=}"
