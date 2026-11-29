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

check-format:
    ruff format . --check

watch pattern="":
    watchexec -c -r --no-process-group -- uv run pytest {{ if pattern != "" { "-k " + pattern } else { "" } }}

all: format lint test
