import math
from collections.abc import Callable
from pathlib import Path


def parse_input(file: Path) -> tuple[list[list[int]], list[str]]:
    lines = list(map(str.split, file.read_text().splitlines()))

    ns = [list(map(int, line)) for line in lines[:-1]]
    ns_pivot = list(map(list, zip(*ns)))
    ops = lines[-1]

    return ns_pivot, ops


def part_one(file: Path) -> int:
    ns, ops = parse_input(file)

    total = 0

    for numbers, op in zip(ns, ops):
        total += map_operation(op)(numbers)

    return total


def map_operation(op: str) -> Callable:
    match op:
        case "+":
            return sum
        case "*":
            return math.prod
        case _:
            raise NotImplementedError(op)
