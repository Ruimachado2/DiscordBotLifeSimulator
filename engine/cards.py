"""
Card checks: mistakes in event cards (and omens) are found when the
engine loads, so a broken card stops the bot instead of breaking a poll.
"""

import re
from typing import Any, cast

from events import EVENTS, LENIENT, SOURCES, get_event

from .cast import featured_cast
from .chains import chain_problems
from .data import names, omens, seasons
from .data.cast import CAST
from .data.conduct import CONDUCT
from .data.constants import (
    DIFFICULTY,
    EFFECT_SIZES,
    HEAL_ANY_INJURY_FLAG,
    HOUSING,
    INJURY_PREFIX,
    MAX_OPTIONS,
    MENUS,
    MONEY_SIZES,
    OUTCOME_TEXTS,
    PARTNER_STATUSES,
    PLACEHOLDER_PATTERN,
    STAGE_IDS,
    STATS,
    TEXT_FIELDS,
)
from .data.crossovers import CROSSOVERS, REACTION_TRIGGERS
from .data.demon import DEMON_NAME, DEMON_OPTION
from .data.echoes import ECHO_OUTCOMES
from .data.factions import FACTIONS
from .data.forms import FORMS
from .data.items import TAKE_ANY_ITEM_FLAG
from .data.moodlets import MOODLETS
from .data.mutations import MUTATIONS, RANDOM_MUTATION
from .data.mystery import CASES, FACTS, SUSPECTS
from .data.personality import PERSONALITY
from .data.places import HOME, PLACES
from .data.town_stories import ANSWERS
from .data.wanted import CLEAR_ANY_WANTED_FLAG, HUNTERS
from .data.witch import FROG_OPTION
from .experiences import experience_rule_problems
from .factions import rep_condition_problems
from .injuries import INJURIES
from .past import past_rule_problems
from .types import Character, Event, Option

# The fields a card may use: the ones in types.py, less the special
# options' markers the engine adds itself.
EVENT_FIELDS = Event.__required_keys__ | Event.__optional_keys__
OPTION_FIELDS = (Option.__required_keys__ | Option.__optional_keys__) - {
    "fate",
    "veto",
    "leave",
    "choice_key",
    "mutation",
    "demon",
}


# What a "conditions" block may ask about: the character's own fields, and
# the things worked out from them (options.py unmet_conditions()).
CONDITION_FIELDS = Character.__annotations__.keys() | {
    "artefacts",
    "cast",
    "days_away",
    "experiences",
    "happened",
    "town",
    "injuries",
    "mutations",
    "not_happened",
    "personality",
    "rep",
}


def condition_field_problems(where: str, conditions: Any) -> list[str]:
    """A misspelt or misplaced condition would only crash the game once it was checked."""

    return [
        f"{where}: unknown condition '{field}'"
        for field in sorted((conditions or {}).keys() - CONDITION_FIELDS)
    ]


