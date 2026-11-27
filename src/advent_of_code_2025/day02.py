from pathlib import Path


def parse_input(file: Path) -> list[tuple[int, int]]:
    return [
        (int(start), int(end))
        for id_range in file.read_text().split(",")
        for start, end in (id_range.split("-"),)
    ]


def part_one(file: Path) -> int:
    total = 0
    for start, end in parse_input(file):
        print("-----")
        total += count_invalid_ids(start, end)

    return total


def count_invalid_ids(start: int, end: int) -> int:
    print(f"{start=} {end=}")
    assert end > start

    n_digits_start = n_digits(start)
    n_digits_end = n_digits(end)

    # if end has more digits than start, split into two intervals and do the algorithm again for each interval
    if n_digits_end > n_digits_start:
        assert n_digits_end == n_digits_start + 1
        largest_same_digit = largest_same_digit_n(start)
        return count_invalid_ids(start, largest_same_digit) + count_invalid_ids(
            largest_same_digit + 1, end
        )

    assert n_digits_end == n_digits_start

    # odd numbers can never have invalid IDs
    if n_digits_start % 2 != 0:
        return 0

    start_first_half = first_half_digits(start)
    end_first_half = first_half_digits(end)

    # construct invalid IDs and check if in range
    # this way we search far fewer numbers than a naive range
    total = 0
    for i in range(start_first_half, end_first_half + 1):
        id = int(str(i) + str(i))
        print(f"\t{id=}")

        if id >= start and id <= end:
            total += id
        else:
            print(f"bad: {id=}")

    return total


def n_digits(n: int) -> int:
    return len(str(n))


def first_half_digits(n: int) -> int:
    digits = n_digits(n)
    return int(str(n)[: (digits // 2)])


def largest_same_digit_n(n: int) -> int:
    return int("".join("9" for _ in range(n_digits(n))))
