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

Every run writes a readable log in logs/ (see logs/README.md), with the
seed needed to replay it. Pass --no-log to skip it.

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

from datetime import date, datetime

import database
import engine
import runlog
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
  lucky           arm a community token: a failed roll is rerolled once

  reroll          draw a different event for today
  event <id>      force a specific event (even if it isn't eligible)
  events          list every event and whether it can happen now
  draw            show today's event draw again (odds of each event)

  set <field> <v> change a field, e.g. "set money 5", "set age 40",
                  "set income 8", "set living own_place",
                  "set partner married", "set children 2", "set pets 1",
                  "set form vampire" (human, werewolf, vampire, frog, zombie),
                  "set name Brenda" (the life's name), "set tokens 2"
                  "set flags spider_powers,abducted" ("set flags -" clears)
  stats           show the character
  hall            show the hall of past lives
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
        if field == "flags":
            parts.append("flags " + ",".join(rule))
        elif isinstance(rule, dict):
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
    status = (f"{engine.life_name(character)}  |  "
              f"Day {character['day']}  |  Age {character['age']} "
              f"({engine.stage_name(character['age'])}, "
              f"day {character['year_day'] + 1} of "
              f"{engine.days_per_year(character['age'])} this year)")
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
    print(f"  {'family':<13}{engine.family_text(character) or 'single'}")
    if character["tokens"]:
        print(f"  {'tokens':<13}{character['tokens']} (veto an event or "
              f"reroll a failure)")
    season = engine.current_season()
    omen = engine.omen_for(character)
    print(dim(f"  date {engine.today()}"
              + (f"   season: {season['name']}" if season else "")
              + (f"   omen today: {omen['name']} "
                 f"({signed(omen['modifier'])} to every roll)" if omen else "")))
    print(f"  {'income':<13}{character['income']}/day   rent {rent}/day"
          f"   net {coloured_signed(net, 'money')}/day")
    form = engine.form_of(character)
    print(f"  {'form':<13}{form['emoji']} {form['name']}"
          + (f"  ({form['description']}, for {engine.days_in_form(character)} days)"
             if character["form"] != "human" else ""))
    print(dim(f"  max health at this age: "
              f"{engine.max_health(character['age'], character['form'])}"
              f"   old-age death chance: "
              f"{engine.old_age_death_chance(character['age'], character['form']) * 100:.1f}%/day"))
    if character["flags"]:
        names = [
            engine.TRAITS[f]["name"] + " (trait)" if f in engine.TRAITS else f
            for f in character["flags"]
        ]
        print(f"  {'flags':<13}{', '.join(names)}")
    unlocked = database.get_unlocked()
    print(f"  {'achievements':<13}{len(unlocked)} of {len(engine.ACHIEVEMENTS)}"
          + (": " + ", ".join(engine.ACHIEVEMENTS_BY_ID[a]["name"]
                              for a in unlocked if a in engine.ACHIEVEMENTS_BY_ID)
             if unlocked else ""))
    print(f"  {'vote streak':<13}{character['vote_streak']} day(s)"
          f" (+{engine.STREAK_BONUS} to rolls from {engine.STREAK_DAYS})")
    scheduled = database.get_scheduled()
    if scheduled:
        print(f"  {'follow-ups':<13}" + ", ".join(
            f"{event_id} on day {day}" for event_id, day in scheduled))


def show_draw(character):
    happened = engine.past_event_ids()
    recent = engine.recent_event_titles()
    eligible, rule = engine.eligible_events(
        character, happened, recent, database.get_scheduled())
    total_weight = sum(engine.event_weight(e, character) for e in eligible)

    heading("Event draw")
    print(f"  Rule used: {bold(rule)}   "
          f"Eligible: {len(eligible)} of {len(EVENTS)}   "
          f"Total weight: {total_weight:g}")
    if recent:
        print(dim(f"  Blocked as recent: {', '.join(sorted(recent))}"))
    if happened:
        print(dim(f"  Events already happened: {', '.join(sorted(happened))}"))
    print()

    ordered = sorted(eligible, key=lambda e: -engine.event_weight(e, character))
    for event in ordered:
        weight = engine.event_weight(event, character)
        chance = weight / total_weight * 100
        tags = []
        if event.get("conditions"):
            tags.append("state:" + describe_conditions(event["conditions"]))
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
    event = engine.personalise(event, character)
    omen = engine.omen_for(character)
    heading(f"{event['title']}")
    meta = [
        f"id={event['id']}",
        f"category={event['category']}",
        "stages " + "/".join(event.get("stages") or ["all"]),
        f"weight={event.get('weight', 1):g}",
    ]
    if event.get("conditions"):
        meta.append("conditions: " + describe_conditions(event["conditions"]))
    if event.get("once"):
        meta.append("once")
    if event.get("sets"):
        meta.append(f"always sets: {event['sets']}")
    if event.get("followup"):
        meta.append(f"followup: {event['followup']['event']} in "
                    f"{event['followup']['in_days']} days")
    if event.get("followup_only"):
        meta.append("follow-up only")
    print(dim("  " + "  |  ".join(meta)))
    print()
    wrap(event["description"])
    if omen:
        print(yellow(f"\n  Omen: {omen['name']} ({omen['text']}) "
                     f"{signed(omen['modifier'])} to every roll today"))

    options = engine.available_options(event, character)
    print()
    for index, option in enumerate(options):
        if option.get("veto"):
            print(bold(f"  {chr(65 + index)}. {option['label']}") +
                  cyan(f"   spends a token ({character['tokens']} left), "
                       f"draws a new event"))
            continue
        if option.get("fate"):
            print(bold(f"  {chr(65 + index)}. {option['label']}") +
                  cyan(f"   a random option above, "
                       f"+{engine.FATE_BONUS} to the roll"))
            continue
        mods = engine.roll_modifiers(option, character)
        total = engine.option_modifier(option, character,
                                       engine.omen_modifiers(omen))
        name, bonus, reward_scale = engine.difficulty_of(option)
        letter = chr(65 + index)

        extras = ""
        if bonus:
            extras += cyan(f"   {name.lower()} ({signed(bonus)}, "
                           f"rewards x{reward_scale:g})")
        cost = engine.money_cost(option, character)
        if cost:
            extras += yellow(f"   costs {cost}")
        if option.get("deadly"):
            extras += red("   DEADLY on a natural 1")

        print(bold(f"  {letter}. {option['label']}") +
              f"   {engine.success_chance(total)}% "
              f"(modifier {coloured_signed(total)}){extras}")
        print(dim(f"     {option['description']}"))

        effects = engine.resolve_effects(option["effects"], character)
        rewards = {s: v for s, v in effects.items() if engine.is_good(s, v)}
        costs = {s: v for s, v in effects.items() if not engine.is_good(s, v)}
        detail = [f"rewards: {describe_changes(rewards)}"]
        if costs:
            detail.append(f"always: {describe_changes(costs)}")
        if option.get("failure_effects"):
            detail.append(
                "on failure: " + describe_changes(engine.resolve_effects(
                    option["failure_effects"], character))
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
        for key in ("followup", "failure_followup"):
            if option.get(key):
                detail.append(f"{key}: {option[key]['event']} in "
                              f"{option[key]['in_days']} days")
        if mods:
            parts = ", ".join(f"{r} {signed(a)}" for r, a in mods)
            capped = (" (capped)" if total - bonus != sum(a for _, a in mods)
                      else "")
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

    if report["vetoed"]:
        heading("Vetoed")
        print(cyan(f"  The community spent a token to skip "
                   f"{report['event']['title']}. ({after['tokens']} left)"))
        return

    if result:
        option = report["option"]
        heading("Result")
        if report["fate"]:
            print(f"  Chosen: {bold('Let fate decide')} -> fate picked "
                  f"{bold(option['label'])}")
        else:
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

        if report["lucky"]:
            print(cyan(f"  Lucky token: rolled {report['lucky'][0]}, "
                       f"rerolled {report['lucky'][1]} (better one counts)"))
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
        if report["flag_changes"]:
            print(f"  Flags:          {', '.join(report['flag_changes'])}")
        for event_id, day in report["scheduled"]:
            print(cyan(f"  Follow-up:      {event_id} scheduled for day {day}"))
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
    for field in ("living", "partner", "children", "pets", "form"):
        if after[field] != before[field]:
            print(f"    {field:<13} {before[field]} -> {after[field]}")

    if report["birthday"]:
        print(green(f"\n  Birthday! The character is now {after['age']}."))
        if engine.stage_of(after["age"]) != engine.stage_of(before["age"]):
            print(green(f"  New life stage: {engine.stage_name(after['age'])}"))

    if report["voters"] is not None:
        print(dim(f"\n  Voters: {report['voters']}   "
                  f"turnout streak: {report['streak']} day(s)"))
    if report["token_earned"]:
        print(green(f"  Token earned! Now {after['tokens']}."))

    for achievement in report["achievements"]:
        print(green(f"\n  Achievement unlocked: {achievement['name']} "
                    f"({achievement['description']})"))

    if report["died"]:
        life = report["life"]
        heirloom = engine.TRAITS[life["heirloom"]]["name"]
        heading("GAME OVER")
        print(red(bold(f"  {report['cause']}.")))
        print(f"  Died at age {after['age']} on day {after['day']}.")
        print(f"  Life score: {bold(life['score'])}   "
              f"achievements: {len(life['achievements'])}")
        print(f"  Next character inherits: {heirloom} and "
              f"{life['inheritance']} money")
        print("  Epitaph choices: " + " / ".join(
            f'"{text}"' for text in report["epitaphs"]))
        print(dim("  Type 'new' to start a new life."))


def show_hall():
    heading("Hall of past lives (best first)")
    lives = database.get_lives(order="score", limit=10)
    if not lives:
        print(dim("  No life has ended yet."))
    for life in lives:
        names = ", ".join(engine.ACHIEVEMENTS_BY_ID[a]["name"]
                          for a in life["achievements"]
                          if a in engine.ACHIEVEMENTS_BY_ID)
        print(f"  #{life['id']:<3} {life['score']:>5} pts  age {life['age']:<3}"
              f" {life['cause']}")
        if names:
            print(dim(f"        {names}"))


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

# The log of the current interactive session (None when not logging).
SESSION_LOG = None


def log_note(text):
    if SESSION_LOG:
        SESSION_LOG.note(text)


# Events vetoed today (not drawn again until the day moves on), and
# whether a lucky token is armed for the next roll.
VETOED = []
LUCKY = False


def play(event, options, index, roll=None, votes=None):
    global LUCKY

    if event.get("no_vote") and index is not None:
        index = engine.no_vote_choice(event, database.get_character())
        votes = None
        print(yellow(f"  No vote tonight: the moon picks "
                     f"{chr(65 + index)}."))
        log_note("No-vote event: the option was picked at random")

    report = engine.play_day(event, index, votes=votes, roll=roll,
                             lucky=LUCKY)
    LUCKY = False

    if report["vetoed"]:
        VETOED.append(event["id"])
    else:
        VETOED.clear()

    if SESSION_LOG:
        if roll is not None:
            SESSION_LOG.note(f"Dice forced to {roll}")
        SESSION_LOG.day(report, votes)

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
    if field == "flags":
        flags = [] if value == "-" else value.split(",")
        database.set_character(flags=flags)
        return

    if field == "name":
        database.set_character(life_name=value)
        return

    if field == "form":
        if value not in engine.FORMS:
            raise ValueError(f"form must be one of {', '.join(engine.FORMS)}")
        database.set_character(form=value,
                               form_day=database.get_character()["day"])
        return

    if field == "partner":
        if value not in engine.PARTNER:
            raise ValueError(f"partner must be one of {', '.join(engine.PARTNER)}")
        database.set_character(partner=value)
        return

    if field == "living":
        if value not in engine.LIVING:
            raise ValueError(f"living must be one of {', '.join(engine.LIVING)}")
        database.set_character(living=value)
        return

    if field not in engine.STATS + ("age", "day", "income", "children",
                                    "pets", "tokens"):
        raise ValueError(f"unknown field '{field}'")

    value = int(value)
    if field in engine.BOUNDED_STATS:
        value = max(0, min(100, value))
    if field == "tokens":
        value = max(0, min(engine.TOKENS_MAX, value))
    database.set_character(**{field: value})
    if field == "age":
        database.set_character(year_day=0)


# -----------------------------------
# MODES
# -----------------------------------

def interactive(seed, log_path):
    global SESSION_LOG

    print(bold("Life Simulator playtest") +
          dim(f"   seed {seed}   database: {database.DB_PATH}"
              "   type 'help' for commands"))

    if log_path:
        SESSION_LOG = runlog.RunLog(log_path, f"Interactive session (seed {seed})", {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Seed": seed,
            "Database": database.DB_PATH,
            "Ageing": engine.ageing_text(),
        })
        print(dim(f"  Logging to {log_path}"))

    try:
        interactive_loop()
    finally:
        if SESSION_LOG:
            SESSION_LOG.close()
            print(dim(f"  Log saved: {log_path}"))


def interactive_loop():
    global LUCKY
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
                event = engine.choose_event(character, exclude=VETOED)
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
                    legacy = engine.new_life()
                    log_note("Started a new life")
                    print(green("  Fresh character created."))
                    if legacy:
                        trait = engine.TRAITS[legacy["heirloom"]]
                        text = (f"Inherited {trait['name']} and "
                                f"{legacy['inheritance']} money from life "
                                f"#{legacy['from_life']}")
                        log_note(text)
                        print(green(f"  {text}."))

                elif command == "hall":
                    show_hall()
                    event = None
                    break

                elif dead:
                    print(red("  The character is dead. Type 'new'."))

                elif command == "events":
                    show_event_list(database.get_character())

                elif command == "draw":
                    show_draw(database.get_character())

                elif command == "reroll":
                    log_note(f"Rerolled away from {event['id']}")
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
                    log_note(f"Forced event {forced['id']}")
                    event = forced
                    break

                elif command == "set":
                    if len(args) < 2:
                        raise ValueError("usage: set <field> <value>")
                    value = " ".join(args[1:])
                    set_field(args[0].lower(), value)
                    engine.sync_names()
                    log_note(f"Set {args[0].lower()} to {value}")
                    print(green(f"  {args[0]} set."))
                    # Options and modifiers depend on stats: redraw them.
                    break

                elif command == "lucky":
                    if not database.get_character()["tokens"]:
                        raise ValueError("no tokens (try 'set tokens 1')")
                    LUCKY = True
                    log_note("Armed a lucky token")
                    print(green("  Lucky token armed for the next roll."))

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
                        log_note(f"Tie between {letters}: randomly "
                                 f"picked {chr(65 + winner)}")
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

    # Simulated voters never veto (they use tokens as lucky rerolls).
    choices = [i for i in range(len(options)) if not options[i].get("veto")]

    if policy == "careful":
        # Careful voters avoid deadly options, and fate (it might pick one).
        safe = [i for i in choices
                if not options[i].get("deadly") and not options[i].get("fate")]
        choices = safe or choices

    return random.choice(choices)


# How many voters simulated runs pretend to have (0 = no poll, just a
# pick, so the voting rules don't apply). Set by --voters.
VOTERS = 0

# Chance that a simulated voter backs the crowd's favourite instead of
# making their own pick.
FOLLOW_THE_CROWD = 0.6


def simulated_votes(options, policy):
    """A pretend community poll: {option_index: votes}."""

    favourite = pick_for_policy(options, policy)
    votes = collections.Counter()

    for _ in range(VOTERS):
        if random.random() < FOLLOW_THE_CROWD:
            votes[favourite] += 1
        else:
            votes[pick_for_policy(options, policy)] += 1

    return dict(votes)


def simulated_day(policy, before_play=None):
    """
    Play one day with a simulated choice and return the report.
    Autopilot and --lives both use this, in the same order of random
    draws, so a life from --lives can be replayed exactly with --auto.
    """

    character = database.get_character()
    event = engine.choose_event(character)
    options = engine.available_options(event, character)

    if before_play:
        before_play(character, event)

    if event.get("no_vote"):
        return engine.play_day(event, engine.no_vote_choice(event, character))

    if VOTERS:
        votes = simulated_votes(options, policy)
        winner, _ = engine.pick_winner(votes)
        return engine.play_day(event, winner, votes=votes, lucky=True)

    return engine.play_day(event, pick_for_policy(options, policy))


def replay_command(seed, policy, days):
    return (f"python playtest.py --new --seed {seed} --auto {days} "
            f"--policy {policy}" + (f" --voters {VOTERS}" if VOTERS else "")
            + f" --date {engine.today()}")


def autopilot(days, verbose, policy, seed, log_path):
    print(bold(f"Autopilot: {days} days, {policy} choices, seed {seed}") +
          dim(f"   database: {database.DB_PATH}"))

    outcomes = collections.Counter()
    categories = collections.Counter()
    start = database.get_character()

    if not start["alive"]:
        print(red("  The character is dead. Use --new."))
        return

    log = None
    if log_path:
        log = runlog.RunLog(log_path, f"Autopilot run (seed {seed})", {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Seed": seed,
            "Policy": policy,
            "Days requested": days,
            "Ageing": engine.ageing_text(),
            "Replay": f"`{replay_command(seed, policy, days)}`",
        })

    def show_before(character, event):
        if verbose:
            show_stats(character)
            show_event(event, character)

    for _ in range(days):
        report = simulated_day(policy, show_before)
        result = report["result"]
        event = report["event"]
        before, after = report["before"], report["after"]

        if log:
            log.day(report)

        outcomes[result["outcome"]] += 1
        categories[event["category"]] += 1

        if verbose:
            show_report(report)
        else:
            index = engine.available_options(event, before).index(
                report["chosen"]
            )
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

    if log:
        log.close()
        print(f"\n  Log: {log_path}")


def simulate_lives(lives, max_days, policy, seed, log_dir):
    """Play many whole lives with simulated choices and summarise them."""

    print(bold(f"Simulating {lives} lives ({policy} choices, "
               f"up to {max_days} days each, seed {seed})"))

    ages, days_lived = [], []
    causes = collections.Counter()
    samples = collections.defaultdict(list)   # stat -> values sampled daily
    in_debt_days = 0
    total_days = 0
    life_rows = []
    scores = []
    achievement_counts = collections.Counter()
    all_lives = runlog.LifeStats()   # numbers across every life

    for number in range(1, lives + 1):
        # Each life gets its own seed so it can be replayed on its own.
        life_seed = seed + number - 1
        random.seed(life_seed)
        engine.new_life(inherit=False)

        log = None
        if log_dir:
            log = runlog.RunLog(
                log_dir / f"life_{number:03d}.md",
                f"Life {number} of {lives} (seed {life_seed})",
                {
                    "Seed": life_seed,
                    "Policy": policy,
                    "Ageing": engine.ageing_text(),
                    "Replay": f"`{replay_command(life_seed, policy, max_days)}`",
                },
            )

        for _ in range(max_days):
            report = simulated_day(policy)
            after = report["after"]
            total_days += 1
            all_lives.add(report)

            if log:
                log.day(report)

            for stat in engine.STATS:
                samples[stat].append(after[stat])
            if after["money"] < 0:
                in_debt_days += 1

            if report["died"]:
                break

        end = log.close() if log else database.get_character()
        if report["life"]:
            scores.append(report["life"]["score"])
        achievement_counts.update(database.get_unlocked())
        ages.append(end["age"])
        days_lived.append(end["day"])
        cause = end["cause_of_death"] or "still alive at the end"
        causes[cause] += 1
        life_rows.append((number, life_seed, end["age"], end["day"], cause))

    heading("Lifespan")
    print(f"  Age at end:   median {statistics.median(ages)}, "
          f"min {min(ages)}, max {max(ages)}")
    print(f"  Days played:  median {statistics.median(days_lived)}, "
          f"min {min(days_lived)}, max {max(days_lived)}")

    heading("How lives ended")
    for cause, count in causes.most_common(15):
        print(f"  {count:>4}  {cause}")

    heading("Stats across every day played")
    stat_rows = []
    print(f"  {'stat':<13}{'p10':>6}{'median':>8}{'p90':>6}"
          f"{'% at 0':>8}{'% at 100':>10}")
    for stat in engine.STATS:
        values = sorted(samples[stat])
        p10 = values[len(values) // 10]
        p90 = values[len(values) * 9 // 10]
        median = statistics.median(values)
        at0 = sum(v <= 0 for v in values) / len(values) * 100
        at100 = sum(v >= 100 for v in values) / len(values) * 100
        top = "" if stat == "money" else f"{at100:>9.1f}%"
        print(f"  {stat:<13}{p10:>6}{median:>8}{p90:>6}"
              f"{at0:>7.1f}%{top}")
        stat_rows.append((stat, p10, median, p90))
    debt = in_debt_days / total_days * 100
    print(f"\n  Days spent in debt: {debt:.1f}%")

    heading("Score and achievements")
    if scores:
        print(f"  Life score:   median {statistics.median(scores)}, "
              f"min {min(scores)}, max {max(scores)}")
    for achievement in engine.ACHIEVEMENTS:
        count = achievement_counts[achievement["id"]]
        print(f"  {count / lives * 100:5.0f}%  {achievement['name']:<20}"
              f"{dim(achievement['description'])}")

    if log_dir:
        with open(log_dir / "summary.md", "w", encoding="utf-8") as f:
            f.write(f"# Simulation of {lives} lives\n\n")
            f.write(f"- **Date:** {datetime.now():%Y-%m-%d %H:%M}\n")
            f.write(f"- **Seeds:** {seed} to {seed + lives - 1} "
                    f"(one per life)\n")
            f.write(f"- **Policy:** {policy}"
                    + (f", {VOTERS} simulated voters" if VOTERS else "")
                    + "\n")
            if scores:
                f.write(f"- **Life score:** median "
                        f"{statistics.median(scores)}, min {min(scores)}, "
                        f"max {max(scores)}\n")
            f.write(f"- **Ageing:** {engine.ageing_text()}\n")
            f.write(f"- **Age at end:** median {statistics.median(ages)}, "
                    f"min {min(ages)}, max {max(ages)}\n")
            f.write(f"- **Days in debt:** {debt:.1f}%\n\n")

            f.write("## Lives\n\n| Life | Seed | Age | Days | How it ended |\n"
                    "|---|---|---|---|---|\n")
            for number, life_seed, age, days, cause in life_rows:
                f.write(f"| [Life {number}](life_{number:03d}.md) | "
                        f"{life_seed} | {age} | {days} | {cause} |\n")

            f.write("\n## How lives ended\n\n")
            for cause, count in causes.most_common():
                f.write(f"- {count} × {cause}\n")

            f.write("\n## All lives in numbers\n\n")
            f.write("\n".join(all_lives.lines()) + "\n")

            f.write("\n## Achievements (share of lives)\n\n")
            for achievement in engine.ACHIEVEMENTS:
                count = achievement_counts[achievement["id"]]
                f.write(f"- {count / lives * 100:.0f}% {achievement['name']}"
                        f" ({achievement['description']})\n")

            f.write("\n## Stats across every day played\n\n"
                    "| Stat | p10 | Median | p90 |\n|---|---|---|---|\n")
            for stat, p10, median, p90 in stat_rows:
                f.write(f"| {stat} | {p10} | {median} | {p90} |\n")

        print(f"\n  Logs: {log_dir}")


def main():
    parser = argparse.ArgumentParser(
        description="Play the life simulator in the terminal."
    )
    parser.add_argument("--new", action="store_true",
                        help="start a fresh test character")
    parser.add_argument("--seed", type=int,
                        help="fix the random seed (repeatable runs); "
                             "a random one is picked and logged otherwise")
    parser.add_argument("--auto", type=int, metavar="DAYS",
                        help="play this many days with simulated choices")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="with --auto, show every detail")
    parser.add_argument("--lives", type=int, metavar="N",
                        help="simulate N whole lives and summarise them")
    parser.add_argument("--max-days", type=int, default=3000,
                        help="with --lives, stop a life after this many days")
    parser.add_argument("--policy", choices=("random", "careful"),
                        default="careful",
                        help="with --auto/--lives: how the simulated players "
                             "vote (careful avoids deadly options)")
    parser.add_argument("--voters", type=int, default=0, metavar="N",
                        help="with --auto/--lives: simulate a poll with N "
                             "voters, so the voting rules apply")
    parser.add_argument("--date", type=date.fromisoformat,
                        metavar="YYYY-MM-DD",
                        help="pretend it's this date (seasons and date "
                             "omens); default today")
    parser.add_argument("--no-log", action="store_true",
                        help="don't write a log file in logs/")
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

    # Every run has a seed, so any run in the logs can be replayed.
    seed = args.seed
    if seed is None:
        seed = random.SystemRandom().randrange(1, 1_000_000)
    random.seed(seed)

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

    global VOTERS
    VOTERS = args.voters
    engine.TODAY = args.date or date.today()

    if args.new:
        engine.new_life(inherit=False)

    stamp = runlog.timestamp()
    log_dir = runlog.LOG_DIR

    if args.lives:
        simulate_lives(
            args.lives, args.max_days, args.policy, seed,
            None if args.no_log
            else log_dir / f"{stamp}_lives{args.lives}_seed{seed}"
        )
    elif args.auto:
        autopilot(
            args.auto, args.verbose, args.policy, seed,
            None if args.no_log else log_dir / f"{stamp}_auto_seed{seed}.md"
        )
    else:
        interactive(
            seed,
            None if args.no_log
            else log_dir / f"{stamp}_interactive_seed{seed}.md"
        )


if __name__ == "__main__":
    main()
