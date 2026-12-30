"""
The interactive mode: you pick the options, the commands typed at
the prompt (help lists them).
"""

import contextlib
import random
from datetime import datetime
from pathlib import Path

import database
import engine
from engine import EMOJI
from engine.types import Character, Event, Option
from events import get_event

from . import runlog, session
from .actions import log_note, parse_votes, play, possess_counts, set_field
from .dashboard import Dashboard
from .menus import menu_command
from .output import bold, cyan, dim, green, red, say, yellow
from .screen import Screen
from .sql import sql_command
from .view_event import show_event
from .view_play import show_poll, show_status
from .view_tester import (
    show_achievements,
    show_case,
    show_event_draw,
    show_event_list,
    show_gallery,
    show_hall,
    show_history,
    show_recap,
    show_stats,
)

# The tester's own player, for personal tokens.
PLAYER = 1

HELP = """
Commands
  a, b, c...      pick that option (as if it won the vote) and roll
  a 17            pick option A and force the dice to land on 17
  r               pick a random option
  vote 3 1 4 0    simulate vote counts per option (ties settled randomly;
                  with 3+ votes, one may be possessed)
  skip            nobody votes: the day passes with no decision
  lucky           arm a community token: a failed roll is rerolled once
  stakes          make the next roll a high-stakes poll (everything counts double)
  bless, curse    list the blessings or curses a player can cast
  bless <id>      cast one as "you" (no token needed here; one a day),
  curse <id>      e.g. "curse curse_hiccups". Favour shows in "token"
  token           your personal tokens and favour
  sponsor b       sponsor option B as "you": +1 to its roll if it wins
  name baby Bob   name the next partner, baby or pet ("name pet Rex")
  exorcise        lift the newest curse (and you can't be possessed today)
  donate          turn personal tokens into a community token

  shop            open the shop: what's on sale and the odds (any time)
  shop b          buy B (as if it won the shop vote); "shop b 17" forces the dice
  shop vote 3 1 0 shop vote counts per choice: bought only with a majority
  home            moving house (flat share, renting, buying), like the shop
  do              activities (gym, job, course, night out), like the shop:
                  "do a", "do a 17", "do vote 2 0 1"

  reroll          draw a different event for today
  event <id>      force a specific event (even if it isn't eligible)
  events          list every event and whether it can happen now
  draw            show today's event draw again (odds of each event)

  set <field> <v> change a field, e.g. "set money 5", "set age 40",
                  "set income 8", "set flags has_job", "set living own_place",
                  "set partner married", "set lovers 2", "set children 2",
                  "set pets 1", "set gloom 8" (8+ makes the character
                  depressed at the end of the day),
                  "set form vampire" (human, werewolf, vampire, frog, zombie,
                  miniature, ghost, robot, gnome, portrait),
                  "set place lintwold" (home or any id in
                  engine/data/places.py),
                  "set name Brenda" (the life's name), "set tokens 2"
                  "set flags spider_powers,abducted" ("set flags -" clears)
                  "set experiences driving" ("-driving" takes it away)
                  "set personality daring 2" (-2 to 2), "set personality
                  random" (a new roll) or "set personality -" (balanced)
  sql             list the database tables and their columns
  sql <query>     run a query, e.g. "sql SELECT * FROM character";
                  :game is this game's id ("... WHERE game_id = :game")
  stats           show the character
  recap           the weekly recap, for the whole life so far
  gallery         everyone who has appeared in this life
  case            what there is to work out: clues, maps, bets
  hall            show the hall of past lives
  achievements    this life's achievements, and how close the next ones are
  history         show past events
  new             start a fresh character
  help            show this list
  quit            leave
"""