def card_problems(event: Event) -> list[str]:
    """Mistakes in a card's use of the engine's fields (empty if none)."""

    problems: list[str] = []

    for field in sorted(event.keys() - EVENT_FIELDS):
        problems.append(f"unknown field '{field}' (see engine/types.py)")

    # Cards are written by hand, so these take Any: anything could be there.
    def check_effects(where: str, effects: Any) -> None:
        for stat, value in (effects or {}).items():
            if stat not in STATS:
                problems.append(f"{where}: unknown stat '{stat}'")
            elif isinstance(value, str) and value.startswith("="):
                numbers = value[1:].split(":")

                if (
                    len(numbers) > 2
                    or not all(n.lstrip("-").isdigit() for n in numbers)
                    or (stat != "money" and not all(0 <= int(n) <= 100 for n in numbers))
                ):
                    problems.append(
                        f"{where}: '{value}' should be = and a number, or =low:high "
                        f"(0-100 for {stat})"
                    )
            elif isinstance(value, str):
                sizes = MONEY_SIZES if stat == "money" else EFFECT_SIZES
                if value[:1] not in "+-" or value[1:] not in sizes:
                    problems.append(
                        f"{where}: '{value}' should be + or - and one of {', '.join(sizes)}"
                    )
            elif not isinstance(value, int):
                problems.append(f"{where}: {stat} must be a size or a number")

    def check_stat_checks(where: str, stat_checks: Any) -> None:
        for stat, direction in (stat_checks or {}).items():
            if stat not in STATS:
                problems.append(f"{where}: checks an unknown stat '{stat}'")
            elif direction not in (1, -1):
                problems.append(
                    f"{where}: checks {stat} with {direction!r}; use 1 (a high {stat} helps) "
                    f"or -1 (a low {stat} helps)"
                )

    def check_followup(where: str, followup: Any) -> None:
        if followup is None:
            return
        if (
            not isinstance(followup, dict)
            or "event" not in followup
            or not isinstance(followup.get("in_days"), int)
        ):
            problems.append(f"{where}: needs {{'event': id, 'in_days': n}}")
        elif not get_event(followup["event"]):
            problems.append(f"{where}: unknown event '{followup['event']}'")

    def check_flags(where: str, flags: Any) -> None:
        if not isinstance(flags, list) or not all(
            isinstance(f, str) and f.lstrip("-") for f in flags
        ):
            problems.append(f"{where}: flags must be a list of names")
            return
        for flag in flags:
            name = flag.lstrip("-")
            if name.startswith("mut_") and name not in MUTATIONS and name != RANDOM_MUTATION:
                problems.append(
                    f"{where}: unknown mutation '{flag}' (see engine/data/mutations.py)"
                )
            if (
                name.startswith(INJURY_PREFIX)
                and name not in INJURIES
                and name != HEAL_ANY_INJURY_FLAG
            ):
                problems.append(f"{where}: unknown injury '{flag}' (see engine/data/traits.py)")
            if name == HEAL_ANY_INJURY_FLAG and not flag.startswith("-"):
                problems.append(
                    f"{where}: '{HEAL_ANY_INJURY_FLAG}' only heals: write '-{HEAL_ANY_INJURY_FLAG}'"
                )
            if name == TAKE_ANY_ITEM_FLAG and not flag.startswith("-"):
                problems.append(
                    f"{where}: '{TAKE_ANY_ITEM_FLAG}' only takes away: write '-{TAKE_ANY_ITEM_FLAG}'"
                )
            if flag == CLEAR_ANY_WANTED_FLAG:
                problems.append(
                    f"{where}: '{CLEAR_ANY_WANTED_FLAG}' only clears: "
                    f"write '-{CLEAR_ANY_WANTED_FLAG}'"
                )
            if flag.lstrip("-").startswith("mood_") and flag.lstrip("-") not in MOODLETS:
                problems.append(f"{where}: unknown mood '{flag}' (see engine/data/moodlets.py)")

    def check_personality(where: str, scales: Any) -> None:
        if not isinstance(scales, dict):
            problems.append(f"{where}: personality must be {{scale: ...}}")
            return
        for scale in scales:
            if scale not in PERSONALITY:
                problems.append(
                    f"{where}: unknown personality '{scale}' (use {', '.join(PERSONALITY)})"
                )

    def check_cast(where: str, rule: Any, is_set: bool) -> None:
        if not isinstance(rule, dict):
            problems.append(f"{where}: cast must be {{role: ...}}")
            return
        for role, value in rule.items():
            if role not in CAST:
                problems.append(f"{where}: unknown cast role '{role}' (use {', '.join(CAST)})")
            elif is_set and not (
                value in ("gone", "friend")
                or isinstance(value, int)
                or (isinstance(value, str) and value[:1] in "+-" and value[1:].isdigit())
            ):
                problems.append(
                    f'{where}: cast {role} must be a change like "+1", "gone", "frog" or "friend"'
                )
            elif not is_set and value not in ("met", "unmet") and not isinstance(value, dict):
                problems.append(f'{where}: cast {role} must be "met", "unmet" or {{"min", "max"}}')

    def check_rep(where: str, changes: Any) -> None:
        if not isinstance(changes, dict):
            problems.append(f'{where}: rep must be {{faction: "+n"}}')
            return
        for key, change in changes.items():
            if key not in FACTIONS:
                problems.append(f"{where}: unknown faction '{key}' (use {', '.join(FACTIONS)})")
            elif not (isinstance(change, str) and change[:1] in "+-" and change[1:].isdigit()):
                problems.append(f'{where}: rep change for {key} must be like "+2" or "-1"')

    def check_sets(where: str, sets: Any) -> None:
        for field, value in (sets or {}).items():
            if field == "flags":
                check_flags(where, value)
            elif field == "cast":
                check_cast(where, value, is_set=True)
            elif field == "personality":
                check_personality(where, value)
            elif field == "experiences":
                problems.extend(experience_rule_problems(where, value))
            elif field == "rep":
                check_rep(where, value)
            elif field == "living" and value not in HOUSING:
                problems.append(f"{where}: living must be one of {', '.join(HOUSING)}")
            elif field == "form" and value not in FORMS:
                problems.append(f"{where}: form must be one of {', '.join(FORMS)}")
            elif field == "place" and value not in PLACES:
                problems.append(f"{where}: place must be one of {', '.join(PLACES)}")
            elif field == "partner" and value not in PARTNER_STATUSES:
                problems.append(f"{where}: partner must be one of {', '.join(PARTNER_STATUSES)}")
            elif field in ("income", "children", "pets", "lovers", "gloom", "age"):
                if not (
                    isinstance(value, int)
                    or (isinstance(value, str) and value[:1] in "+-" and value[1:].isdigit())
                ):
                    problems.append(f'{where}: {field} must be a number or a change like "+1"')
            elif field == "friend_name":
                if where == "sets":
                    problems.append(f"{where}: friend_name goes in an option's sets")
                elif not (isinstance(value, str) and value.strip()):
                    problems.append(f"{where}: friend_name must be a name")
                elif "best_friend" not in sets.get("flags", []):
                    problems.append(f"{where}: friend_name needs the best_friend flag beside it")
            elif field == "partner_name":
                if not (isinstance(value, str) and value.strip()):
                    problems.append(f"{where}: partner_name must be a name")
                elif sets.get("partner") not in ("dating", "married"):
                    problems.append(f"{where}: partner_name needs a new partner beside it")
            elif field not in (
                "living",
                "partner",
                "form",
                "place",
                "personality",
                "rep",
                "cast",
                "experiences",
            ):
                problems.append(f"{where}: can't set '{field}'")

    menus = [kind for kind in MENUS if event.get(kind)]
    menu = menus[0] if menus else None

    if len(menus) > 1:
        problems.append(f"a card can only be in one menu, not {' and '.join(menus)}")

    if not 2 <= len(event["options"]) <= MAX_OPTIONS:
        problems.append(f"needs 2 to {MAX_OPTIONS} options, not {len(event['options'])}")

    if "requires" in event:
        problems.append("'requires' was replaced by flags (see events/__init__.py)")

    texts = [("title", event.get("title", "")), ("description", event.get("description", ""))]
    texts += [
        (f"option '{option.get('label')}' {field}", option[field])
        # The fields are named by a variable, so mypy sees plain dicts.
        for option in cast(list[dict[str, Any]], event["options"])
        for field in TEXT_FIELDS
        if isinstance(option.get(field), str)
    ]

    for where, text in texts:
        for name in PLACEHOLDER_PATTERN.findall(text):
            if name not in names.NAME_FALLBACKS:
                problems.append(
                    f"{where}: unknown name {{{name}}} (use "
                    + ", ".join("{" + n + "}" for n in names.NAME_FALLBACKS)
                    + ")"
                )

    for form in event.get("forms", []):
        if form not in FORMS:
            problems.append(f"unknown form '{form}'")

    if "season" in event and event["season"] not in (s["id"] for s in seasons.SEASONS):
        problems.append(
            f"unknown season '{event['season']}' (use "
            + ", ".join(s["id"] for s in seasons.SEASONS)
            + ")"
        )

    if event.get("place", HOME) not in PLACES:
        problems.append(f"unknown place '{event.get('place')}' (use {', '.join(PLACES)})")
    elif event.get("place", HOME) != HOME and (menu or event.get("meltdown")):
        problems.append("menu and meltdown cards happen at home: they can't have a place")

    for where, rule in [("conditions", event.get("conditions", {}))] + [
        (f"option '{option.get('label')}' conditions", option.get("conditions", {}))
        for option in event["options"]
    ]:
        problems += condition_field_problems(where, rule)
        wanted = rule.get("place", [])
        for place in [wanted] if isinstance(wanted, str) else wanted:
            if place not in PLACES:
                problems.append(f"{where}: unknown place '{place}' (use {', '.join(PLACES)})")

    for stage in event.get("stages", []):
        if stage not in STAGE_IDS:
            problems.append(f"unknown stage '{stage}'")

    if "reaction" in event:
        if event["reaction"] not in REACTION_TRIGGERS:
            problems.append(
                f"unknown reaction '{event['reaction']}' (use {', '.join(REACTION_TRIGGERS)})"
            )
        if not event.get("followup_only"):
            problems.append("reaction cards need followup_only: True (they're booked, not drawn)")

    if "ambush" in event:
        hunter = event["ambush"]
        if hunter not in HUNTERS:
            problems.append(f"unknown hunter '{hunter}' (use {', '.join(HUNTERS)})")
        elif not any(
            f"-wanted_{hunter}" in (sets or {}).get("flags", [])
            for option in event["options"]
            for sets in (option.get("sets"), option.get("failure_sets"))
        ):
            problems.append(f"an ambush needs an option that clears '-wanted_{hunter}'")
        if menu or event.get("meltdown") or event.get("place", HOME) != HOME:
            problems.append("ambush cards happen at home, and aren't menus or meltdowns")

    check_followup("followup", event.get("followup"))

    problems += chain_problems(event)

    if "after" in event and (menu or event.get("meltdown") or event.get("ambush")):
        problems.append("a card that follows on from another can't be a menu, meltdown or ambush")

    if "echo" in event and event["echo"] not in ECHO_OUTCOMES:
        problems.append(f"echo must be one of {', '.join(ECHO_OUTCOMES)}")

    if "echo" not in event and "{past_" in str(event):
        problems.append('{past_event} and the like need "echo" on the card')

    check_sets("sets", event.get("sets"))

    if "personality" in event.get("conditions", {}):
        check_personality("conditions", event["conditions"]["personality"])

    if "flags" in event.get("conditions", {}):
        check_flags("conditions", event["conditions"]["flags"])

    if "experiences" in event.get("conditions", {}):
        problems += experience_rule_problems("conditions", event["conditions"]["experiences"])

    for field in ("happened", "not_happened"):
        if field in event.get("conditions", {}):
            problems += past_rule_problems(f"conditions {field}", event["conditions"][field])

    keys = [option["key"] for option in event["options"] if "key" in option]
    for key in sorted({key for key in keys if keys.count(key) > 1}):
        problems.append(f"two options have the key '{key}'")
    for key in keys:
        if not re.fullmatch(r"[a-z0-9_]+", key):
            problems.append(
                f"option key '{key}' must be lower case letters, digits and underscores"
            )

    # A card that names someone from the cast must make sure they're
    # around (or, for an introduction, not met yet).
    cast_rule = event.get("conditions", {}).get("cast", {})
    check_cast("conditions", cast_rule, is_set=False)

    for role in sorted(featured_cast(event) - set(cast_rule)):
        problems.append(f'names {{{role}}} but has no "cast" condition on {role}')

    if "rep" in event.get("conditions", {}):
        problems += [f"conditions: {p}" for p in rep_condition_problems(event["conditions"]["rep"])]

    if event.get("faction") is not None and event.get("faction") not in FACTIONS:
        problems.append(f"unknown faction '{event.get('faction')}' (use {', '.join(FACTIONS)})")

    for option in event["options"]:
        where = f"option '{option.get('label')}'"
        for field in sorted(option.keys() - OPTION_FIELDS):
            problems.append(f"{where}: unknown field '{field}' (see engine/types.py)")
        check_effects(where, option.get("effects"))
        check_effects(where + " failure_effects", option.get("failure_effects"))
        for key in ("critical_success_effects", "critical_failure_effects"):
            check_effects(f"{where} {key}", option.get(key))
        for result, amount in option.get("money_lost", {}).items():
            if result not in OUTCOME_TEXTS.values():
                problems.append(f"{where} money_lost: unknown result '{result}'")
            if not str(amount).startswith("-"):
                problems.append(f"{where} money_lost: use a loss like \"-S\", not '{amount}'")
            check_effects(f"{where} money_lost", {"money": amount})
        for result, gain in option.get("money_gained", {}).items():
            if result not in OUTCOME_TEXTS.values():
                problems.append(f"{where} money_gained: unknown result '{result}'")
            if str(gain).startswith(("-", "=")):
                problems.append(f"{where} money_gained: use a gain like \"+S\", not '{gain}'")
            check_effects(f"{where} money_gained", {"money": gain})
        for result, changes in option.get("standing", {}).items():
            if result not in OUTCOME_TEXTS.values():
                problems.append(f"{where} standing: unknown result '{result}'")
            check_rep(f"{where} standing", changes)
        for result, amount in option.get("performance_lost", {}).items():
            if result not in OUTCOME_TEXTS.values():
                problems.append(f"{where} performance_lost: unknown result '{result}'")
            if not str(amount).startswith("-"):
                problems.append(f"{where} performance_lost: use a loss like \"-S\", not '{amount}'")
            check_effects(f"{where} performance_lost", {"job_performance": amount})
        check_stat_checks(where, option.get("checks"))
        check_followup(where + " followup", option.get("followup"))
        check_followup(where + " failure_followup", option.get("failure_followup"))

        missing = [
            field for field in OUTCOME_TEXTS.values() if not str(option.get(field, "")).strip()
        ]
        if missing:
            problems.append(f"{where}: needs a text for {', '.join(missing)}")
        if not str(option.get("description") or "").strip():
            problems.append(f"{where}: needs a description (the line under its label on the poll)")

        for variant in option.get("text_variants", []):
            problems += check_variant(f"{where} text_variants", variant, cast_rule)

        if option.get("difficulty", "normal") not in DIFFICULTY:
            problems.append(f"{where}: difficulty must be one of {', '.join(DIFFICULTY)}")

        if "answer" in option and option["answer"] not in ANSWERS.get(event["category"], []):
            answers = ", ".join(ANSWERS.get(event["category"], [])) or "left out in this folder"
            problems.append(f"{where}: answer must be {answers}")

        if "conduct" in option and option["conduct"] not in CONDUCT:
            problems.append(f"{where}: conduct must be one of {', '.join(CONDUCT)}")

        for key in (
            "choice_sets",
            "sets",
            "failure_sets",
            "critical_success_sets",
            "mild_success_sets",
            "high_failure_sets",
            "critical_failure_sets",
        ):
            check_sets(f"{where} {key}", option.get(key))

        if "personality" in option.get("conditions", {}):
            check_personality(where + " conditions", option["conditions"]["personality"])

        if "flags" in option.get("conditions", {}):
            check_flags(where + " conditions", option["conditions"]["flags"])

        if "experiences" in option.get("conditions", {}):
            problems += experience_rule_problems(
                where + " conditions", option["conditions"]["experiences"]
            )

        for field in ("happened", "not_happened"):
            if field in option.get("conditions", {}):
                problems += past_rule_problems(
                    f"{where} conditions {field}", option["conditions"][field]
                )

        if "rep" in option.get("conditions", {}):
            problems += [
                f"{where} conditions: {p}"
                for p in rep_condition_problems(option["conditions"]["rep"])
            ]

        if "cast" in option.get("conditions", {}):
            check_cast(where + " conditions", option["conditions"]["cast"], is_set=False)

        if menu:
            problems += check_menu_choice(menu, where, option)

    return problems


