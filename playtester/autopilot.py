"""
Autopilot (--auto): simulated voters play day after day.
"""

import collections
import random
from datetime import datetime

import database
import engine

from . import runlog, session
from .menus import show_choice
from .output import bold, dim, heading, red, signed
from .view_event import show_event, show_report
from .view_tester import show_stats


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
        safe = [i for i in choices if not options[i].get("deadly") and not options[i].get("fate")]
        choices = safe or choices

    return random.choice(choices)


# Chance that a simulated voter backs the crowd's favourite instead of
# making their own pick.
FOLLOW_THE_CROWD = 0.6


def simulated_votes(options, policy):
    """A pretend community poll: {option_index: votes}."""

    favourite = pick_for_policy(options, policy)
    votes = collections.Counter()

    for _ in range(session.VOTERS):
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
        report = engine.play_day(event, engine.no_vote_choice(event, character))
    elif session.VOTERS:
        votes = simulated_votes(options, policy)
        winner, _ = engine.pick_winner(votes)
        report = engine.play_day(event, winner, votes=votes, lucky=True)
    else:
        report = engine.play_day(event, pick_for_policy(options, policy))

    # Now and then someone opens the shop or picks an activity:
    # report["menus"] lists what they did.
    report["menus"] = []

    for kind, chance in MENU_CHANCES.items():
        if database.get_character()["alive"] and random.random() < chance:
            done = simulated_menu(kind, policy)

            if done:
                report["menus"].append(done)

    return report


# The chance that the simulated community uses each menu after a day.
MENU_CHANCES = {"shop": 0.1, "activity": 0.3}


def simulated_menu(kind, policy):
    """
    A pretend menu vote: the community votes (the majority rule applies
    with --voters) and does what won. Returns engine.take_choice's
    report, or None when nothing happened.
    """

    options = engine.menu_options(kind, database.get_character())

    if len(options) < 2:
        return None

    votes = None

    if session.VOTERS:
        votes = simulated_votes(options, policy)
        winner = engine.menu_winner(votes)
    else:
        winner = pick_for_policy(options, policy)

    if winner is None or options[winner].get("leave"):
        return None

    return engine.take_choice(kind, options[winner], votes, winner)


def replay_command(seed, policy, days):
    return (
        f"python playtest.py --new --seed {seed} --auto {days} "
        f"--policy {policy}"
        + (f" --voters {session.VOTERS}" if session.VOTERS else "")
        + f" --date {engine.today()}"
    )


def autopilot(days, verbose, policy, seed, log_path):
    print(
        bold(f"Autopilot: {days} days, {policy} choices, seed {seed}")
        + dim(f"   database: {database.connection.DB_PATH}")
    )

    outcomes = collections.Counter()
    categories = collections.Counter()
    start = database.get_character()

    if not start["alive"]:
        print(red("  The character is dead. Use --new."))
        return

    log = None
    if log_path:
        log = runlog.RunLog(
            log_path,
            f"Autopilot run (seed {seed})",
            {
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Seed": seed,
                "Policy": policy,
                "Days requested": days,
                "Ageing": engine.ageing_text(),
                "Replay": f"`{replay_command(seed, policy, days)}`",
            },
        )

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

            for done in report["menus"]:
                log.menu(done)

        outcomes[result["outcome"]] += 1
        categories[event["category"]] += 1

        if verbose:
            show_report(report)
        else:
            index = engine.available_options(event, before).index(report["chosen"])
            changes = " ".join(
                f"{stat[:3]}{signed(after[stat] - before[stat])}"
                for stat in engine.STATS
                if after[stat] != before[stat]
            )
            print(
                f"  Day {before['day']:>3} age {before['age']}  "
                f"{event['id']:<30} {chr(65 + index)}  "
                f"d{result['roll']:>2}{signed(result['modifier']):>3}"
                f"={result['total']:>3} {result['outcome']:<17} {changes}"
            )
            if report["died"]:
                print(red(f"  DIED: {report['cause']}"))

        for done in report["menus"]:
            if verbose:
                show_choice(done)
            else:
                print(
                    f"  {'':>16}{done['kind']}: {done['choice']['label']} "
                    f"(d{done['result']['roll']} {done['result']['outcome']})"
                )

        if report["died"]:
            break

    end = database.get_character()

    heading("Summary")
    print("  Stats   " + "  ".join(f"{stat}: {start[stat]}->{end[stat]}" for stat in engine.STATS))
    print(
        f"  Living: {end['living']}   income: {end['income']}/day   "
        f"alive: {'yes' if end['alive'] else 'no'}"
    )
    print("  Outcomes   " + ", ".join(f"{k}: {v}" for k, v in outcomes.most_common()))
    print("  Categories " + ", ".join(f"{k}: {v}" for k, v in categories.most_common()))

    if log:
        log.close()
        print(f"\n  Log: {log_path}")
