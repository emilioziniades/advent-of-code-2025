from pathlib import Path


def parse_input(file: Path) -> dict[complex, str]:
    return {
        complex(x, y): cell
        for y, row in enumerate(file.read_text().splitlines())
        for x, cell in enumerate(row)
    }


def part_one(file: Path) -> int:
    return len(removable_items(parse_input(file)))


def part_two(file: Path) -> int:
    grid = parse_input(file)

    total = 0

    while True:
        removables = removable_items(grid)
        n_removables = len(removables)

        if n_removables == 0:
            break

        for removable in removables:
            grid.pop(removable)

        total += n_removables

    return total


def removable_items(grid) -> list[complex]:
    removable = []

    for pos, cell in grid.items():
        if cell == "@" and can_remove(pos, grid):
            removable.append(pos)

    return removable


def can_remove(pos: complex, grid: dict[complex, str]) -> bool:
    n_adjacent = 0
    for neighbour in neighbours(pos):
        if neighbour not in grid:
            continue

        if grid[neighbour] == "@":
            n_adjacent += 1

    return n_adjacent < 4


def neighbours(pos: complex) -> list[complex]:
    return [pos + complex(dx, dy) for dx in [1, 0, -1] for dy in [1, 0, -1] if dx or dy]
