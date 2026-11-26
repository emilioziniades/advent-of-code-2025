from pathlib import Path


def solve(file: Path) -> int:
    data = file.read_text()

    position = 50
    zeroes = 0

    for line in data.splitlines():
        direction, count = line[0], int(line[1:])
        # print(direction, count)

        match direction:
            case "L":
                position = (position - count) % 100
            case "R":
                position = (position + count) % 100
            case _:
                raise ValueError(f"Unknown direction: {direction}")

        if position == 0:
            zeroes += 1

    return zeroes
