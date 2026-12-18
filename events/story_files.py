"""
Story files: event cards written in plain-text YAML, for writers who don't
code. One file in stories/ holds one story (a few cards that belong
together); it's turned into the same cards the Python files in the
category folders hold, so the engine can't tell them apart.

The format is explained for writers in docs/story_writing_guide.md, and
stories/_example_story.yaml is a template to copy. In short:

    story: lost_dog              # the story's name; its cards' ids start with it
    category: pets_and_animals   # optional: which category the cards count as
    cards:
      - id: poster               # becomes lost_dog_poster
        title: ...
        text: ...                # the card's description
        when: {...}              # the card's conditions
        after: {event: ..., outcome: win}
        options:
          - label: ...
            description: ...
            outcomes:            # all six texts
              critical_failure: ...
              ...

Everything else on a card or option has the same name and shape as in
events/__init__.py (effects, sets, checks, followup...). Differences:

  * "text" for "description", "when" for "conditions", and the six
    outcome texts go under "outcomes" (the flat fields work too).
  * "stages" may be one word instead of a list.
  * Ids are short: the story's name is put in front. A card, followup,
    "after" or "happened" that names a card of the same story by its short
    id is changed to its full id.
  * "+1", "-S", "=100" and "yes" stay text, as the engine wants them (plain
    YAML would turn "+1" into the number 1, and "no" into false).
  * A key written twice is a mistake, not "the last one wins".

Files starting with "_" are ignored (templates, drafts). Every mistake in
every file is reported at once, with the file and the card.
"""

import os
import re
from pathlib import Path
from typing import Any

import yaml

# The folder of story files. LIFE_SIMULATOR_STORIES points somewhere else (the tests use it).
STORIES_DIR = Path(
    os.environ.get("LIFE_SIMULATOR_STORIES") or Path(__file__).resolve().parent.parent / "stories"
)

# The six outcome texts of an option (the same as OUTCOME_TEXTS in
# engine/data/constants.py: tests/test_story_files.py checks they match).
OUTCOME_FIELDS = (
    "critical_failure",
    "failure",
    "mild_failure",
    "mild_success",
    "success",
    "critical_success",
)

NAME_PATTERN = re.compile(r"[a-z0-9_]+")
SIGNED_NUMBER = re.compile(r"[+-]\d+")
EFFECT_FIELDS = (
    "effects",
    "failure_effects",
    "critical_success_effects",
    "critical_failure_effects",
)
STORY_FIELDS = {"story", "category", "cards"}

# A card as read from a story file, with its category and the file it came from.
StoryCard = tuple[dict[str, Any], str, str]


class _StoryLoader(yaml.SafeLoader):
    """
    YAML with the surprises taken out: only true and false are booleans
    (not yes, no, on, off), numbers with a sign stay text ("+1" is a
    change, 1 is an exact value), and a key written twice is an error.
    """

    def construct_mapping(self, node: Any, deep: bool = False) -> dict[Any, Any]:
        seen: set[Any] = set()

        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)

            if key in seen:
                raise yaml.constructor.ConstructorError(
                    None,
                    None,
                    f"'{key}' is written twice in the same place",
                    key_node.start_mark,
                )

            seen.add(key)

        return super().construct_mapping(node, deep)


_StoryLoader.yaml_implicit_resolvers = {
    first: [
        (tag, pattern)
        for tag, pattern in resolvers
        if tag not in ("tag:yaml.org,2002:bool", "tag:yaml.org,2002:int")
    ]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_StoryLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|false)$"), list("tf")
)
_StoryLoader.add_implicit_resolver(
    "tag:yaml.org,2002:int", re.compile(r"^(?:0|[1-9][0-9]*)$"), list("0123456789")
)


def _tidy(value: Any) -> Any:
    """Cut the stray newline a block of text ends with, everywhere in the card."""

    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):
        return [_tidy(item) for item in value]
    if isinstance(value, dict):
        return {key: _tidy(item) for key, item in value.items()}
    return value


def _effects(effects: Any) -> Any:
    """In effects a plain number is an exact amount, so a signed one is read back as a number."""

    if not isinstance(effects, dict):
        return effects

    return {
        stat: int(value) if isinstance(value, str) and SIGNED_NUMBER.fullmatch(value) else value
        for stat, value in effects.items()
    }


def _localise_followup(followup: Any, story: str, short_ids: set[str]) -> None:
    if isinstance(followup, dict) and followup.get("event") in short_ids:
        followup["event"] = f"{story}_{followup['event']}"


def _localise_conditions(conditions: Any, story: str, short_ids: set[str]) -> None:
    if not isinstance(conditions, dict):
        return

    for field in ("happened", "not_happened"):
        rule = conditions.get(field)

        for entry in [rule] if isinstance(rule, dict) else rule if isinstance(rule, list) else []:
            _localise_followup(entry, story, short_ids)


def _localise(card: dict[str, Any], story: str, short_ids: set[str]) -> None:
    """Change short ids of the story's own cards into full ids, wherever a card names another."""

    after = card.get("after")

    for trigger in [after] if isinstance(after, dict) else after if isinstance(after, list) else []:
        _localise_followup(trigger, story, short_ids)

    for place in [card, *(o for o in card.get("options", []) if isinstance(o, dict))]:
        _localise_followup(place.get("followup"), story, short_ids)
        _localise_followup(place.get("failure_followup"), story, short_ids)
        _localise_conditions(place.get("conditions"), story, short_ids)


