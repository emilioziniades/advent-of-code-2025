import operator
from enum import StrEnum
from pathlib import Path

import pytest

START_POSITION = 50


class Direction(StrEnum):
    LEFT = "L"
    RIGHT = "R"


def parse_input(file: Path) -> list[tuple[Direction, int]]:
    return [
        (Direction(line[0]), int(line[1:])) for line in file.read_text().splitlines()
    ]


def part_one(file: Path) -> int:
    position = START_POSITION
    zeroes = 0

    for direction, count in parse_input(file):
        if direction is Direction.LEFT:
            count = -count
        position = (position + count) % 100
        if position == 0:
            zeroes += 1

    return zeroes


def part_two(file: Path) -> int:
    position = START_POSITION
    zeroes = 0

    for direction, count in parse_input(file):
        zeroes += count_crossing(position, count, direction)
        if direction is Direction.LEFT:
            count = -count
        position = (position + count) % 100

    return zeroes


def count_crossing(position: int, count: int, direction: Direction):
    crossings = 0

    n_rotations = count // 100
    if n_rotations == 0:
        remaining_count = count
    else:
        remaining_count = count % (n_rotations * 100)

    match direction:
        case Direction.LEFT:
            op = operator.sub
        case Direction.RIGHT:
            op = operator.add

    new_position = op(position, remaining_count)

    crossings += n_rotations

    if (
        remaining_count != 0
        and position != 0
        and (new_position <= 0 or new_position > 99)
    ):
        crossings += 1

    return crossings


@pytest.mark.parametrize(
    "position, count, direction, expected",
    [
        (0, 100, Direction.LEFT, 1),
        (0, 100, Direction.RIGHT, 1),
        (50, 100, Direction.LEFT, 1),
        (5, 10, Direction.LEFT, 1),
        (5, 110, Direction.LEFT, 2),
        (5, 210, Direction.LEFT, 3),
        (5, 310, Direction.LEFT, 4),
        (50, 150, Direction.LEFT, 2),
        (52, 48, Direction.RIGHT, 1),
        (0, 5, Direction.LEFT, 0),
        (5, 5, Direction.LEFT, 1),
    ],
)
def test_crossing(position: int, count: int, direction: Direction, expected: int):
    actual = count_crossing(position, count, direction)
    assert expected == actual
