# pantry

A small command line tool that keeps track of what is in the pantry and when it expires.

```console
$ pantry add milk --expires 2026-12-10
Added 1 x milk
$ pantry add eggs --qty 12 --expires 2026-12-20
Added 12 x eggs
$ pantry list
milk             x1   2026-12-10  (expires in 2d)
eggs             x12  2026-12-20  (expires in 12d)
$ pantry expired
$ pantry remove milk
Removed milk
```

## Install

```bash
pip install -e '.[dev]'
```

Python 3.12 or later. `pantry` has no dependencies outside the standard library.

## Where the pantry is kept

Items are saved as JSON in `~/.pantry.json`. Set `PANTRY_FILE` to use another file:

```bash
PANTRY_FILE=/tmp/test-pantry.json pantry list
```

## Development

```bash
pytest              # tests
ruff check .        # lint
ruff format .       # format
```

CI runs `lint` and `test` on every push; both must pass before a pull request can merge into `main`.

## About this repository

This repository is a demo for [opencode-github-app](https://github.com/minulo/opencode-github-app). Its issues and
pull requests are staged for demos and are reset between them. Reviews and pull requests from `github-actions[bot]`
are posted by the `Demo bot` workflow, which stands in for a second person.
