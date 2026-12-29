"""The four doors: one path a life, and it shuts other things."""

from engine.data.constants import PATH_EVENT_ID
from events import get_event

PATHS = ("committee", "crime", "llama", "stage")


def test_only_the_fork_opens_a_path():
    fork = get_event(PATH_EVENT_ID)
    keys = [option["key"] for option in fork["options"] if "choice_sets" in option]
    assert keys == list(PATHS)


def test_every_path_has_three_parts_and_a_way_out():
    for path in PATHS:
        for part in (1, 2, 3):
            card = get_event(f"path_{path}_{part}")
            assert card["conditions"] == {"flags": [f"path_{path}"]}
            assert any(f"-path_{path}" in str(o.get("choice_sets")) for o in card["options"])


def test_locked_stories():
    for card, path in (
        ("heist_the_offer", "committee"),
        ("election_the_nomination", "crime"),
        ("song_the_envelope", "llama"),
    ):
        assert f"-path_{path}" in get_event(card)["conditions"]["flags"]
