"""
Play the life simulator in the terminal, without Discord.

It uses the real game rules (engine.py) and a separate database
(data/playtest.db), so your Discord game is never touched.

    python playtest.py                 continue the test character
    python playtest.py --new           start a fresh test character
    python playtest.py --seed 42       same dice and events every run
    python playtest.py --auto 30       play 30 days on autopilot
    python playtest.py --auto 30 -v    ...showing every detail
    python playtest.py --lives 200     simulate 200 whole lives (balance check)

Type "help" at the prompt for the list of commands.
"""

import argparse
import collections
import os
import random
import statistics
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

  set <field> <v> change a field, e.g. "set money 5", "set age 40",
                  "set income 8", "set living own_place"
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
    text = signed(n)
    if n == 0:
        return dim(text)
    return green(text) if engine.is_good(stat, n) else red(text)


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
    filled = max(0, min(20, round(value / 5)))
    return "[" + "#" * filled + "." * (20 - filled) + "]"


def describe_conditions(conditions):
    parts = []
    for field, rule in (conditions or {}).items():
        if isinstance(rule, dict):
            if "min" in rule:
                parts.append(f"{field}>={rule['min']}")
            if "max" in rule:
                parts.append(f"{field}<={rule['max']}")
        elif isinstance(rule, (list, tuple)):
            parts.append(f"{field} in {'/'.join(rule)}")
        else:
            parts.append(f"{field}={rule}")
    return ", ".join(parts)


def describe_checks(checks):
    return ", ".join(
        f"{stat}{'+' if d > 0 else '-'}" for stat, d in (checks or {}).items()
    )


def describe_changes(changes):
    return ", ".join(
        f"{stat} {coloured_signed(v, stat)}" for stat, v in changes.items()
    ) or dim("nothing")


# -----------------------------------
# DISPLAY
# -----------------------------------

def show_stats(character):
    status = f"Day {character['day']}  |  Age {character['age']}"
    if not character["alive"]:
        status += "  |  DECEASED"
    heading(status)

    for stat in engine.BOUNDED_STATS:
        value = character[stat]
        note = ""
        if stat == "stress" and value >= 80:
            note = red("  overwhelmed: -2 to rolls, -3 health a day")
        elif stat == "health" and value <= 25:
            note = red("  poor health: -2 to rolls")
        elif stat == "happiness" and value <= 10:
            note = red("  miserable: -1 to rolls, -2 health a day")
        elif stat == "happiness" and value <= 20:
            note = red("  feeling low: -1 to rolls")
        elif stat == "happiness" and value >= 80:
            note = green("  high spirits: +1 to rolls")
        print(f"  {stat:<13}{value:>4}  {bar(value)}{note}")

    living, rent = engine.LIVING.get(character["living"], ("?", 0))
    net = character["income"] - rent
    money_note = dim(f"  (roll score {signed(engine.money_score(character['money']))})")
    print(f"  {'money':<13}{character['money']:>4}{money_note}")
    print(f"  {'living':<13}{living} ({character['living']})")
    print(f"  {'income':<13}{character['income']}/day   rent {rent}/day"
          f"   net {coloured_signed(net, 'money')}/day")
    print(dim(f"  max health at this age: {engine.max_health(character['age'])}"
              f"   old-age death chance: "
              f"{engine.old_age_death_chance(character['age']) * 100:.1f}%/day"))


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

        extras = ""
        if engine.money_cost(option):
            extras += yellow(f"   costs {engine.money_cost(option)}")
        if option.get("deadly"):
            extras += red("   DEADLY on a natural 1")

        print(bold(f"  {letter}. {option['label']}") +
              f"   roll modifier {coloured_signed(total)}{extras}")
        print(dim(f"     {option['description']}"))

        rewards = {s: v for s, v in option["effects"].items()
                   if engine.is_good(s, v)}
        costs = {s: v for s, v in option["effects"].items()
                 if not engine.is_good(s, v)}
        detail = [f"rewards: {describe_changes(rewards)}"]
        if costs:
            detail.append(f"always: {describe_changes(costs)}")
        if option.get("failure_effects"):
            detail.append(
                f"on failure: {describe_changes(option['failure_effects'])}"
            )
        print("     " + "  |  ".join(detail))

        detail = []
        if option.get("checks"):
            detail.append(f"checks: {describe_checks(option['checks'])}")
        if option.get("conditions"):
            detail.append(
                f"needs: {describe_conditions(option['conditions'])}"
            )
        if option.get("sets"):
            detail.append(f"success sets: {option['sets']}")
        if option.get("failure_sets"):
            detail.append(f"failure sets: {option['failure_sets']}")
        if mods:
            parts = ", ".join(f"{r} {signed(a)}" for r, a in mods)
            capped = " (capped)" if total != sum(a for _, a in mods) else ""
            detail.append(f"modifier from: {parts}{capped}")
        if detail:
            print(dim("     " + "  |  ".join(detail)))

    locked = [o for o in event["options"] if o not in options]
    for option in locked:
        reasons = engine.option_blockers(option, character)
        print(red(f"  [locked] {option['label']}: {', '.join(reasons)}"))

    return options


