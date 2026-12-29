# Contributing

Use `uv sync --group dev`, then run `uv run pytest` and
`uv run ruff check src tests`. Add temporary-directory tests for every
configuration change. Never write to real user configurations in tests.