# The commands in --play mode: what a player could do on Discord.
PLAY_HELP = """
Commands
  a, b, c...      vote for that option (it wins) and roll
  r               pick a random option
  vote 3 1 4 0    vote counts per option, as if several people voted
  skip            nobody votes: the day passes with no decision
  lucky           spend a community token: a failed roll is rerolled once
  bless, curse    list the blessings or curses; "bless <id>" casts one
  token           your personal tokens and how the character feels about you
  shop            the shop; "shop b" buys B
  home            move house; "home b" moves
  do              activities (gym, job, course, night out); "do a" picks A
  stats           show the character
  recap           the life so far
  gallery         everyone who has appeared in this life
  case            what there is to work out: clues, maps, bets
  hall            the hall of past lives
  achievements    how close the next achievements are
  history         past events
  new             start a new life (after a death)
  help            show this list
  quit            leave

Keys on the split screen
  up, down        scroll the page (or Page Up and Page Down)
  left, right     look back at earlier pages, such as the last results
  Enter           on an empty line: read on, or go back to today's event
"""

# Testing commands that --play turns off: they show or change what
# players can't.
TESTING_COMMANDS = {"reroll", "event", "events", "draw", "set", "sql", "stakes"}


def interactive(seed: int, log_path: Path | None, split: bool = False) -> None:
    """
    Play by hand: the header, the log if asked for, then the prompt until
    quit. With split, on the split screen (screen.py).
    """

    # Print the starting header
    if session.PLAY:
        print(bold("Life Simulator") + dim("   type 'help' for commands"))
    else:
        print(
            bold("Life Simulator playtest")
            + dim(
                f"   seed {seed}   database: {database.connection.DB_PATH}   type 'help' for commands"
            )
        )

    # Set up the log if requested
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
        if not session.PLAY:
            print(dim(f"  Logging to {log_path}"))

    # Start the interactive loop, and make sure to close the log at the end of the session.
    try:
        if split:
            split_screen_loop()
        else:
            interactive_loop()
    finally:
        if session.SESSION_LOG:
            session.SESSION_LOG.close()
            if not session.PLAY:
                print(dim(f"  Log saved: {log_path}"))


def split_screen_loop() -> None:
    """The game on the split screen, then a goodbye once the terminal is back to normal."""

    session.SCREEN = Screen(Dashboard().draw)

    try:
        # Ctrl+C while reading a page leaves the game, as it does at the prompt.
        with session.SCREEN.opened(), contextlib.suppress(KeyboardInterrupt, EOFError):
            interactive_loop()
    finally:
        session.SCREEN = None

    character = database.get_character()
    print(dim(f"  {engine.life_name(character)} is saved on day {character['day']}. See you soon!"))


def read_command() -> str:
    """Wait for the player to type a command."""

    if session.SCREEN:
        return session.SCREEN.ask()

    return input(bold("\n> ")).strip()


