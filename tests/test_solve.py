from collections.abc import Callable
from pathlib import Path

import pytest

from advent_of_code_2025 import day01
from advent_of_code_2025.fetch import fetch


@pytest.mark.parametrize(
    "day, prefix, expected, testfn",
    [
        (1, "example", 3, day01.solve),
        (1, "input", 1102, day01.solve),
    ],
)
def test_solve(day: int, prefix: str, expected: int, testfn: Callable[[Path], int]):

    if prefix == "input":
        fetch(day)

    file = Path(f"data/{prefix}/day{day:02}.txt")
    actual = testfn(file)
    assert actual == expected
