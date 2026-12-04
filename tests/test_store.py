from datetime import date

import pytest

from pantry import store
from pantry.store import Item

MILK = Item("milk", 1, date(2026, 12, 10))
EGGS = Item("eggs", 12, date(2026, 12, 20))


def test_a_missing_file_is_an_empty_pantry(tmp_path):
    assert store.load(tmp_path / "pantry.json") == []


def test_save_then_load_gives_back_the_same_items(tmp_path):
    path = tmp_path / "pantry.json"
    store.save(path, [MILK, EGGS])
    assert store.load(path) == [MILK, EGGS]


def test_adding_the_same_item_adds_to_its_quantity():
    assert store.add([MILK], Item("milk", 2, MILK.expires)) == [Item("milk", 3, MILK.expires)]


def test_the_same_food_with_another_expiry_date_is_a_new_item():
    later = Item("milk", 1, date(2026, 12, 17))
    assert store.add([MILK], later) == [MILK, later]


def test_quantity_must_be_at_least_one():
    with pytest.raises(ValueError):
        store.add([], Item("rice", 0, date(2027, 6, 1)))


def test_remove_takes_every_item_with_that_name():
    later = Item("milk", 1, date(2026, 12, 17))
    assert store.remove([MILK, EGGS, later], "milk") == [EGGS]


def test_removing_an_unknown_item_fails():
    with pytest.raises(KeyError):
        store.remove([MILK], "bread")


def test_expired_lists_the_items_before_today():
    assert store.expired([MILK, EGGS], today=date(2026, 12, 15)) == [MILK]


def test_read_csv_reads_one_item_per_row(tmp_path):
    path = tmp_path / "shopping.csv"
    path.write_text("name,quantity,expires\nmilk,1,2026-12-10\neggs,12,2026-12-20\n")
    assert store.read_csv(path) == [MILK, EGGS]