def _option(option: Any, where: str, problems: list[str]) -> Any:
    """One option as the engine wants it: the outcomes spread out, effects read right."""

    if not isinstance(option, dict):
        problems.append(f"{where}: each option must be a list of fields like 'label: ...'")
        return option

    option = dict(option)
    outcomes = option.pop("outcomes", None)

    if outcomes is not None:
        if not isinstance(outcomes, dict):
            problems.append(f"{where}: outcomes must list {', '.join(OUTCOME_FIELDS)}")
        else:
            for name in outcomes.keys() - set(OUTCOME_FIELDS):
                problems.append(
                    f"{where}: unknown outcome '{name}' (use {', '.join(OUTCOME_FIELDS)})"
                )
            for name in outcomes.keys() & set(OUTCOME_FIELDS):
                if name in option:
                    problems.append(
                        f"{where}: '{name}' is written twice (in outcomes and beside it)"
                    )
            option.update({name: text for name, text in outcomes.items() if name in OUTCOME_FIELDS})

    for field in EFFECT_FIELDS:
        if field in option:
            option[field] = _effects(option[field])

    return option


def _card(
    raw: Any, story: str, where: str, short_ids: set[str], problems: list[str]
) -> dict[str, Any] | None:
    """One card of a story as an event dict, or None when it can't be read."""

    if not isinstance(raw, dict):
        problems.append(f"{where}: each card must be a list of fields like 'id: ...'")
        return None

    card = dict(raw)
    short_id = card.get("id")

    if not isinstance(short_id, str) or not NAME_PATTERN.fullmatch(short_id):
        problems.append(f"{where}: needs an 'id' of lower case letters, digits and underscores")
        return None

    where = f"{where} '{short_id}'"
    card["id"] = f"{story}_{short_id}"

    for friendly, engine_name in (("text", "description"), ("when", "conditions")):
        if friendly in card:
            if engine_name in card:
                problems.append(f"{where}: has both '{friendly}' and '{engine_name}'")
            card[engine_name] = card.pop(friendly)

    for field in ("title", "description", "options"):
        if field not in card:
            problems.append(f"{where}: needs '{'text' if field == 'description' else field}'")

    if isinstance(card.get("stages"), str):
        card["stages"] = [card["stages"]]

    if "category" in card:
        problems.append(
            f"{where}: 'category' goes at the top of the file, once for the whole story"
        )

    options = card.get("options")

    if isinstance(options, list):
        card["options"] = [
            _option(option, f"{where} option {number}", problems)
            for number, option in enumerate(options, start=1)
        ]
    elif options is not None:
        problems.append(f"{where}: 'options' must be a list")

    for field in EFFECT_FIELDS:
        if field in card:
            card[field] = _effects(card[field])

    _localise(card, story, short_ids)
    return card


def read_story(path: Path, root: Path, problems: list[str]) -> list[StoryCard]:
    """The cards of one story file; mistakes are added to problems."""

    name = path.relative_to(root).as_posix()

    try:
        data = yaml.load(path.read_text(encoding="utf-8"), Loader=_StoryLoader)
    except yaml.YAMLError as error:
        problems.append(
            f"{name}: can't be read as YAML: {error}\n    Tip: text that starts with {{ [ ' \" * & ! % @ "
            "or has a colon and a space inside needs double quotes around it."
        )
        return []

    if not isinstance(data, dict):
        problems.append(f"{name}: should start with 'story: ...' and 'cards:'")
        return []

    for field in data.keys() - STORY_FIELDS:
        problems.append(f"{name}: unknown field '{field}' (use {', '.join(sorted(STORY_FIELDS))})")

    story = data.get("story")

    if not isinstance(story, str) or not NAME_PATTERN.fullmatch(story):
        problems.append(
            f"{name}: needs 'story:' with a name of lower case letters, digits and underscores"
        )
        return []

    category = data.get("category", story)

    if not isinstance(category, str) or not NAME_PATTERN.fullmatch(category):
        problems.append(f"{name}: 'category' must be lower case letters, digits and underscores")
        return []

    raw_cards = data.get("cards")

    if not isinstance(raw_cards, list) or not raw_cards:
        problems.append(f"{name}: needs 'cards:' with at least one card")
        return []

    short_ids = {
        card["id"]
        for card in raw_cards
        if isinstance(card, dict) and isinstance(card.get("id"), str)
    }
    cards = []

    for number, raw in enumerate(raw_cards, start=1):
        card = _card(_tidy(raw), story, f"{name}, card {number}", short_ids, problems)

        if card:
            cards.append((card, category, name))

    return cards


def story_files(directory: Path = STORIES_DIR, drafts: bool = False) -> list[Path]:
    """The story files in the folder (and its subfolders); drafts are the ones starting with _."""

    if not directory.is_dir():
        return []

    return [
        path
        for path in sorted(directory.rglob("*"))
        if path.suffix in (".yaml", ".yml") and (drafts or not path.name.startswith("_"))
    ]


def read_story_cards(directory: Path = STORIES_DIR) -> tuple[list[StoryCard], list[str]]:
    """Every card of every story file in the folder, and the mistakes found along the way."""

    problems: list[str] = []
    cards: list[StoryCard] = []

    for path in story_files(directory):
        cards += read_story(path, directory.parent, problems)

    return cards, problems


def load_story_cards(directory: Path = STORIES_DIR) -> list[StoryCard]:
    """
    Every card of every story file in the folder (and its subfolders), as
    (card, category, file). Raises one ValueError listing every mistake.
    """

    cards, problems = read_story_cards(directory)

    if problems:
        raise ValueError("Problems in story files:\n" + "\n".join(problems))

    return cards
