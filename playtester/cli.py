"""
The command line: parses the options and starts the right mode.
"""

import argparse
import io
import os
import random
import sys
from datetime import date
from pathlib import Path

import database
import engine

from . import runlog, session
from .autopilot import autopilot
from .balance import balance_report
from .interactive import interactive
from .lives import simulate_lives
from .output import Colour
from .run_lock import AlreadyRunning, only_one_run
from .screen import can_split
from .story_run import play_story

# In the packaged exe, saves and logs sit beside the exe, not in its temporary folder.
PROJECT_ROOT = (
    Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False)
    else Path(__file__).resolve().parent.parent
)


DEFAULT_DB = PROJECT_ROOT / "data" / "playtest.db"


def main() -> None:
    parser = argparse.ArgumentParser(description="Play the life simulator in the terminal.")
    parser.add_argument("--new", action="store_true", help="start a fresh test character")
    parser.add_argument(
        "--seed",
        type=int,
        help="fix the random seed (repeatable runs); a random one is picked and logged otherwise",
    )
    parser.add_argument(
        "--auto", type=int, metavar="DAYS", help="play this many days with simulated choices"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="with --auto, show every detail"
    )
    parser.add_argument(
        "--lives", type=int, metavar="N", help="simulate N whole lives and summarise them"
    )
    parser.add_argument(
        "--balance",
        type=int,
        metavar="N",
        help="play N whole lives and write a balance report: how often everything happens",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=0,
        metavar="N",
        help="with --balance, processes to use (default: one per CPU)",
    )
    parser.add_argument(
        "--max-days",
        type=int,
        default=3000,
        help="with --lives/--balance, stop a life after this many days",
    )
    parser.add_argument(
        "--policy",
        choices=("random", "careful"),
        default="careful",
        help="with --auto/--lives/--balance: how the simulated players vote (careful avoids deadly options)",
    )
    parser.add_argument(
        "--voters",
        type=int,
        default=0,
        metavar="N",
        help="with --auto/--lives/--balance: simulate a poll with N voters, so the voting rules apply",
    )
    parser.add_argument(
        "--date",
        type=date.fromisoformat,
        metavar="YYYY-MM-DD",
        help="pretend it's this date (seasons and date omens); default today",
    )
    parser.add_argument(
        "--play",
        action="store_true",
        help="play it like the Discord game: no event draw, ids or testing commands",
    )
    parser.add_argument(
        "--no-split",
        action="store_true",
        help="with --play: let the text scroll, instead of keeping the character at the top",
    )
    parser.add_argument(
        "--story",
        metavar="NAME",
        help="play one story card by card (a story's name, or a card id); see --path and --set",
    )
    parser.add_argument(
        "--path",
        default="",
        metavar="STEPS",
        help='with --story: what to pick at each card, like "1:win, 2:loss, 3" (option, then win, loss or 1-20)',
    )
    parser.add_argument(
        "--set",
        action="append",
        default=[],
        metavar="FIELD=VALUE",
        dest="sets",
        help="with --story: change the character first, e.g. --set partner=dating (repeatable)",
    )
    parser.add_argument("--no-log", action="store_true", help="don't write a log file in logs/")
    parser.add_argument(
        "--db", default=str(DEFAULT_DB), help="database file (default: data/playtest.db)"
    )
    parser.add_argument("--no-colour", action="store_true", help="plain text output")
    args = parser.parse_args()

    if args.play and (args.auto or args.lives or args.balance):
        parser.error("--play is for playing by hand, not with --auto, --lives or --balance")

    if (args.path or args.sets) and not args.story:
        parser.error("--path and --set are for --story")

    if args.story and (args.auto or args.lives or args.balance or args.play):
        parser.error(
            "--story plays one story by itself: leave out --auto, --lives, --balance and --play"
        )

    # Never touch the real game's database by accident.
    if Path(args.db).resolve() == (PROJECT_ROOT / "data" / "life.db").resolve():
        parser.error("refusing to use the Discord game's database")

    # Characters an old Windows code page can't show (like → or ★) print
    # as "?" instead of crashing. Skipped if stdout was swapped for a
    # stream without reconfigure(), such as a test runner's capture.
    if isinstance(sys.stdout, io.TextIOWrapper):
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

    if args.lives or args.balance or args.story:
        # Simulations and story runs use a throwaway in-memory database: much faster,
        # and the test character in data/playtest.db is left alone.
        # (The memory DB lives as long as the database's shared connection.)
        database.use("file:lifesim?mode=memory&cache=shared", uri=True)
    else:
        Path(args.db).parent.mkdir(parents=True, exist_ok=True)
        database.use(args.db)

    database.initialize()

    # The playtester plays one game: game 1 (the bot keeps one per server).
    database.open_game(1)
    database.select_game(1)

    session.VOTERS = args.voters
    session.PLAY = args.play
    engine.dates.TODAY = args.date or date.today()

    if args.new:
        engine.new_life(inherit=False)

    stamp = runlog.timestamp()
    log_dir = runlog.LOG_DIR

    if args.story:
        try:
            play_story(args.story, args.path, args.sets)
        except ValueError as error:
            parser.error(str(error))
    elif args.balance:
        try:
            with only_one_run(f"--balance {args.balance} --seed {seed}"):
                balance_report(
                    args.balance,
                    args.max_days,
                    args.policy,
                    seed,
                    args.jobs,
                    None
                    if args.no_log
                    else log_dir / f"{stamp}_balance{args.balance}_seed{seed}.md",
                )
        except AlreadyRunning as running:
            parser.exit(
                1,
                f"Another balance report is already running: {running}\n"
                "Only one runs at a time. Start yours when that one has finished.\n",
            )
    elif args.lives:
        simulate_lives(
            args.lives,
            args.max_days,
            args.policy,
            seed,
            None if args.no_log else log_dir / f"{stamp}_lives{args.lives}_seed{seed}",
        )
    elif args.auto:
        autopilot(
            args.auto,
            args.verbose,
            args.policy,
            seed,
            None if args.no_log else log_dir / f"{stamp}_auto_seed{seed}.md",
        )
    else:
        interactive(
            seed,
            None if args.no_log else log_dir / f"{stamp}_interactive_seed{seed}.md",
            split=args.play and not args.no_split and can_split(),
        )
