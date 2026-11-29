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
