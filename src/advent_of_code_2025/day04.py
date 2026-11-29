from pathlib import Path


def parse_input(file: Path) -> dict[complex, str]:
    return {
        complex(x, y): cell
        for y, row in enumerate(file.read_text().splitlines())
        for x, cell in enumerate(row)
    }


def part_one(file: Path) -> int:
    grid = parse_input(file)

    total = 0

    for pos, cell in grid.items():
        if cell != "@":
            continue

        n_adjacent = 0
        for neighbour in neighbours(pos):
            if neighbour not in grid:
                continue

            if grid[neighbour] == "@":
                n_adjacent += 1

        if n_adjacent < 4:
            print(pos, cell)
            total += 1

    return total


def neighbours(pos: complex) -> list[complex]:
    return [pos + complex(dx, dy) for dx in [1, 0, -1] for dy in [1, 0, -1] if dx or dy]
