"""
Play the life simulator in the terminal, without Discord.

It uses the real game rules (engine.py) and a separate database
(data/playtest.db), so your Discord game is never touched.

    python playtest.py               continue the test character
    python playtest.py --new         start a fresh test character
    python playtest.py --seed 42     same dice and events every run
    python playtest.py --auto 30     play 30 days on autopilot
    python playtest.py --auto 30 -v  ...showing every detail

Type "help" at the prompt for the list of commands.
"""

import argparse
import collections
import os
import random
import sys
import textwrap
from pathlib import Path

import database
import engine
from events import EVENTS, get_event


HERE = Path(__file__).resolve().parent
DEFAULT_DB = HERE / "data" / "playtest.db"
WIDTH = 78

HELP = """
Commands
  a, b, c...      pick that option (as if it won the vote) and roll
  a 17            pick option A and force the dice to land on 17
  r               pick a random option
  vote 3 1 4 0    simulate vote counts per option (ties settled randomly)
  skip            nobody votes: the day passes with no decision

  reroll          draw a different event for today
  event <id>      force a specific event (even if it isn't eligible)
  events          list every event and whether it can happen now
  draw            show today's event draw again (odds of each event)

  set <field> <n> change a stat, age or day, e.g. "set money 5"
  stats           show the character
  history         show past events
  new             start a fresh character
  help            show this list
  quit            leave
"""


# -----------------------------------
# OUTPUT HELPERS
# -----------------------------------

class Colour:
    on = True

    @classmethod
    def wrap(cls, code, text):
        return f"\033[{code}m{text}\033[0m" if cls.on else str(text)


def bold(t): return Colour.wrap("1", t)
def dim(t): return Colour.wrap("2", t)
def red(t): return Colour.wrap("31", t)
def green(t): return Colour.wrap("32", t)
def yellow(t): return Colour.wrap("33", t)
def cyan(t): return Colour.wrap("36", t)


def signed(n):
    return engine.format_modifier(n)


def coloured_signed(n, stat=None):
    good = n < 0 if stat == "stress" else n > 0
    text = signed(n)
    if n == 0:
        return dim(text)
    return green(text) if good else red(text)


def heading(text):
    print()
    print(bold(cyan(f"== {text} ".ljust(WIDTH, "="))))


def wrap(text, indent="  "):
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            print()
            continue
        print(textwrap.fill(
            paragraph, WIDTH,
            initial_indent=indent, subsequent_indent=indent
        ))


def bar(value):
    filled = round(value / 5)
    return "[" + "#" * filled + "." * (20 - filled) + "]"


def describe_conditions(conditions):
    parts = []
    for stat, bounds in (conditions or {}).items():
        if "min" in bounds:
            parts.append(f"{stat}>={bounds['min']}")
        if "max" in bounds:
            parts.append(f"{stat}<={bounds['max']}")
    return ", ".join(parts)


def describe_checks(checks):
    return ", ".join(
        f"{stat}{'+' if d > 0 else '-'}" for stat, d in (checks or {}).items()
    )


def describe_effects(effects):
    return ", ".join(f"{stat} {signed(v)}" for stat, v in effects.items())


# -----------------------------------
# DISPLAY
# -----------------------------------

def show_stats(character):
    heading(f"Day {character['day']}  |  Age {character['age']}")
    for stat in engine.STATS:
        value = character[stat]
        note = ""
        if stat == "stress" and value >= 80:
            note = red("  overwhelmed: -2 to every roll")
        elif stat == "health" and value <= 25:
            note = red("  poor health: -2 to every roll")
        elif stat == "happiness" and value <= 20:
            note = red("  feeling low: -1 to every roll")
        elif stat == "happiness" and value >= 80:
            note = green("  high spirits: +1 to every roll")
        print(f"  {stat:<13}{value:>3}  {bar(value)}{note}")


