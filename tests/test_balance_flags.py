"""The balance report's "Every flag" tables."""

import database
from playtester import balance


def test_a_flag_used_up_the_same_day_still_counts(character):
    with balance.watch_flags() as seen:
        database.update_character({"flags": ["spread_fire"]})
        database.update_character({"flags": []})

    assert "spread_fire" in seen


def test_every_flag_is_listed_even_at_nought():
    text = "\n".join(balance.flag_tables([{"flags": {"pet_toaster"}}, {"flags": set()}]))

    assert "| pet_toaster | 50.0% |" in text
    assert "| toaster_grudge | 0.0% |" in text
    assert "item_any" not in text