def show_report(report, votes_text=None):
    before = report["before"]
    after = report["after"]
    result = report["result"]

    if result:
        option = report["option"]
        heading("Result")
        print(f"  Chosen: {bold(option['label'])}")
        if votes_text:
            print(f"  Votes:  {votes_text}")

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

        colour = green if result["level"] >= engine.SUCCESS else (
            yellow if result["level"] == engine.MIXED_SUCCESS else red)
        source = ("failure_effects" if result["uses_failure_effects"]
                  else "rewards")
        print(f"  Outcome: {colour(bold(result['outcome']))} "
              f"(level {result['level']}, {source} x{result['multiplier']:g})")

        print()
        wrap(result["narrative"])

        print()
        print(f"  Always applied: {describe_changes(result['costs'])}")
        print(f"  From the roll:  {describe_changes(result['roll_changes'])}")
        if result["sets"]:
            print(f"  Sets:           {result['sets']}")
        if result["deadly"]:
            print(red(f"  DEADLY: {result['deadly']}"))
    else:
        heading("Result")
        print(yellow("  Nobody voted. No decision was made."))

    if report["upkeep"]:
        print()
        print("  Daily upkeep")
        for reason, changes in report["upkeep"]:
            print(f"    {reason:<36} {describe_changes(changes)}")

    print()
    print("  Day summary")
    for stat in engine.STATS + ("income",):
        if after[stat] != before[stat]:
            print(f"    {stat:<13} {before[stat]:>4} -> {after[stat]:<4} "
                  f"({coloured_signed(after[stat] - before[stat], stat)})")
    if after["living"] != before["living"]:
        print(f"    {'living':<13} {before['living']} -> {after['living']}")

    if report["birthday"]:
        print(green(f"\n  Birthday! The character is now {after['age']}."))

    if report["died"]:
        heading("GAME OVER")
        print(red(bold(f"  {report['cause']}.")))
        print(f"  Died at age {after['age']} on day {after['day']}.")
        print(dim("  Type 'new' to start a new life."))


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

def play(event, options, index, roll=None, votes=None):
    report = engine.play_day(event, index, votes=votes, roll=roll)

    votes_text = None
    if votes:
        votes_text = "  ".join(
            f"{chr(65 + i)}={votes.get(i, 0)}" for i in range(len(options))
        )

    show_report(report, votes_text)
    return report


def parse_votes(args, options):
    if len(args) != len(options):
        raise ValueError(f"give one number per option ({len(options)})")
    counts = [int(a) for a in args]
    if any(c < 0 for c in counts) or not any(counts):
        raise ValueError("vote counts must be >= 0 with at least one vote")
    return {i: c for i, c in enumerate(counts) if c > 0}


def set_field(field, value):
    if field == "living":
        if value not in engine.LIVING:
            raise ValueError(f"living must be one of {', '.join(engine.LIVING)}")
        database.set_character(living=value)
        return

    if field not in engine.STATS + ("age", "day", "income"):
        raise ValueError(f"unknown field '{field}'")

    value = int(value)
    if field in engine.BOUNDED_STATS:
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
        dead = not character["alive"]

        if dead:
            show_stats(character)
            print(red(f"\n  {character['cause_of_death']}."))
            print(dim("  This character is dead. Type 'new' for a new life, "
                      "or 'history'/'quit'."))
            options = []
        else:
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

                elif command == "new":
                    database.reset_game()
                    print(green("  Fresh character created."))
                    event = None
                    break

                elif dead:
                    print(red("  The character is dead. Type 'new'."))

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
                    character = database.get_character()
                    blockers = engine.event_blockers(
                        forced, character, engine.past_event_ids()
                    )
                    if blockers:
                        print(yellow("  Note: this event wouldn't normally "
                                     "happen now: " + "; ".join(blockers)))
                    if not engine.available_options(forced, character):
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

                elif command == "skip":
                    play(event, options, None)
                    event = None
                    break

                elif command == "r":
                    play(event, options, random.randrange(len(options)))
                    event = None
                    break

                elif command == "vote":
                    votes = parse_votes(args, options)
                    winner, tied = engine.pick_winner(votes)
                    if len(tied) > 1:
                        letters = ", ".join(chr(65 + i) for i in tied)
                        print(yellow(f"  Tie between {letters}: "
                                     f"randomly picked {chr(65 + winner)}"))
                    play(event, options, winner, votes=votes)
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
                    play(event, options, index, roll=roll)
                    event = None
                    break

                else:
                    print(red(f"  Unknown command '{command}'. "
                              "Type 'help'."))

            except ValueError as error:
                print(red(f"  {error}"))


def pick_for_policy(options, policy):
    """
    How the simulated community votes:
    random  - any option
    careful - any option except ones marked deadly (if possible)
    """

    choices = list(range(len(options)))

    if policy == "careful":
        safe = [i for i in choices if not options[i].get("deadly")]
        choices = safe or choices

    return random.choice(choices)


def random_day(policy="random"):
    """Play one day with a simulated choice. Returns the report."""

    character = database.get_character()
    event = engine.choose_event(character)
    options = engine.available_options(event, character)
    return engine.play_day(event, pick_for_policy(options, policy))


