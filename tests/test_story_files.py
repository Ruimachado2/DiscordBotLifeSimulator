"""
YAML story files: writers' plain-text cards become the same cards as the
Python ones, and mistakes are reported with the file and card.
"""

import shutil
from pathlib import Path

import pytest

import events
from engine.cards import card_problems
from engine.chains import _index
from engine.data.constants import OUTCOME_TEXTS
from engine.types import Character, Event
from events import story_files

EXAMPLE = Path(story_files.STORIES_DIR) / "_example_story.yaml"

SIX = """
        outcomes:
          critical_failure: a
          failure: b
          mild_failure: c
          mild_success: d
          success: e
          critical_success: f
"""


def story(tmp_path: Path, text: str) -> list[story_files.StoryCard]:
    folder = tmp_path / "stories"
    folder.mkdir(exist_ok=True)
    (folder / "test.yaml").write_text(text, encoding="utf-8")
    return story_files.load_story_cards(folder)


def one_card(tmp_path: Path, extra: str = "", option_extra: str = "") -> Event:
    cards = story(
        tmp_path,
        f"""
story: tale
cards:
  - id: start
    title: Start
    text: The beginning.
{extra}    options:
      - label: First
        description: d
{option_extra}{SIX}
      - label: Second
        description: d
{SIX}
""",
    )
    return cards[0][0]


def test_the_outcome_fields_match_the_engine() -> None:
    assert set(story_files.OUTCOME_FIELDS) == set(OUTCOME_TEXTS.values())


def test_friendly_names_become_the_engine_names(tmp_path: Path) -> None:
    card = one_card(tmp_path, extra="    stages: adult\n    when: {money: {min: 5}}\n")

    assert card["id"] == "tale_start"
    assert card["description"] == "The beginning."
    assert card["stages"] == ["adult"]
    assert card["conditions"] == {"money": {"min": 5}}
    assert card["options"][0]["critical_success"] == "f"
    assert "outcomes" not in card["options"][0]


def test_signs_and_yes_and_no_stay_as_the_engine_wants_them(tmp_path: Path) -> None:
    card = one_card(
        tmp_path,
        option_extra=(
            "        effects: {happiness: +M, money: -50, stress: =0}\n"
            "        sets: {income: +5, lovers: -1, flags: [no, yes, on]}\n"
        ),
    )
    option = card["options"][0]

    assert option["effects"] == {"happiness": "+M", "money": -50, "stress": "=0"}
    assert option["sets"] == {"income": "+5", "lovers": "-1", "flags": ["no", "yes", "on"]}


def test_short_ids_of_the_story_become_full_ids(tmp_path: Path) -> None:
    cards = story(
        tmp_path,
        f"""
story: tale
category: work
cards:
  - id: start
    title: Start
    text: x
    options:
      - label: Go
        description: d
        followup: {{event: later, in_days: 2}}
{SIX}
      - label: Stay
        description: d
{SIX}
  - id: later
    title: Later
    text: y
    after: {{event: start, option: go, outcome: win}}
    when: {{happened: [{{event: start}}]}}
    options:
      - label: Go
        description: d
{SIX}
      - label: Stay
        description: d
{SIX}
""",
    )
    start, later = (card for card, _, _ in cards)

    assert {category for _, category, _ in cards} == {"work"}
    assert start["options"][0]["followup"]["event"] == "tale_later"
    assert later["after"]["event"] == "tale_start"
    assert later["conditions"]["happened"][0]["event"] == "tale_start"


def test_the_chain_of_a_story_file_books_its_cards(tmp_path: Path, character: Character) -> None:
    cards = [card for card, _, _ in story_files.load_story_cards(_example_folder(tmp_path))]
    prepared = [_prepare(card) for card in cards]
    followers = _index(prepared)
    found = next(c for c in prepared if c["id"] == "example_umbrella_found")
    hand_in = next(o for o in found["options"] if o["key"] == "hand_in")

    assert {c["id"] for c, _ in followers["example_umbrella_found"]} == {
        "example_umbrella_thank_you",
        "example_umbrella_rightful_owner",
    }
    assert all(card["followup_only"] for card in prepared[1:])
    assert hand_in["label"] == "Hand it in"


