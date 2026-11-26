set dotenv-load

[default]
test:
    uv run pytest

lint:
    ty check
    ruff check

format:
    ruff check --select I --fix .
    ruff format .

all: format lint test