def interactive_loop() -> None:
    """The game and its prompt: show the day, read commands, play the picked option."""

    event: Event | None = None

    # The game loop: only stop when the user types "quit" or Ctrl-D.
    while True:
        character = database.get_character()
        dead = not character["alive"]

        if session.SCREEN:
            session.SCREEN.start_page()

        if dead:
            # The character is dead and this run ended. You can start a new life, or look at the history or hall of fame.
            if not session.SCREEN:
                status_view(character)
            print(red(f"\n  {character['cause_of_death']}."))
            print(dim("  This character is dead. Type 'new' for a new life, or 'history'/'quit'."))
            options: list[Option] = []
        else:
            # Print the stats and draw the event only if we don't have an event already
            if event is None:
                if not session.SCREEN:
                    status_view(character)
                if not session.PLAY:
                    show_event_draw(character)
                event = engine.choose_event(character, exclude=session.VETOED)
            options = show_poll(event, character) if session.PLAY else show_event(event, character)

        # The command prompt loop: only stop when the user picks an option, or types "quit" or Ctrl-D.
        while True:
            try:
                line = read_command()
            except (EOFError, KeyboardInterrupt):
                print()
                return

            if not line:
                continue

            command, *args = line.split()
            command = command.lower()

            # Possible commands and actions. (The main gameplay mechanic is at the end: pick an option by letter.)
            try:
                if command in ("quit", "exit", "q"):
                    return

                if command == "help":
                    print_help()

                elif session.PLAY and command in TESTING_COMMANDS:
                    print(red(f"  '{command}' is a testing command: not in --play."))

                elif command == "sql":
                    sql_command(line[len(command) :].strip())

                elif command == "stats":
                    status_view(database.get_character())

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
                    session.VETOED.clear()
                    event = None
                    break

                elif command == "recap":
                    show_recap()

                elif command == "gallery":
                    show_gallery()

                elif command == "case":
                    show_case()

                elif command == "achievements":
                    show_achievements(database.get_character())

                elif command == "hall":
                    show_hall()

                elif dead:
                    print(red("  The character is dead. Type 'new'."))

                elif command in ("shop", "do", "home"):
                    if menu_command("activity" if command == "do" else command, args):
                        # The money and flags changed: show the day again.
                        break

                elif command == "events":
                    show_event_list(database.get_character())

                elif command == "draw":
                    show_event_draw(database.get_character())

                elif command == "reroll":
                    log_note(f"Rerolled away from {todays_event(event)['id']}")
                    event = engine.choose_event(database.get_character())
                    break

                elif command == "event":
                    if not args:
                        raise ValueError("usage: event <id>")
                    forced_event = get_event(args[0])

                    if forced_event is None:
                        raise ValueError(f"no event with id '{args[0]}'")

                    character = database.get_character()
                    blockers = engine.event_blockers(
                        forced_event, character, engine.past_event_ids()
                    )

                    if blockers:
                        print(
                            yellow(
                                "  Note: this event wouldn't normally "
                                "happen now: " + "; ".join(blockers)
                            )
                        )

                    if not engine.available_options(forced_event, character):
                        raise ValueError("no options available for it now")

                    log_note(f"Forced event {forced_event['id']}")
                    event = forced_event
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

                elif command in ("bless", "curse"):
                    if spell_command(command, args):
                        break

                elif command == "sponsor":
                    if not args:
                        raise ValueError("usage: sponsor <letter>")
                    database.remember_player_name(PLAYER, "you")
                    problem = engine.sponsor_option(
                        PLAYER, todays_event(event), ord(args[0].lower()) - ord("a"), playtest=True
                    )
                    if problem:
                        raise ValueError(problem)
                    log_note(f"Sponsored option {args[0].upper()}")
                    print(green(f"  Sponsored option {args[0].upper()}."))

                elif command == "name":
                    keys = {word: key for key, word in engine.NAMEABLE.items()}
                    if len(args) < 2 or args[0].lower() not in keys:
                        raise ValueError("usage: name <partner|baby|pet> <name>")
                    database.remember_player_name(PLAYER, "you")
                    problem = engine.reserve_name(
                        PLAYER, keys[args[0].lower()], " ".join(args[1:]), playtest=True
                    )
                    if problem:
                        raise ValueError(problem)
                    log_note(f"Named the next {args[0]} {' '.join(args[1:])}")
                    print(green(f"  The next {args[0]} will be called {' '.join(args[1:])}."))

                elif command == "exorcise":
                    database.remember_player_name(PLAYER, "you")
                    problem, lifted = engine.exorcise(PLAYER, playtest=True)
                    if problem:
                        raise ValueError(problem)
                    log_note(f"Exorcised{f': lifted {lifted}' if lifted else ''}")
                    print(
                        green(
                            f"  Exorcised. {f'Lifted {lifted}.' if lifted else 'No curse to lift.'}"
                        )
                    )
                    break

                elif command == "donate":
                    database.remember_player_name(PLAYER, "you")
                    problem = engine.donate(PLAYER, playtest=True)
                    if problem:
                        raise ValueError(problem)
                    log_note("Donated a community token")
                    print(green("  Donated: the community has one more token."))
                    break

                elif command == "token":
                    print(engine.player_text(PLAYER, database.get_character()).replace("**", ""))

                elif command == "lucky":
                    if not database.get_character()["tokens"]:
                        raise ValueError("no tokens (try 'set tokens 1')")
                    session.LUCKY = True
                    log_note("Armed a lucky token")
                    print(green("  Lucky token armed for the next roll."))

                elif command == "stakes":
                    session.STAKES = True
                    log_note("The next roll is high stakes")
                    print(green("  The next roll is high stakes: everything counts double."))

                elif command == "skip":
                    play(todays_event(event), options, None)
                    event = None
                    break

                elif command == "r":
                    play(todays_event(event), options, random.randrange(len(options)))
                    event = None
                    break

                elif command == "vote":
                    votes = parse_votes(args, options)
                    possession = possess_counts(votes, options)
                    winner, tied = engine.pick_winner(votes)
                    if len(tied) > 1:
                        letters = ", ".join(chr(65 + i) for i in tied)
                        print(
                            yellow(f"  Tie between {letters}: randomly picked {chr(65 + winner)}")
                        )
                        log_note(f"Tie between {letters}: randomly picked {chr(65 + winner)}")
                    if possession:
                        line = (
                            f"  {EMOJI.POSSESSION} Voter #{possession['voter']} was possessed: their vote for "
                            f"{chr(65 + possession['was'])} became a vote for {chr(65 + possession['now'])}"
                            + (
                                " (it changed the decision!)"
                                if engine.possession_changed_result(votes, possession, winner)
                                else ""
                            )
                        )
                        print(cyan(line))
                        log_note(line.strip())
                    play(todays_event(event), options, winner, votes=votes)
                    event = None
                    break

                # Main gameplay mechanic: pick an option by letter (optionally forcing the dice roll in testing).
                elif len(command) == 1 and command.isalpha():
                    option_index = ord(command) - ord("a")
                    if not 0 <= option_index < len(options):
                        raise ValueError(f"no option {command.upper()}")

                    # Optionally force dice roll (Only for testing).
                    roll = None
                    if args and session.PLAY:
                        raise ValueError("no forcing the dice in --play")
                    if args:
                        roll = int(args[0])
                        if not 1 <= roll <= 20:
                            raise ValueError("roll must be 1-20")

                    # Pay the event
                    play(todays_event(event), options, option_index, roll=roll)
                    event = None
                    break

                else:
                    print(red(f"  Unknown command '{command}'. Type 'help'."))

            except ValueError as error:
                print(red(f"  {error}"))


