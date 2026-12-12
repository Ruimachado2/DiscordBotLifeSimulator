"""
The shop in the tester: what's on sale with the odds, and buying, by
pick ("shop b") or by typed votes with the majority rule ("shop vote").
Unlike on Discord, the tester can open the shop as often as it likes.
"""

import database
import engine

from . import session
from .actions import log_note, parse_votes
from .output import bold, coloured_signed, cyan, describe_changes, dim, green, heading, yellow


def show_shop(character):
    """Print the shop poll's choices and return them."""

    options = engine.shop_options(character)
    heading(engine.SHOP_TITLE)
    majority = round(engine.SHOP_MAJORITY * 100)
    print(dim(f"  Bought only with more than {majority}% of the votes. Doesn't use up a day."))
    print()

    for index, option in enumerate(options):
        letter = chr(65 + index)

        if option.get("leave"):
            print(bold(f"  {letter}. {option['label']}") + cyan("   nothing is bought"))
            continue

        modifier = engine.option_modifier(option, character)
        cost = engine.money_cost(option, character)
        print(
            bold(f"  {letter}. {option['label']}")
            + f"   {engine.success_chance(modifier)}% (modifier {coloured_signed(modifier)})"
            + yellow(f"   costs {cost}")
        )
        print(dim(f"     {option['description']}"))

        trait = next(
            (
                engine.TRAITS[flag]
                for flag in option.get("sets", {}).get("flags", [])
                if flag in engine.TRAITS
            ),
            None,
        )

        if trait:
            print(f"     gives {trait['name']}: {trait['description']}")

    owned = [
        item["label"]
        for item in engine.shelf_items(character)
        if item not in options and engine.option_blockers(item, character)
    ]

    if owned:
        print(dim("  Not on sale now (owned or too dear): " + ", ".join(owned)))

    return options


def show_purchase(report, votes_text=None):
    """Print what a shop visit bought and how it went."""

    item = report["item"]
    heading("Shop")

    if report["blocked"]:
        print(yellow(f"  Couldn't buy {item['label']}: {'; '.join(report['blocked'])}"))
        return

    result = report["result"]
    print(f"  Bought: {bold(item['label'])}")

    if votes_text:
        print(f"  Votes:  {votes_text}")

    print(
        f"  Roll {result['roll']} {coloured_signed(result['modifier'])} = "
        f"{result['total']}: {bold(result['outcome'])}"
    )
    print(f"  {result['narrative']}")
    print(green(f"  Effects: {describe_changes(result['effects'])}"))

    if report["flag_changes"]:
        print(green(f"  Flags: {', '.join(report['flag_changes'])}"))


def shop_command(args):
    """
    The prompt's shop command:
      shop              show what's on sale
      shop b [roll]     buy B (as if it won the vote), optionally forcing the dice
      shop vote 3 1 0   vote counts per choice; bought only with a majority
    """

    character = database.get_character()
    options = engine.shop_options(character)

    if not args:
        show_shop(character)
        return False

    votes = None
    roll = None

    if args[0].lower() == "vote":
        votes = parse_votes(args[1:], options)
        index = engine.shop_winner(votes)

        if index is None:
            print(yellow("  No choice has a majority: nothing is bought."))
            log_note("Shop: no majority, nothing bought")
            return False
    else:
        index = ord(args[0].lower()) - ord("a")

        if len(args[0]) != 1 or not 0 <= index < len(options):
            raise ValueError(f"no shop choice {args[0].upper()} (type 'shop' to see them)")

        if len(args) > 1:
            roll = int(args[1])

            if not 1 <= roll <= 20:
                raise ValueError("roll must be 1-20")

    if options[index].get("leave"):
        print(green("  The community buys nothing."))
        log_note("Shop: bought nothing")
        return False

    report = engine.buy_item(options[index], votes, index, roll=roll)

    if session.SESSION_LOG:
        if roll is not None:
            session.SESSION_LOG.note(f"Dice forced to {roll}")
        session.SESSION_LOG.shop(report)

    votes_text = None

    if votes:
        votes_text = "  ".join(f"{chr(65 + i)}={votes.get(i, 0)}" for i in range(len(options)))

    show_purchase(report, votes_text)
    return not report["blocked"]