def show_draw(character):
    happened = engine.past_event_ids()
    recent = engine.recent_event_titles()
    eligible, rule = engine.eligible_events(character, happened, recent)
    total_weight = sum(e.get("weight", 1) for e in eligible)

    heading("Event draw")
    print(f"  Rule used: {bold(rule)}   "
          f"Eligible: {len(eligible)} of {len(EVENTS)}   "
          f"Total weight: {total_weight:g}")
    if recent:
        print(dim(f"  Blocked as recent: {', '.join(sorted(recent))}"))
    if happened:
        print(dim(f"  Events already happened: {', '.join(sorted(happened))}"))
    print()

    ordered = sorted(eligible, key=lambda e: -e.get("weight", 1))
    for event in ordered:
        weight = event.get("weight", 1)
        chance = weight / total_weight * 100
        tags = []
        if event.get("conditions"):
            tags.append("state:" + describe_conditions(event["conditions"]))
        if event.get("requires"):
            tags.append("after:" + ",".join(event["requires"]))
        if event.get("once"):
            tags.append("once")
        print(f"  {chance:5.1f}%  w={weight:<4g} {event['id']:<32}"
              f"{dim(event['category'])} {yellow(' '.join(tags))}")


def show_event_list(character):
    happened = engine.past_event_ids()
    recent = engine.recent_event_titles()

    heading("All events")
    by_category = collections.defaultdict(list)
    for event in EVENTS:
        by_category[event["category"]].append(event)

    for category in sorted(by_category):
        print(bold(f"  {category}"))
        for event in by_category[category]:
            blockers = engine.event_blockers(event, character, happened)
            if blockers:
                status = red("blocked: " + "; ".join(blockers))
            elif event["title"] in recent:
                status = yellow("recent (only if nothing else fits)")
            else:
                status = green("can happen")
            print(f"    {event['id']:<32} {status}")


def show_event(event, character):
    heading(f"{event['title']}")
    meta = [
        f"id={event['id']}",
        f"category={event['category']}",
        f"age {event['min_age']}-{event['max_age']}",
        f"weight={event.get('weight', 1):g}",
    ]
    if event.get("conditions"):
        meta.append("conditions: " + describe_conditions(event["conditions"]))
    if event.get("requires"):
        meta.append("requires: " + ", ".join(event["requires"]))
    if event.get("once"):
        meta.append("once")
    print(dim("  " + "  |  ".join(meta)))
    print()
    wrap(event["description"])

    options = engine.available_options(event, character)
    print()
    for index, option in enumerate(options):
        mods = engine.roll_modifiers(option, character)
        total = engine.total_modifier(mods)
        letter = chr(65 + index)

        print(bold(f"  {letter}. {option['label']}") +
              f"   roll modifier {coloured_signed(total)}")
        print(dim(f"     {option['description']}"))
        detail = [f"effects: {describe_effects(option['effects'])}"]
        if option.get("checks"):
            detail.append(f"checks: {describe_checks(option['checks'])}")
        if option.get("conditions"):
            detail.append(
                f"needs: {describe_conditions(option['conditions'])}"
            )
        print(dim("     " + "  |  ".join(detail)))
        if mods:
            parts = ", ".join(f"{r} {signed(a)}" for r, a in mods)
            capped = " (capped)" if total != sum(a for _, a in mods) else ""
            print(dim(f"     modifier from: {parts}{capped}"))

    locked = [o for o in event["options"] if o not in options]
    for option in locked:
        reasons = engine.unmet_conditions(option.get("conditions"), character)
        print(red(f"  [locked] {option['label']}: {', '.join(reasons)}"))

    return options


def show_result(event, option, result, before, after, votes=None):
    heading("Result")
    print(f"  Chosen: {bold(option['label'])}")
    if votes:
        print(f"  Votes:  {votes}")

    print()
    for reason, amount in result["modifiers"]:
        print(f"    {reason:<28}{coloured_signed(amount)}")
    if not result["modifiers"]:
        print(dim("    no modifiers"))
    if result["modifier_capped"]:
        print(yellow(f"    capped at +/-{engine.MAX_MODIFIER}"))

    roll = result["roll"]
    natural = ""
    if roll == 1:
        natural = red("  natural 1!")
    elif roll == 20:
        natural = green("  natural 20!")

    used = max(2, min(19, result["total"]))
    clamp_note = ""
    if roll not in (1, 20) and used != result["total"]:
        clamp_note = dim(f"  (counts as {used})")

    print(f"  Dice:   {bold(roll)} {signed(result['modifier'])} = "
          f"{bold(result['total'])}{clamp_note}{natural}")

    outcome = result["outcome"]
    colour = green if result["level"] >= 4 else (
        yellow if result["level"] == 3 else red)
    print(f"  Outcome: {colour(bold(outcome))} "
          f"(level {result['level']}, effects x{result['multiplier']:g})")

    print()
    wrap(result["narrative"])

    print()
    print("  Stat changes")
    for stat in engine.STATS:
        base = option["effects"].get(stat)
        change = result["effects"].get(stat)
        if base is None:
            continue
        actual = after[stat] - before[stat]
        clamp = ""
        if actual != change:
            clamp = yellow(f"  (limited by 0-100, applied {signed(actual)})")
        print(f"    {stat:<13} {signed(base):>4} x{result['multiplier']:<5g}"
              f"= {coloured_signed(change, stat):>4}   "
              f"{before[stat]:>3} -> {after[stat]:<3}{clamp}")

    if after["age"] != before["age"]:
        print(green(f"\n  Birthday! The character is now {after['age']}."))


