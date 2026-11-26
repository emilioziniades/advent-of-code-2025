from os import environ
from pathlib import Path

import requests


def fetch(day: int):
    input_dir = Path("data/input")
    input_dir.mkdir(exist_ok=True)
    input_file = input_dir / f"day{day:02}.txt"

    if input_file.exists():
        return

    cookie = environ["AOC_COOKIE"]
    url = f"https://adventofcode.com/2025/day/{day}/input"

    resp = requests.get(url, cookies={"session": cookie})
    resp.raise_for_status()

    body = resp.text
    print(body)
    input_file.write_text(body)
