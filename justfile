set dotenv-load

[default]
test pattern="":
    uv run pytest {{ if pattern != "" { "-k " + quote(pattern) } else { "" } }}

lint:
    uv run ty check
    uv run ruff check

format:
    uv run ruff check --select I --fix .
    uv run ruff format .

check-format:
    uv run ruff format . --check

watch pattern="":
    watchexec -c -r --no-process-group -e py --shell none -- uv run pytest {{ if pattern != "" { "-k " + quote(pattern) } else { "" } }}

sync:
    uv sync --locked

all: format lint test
