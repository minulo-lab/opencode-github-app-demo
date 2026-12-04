"""The pantry's items, and the JSON file they are kept in."""

from __future__ import annotations

import csv
import json
import os
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path

DEFAULT_FILE = Path.home() / ".pantry.json"


@dataclass(frozen=True)
class Item:
    name: str
    quantity: int
    expires: date


def pantry_file() -> Path:
    """The file the pantry is kept in: $PANTRY_FILE, else ~/.pantry.json."""
    return Path(os.environ.get("PANTRY_FILE", DEFAULT_FILE))


def load(path: Path) -> list[Item]:
    if not path.exists():
        return []
    entries = json.loads(path.read_text())
    return [Item(entry["name"], entry["quantity"], date.fromisoformat(entry["expires"])) for entry in entries]


def save(path: Path, items: list[Item]) -> None:
    entries = [{"name": item.name, "quantity": item.quantity, "expires": item.expires.isoformat()} for item in items]
    path.write_text(json.dumps(entries, indent=2) + "\n")


def add(items: list[Item], new: Item) -> list[Item]:
    """Add an item. The same food with the same expiry date adds to its quantity."""
    if new.quantity < 1:
        raise ValueError("quantity must be at least 1")
    for index, item in enumerate(items):
        if item.name == new.name and item.expires == new.expires:
            merged = replace(item, quantity=item.quantity + new.quantity)
            return [*items[:index], merged, *items[index + 1 :]]
    return [*items, new]


def remove(items: list[Item], name: str) -> list[Item]:
    """Remove every item with this name."""
    kept = [item for item in items if item.name != name]
    if len(kept) == len(items):
        raise KeyError(name)
    return kept


def expired(items: list[Item], today: date) -> list[Item]:
    """Items whose expiry date is before today."""
    return [item for item in items if item.expires < today]


def read_csv(path: Path) -> list[Item]:
    """Items from a CSV file with the columns name, quantity and expires."""
    with path.open(newline="") as file:
        rows = list(csv.DictReader(file))
    return [Item(row["name"], int(row["quantity"]), date.fromisoformat(row["expires"])) for row in rows]
