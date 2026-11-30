from collections import defaultdict
from pathlib import Path

from advent_of_code_2025.collections import OrderedSet
from advent_of_code_2025.grid import to_grid


def parse_input(file: Path) -> dict[complex, str]:
    return to_grid(file)


def part_one(file: Path) -> int:
    grid = parse_input(file)
    graph = to_graph(grid)
    splits = [v for v in graph.values() if len(v) == 2]
    return len(splits)


def part_two(file: Path) -> int:
    grid = parse_input(file)
    graph = to_graph(grid)

    # caching is essential to avoid duplicated work, without the cache
    # this function takes very long to complete
    cache = {}

    def count_traversals(k: complex, d: dict[complex, list[complex]]) -> int:
        if k in cache:
            return cache[k]

        vs = d[k]

        if not vs:
            return 1

        total = 0
        for v in vs:
            total += count_traversals(v, d)
        cache[k] = total
        return total

    start = find_start(grid)

    return count_traversals(start, graph)


def to_graph(grid: dict[complex, str]) -> dict[complex, list[complex]]:
    start = find_start(grid)
    beams = OrderedSet([start])

    timelines = defaultdict(set)

    while not beams.is_empty():
        beam = beams.pop()

        down = beam + 1j
        down_left = beam - 1 + 1j
        down_right = beam + 1 + 1j
        cell = grid.get(down)

        if cell is None:
            # we have reached bottom of grid
            continue
        elif cell == "^":
            # split
            if down_left in grid:
                beams.appendleft(down_left)
                timelines[beam].add(down_left)
            if down_right in grid:
                beams.appendleft(down_right)
                timelines[beam].add(down_right)

        elif cell == ".":
            # move down
            beams.appendleft(down)
            timelines[beam].add(down)
        else:
            raise NotImplementedError()

    return timelines


def find_start(grid: dict[complex, str]) -> complex:
    return next(pos for pos, item in grid.items() if item == "S")