def check_variant(where: str, variant: Any, card_cast: Any) -> list[str]:
    """
    Mistakes in one "text_variants" entry: it needs conditions and at
    least one outcome text, and may only name cast members that its own
    (or the card's) conditions make sure are around.
    """

    texts = [variant[field] for field in OUTCOME_TEXTS.values() if field in variant]
    problems = []

    for field in sorted(variant.keys() - {"conditions", *OUTCOME_TEXTS.values()}):
        problems.append(f"{where}: unknown field '{field}'")

    if not variant.get("conditions") or not texts:
        problems.append(f"{where}: needs conditions and at least one outcome text")

    conditions = variant.get("conditions", {})
    problems += condition_field_problems(where, conditions)

    # A misspelt event or option here wouldn't crash: the text would just
    # never be shown.
    for field in ("happened", "not_happened"):
        if field in conditions:
            problems += past_rule_problems(f"{where} conditions {field}", conditions[field])

    have = {*card_cast, *variant.get("conditions", {}).get("cast", {})}

    for name in sorted({name for text in texts for name in PLACEHOLDER_PATTERN.findall(text)}):
        if name not in names.NAME_FALLBACKS:
            problems.append(f"{where}: unknown name {{{name}}}")
        elif name in CAST and name not in have:
            problems.append(f'{where}: names {{{name}}} but has no "cast" condition on {name}')

    return problems