def show_history():
    heading("History (most recent first)")
    rows = database.get_history()
    if not rows:
        print(dim("  Nothing yet."))
    for row in rows:
        print(f"  Day {row['day']:>3}  {row['event_title']:<34} "
              f"{row['chosen_option']:<30} d{row['dice']:<3} {row['outcome']}")


# -----------------------------------
# GAME ACTIONS
# -----------------------------------

def play_option(event, options, index, roll=None, votes=None, quiet=False):
    """Same steps as game.finish_day, minus Discord."""

    character = database.get_character()
    option = options[index]
    result = engine.resolve_option(option, character, roll=roll)

    database.update_character(result["effects"])
    database.save_history(
        character["day"], event["id"], event["title"], option["label"],
        (votes or {}).get(index, 1), result["roll"], result["outcome"]
    )
    database.advance_day()

    after = database.get_character()

    if not quiet:
        vote_text = None
        if votes:
            vote_text = "  ".join(
                f"{chr(65 + i)}={votes.get(i, 0)}" for i in range(len(options))
            )
        show_result(event, option, result, character, after, vote_text)

    return option, result, character, after


def parse_votes(args, options):
    if len(args) != len(options):
        raise ValueError(f"give one number per option ({len(options)})")
    counts = [int(a) for a in args]
    if any(c < 0 for c in counts) or not any(counts):
        raise ValueError("vote counts must be >= 0 with at least one vote")
    return {i: c for i, c in enumerate(counts) if c > 0}


def set_field(field, value):
    if field not in engine.STATS + ("age", "day"):
        raise ValueError(f"unknown field '{field}'")
    value = int(value)
    if field in engine.STATS:
        value = max(0, min(100, value))
    database.set_character(**{field: value})


# -----------------------------------
# MODES
# -----------------------------------

def interactive():
    print(bold("Life Simulator playtest") +
          dim(f"   database: {database.DB_PATH}   type 'help' for commands"))

    event = None

    while True:
        character = database.get_character()

        if event is None:
            show_stats(character)
            show_draw(character)
            event = engine.choose_event(character)

        options = show_event(event, character)

        while True:
            try:
                line = input(bold("\n> ")).strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return

            if not line:
                continue

            command, *args = line.split()
            command = command.lower()

            try:
                if command in ("quit", "exit", "q"):
                    return

                if command == "help":
                    print(HELP)

                elif command == "stats":
                    show_stats(database.get_character())

                elif command == "history":
                    show_history()

                elif command == "events":
                    show_event_list(database.get_character())

                elif command == "draw":
                    show_draw(database.get_character())

                elif command == "reroll":
                    event = engine.choose_event(database.get_character())
                    break

                elif command == "event":
                    if not args:
                        raise ValueError("usage: event <id>")
                    forced = get_event(args[0])
                    if forced is None:
                        raise ValueError(f"no event with id '{args[0]}'")
                    blockers = engine.event_blockers(
                        forced, database.get_character(),
                        engine.past_event_ids()
                    )
                    if blockers:
                        print(yellow("  Note: this event wouldn't normally "
                                     "happen now: " + "; ".join(blockers)))
                    if len(engine.available_options(
                            forced, database.get_character())) == 0:
                        raise ValueError("no options available for it now")
                    event = forced
                    break

                elif command == "set":
                    if len(args) != 2:
                        raise ValueError("usage: set <field> <value>")
                    set_field(args[0].lower(), args[1])
                    print(green(f"  {args[0]} set."))
                    # Options and modifiers depend on stats: redraw them.
                    break

                elif command == "new":
                    database.reset_game()
                    print(green("  Fresh character created."))
                    event = None
                    break

                elif command == "skip":
                    database.advance_day()
                    print(yellow("  Nobody voted. The day passes."))
                    event = None
                    break

                elif command == "r":
                    play_option(event, options,
                                random.randrange(len(options)))
                    event = None
                    break

                elif command == "vote":
                    votes = parse_votes(args, options)
                    winner, tied = engine.pick_winner(votes)
                    if len(tied) > 1:
                        letters = ", ".join(chr(65 + i) for i in tied)
                        print(yellow(f"  Tie between {letters}: "
                                     f"randomly picked {chr(65 + winner)}"))
                    play_option(event, options, winner, votes=votes)
                    event = None
                    break

                elif len(command) == 1 and command.isalpha():
                    index = ord(command) - ord("a")
                    if not 0 <= index < len(options):
                        raise ValueError(f"no option {command.upper()}")
                    roll = None
                    if args:
                        roll = int(args[0])
                        if not 1 <= roll <= 20:
                            raise ValueError("roll must be 1-20")
                    play_option(event, options, index, roll=roll)
                    event = None
                    break

                else:
                    print(red(f"  Unknown command '{command}'. "
                              "Type 'help'."))

            except ValueError as error:
                print(red(f"  {error}"))


