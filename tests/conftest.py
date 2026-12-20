"""
Shared set-up for the unit tests: an in-memory database with one game
in it, and a plain, average character to change for each test.

The database lives in memory only (like the balance report's workers),
so the tests never touch data/playtest.db.
"""

import random
from collections.abc import Iterator

import pytest

import database
import engine
from engine.types import Character

GAME = 1


@pytest.fixture(scope="session")
def _memory_database() -> None:
    """One in-memory database for the whole test run, with game 1 opened."""

    database.use("file:unit_tests?mode=memory&cache=shared", uri=True)
    database.initialize()
    database.open_game(GAME)


@pytest.fixture
def game(_memory_database: None) -> Iterator[None]:
    """Choose game 1 for the test, starting from a brand-new life."""

    random.seed(1)

    with database.game(GAME):
        engine.new_life(inherit=False)
        yield


@pytest.fixture
def character(game: None) -> Character:
    """
    A fresh character with everything average: no personality, traits,
    job, debt or extreme stats, so no modifier applies unless a test
    sets one up.
    """

    person = database.get_character()
    person.update(
        happiness=50,
        health=80,
        fitness=50,
        intelligence=50,
        academics=50,
        job_performance=50,
        social=50,
        stress=20,
        money=100,
        income=0,
        age=30,
        living="shared",
        partner="single",
        lovers=0,
        children=0,
        pets=0,
        form="human",
        place="home",
        flags=[],
        momentum=0,
        gloom=0,
        personality="{}",
    )
    return person