def _example_folder(tmp_path: Path) -> Path:
    folder = tmp_path / "stories"
    folder.mkdir(exist_ok=True)
    shutil.copy(EXAMPLE, folder / "example.yaml")
    return folder


def _prepare(card: Event) -> Event:
    events._prepare(card, "example_umbrella")
    return card


def test_the_example_story_passes_the_card_checker(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cards = [_prepare(c) for c, _, _ in story_files.load_story_cards(_example_folder(tmp_path))]

    for card in cards:
        monkeypatch.setitem(events._BY_ID, card["id"], card)

    problems = [problem for card in cards for problem in card_problems(card)]

    assert problems == []
    assert len(cards) == 3


def test_every_mistake_is_reported_with_its_file_and_card(tmp_path: Path) -> None:
    with pytest.raises(ValueError) as error:
        story(
            tmp_path,
            """
story: Bad Name
cards:
  - id: start
    title: Start
""",
        )

    message = str(error.value)

    assert "stories/test.yaml" in message
    assert "'story:'" in message

    with pytest.raises(ValueError) as error:
        story(
            tmp_path,
            f"""
story: tale
cards:
  - id: start
    title: Start
    options:
      - label: One
        description: d
        outcomes:
          critical_failure: a
          sucess: typo
      - label: Two
        description: d
{SIX}
""",
        )

    message = str(error.value)

    assert "card 1 'start'" in message
    assert "needs 'text'" in message
    assert "unknown outcome 'sucess'" in message


def test_a_key_written_twice_is_refused(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="'title' is written twice"):
        story(tmp_path, "story: tale\ncards:\n  - id: a\n    title: A\n    title: B\n")


def test_the_engine_checker_still_catches_what_the_loader_leaves_to_it(tmp_path: Path) -> None:
    card = one_card(tmp_path, extra="    colour: red\n")

    assert any("unknown field 'colour'" in problem for problem in card_problems(card))


def test_story_cards_say_which_file_they_came_from() -> None:
    assert all(source.startswith("stories/") for source in events.SOURCES.values())


def _strict_env(folder: Path) -> dict[str, str]:
    """The environment for a fresh game start-up that reads this stories folder, not lenient."""

    import os

    env = {**os.environ, "LIFE_SIMULATOR_STORIES": str(folder)}
    env.pop("LIFE_SIMULATOR_LENIENT", None)  # importing writer_tools elsewhere sets it
    return env


def test_story_files_load_into_the_game_at_start_up(tmp_path: Path) -> None:
    """The whole path, in a fresh process: files in the stories folder become cards."""

    import subprocess
    import sys

    _example_folder(tmp_path)
    code = (
        "import engine, events; "
        "ids = sorted(e['id'] for e in events.EVENTS if e['category'] == 'example_umbrella'); "
        "print(ids); print(sorted(events.SOURCES.values())[0]); "
        "print(len(engine.chains._FOLLOWERS['example_umbrella_found']))"
    )
    env = _strict_env(tmp_path / "stories")
    done = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        cwd=Path(__file__).resolve().parent.parent,
        env=env,
    )

    assert done.returncode == 0, done.stderr
    assert "example_umbrella_thank_you" in done.stdout
    assert done.stdout.strip().endswith("2")


def test_a_broken_story_stops_the_game_loading_unless_a_writers_tool_asks_otherwise(
    tmp_path: Path,
) -> None:
    import subprocess
    import sys

    folder = tmp_path / "stories"
    folder.mkdir()
    (folder / "bad.yaml").write_text("story: tale\ncards: nope\n", encoding="utf-8")
    root = Path(__file__).resolve().parent.parent
    env = _strict_env(folder)

    strict = subprocess.run(
        [sys.executable, "-c", "import engine"], capture_output=True, text=True, cwd=root, env=env
    )
    lenient = subprocess.run(
        [sys.executable, "-c", "import engine, events; print(events.STORY_PROBLEMS)"],
        capture_output=True,
        text=True,
        cwd=root,
        env={**env, "LIFE_SIMULATOR_LENIENT": "1"},
    )

    assert strict.returncode != 0
    assert "needs 'cards:'" in strict.stderr
    assert lenient.returncode == 0, lenient.stderr
    assert "needs 'cards:'" in lenient.stdout
