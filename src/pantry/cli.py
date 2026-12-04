"""The `pantry` command."""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from pantry import store


def describe(item: store.Item, today: date) -> str:
    days = (item.expires - today).days
    if days < 0:
        when = f"expired {-days}d ago"
    elif days == 0:
        when = "expires today"
    else:
        when = f"expires in {days}d"
    return f"{item.name:<16} x{item.quantity:<3} {item.expires.isoformat()}  ({when})"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pantry", description="Keep track of what is in the pantry.")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="add an item")
    add.add_argument("name")
    add.add_argument("--qty", type=int, default=1, help="how many (default: 1)")
    add.add_argument("--expires", type=date.fromisoformat, required=True, help="expiry date, YYYY-MM-DD")

    commands.add_parser("list", help="list every item")

    remove = commands.add_parser("remove", help="remove an item")
    remove.add_argument("name")

    commands.add_parser("expired", help="list the items past their expiry date")

    importing = commands.add_parser("import", help="add the items in a CSV file")
    importing.add_argument("file", type=Path, help="CSV with the columns name, quantity, expires")
    return parser


def main(argv: list[str] | None = None, today: date | None = None) -> int:
    args = build_parser().parse_args(argv)
    today = today or date.today()
    path = store.pantry_file()
    items = store.load(path)

    if args.command == "add":
        try:
            items = store.add(items, store.Item(args.name, args.qty, args.expires))
        except ValueError as error:
            print(f"pantry: {error}", file=sys.stderr)
            return 2
        store.save(path, items)
        print(f"Added {args.qty} x {args.name}")
    elif args.command == "list":
        if not items:
            print("The pantry is empty.")
        for item in items:
            print(describe(item, today))
    elif args.command == "remove":
        try:
            items = store.remove(items, args.name)
        except KeyError:
            print(f"pantry: no item called {args.name!r}", file=sys.stderr)
            return 1
        store.save(path, items)
        print(f"Removed {args.name}")
    elif args.command == "expired":
        for item in store.expired(items, today):
            print(describe(item, today))
    elif args.command == "import":
        for item in store.read_csv(args.file):
            items = store.add(items, item)
        store.save(path, items)
        print(f"Imported {args.file}")
    return 0
