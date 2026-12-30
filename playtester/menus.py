"""
Menus in the tester: the shop ("shop"), homes ("home") and activities ("do"). Shows
what's on offer with the odds, then picks one ("shop b", "do a 17") or
counts typed votes with the majority rule ("do vote 3 1 0"). Unlike on
Discord, the tester can use them as often as it likes.
"""

import database
import engine
from engine.types import Character, MenuReport, Option, Trait

from . import session
from .actions import log_note, parse_votes
from .output import bold, coloured_signed, cyan, describe_changes, dim, green, heading, wrap, yellow
from .view_play import trait_lines

# The prompt command for each menu.
MENU_COMMANDS = {"shop": "shop", "activity": "do", "home": "home"}


def choice_trait(choice: Option) -> Trait | None:
    """The trait a choice gives (from its "sets" flags), or None."""

    for flag in choice.get("sets", {}).get("flags", []):
        if flag in engine.TRAITS:
            return engine.TRAITS[flag]

    return None


def show_menu(kind: str, character: Character) -> list[Option]:
    """Print a menu's options and return them."""

    options = engine.menu_options(kind, character)
    heading(engine.MENUS[kind]["title"])
    majority = round(engine.VOTE_SHARE_TO_PICK_MENU_CHOICE * 100)
    print(dim(f"  Happens only with more than {majority}% of the votes. Doesn't use up a day."))
    print()

    for index, option in enumerate(options):
        letter = chr(65 + index)

        if option.get("leave"):
            print(bold(f"  {letter}. {option['label']}") + cyan("   nothing happens"))
            continue

        if option.get("save_for"):
            print(
                bold(f"  {letter}. {option['label']}")
                + yellow(f"   {option['save_for']} money needed")
            )
            continue

        modifier = engine.option_modifier(option, character)
        cost = engine.money_cost(option, character)
        print(
            bold(f"  {letter}. {option['label']}")
            + f"   {engine.success_chance(modifier)}% (modifier {coloured_signed(modifier)})"
            + (yellow(f"   costs {cost}") if cost else "")
        )
        print(dim(f"     {option['description']}"))

        if session.PLAY:
            continue

        effects = engine.resolve_effects(option["effects"], character)
        rewards = {s: v for s, v in effects.items() if engine.is_good(s, v)}
        costs = {s: v for s, v in effects.items() if not engine.is_good(s, v)}
        detail = [f"rewards: {describe_changes(rewards)}"]

        if costs:
            detail.append(f"always: {describe_changes(costs)}")

        trait = choice_trait(option)

        if trait:
            detail.append(f"gives {trait['name']}: {trait['description']}")

        for key in ("followup", "failure_followup"):
            if option.get(key):
                detail.append(f"{key}: {option[key]['event']} in {option[key]['in_days']} days")

        print("     " + "  |  ".join(detail))

    for entry, reasons in engine.menu_locked(kind, character):
        if kind != "activity" or not session.PLAY:
            print(dim(f"  Not yet: {entry['label']} ({'; '.join(reasons)})"))

    if goal := engine.savings_text(character):
        print(f"  {goal}")

    return options


def show_choice(report: MenuReport, votes_text: str | None = None) -> None:
    """Print what a menu vote did and how it went."""

    choice = report["choice"]
    heading(engine.MENUS[report["kind"]]["title"])

    if report["blocked"]:
        print(yellow(f"  Couldn't do {choice['label']}: {'; '.join(report['blocked'])}"))
        return

    result = report["result"]
    assert result is not None  # only a blocked choice has no result
    print(f"  Chosen: {bold(choice['label'])}")

    if votes_text:
        print(f"  Votes:  {votes_text}")

    print(
        f"  Roll {result['roll']} {coloured_signed(result['modifier'])} = "
        f"{result['total']}: {bold(result['outcome'])}"
    )
    wrap(result["narrative"])
    print(green(f"  Effects: {describe_changes(result['effects'])}"))

    if session.PLAY:
        for line in trait_lines(report):
            print(green(f"  {line}"))
        return

    if result["sets"]:
        print(green("  Sets: " + ", ".join(f"{k} = {v}" for k, v in result["sets"].items())))

    if report["flag_changes"]:
        print(green(f"  Flags: {', '.join(report['flag_changes'])}"))

    for line in engine.rep_change_text(report["rep_changes"]):
        print(green(f"  {line}"))

    for line in report.get("place_news", []):
        print(green(f"  {line}"))

    for line in report["money_news"]:
        print(green(f"  {line}"))

    for line in report["mark_news"]:
        print(green(f"  {line.replace('**', '')}"))

    for change in report["experience_changes"]:
        print(green(f"  {engine.experience_change_text(change)}"))

    for combo in report["combos"]:
        print(green(f"  Moods fused: {engine.combo_text(combo).replace('**', '')}"))

    for event_id, day in report["scheduled"]:
        print(green(f"  Follow-up: {event_id} on day {day}"))


def menu_command(kind: str, args: list[str]) -> bool:
    """
    The prompt's menu commands ("shop" or "do"):
      do                show what's on offer
      do b [roll]       pick B (as if it won the vote), optionally forcing the dice
      do vote 3 1 0     vote counts per option; it happens only with a majority
    Returns True when something happened (the character changed).
    """

    character = database.get_character()
    options = engine.menu_options(kind, character)
    command = MENU_COMMANDS[kind]

    if not args:
        show_menu(kind, character)
        return False

    votes = None
    roll = None

    if args[0].lower() == "vote":
        votes = parse_votes(args[1:], options)
        index = engine.menu_winner(votes)

        if index is None:
            print(yellow("  Nothing has a majority: nothing happens."))
            log_note(f"{engine.MENUS[kind]['title']}: no majority, nothing happened")
            return False
    else:
        index = ord(args[0].lower()) - ord("a")

        if len(args[0]) != 1 or not 0 <= index < len(options):
            raise ValueError(f"no choice {args[0].upper()} (type '{command}' to see them)")

        if len(args) > 1 and session.PLAY:
            raise ValueError("no forcing the dice in --play")

        if len(args) > 1:
            roll = int(args[1])

            if not 1 <= roll <= 20:
                raise ValueError("roll must be 1-20")

    if options[index].get("leave"):
        print(green(f"  {options[index]['label']}."))
        log_note(f"{engine.MENUS[kind]['title']}: {options[index]['label']}")
        return False

    if options[index].get("save_for"):
        news = engine.start_saving(options[index]).replace("**", "")
        print(green(f"  {news}"))
        log_note(news)
        return True

    report = engine.take_choice(kind, options[index], votes, index, roll=roll)

    if session.SESSION_LOG:
        if roll is not None:
            session.SESSION_LOG.note(f"Dice forced to {roll}")
        session.SESSION_LOG.menu(report)

    votes_text = None

    if votes:
        votes_text = "  ".join(f"{chr(65 + i)}={votes.get(i, 0)}" for i in range(len(options)))

    show_choice(report, votes_text)
    return not report["blocked"]
