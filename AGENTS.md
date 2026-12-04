# Notes for agents

- Run the tests with `uvx --python 3.12 pytest -q`, and lint with
  `uvx ruff@0.15.22 check . && uvx ruff@0.15.22 format --check .`. Don't rely on a `pytest` or `ruff` already on the
  PATH. CI runs the same two checks, `test` and `lint`, and both must pass before a pull request merges into `main`.
- `pantry` uses only the standard library: don't add dependencies.
- Keep the README's examples in step with what the CLI prints.
