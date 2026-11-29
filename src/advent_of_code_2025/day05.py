from collections import deque
from pathlib import Path


def parse_input(file: Path) -> tuple[list[tuple[int, int]], list[int]]:
    lines = file.read_text().splitlines()
    blankline = lines.index("")

    def parse_ranges(line: str) -> tuple[int, int]:
        ns = line.split("-")
        return (int(ns[0]), int(ns[1]))

    return (
        list(map(parse_ranges, lines[:blankline])),
        list(map(int, lines[blankline + 1 :])),
    )


def part_one(file: Path) -> int:
    ranges, ids = parse_input(file)

    total = 0

    for id in ids:
        for start, end in ranges:
            if id >= start and id <= end:
                total += 1
                break

    return total


def part_two(file: Path) -> int:
    ranges, _ = parse_input(file)
    ranges = deque(sorted(ranges))

    # dedupe ranges before calculating
    unique_ranges = []
    while True:
        if len(ranges) == 1:
            unique_ranges.extend(ranges)
            break

        s1, e1 = ranges.popleft()
        s2, e2 = ranges.popleft()

        if overlaps((s1, e1), (s2, e2)):
            # they overlap, combine them and reinsert into the deque
            new_range = (min(s1, s2, e1, e2), max(s1, s2, e1, e2))
            ranges.appendleft(new_range)
        else:
            # they don't overlap, put first into results and second back into deque
            unique_ranges.append((s1, e1))
            ranges.appendleft((s2, e2))

    total = 0
    for s, e in unique_ranges:
        total += (e - s) + 1

    return total


def overlaps(range1: tuple[int, int], range2: tuple[int, int]) -> bool:
    s1, e1 = range1
    s2, e2 = range2
    return (
        (s1 >= s2 and s1 <= e2)
        or (e1 >= s2 and e1 <= e2)
        or (s2 >= s1 and s2 <= e1)
        or (e2 >= s1 and e2 <= e1)
    )