def todays_event(event: Event | None) -> Event:
    """Today's event, for the commands that need one: there's none once the character has died."""

    if event is None:
        raise ValueError("no event today: the character has died (type 'new')")

    return event


def print_help() -> None:
    """The commands: only the players' ones in --play, and the split screen's keys if it's on."""

    text = PLAY_HELP if session.PLAY else HELP

    if not session.SCREEN:
        text = text.partition("\nKeys on the split screen")[0]

    print(text)


def status_view(character: Character) -> None:
    """The character: as players see it in --play, every detail otherwise."""

    if session.PLAY:
        show_status(character)
    else:
        show_stats(character)


def spell_command(command: str, args: list[str]) -> bool:
    """
    "bless" / "curse": list the spells; with an id, cast it as the
    tester's player. Returns True when the screen should be redrawn.
    """

    spells = engine.BLESSINGS if command == "bless" else engine.CURSES

    if not args:
        for flag, spell in spells.items():
            say(f"  {flag:<24} {spell['emoji']} {spell['name']}: {spell['description']}", 27)
        return False

    if args[0] not in spells:
        raise ValueError(f"no {command} called {args[0]} (type '{command}' for the list)")

    database.remember_player_name(PLAYER, "you")
    problem = engine.cast_spell(args[0], PLAYER, playtest=True)

    if problem:
        raise ValueError(problem)

    log_note(f"Cast {spells[args[0]]['name']}")
    print(green(f"  Cast {spells[args[0]]['name']}."))
    print(engine.player_text(PLAYER, database.get_character()).replace("**", ""))
    return True
