"""
Remembered reads (database/connection.py) must never hand out an old
answer, or one a caller has changed.
"""

import sqlite3
from collections.abc import Iterator
from pathlib import Path

import pytest

import database
from database import connection
from engine.types import Character


def test_a_saved_change_is_seen_at_once(character: Character) -> None:
    before = database.get_character()["money"]

    database.update_character({"money": 5})

    assert database.get_character()["money"] == before + 5


def test_changing_what_was_read_does_not_change_the_next_read(character: Character) -> None:
    first = database.get_character()
    first["flags"].append("made_up")
    first["money"] += 100

    second = database.get_character()

    assert "made_up" not in second["flags"]
    assert second["money"] == first["money"] - 100


def test_an_undone_change_is_forgotten(character: Character) -> None:
    before = database.get_character()["money"]

    with pytest.raises(ValueError), database.connect():
        database.update_character({"money": 5})
        assert database.get_character()["money"] == before + 5
        raise ValueError

    assert database.get_character()["money"] == before


@pytest.fixture
def database_file(tmp_path: Path, _memory_database: None) -> Iterator[Path]:
    """A database on disk for one test, then back to the one before."""

    before = connection.DB_PATH, connection.DB_IS_URI
    # An in-memory database is gone once nothing has it open.
    keeper = sqlite3.connect(before[0], uri=before[1])
    path = tmp_path / "life.db"
    database.use(path)
    database.initialize()
    database.open_game(1)
    with database.game(1):
        yield path
    database.use(*before)
    with database.connect():
        keeper.close()


def test_a_change_from_another_connection_is_seen(database_file: Path) -> None:
    database.get_character()

    other = sqlite3.connect(database_file)
    with other:
        other.execute("UPDATE character SET money = 1234 WHERE game_id = 1")
    other.close()

    assert database.get_character()["money"] == 1234