def check_menu_choice(menu: str, where: str, option: Option) -> list[str]:
    """
    A menu card's options (shop items, activities) can't hurt or kill:
    menus don't check for deaths, so risks belong in events they lead to.
    Shop items also need a price.
    """

    problems = []
    money = option.get("effects", {}).get("money")

    priced = (isinstance(money, str) and money.startswith("-")) or (
        isinstance(money, int) and money < 0
    )

    if menu == "shop" and not priced:
        problems.append(f'{where}: a shop item needs a price ("money": "-M")')

    if option.get("deadly"):
        problems.append(f"{where}: a {menu} choice can't be deadly")

    for key in ("effects", "failure_effects", "critical_failure_effects"):
        health = cast(dict[str, Any], option).get(key, {}).get("health", 0)

        if (isinstance(health, str) and health.startswith(("-", "="))) or (
            isinstance(health, int) and health < 0
        ):
            problems.append(f"{where}: a {menu} choice can't cost health ({key})")

    return problems


def mutation_problems() -> list[str]:
    """
    Mistakes in the mutations' own options (data/mutations.py). They're
    checked like a card's options, on a stand-in card holding one.
    """

    problems = []

    for flag, mutation in MUTATIONS.items():
        if not flag.startswith("mut_") or flag == RANDOM_MUTATION:
            problems.append(
                f"mutation '{flag}': must start with mut_ (and isn't {RANDOM_MUTATION})"
            )

        card: Event = {
            "id": flag,
            "category": "mutations",
            "title": mutation["name"],
            "description": mutation["description"],
            "options": [mutation["option"], mutation["option"]],
        }
        problems += [f"mutation '{flag}': {problem}" for problem in card_problems(card)]

        if PLACEHOLDER_PATTERN.search(str(mutation["option"])):
            problems.append(f"mutation '{flag}': its option can't use {{names}}")

    return problems


