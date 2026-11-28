from pathlib import Path


def parse_input(file: Path) -> list[tuple[int, int]]:
    return [
        (int(start), int(end))
        for id_range in file.read_text().split(",")
        for start, end in (id_range.split("-"),)
    ]


def part_one(file: Path) -> int:
    return sum(
        sum_invalid_ids(start, end, max_repeat=2) for (start, end) in parse_input(file)
    )


def part_two(file: Path) -> int:
    return sum(sum_invalid_ids(start, end) for (start, end) in parse_input(file))


def sum_invalid_ids(
    start: int,
    end: int,
    max_repeat: int | None = None,
) -> int:
    assert end > start

    n_digits_start = n_digits(start)
    n_digits_end = n_digits(end)

    # if end has more digits than start, split into two intervals and do the algorithm again for each interval
    if n_digits_end > n_digits_start:
        assert n_digits_end == n_digits_start + 1
        largest_same_digit = largest_same_digit_n(start)
        return sum_invalid_ids(
            start,
            largest_same_digit,
            max_repeat,
        ) + sum_invalid_ids(
            largest_same_digit + 1,
            end,
            max_repeat,
        )

    assert n_digits_end == n_digits_start

    ids = set()
    max_repeat_count = max_repeat if max_repeat else n_digits_start
    for repeat_count in range(2, max_repeat_count + 1):
        # n_digits_start does not wholly divide repeat,
        # so cannot form invalid IDs with the same number of digits
        if n_digits_start % repeat_count != 0:
            continue

        length = n_digits_start // repeat_count

        start_first_n = first_n_digits(start, length)
        end_first_n = first_n_digits(end, length)

        # construct invalid IDs and check if in range
        # this way we search far fewer numbers than a naive range
        for i in range(start_first_n, end_first_n + 1):
            id = int(str(i) * repeat_count)
            assert n_digits(id) == n_digits_start
            if id >= start and id <= end:
                ids.add(id)

    return sum(ids)


def n_digits(n: int) -> int:
    return len(str(n))


def first_half_digits(n: int) -> int:
    return first_n_digits(n, n_digits(n) // 2)


def first_n_digits(n: int, d: int) -> int:
    return int(str(n)[:d])


def largest_same_digit_n(n: int) -> int:
    return int("".join("9" for _ in range(n_digits(n))))