def autopilot(days, verbose):
    print(bold(f"Autopilot: {days} days, random choices") +
          dim(f"   database: {database.DB_PATH}"))

    outcomes = collections.Counter()
    categories = collections.Counter()
    start = database.get_character()

    for _ in range(days):
        character = database.get_character()
        event = engine.choose_event(character)
        options = engine.available_options(event, character)
        index = random.randrange(len(options))

        if verbose:
            show_stats(character)
            show_event(event, character)

        option, result, before, after = play_option(
            event, options, index, quiet=not verbose
        )

        outcomes[result["outcome"]] += 1
        categories[event["category"]] += 1

        if not verbose:
            changes = " ".join(
                f"{stat[:3]}{signed(after[stat] - before[stat])}"
                for stat in engine.STATS
                if after[stat] != before[stat]
            )
            print(f"  Day {before['day']:>3} age {before['age']}  "
                  f"{event['id']:<30} {chr(65 + index)}  "
                  f"d{result['roll']:>2}{signed(result['modifier']):>3}"
                  f"={result['total']:>3} {result['outcome']:<17} {changes}")

    end = database.get_character()

    heading("Summary")
    print("  Stats   " + "  ".join(
        f"{stat}: {start[stat]}->{end[stat]}" for stat in engine.STATS))
    print("  Outcomes   " + ", ".join(
        f"{k}: {v}" for k, v in outcomes.most_common()))
    print("  Categories " + ", ".join(
        f"{k}: {v}" for k, v in categories.most_common()))


def main():
    parser = argparse.ArgumentParser(
        description="Play the life simulator in the terminal."
    )
    parser.add_argument("--new", action="store_true",
                        help="start a fresh test character")
    parser.add_argument("--seed", type=int,
                        help="fix the random seed (repeatable runs)")
    parser.add_argument("--auto", type=int, metavar="DAYS",
                        help="play this many days with random choices")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="with --auto, show every detail")
    parser.add_argument("--db", default=str(DEFAULT_DB),
                        help="database file (default: data/playtest.db)")
    parser.add_argument("--no-colour", action="store_true",
                        help="plain text output")
    args = parser.parse_args()

    # Never touch the real game's database by accident.
    if Path(args.db).resolve() == (HERE / "data" / "life.db").resolve():
        parser.error("refusing to use the Discord game's database")

    # Characters like é shouldn't crash an old Windows console.
    sys.stdout.reconfigure(errors="replace")

    if args.no_colour or not sys.stdout.isatty():
        Colour.on = False
    elif os.name == "nt":
        os.system("")  # turns on colour codes in Windows terminals

    if args.seed is not None:
        random.seed(args.seed)

    Path(args.db).parent.mkdir(parents=True, exist_ok=True)
    database.DB_PATH = args.db
    database.initialize()

    if args.new:
        database.reset_game()

    if args.auto:
        autopilot(args.auto, args.verbose)
    else:
        interactive()


if __name__ == "__main__":
    main()