def mystery_problems() -> list[str]:
    """
    Mistakes in the town mystery (data/mystery.py): suspects two clues could
    never tell apart, or a case nobody could confess to.
    """

    problems = []

    for role, suspect in SUSPECTS.items():
        if "name" not in CAST.get(role, {}):
            problems.append(f"suspect '{role}': must be in the cast, with a fixed name")
        if any(str(value) not in FACTS[fact] for fact, value in suspect.items()):
            problems.append(f"suspect '{role}': has a fact no clue points to")
        if any(suspect == other for name, other in SUSPECTS.items() if name != role):
            problems.append(f"suspect '{role}': no clue could tell them from somebody else")

    for case_id, case in CASES.items():
        if case["confessions"].keys() != SUSPECTS.keys():
            problems.append(f"case '{case_id}': needs one confession for each suspect")

    return problems


def demon_problems() -> list[str]:
    """The demon's poll option (data/demon.py), checked like a card's on a stand-in card."""

    card: Event = {
        "id": "demon_option",
        "category": "demon",
        "title": DEMON_NAME,
        "description": DEMON_NAME,
        "options": [DEMON_OPTION, DEMON_OPTION],
    }
    problems = [f"the demon's option: {problem}" for problem in card_problems(card)]

    if PLACEHOLDER_PATTERN.search(str(DEMON_OPTION)):
        problems.append("the demon's option can't use {names}")

    return problems


