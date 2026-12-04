from datetime import date

import pytest

from pantry.cli import main

TODAY = date(2026, 12, 8)


@pytest.fixture(autouse=True)
def pantry_file(tmp_path, monkeypatch):
    path = tmp_path / "pantry.json"
    monkeypatch.setenv("PANTRY_FILE", str(path))
    return path


def run(capsys, *argv):
    code = main(list(argv), today=TODAY)
    return code, capsys.readouterr().out


def test_an_empty_pantry_says_so(capsys):
    assert run(capsys, "list") == (0, "The pantry is empty.\n")


def test_an_added_item_is_listed_with_its_days_left(capsys):
    run(capsys, "add", "milk", "--expires", "2026-12-10")
    code, out = run(capsys, "list")
    assert code == 0
    assert "milk" in out
    assert "expires in 2d" in out


def test_a_quantity_below_one_is_refused(capsys):
    code, _ = run(capsys, "add", "rice", "--qty", "0", "--expires", "2027-06-01")
    assert code == 2


def test_removing_an_unknown_item_fails(capsys):
    code, _ = run(capsys, "remove", "bread")
    assert code == 1


def test_expired_lists_only_the_items_past_their_date(capsys):
    run(capsys, "add", "milk", "--expires", "2026-12-01")
    run(capsys, "add", "eggs", "--expires", "2026-12-20")
    _, out = run(capsys, "expired")
    assert "milk" in out
    assert "eggs" not in out


def test_soon_lists_the_items_expiring_in_the_next_days(capsys):
    run(capsys, "add", "milk", "--expires", "2026-12-10")
    run(capsys, "add", "eggs", "--expires", "2026-12-20")
    _, out = run(capsys, "soon")
    assert "milk" in out
    assert "eggs" not in out
