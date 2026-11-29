from pathlib import Path

from advent_of_code_2025.grid import to_grid


def parse_input(file: Path) -> dict[complex, str]:
    return to_grid(file)


def part_one(file: Path) -> int:
    grid = parse_input(file)
    start = next(pos for pos, item in grid.items() if item == "S")

    beams = {start}
    splits = 0

    while beams:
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
            splits += 1

            if down_left in grid:
                beams.add(down_left)
            if down_right in grid:
                beams.add(down_right)

        elif cell == ".":
            # move down
            beams.add(down)

    return splits


# TODO: works for example but not input
# too high: 6774