def frog_option_problems() -> list[str]:
    """The witch's frog option (data/witch.py), checked like a card's on a stand-in card."""

    card: Event = {
        "id": "witch_frog_option",
        "category": "cast",
        "title": "frog",
        "description": "frog",
        "options": [FROG_OPTION, {**FROG_OPTION, "key": "witch_frog_copy"}],
    }
    return [f"the witch's frog option: {problem}" for problem in card_problems(card)]


def crossover_problems() -> list[str]:
    """Crossovers (data/crossovers.py) must name real categories, stats and cast."""

    categories = {event["category"] for event in EVENTS}
    problems = []

    for crossover_id, crossover in CROSSOVERS.items():
        where = f"crossover '{crossover_id}'"
        for category in [*crossover.get("categories", []), *crossover.get("weights", {})]:
            if category not in categories:
                problems.append(f"{where}: unknown category '{category}'")
        for stat in crossover.get("checks", []):
            if stat not in STATS:
                problems.append(f"{where}: unknown stat '{stat}'")
        featuring = crossover.get("featuring")
        if featuring and featuring not in CAST:
            problems.append(f"{where}: unknown cast member '{featuring}'")
        if not crossover.get("bonus") and not crossover.get("weights"):
            problems.append(f"{where}: needs a bonus or weights")
        form = crossover["when"].get("form")
        for name in [form] if isinstance(form, str) else form or []:
            if name not in FORMS:
                problems.append(f"{where}: unknown form '{name}'")

    return problems


