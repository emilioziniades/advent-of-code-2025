import math
from collections.abc import Callable, Sequence
from itertools import groupby
from pathlib import Path
from typing import TypeGuard, cast


def parse_input(file: Path) -> tuple[Sequence[Sequence[int]], list[str]]:
    lines = list(map(str.split, file.read_text().splitlines()))

    # pivot numbers array to do calculations on columns
    numbers = [list(map(int, line)) for line in lines[:-1]]
    numbers = pivot(numbers)

    ops = lines[-1]

    return numbers, ops


def parse_input_part_two(file: Path) -> tuple[Sequence[Sequence[int]], list[str]]:
    lines = file.read_text().splitlines()

    numbers = lines[:-1]
    ops = lines[-1]

    # pivot raw string rows into columns, collect into ints and split on empty rows (which were empty columns before the pivot)
    numbers = pivot(numbers)
    numbers = ["".join(n).strip() for n in numbers]
    numbers = [int(n) if n else None for n in numbers]
    numbers = [
        cast(list[int], list(group))
        for valid, group in groupby(numbers, is_not_none)
        if valid
    ]

    ops = ops.split()

    return numbers, ops


def part_one(file: Path) -> int:
    return sum([map_operation(op)(numbers) for numbers, op in zip(*parse_input(file))])


def part_two(file: Path) -> int:
    return sum(
        [map_operation(op)(numbers) for numbers, op in zip(*parse_input_part_two(file))]
    )


def map_operation(op: str) -> Callable:
    match op:
        case "+":
            return sum
        case "*":
            return math.prod
        case _:
            raise NotImplementedError(op)


def is_not_none[T](x: T | None) -> TypeGuard[T]:
    return x is not None


def pivot[T](array: Sequence[Sequence[T]]) -> Sequence[Sequence[T]]:
    return list(map(list, zip(*array)))