def autopilot(days, verbose):
    print(bold(f"Autopilot: {days} days, random choices") +
          dim(f"   database: {database.DB_PATH}"))

    outcomes = collections.Counter()
    categories = collections.Counter()
    start = database.get_character()

    if not start["alive"]:
        print(red("  The character is dead. Use --new."))
        return

    for _ in range(days):
        character = database.get_character()
        event = engine.choose_event(character)
        options = engine.available_options(event, character)
        index = random.randrange(len(options))

        if verbose:
            show_stats(character)
            show_event(event, character)

        report = engine.play_day(event, index)
        result = report["result"]
        before, after = report["before"], report["after"]

        outcomes[result["outcome"]] += 1
        categories[event["category"]] += 1

        if verbose:
            show_report(report)
        else:
            changes = " ".join(
                f"{stat[:3]}{signed(after[stat] - before[stat])}"
                for stat in engine.STATS
                if after[stat] != before[stat]
            )
            print(f"  Day {before['day']:>3} age {before['age']}  "
                  f"{event['id']:<30} {chr(65 + index)}  "
                  f"d{result['roll']:>2}{signed(result['modifier']):>3}"
                  f"={result['total']:>3} {result['outcome']:<17} {changes}")
            if report["died"]:
                print(red(f"  DIED: {report['cause']}"))

        if report["died"]:
            break

    end = database.get_character()

    heading("Summary")
    print("  Stats   " + "  ".join(
        f"{stat}: {start[stat]}->{end[stat]}" for stat in engine.STATS))
    print(f"  Living: {end['living']}   income: {end['income']}/day   "
          f"alive: {'yes' if end['alive'] else 'no'}")
    print("  Outcomes   " + ", ".join(
        f"{k}: {v}" for k, v in outcomes.most_common()))
    print("  Categories " + ", ".join(
        f"{k}: {v}" for k, v in categories.most_common()))


def simulate_lives(lives, max_days, policy):
    """Play many whole lives with simulated choices and summarise them."""

    print(bold(f"Simulating {lives} lives ({policy} choices, "
               f"up to {max_days} days each)"))

    ages, days_lived = [], []
    causes = collections.Counter()
    samples = collections.defaultdict(list)   # stat -> values sampled daily
    in_debt_days = 0
    total_days = 0

    for _ in range(lives):
        database.reset_game()

        for _ in range(max_days):
            report = random_day(policy)
            after = report["after"]
            total_days += 1

            for stat in engine.STATS:
                samples[stat].append(after[stat])
            if after["money"] < 0:
                in_debt_days += 1

            if report["died"]:
                break

        end = database.get_character()
        ages.append(end["age"])
        days_lived.append(end["day"])
        causes[end["cause_of_death"] or "still alive at the end"] += 1

    heading("Lifespan")
    print(f"  Age at end:   median {statistics.median(ages)}, "
          f"min {min(ages)}, max {max(ages)}")
    print(f"  Days played:  median {statistics.median(days_lived)}, "
          f"min {min(days_lived)}, max {max(days_lived)}")

    heading("How lives ended")
    for cause, count in causes.most_common(15):
        print(f"  {count:>4}  {cause}")

    heading("Stats across every day played")
    print(f"  {'stat':<13}{'p10':>6}{'median':>8}{'p90':>6}"
          f"{'% at 0':>8}{'% at 100':>10}")
    for stat in engine.STATS:
        values = sorted(samples[stat])
        p10 = values[len(values) // 10]
        p90 = values[len(values) * 9 // 10]
        at0 = sum(v <= 0 for v in values) / len(values) * 100
        at100 = sum(v >= 100 for v in values) / len(values) * 100
        top = "" if stat == "money" else f"{at100:>9.1f}%"
        print(f"  {stat:<13}{p10:>6}{statistics.median(values):>8}{p90:>6}"
              f"{at0:>7.1f}%{top}")
    print(f"\n  Days spent in debt: {in_debt_days / total_days * 100:.1f}%")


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
    parser.add_argument("--lives", type=int, metavar="N",
                        help="simulate N whole lives and summarise them")
    parser.add_argument("--max-days", type=int, default=3000,
                        help="with --lives, stop a life after this many days")
    parser.add_argument("--policy", choices=("random", "careful"),
                        default="careful",
                        help="with --lives: how the simulated players vote "
                             "(careful avoids deadly options)")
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

    if args.lives:
        # Simulations use a throwaway in-memory database: much faster,
        # and the test character in data/playtest.db is left alone.
        database.DB_PATH = "file:lifesim?mode=memory&cache=shared"
        database.DB_IS_URI = True
        keep_alive = database.connect()  # the memory DB lives while open
    else:
        Path(args.db).parent.mkdir(parents=True, exist_ok=True)
        database.DB_PATH = args.db

    database.initialize()

    if args.new:
        database.reset_game()

    if args.lives:
        simulate_lives(args.lives, args.max_days, args.policy)
    elif args.auto:
        autopilot(args.auto, args.verbose)
    else:
        interactive()


if __name__ == "__main__":
    main()