def omen_problems() -> list[str]:
    """
    Every omen needs its own id: an open poll saves only the id and looks
    the omen up again when it closes, so a shared id gives the wrong one.
    """

    seen: set[str] = set()
    problems = []

    for omen in omens.OMENS + [omen for _, omen in omens.DATE_OMENS]:
        if omen["id"] in seen:
            problems.append(f'omen "{omen["id"]}" ({omen["name"]}): another omen has this id')
        seen.add(omen["id"])

    for earned in omens.EARNED_OMENS:
        if earned["omen"] not in seen:
            problems.append(f'earned omen: unknown omen id "{earned["omen"]}"')

        problems += past_rule_problems("earned omen", earned["after"])

    return problems


def _check_cards() -> None:
    problems = [
        f"{event['id']}{f' ({SOURCES[event["id"]]})' if event['id'] in SOURCES else ''}: {problem}"
        for event in EVENTS
        for problem in card_problems(event)
    ]
    problems += mutation_problems()
    problems += demon_problems()
    problems += mystery_problems()
    problems += frog_option_problems()
    problems += crossover_problems()
    problems += omen_problems()

    if problems:
        raise ValueError("Problems in event cards:\n" + "\n".join(problems))


# The writers' tools load the game with mistakes in it so they can report
# them (events.LENIENT); everything else stops here.
if not LENIENT:
    _check_cards()
