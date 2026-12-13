"""
The interactive mode: you pick the options, the commands typed at
the prompt (help lists them).
"""

import random
from datetime import datetime

import database
import engine
from events import get_event

from . import runlog, session
from .actions import log_note, parse_votes, play, set_field
from .display import (
    show_draw,
    show_event_list,
    show_hall,
    show_history,
    show_recap,
    show_stats,
)
from .event_view import show_event
from .menus import menu_command
from .output import bold, dim, green, red, yellow
from .sql import sql_command

HELP = """
Commands
  a, b, c...      pick that option (as if it won the vote) and roll
  a 17            pick option A and force the dice to land on 17
  r               pick a random option
  vote 3 1 4 0    simulate vote counts per option (ties settled randomly)
  skip            nobody votes: the day passes with no decision
  lucky           arm a community token: a failed roll is rerolled once

  shop            open the shop: what's on sale and the odds (any time)
  shop b          buy B (as if it won the shop vote); "shop b 17" forces the dice
  shop vote 3 1 0 shop vote counts per choice: bought only with a majority
  do              activities (gym, job, course, night out), like the shop:
                  "do a", "do a 17", "do vote 2 0 1"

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
                  "set personality daring 2" (-2 to 2), "set personality
                  random" (a new roll) or "set personality -" (balanced)
  sql             list the database tables and their columns
  sql <query>     run a query, e.g. "sql SELECT * FROM character";
                  :game is this game's id ("... WHERE game_id = :game")
  stats           show the character
  recap           the weekly recap, for the whole life so far
  hall            show the hall of past lives
  history         show past events
  new             start a fresh character
  help            show this list
  quit            leave
"""


def interactive(seed, log_path):

    print(
        bold("Life Simulator playtest")
        + dim(
            f"   seed {seed}   database: {database.connection.DB_PATH}   type 'help' for commands"
        )
    )

    if log_path:
        session.SESSION_LOG = runlog.RunLog(
            log_path,
            f"Interactive session (seed {seed})",
            {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Seed": seed,
                "Database": database.connection.DB_PATH,
                "Ageing": engine.ageing_text(),
            },
        )
        print(dim(f"  Logging to {log_path}"))

    try:
        interactive_loop()
    finally:
        if session.SESSION_LOG:
            session.SESSION_LOG.close()
            print(dim(f"  Log saved: {log_path}"))


def interactive_loop():
    event = None

    while True:
        character = database.get_character()
        dead = not character["alive"]

        if dead:
            show_stats(character)
            print(red(f"\n  {character['cause_of_death']}."))
            print(dim("  This character is dead. Type 'new' for a new life, or 'history'/'quit'."))
            options = []
        else:
            if event is None:
                show_stats(character)
                show_draw(character)
                event = engine.choose_event(character, exclude=session.VETOED)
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

                elif command == "sql":
                    sql_command(line[len(command) :].strip())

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
                        text = (
                            f"Inherited {trait['name']} and "
                            f"{legacy['inheritance']} money from life "
                            f"#{legacy['from_life']}"
                        )
                        log_note(text)
                        print(green(f"  {text}."))

                elif command == "recap":
                    show_recap()

                elif command == "hall":
                    show_hall()
                    event = None
                    break

                elif dead:
                    print(red("  The character is dead. Type 'new'."))

                elif command in ("shop", "do"):
                    if menu_command("shop" if command == "shop" else "activity", args):
                        # The money and flags changed: show the day again.
                        break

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
                    blockers = engine.event_blockers(forced, character, engine.past_event_ids())
                    if blockers:
                        print(
                            yellow(
                                "  Note: this event wouldn't normally "
                                "happen now: " + "; ".join(blockers)
                            )
                        )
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
                    session.LUCKY = True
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
                        print(
                            yellow(f"  Tie between {letters}: randomly picked {chr(65 + winner)}")
                        )
                        log_note(f"Tie between {letters}: randomly picked {chr(65 + winner)}")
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
                    print(red(f"  Unknown command '{command}'. Type 'help'."))

            except ValueError as error:
                print(red(f"  {error}"))
