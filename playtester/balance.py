"""
The balance report (--balance N): play N whole lives, spread over a few
processes, and write one Markdown report of how often things happen:
"62% of lives got a mutation", which forms, places and events show up,
how lives end, which cards never came up, and the share of lives that had
each flag in the game.

Every life is independent and seeded (seed, seed + 1, ...), so the same
seed gives the same report on the same code, whatever --jobs is, and any
life can be replayed on its own with the --auto command in the report.

The TARGETS below are guesses at what feels right, not rules: a line
outside its target is marked so it stands out. Change them freely.
"""

import collections
import contextlib
import multiprocessing
import os
import random
import statistics
import sys
import time
from collections.abc import Callable, Iterator
from datetime import date, datetime
from pathlib import Path
from typing import Any

import database
import engine
from engine import EMOJI
from events import EVENTS

from . import runlog, session
from .autopilot import replay_command, simulated_day

PARTNER_RANK = {"single": 0, "dating": 1, "married": 2}
DEEP_DEBT = -60  # money at or below this counts as deep debt
STRONG_STANDING = 5  # faction standing that counts as a strong friend or enemy

# What happened in one life (play_life): counters, sets and numbers by name.
# Plain data, so it can be sent back from a worker process.
Facts = dict[str, Any]

# A share-of-lives line: its label, its test on a life's facts, and its
# target % range (or None).
Target = tuple[float, float] | None
Highlight = tuple[str, Callable[[Facts], object], Target]


# -----------------------------------
# PLAYING ONE LIFE
# -----------------------------------


def setup_worker(voters: int, today: date | None) -> None:
    """
    Give this process its own in-memory database (it lives as long as the
    process's shared connection, see database/connection.py).
    """

    database.use(f"file:balance{os.getpid()}?mode=memory&cache=shared", uri=True)
    database.initialize()
    session.VOTERS = voters
    engine.dates.TODAY = today


def play_life(job: tuple[int, int, str]) -> Facts:
    """
    Play one whole life and return what happened in it, as plain data
    (it's sent back from a worker process).
    """

    life_seed, max_days, policy = job

    # A game of its own, so no earlier life (its achievements, the
    # death collection...) changes this one, whichever process plays it.
    database.open_game(life_seed)
    with database.game(life_seed), watch_flags() as flags_seen:
        facts = _play_life(life_seed, max_days, policy)
    facts["flags"] |= flags_seen
    return facts


@contextlib.contextmanager
def watch_flags() -> Iterator[set[str]]:
    """
    Every flag the character is saved with while this is open, so one
    that is given and used up the same day still counts.
    """

    seen: set[str] = set()
    save = database.update_character

    def save_and_note(values: dict[str, Any]) -> None:
        seen.update(values.get("flags", ()))
        save(values)

    database.update_character = save_and_note
    try:
        yield seen
    finally:
        database.update_character = save


def _play_life(life_seed: int, max_days: int, policy: str) -> Facts:
    random.seed(life_seed)
    engine.new_life(inherit=False)

    facts: Facts = {
        "seed": life_seed,
        "flags": set(),
        "forms": {"human"},
        "form_days": collections.Counter(),
        "places": set(),
        "place_days": collections.Counter(),
        "categories": collections.Counter(),
        "events": collections.Counter(),
        "outcomes": collections.Counter(),
        "wishes": collections.Counter(),
        "menus": collections.Counter(),
        "cast_met": set(),
        "crossovers": set(),
        "reactions": collections.Counter(),
        "rep_high": collections.Counter(),
        "rep_low": collections.Counter(),
        "partner": 0,
        "lovers": 0,
        "children": 0,
        "pets": 0,
        "mutations": 0,
        "witch_powers": False,
        "meltdowns": 0,
        "depressions": 0,
        "depressed_days": 0,
        "debt_days": 0,
        "lowest_money": engine.STARTING_MONEY,
        "had_job": False,
        "own_place": False,
        "days": 0,
        "linked_days": 0,
    }

    report = None

    for _ in range(max_days):
        report = simulated_day(policy)
        after = report["character_after"]
        event = report["event"]
        facts["days"] += 1
        facts["linked_days"] += report["because"] is not None

        facts["flags"].update(after["flags"])
        facts["forms"].add(after["form"])
        facts["form_days"][after["form"]] += 1
        facts["place_days"][after["place"]] += 1
        if after["place"] != engine.HOME:
            facts["places"].add(after["place"])
        facts["categories"][event["category"]] += 1
        facts["events"][event["id"]] += 1
        facts["meltdowns"] += bool(event.get("meltdown"))
        if event.get("reaction"):
            facts["reactions"][event["id"]] += 1
        facts["crossovers"].update(
            crossover_id for crossover_id, _ in engine.active_crossovers(after)
        )

        if report["result"]:
            facts["outcomes"][report["result"]["outcome"]] += 1
        for wish_change in report["wish_changes"]:
            if wish_change.outcome != "new":
                facts["wishes"][f"{wish_change.kind} {wish_change.outcome}"] += 1
        for done in report["menus"]:
            facts["menus"][done["kind"]] += 1
            facts["flags"].update(database.get_character()["flags"])
        for role, before, now in report["cast_changes"]:
            if before is None and now is not None:
                facts["cast_met"].add(role)
        for faction, _before, now in report["rep_changes"]:
            facts["rep_high"][faction] = max(facts["rep_high"][faction], now)
            facts["rep_low"][faction] = min(facts["rep_low"][faction], now)

        facts["partner"] = max(facts["partner"], PARTNER_RANK.get(after["partner"], 0))
        facts["lovers"] = max(facts["lovers"], after["lovers"])
        facts["children"] = max(facts["children"], after["children"])
        facts["pets"] = max(facts["pets"], after["pets"])
        facts["witch_powers"] |= "witch_powers" in after["flags"]
        facts["mutations"] = max(
            facts["mutations"], sum(flag.startswith("mut_") for flag in after["flags"])
        )
        facts["depressions"] += report.get("depression") == "started"
        facts["depressed_days"] += engine.is_depressed(after)
        facts["debt_days"] += after["money"] < 0
        facts["lowest_money"] = min(facts["lowest_money"], after["money"])
        facts["had_job"] |= engine.has_job(after)
        facts["own_place"] |= after["living"] == "own_place"

        if report["died"]:
            break

    end = database.get_character()
    facts["age"] = end["age"]
    facts["cause"] = end["cause_of_death"] or "Still alive at the end"
    facts["score"] = report["life"]["score"] if report and report["life"] else None
    facts["achievements"] = set(database.get_unlocked())
    facts["experiences"] = set(database.get_experiences())
    return facts


# -----------------------------------
# WHAT TO COUNT, AND THE TARGETS
# -----------------------------------


def has_flag(prefix: str) -> Callable[[Facts], bool]:
    """A test for HIGHLIGHTS: did the life ever have a flag starting with prefix?"""

    return lambda f: any(flag.startswith(prefix) for flag in f["flags"])


# Places that should be seen more often than the usual 2-20% of lives
PLACE_TARGETS = {"galactic_services": (4, 8), "thimbledown": (4, 8)}
FORM_TARGETS = {
    "werewolf": (4, 8),
    "vampire": (4, 8),
    "ghost": (3, 15),  # also a Phoenix Amulet comeback
    "robot": (3, 8),
    "gnome": (3, 8),
    "portrait": (3, 8),
}

# (heading, [(label, test on a life's facts, target % range or None)])
HIGHLIGHTS: list[tuple[str, list[Highlight]]] = [
    (
        "Ordinary life",
        [
            ("Got a job at some point", lambda f: f["had_job"], (70, 100)),
            ("Went through one of the four doors", has_flag("path_"), (50, 90)),
            ("Bought a house", lambda f: "home_owner" in f["flags"], (5, 50)),
            ("Told by a gentle storyteller", lambda f: "teller_gentle" in f["flags"], None),
            ("Told by the chaos storyteller", lambda f: "teller_chaos" in f["flags"], None),
            ("Gained a quirk from dwelling", has_flag("quirk_"), (20, 80)),
            (
                "Got caught up in the town's goings-on",
                lambda f: any(
                    e.startswith("town_feud")
                    or e.startswith("town_pals")
                    or e.startswith("town_couple")
                    for e in f["events"]
                ),
                (30, 95),
            ),
            ("Had car trouble", lambda f: "car_verdict" in f["events"], None),
            ("Had house trouble", lambda f: any(e.startswith("house_") for e in f["events"]), None),
            ("Invested money", has_flag("invest_"), None),
            ("Sold at the top", has_flag("sold_at_the_top"), None),
            ("Parents changed the locks", lambda f: "home_parents_locks" in f["events"], (5, 60)),
            ("Joined a club", lambda f: any(x.startswith("club_") for x in f["flags"]), (10, 80)),
            ("Had their own place", lambda f: f["own_place"], (40, 100)),
            ("Dated someone", lambda f: f["partner"] >= 1, (60, 100)),
            ("Got married", lambda f: f["partner"] >= 2, (25, 75)),
            ("Had a child", lambda f: f["children"] > 0, (20, 70)),
            ("Had an ambition", has_flag("ambition_"), (50, 100)),
            ("Fulfilled their ambition", has_flag("fulfilled_"), (5, 40)),
            ("Faced the town mystery", has_flag("mystery_open"), (70, 100)),
            ("Solved the town mystery", has_flag("mystery_solved"), (25, 80)),
            ("Heard about the impostor", has_flag("impostor_about"), (30, 80)),
            ("Unmasked the impostor", has_flag("impostor_unmasked"), None),
            ("Found part of the treasure map", has_flag("map_piece_"), (40, 95)),
            ("Dug for the treasure", has_flag("treasure_dug"), (25, 80)),
            ("Found the treasure", has_flag("treasure_found"), None),
            ("Got the Order's invitation", has_flag("society_"), (30, 80)),
            ("Joined the Order", has_flag("society_member"), None),
            ("Had a faction story", has_flag("had_faction_story"), (25, 40)),
            ("Joined the council staff", has_flag("member_council"), (3, 5)),
            ("Became Chief of the Street", has_flag("member_neighbours"), (3, 5)),
            ("Joined a vampire household", has_flag("member_vampires"), (3, 5)),
            ("Became ambassador to the frogs", has_flag("member_frogs"), (3, 5)),
            ("Joined the flock", has_flag("member_cult"), (3, 5)),
            ("Made the wager", has_flag("wager_on"), (15, 70)),
            ("Won the wager", has_flag("wager_won"), None),
            ("Was right about Mr Sterling", has_flag("read_mr_sterling"), None),
            ("Was there when the town went quiet", has_flag("quiet_town_over"), (30, 80)),
            ("Had a pet", lambda f: f["pets"] > 0, (20, 80)),
            ("Had an extra lover", lambda f: f["lovers"] > 0, (10, 35)),
            ("Learned to drive", lambda f: "driving" in f["experiences"], (45, 85)),
            ("Lived in an open relationship", has_flag("open_relationship"), None),
            (
                "Met the whole recurring cast",
                lambda f: len(f["cast_met"]) >= len(engine.CAST),
                None,
            ),
            ("Met the creepy man in the bunny suit", lambda f: "bunny" in f["cast_met"], (5, 40)),
            ("Met the porcelain clown", lambda f: "clown" in f["cast_met"], None),
            ("Met Gerald the hamster", lambda f: "hamster" in f["cast_met"], None),
            ("Met the talking tree", lambda f: "tree" in f["cast_met"], None),
            ("Someone reacted to a big change", lambda f: bool(f["reactions"]), (30, 90)),
        ],
    ),
    (
        "Trouble",
        [
            ("Fell into debt", lambda f: f["debt_days"] > 0, None),
            ("Fell into deep debt", lambda f: f["lowest_money"] <= DEEP_DEBT, (5, 40)),
            ("Got depressed", lambda f: f["depressions"] > 0, (10, 50)),
            ("Had a stress meltdown", lambda f: f["meltdowns"] > 0, (15, 60)),
            ("Had 3 or more meltdowns", lambda f: f["meltdowns"] >= 3, (0, 25)),
            ("Went mad (strange mood gone wrong)", has_flag("gone_mad"), (0, 10)),
            ("Died of old age", lambda f: f["cause"] == engine.DEATH_OLD_AGE, (0, 55)),
            ("Known for something", has_flag("known_"), (30, 85)),
            ("Had a close shave", lambda f: "on_borrowed_time" in f["flags"], (30, 85)),
            ("Died in a freak mishap", lambda f: f["cause"] in engine.MISHAPS, (5, 45)),
        ],
    ),
    (
        "The weird stuff",
        [
            ("Stole the witch's powers", lambda f: f["witch_powers"], (0, 3)),
            ("Got a mutation", lambda f: f["mutations"] >= 1, (10, 30)),
            ("Had 3 or more mutations at once", lambda f: f["mutations"] >= 3, (0, 8)),
            ("Stopped being human at some point", lambda f: len(f["forms"]) > 1, (15, 60)),
            *(
                (
                    f"Became a {engine.FORMS[form]['name'].lower()}",
                    lambda f, form=form: form in f["forms"],
                    FORM_TARGETS.get(form),
                )
                for form in engine.FORMS
                if form != "human"
            ),
            *(
                (
                    f"Went away: {place['name']}",
                    lambda f, pid=pid: pid in f["places"],
                    PLACE_TARGETS.get(pid, (2, 20)),
                )
                for pid, place in engine.PLACES.items()
                if pid != engine.HOME
            ),
            ("Became a Flumpanian citizen", has_flag("flumpanian_citizen"), None),
            ("Escaped from prison by tunnel", has_flag("tunnelled_out"), None),
            ("Knighted by the Goose King", has_flag("goose_bread_keeper"), None),
            ("Had a strange mood", has_flag("had_strange_mood"), (3, 25)),
            ("Met the Grand Cap (the mushroom trip)", has_flag("met_the_grand_cap"), None),
            ("Won the Song Contest", has_flag("won_song_contest"), (2, 20)),
            ("Reached the middle of the roundabout", has_flag("reached_the_middle"), (2, 25)),
            ("Brought the letter writers together", has_flag("street_romance"), (2, 25)),
            ("Saw the sea with the appliances", has_flag("saw_the_sea"), (2, 25)),
            ("Made an artefact", has_flag("item_artefact_"), None),
            ("Adopted the sentient toaster", has_flag("pet_toaster"), None),
            ("Earned the toaster's grudge", has_flag("toaster_grudge"), None),
            (
                f"A faction at +{STRONG_STANDING} or better",
                lambda f: any(v >= STRONG_STANDING for v in f["rep_high"].values()),
                None,
            ),
            (
                f"A faction at −{STRONG_STANDING} or worse",
                lambda f: any(v <= -STRONG_STANDING for v in f["rep_low"].values()),
                None,
            ),
        ],
    ),
]

# Numbers per life: (label, how to read it from a life's facts)
PER_LIFE = [
    ("Days lived", lambda f: f["days"]),
    ("% of days that followed from a choice", lambda f: 100 * f["linked_days"] / f["days"]),
    ("Age at the end", lambda f: f["age"]),
    ("Most mutations at once", lambda f: f["mutations"]),
    ("Meltdowns", lambda f: f["meltdowns"]),
    ("Depressions", lambda f: f["depressions"]),
    ("Days depressed", lambda f: f["depressed_days"]),
    ("Days in debt", lambda f: f["debt_days"]),
    ("Lowest money", lambda f: f["lowest_money"]),
    ("Most children", lambda f: f["children"]),
    ("Most extra lovers", lambda f: f["lovers"]),
    ("Different flags held", lambda f: len(f["flags"])),
    ("Shop visits", lambda f: f["menus"]["shop"]),
    ("House moves by vote", lambda f: f["menus"]["home"]),
    ("Activities", lambda f: f["menus"]["activity"]),
]


# -----------------------------------
# THE REPORT
# -----------------------------------


def pct(count: float, total: float) -> str:
    return f"{count / total * 100:.1f}%" if total else "–"


def mark(share: float, target: Target) -> str:
    """ "under 40%" or "over 75%" when share (0-100) is outside target, else ""."""

    if not target:
        return ""
    low, high = target
    if share < low:
        return f"under {low}%"
    if share > high:
        return f"over {high}%"
    return ""


def target_text(target: Target) -> str:
    return f"{target[0]}–{target[1]}%" if target else ""


def build_report(lives: list[Facts], settings: dict[str, object]) -> tuple[list[str], list[str]]:
    """The report as Markdown lines, and the warnings on their own."""

    n = len(lives)
    out = [f"# Balance report: {n} lives\n"]
    for key, value in settings.items():
        out.append(f"- **{key}:** {value}")
    out.append("")
    warnings = []
    highlights = []

    highlights.append("## How often things happen (share of lives)\n")
    highlights.append(
        "Targets are guesses at what feels right (`playtester/balance.py` `HIGHLIGHTS`).\n"
    )
    for heading, rows in HIGHLIGHTS:
        highlights.append(f"### {heading}\n")
        highlights.append("| What | Lives | Target | |")
        highlights.append("|---|---|---|---|")
        for label, test, target in rows:
            count = sum(bool(test(f)) for f in lives)
            share = count / n * 100
            note = mark(share, target)
            if note:
                warnings.append(f"{label}: {share:.1f}% ({note})")
            flag = f"{EMOJI.BALANCE_WARNING} {note}" if note else ("ok" if target else "")
            highlights.append(f"| {label} | {pct(count, n)} | {target_text(target)} | {flag} |")
        highlights.append("")

    if warnings:
        out.append("## Outside the targets\n")
        out.extend(f"- {warning}" for warning in warnings)
        out.append("")
    out.extend(highlights)

    # Per-life numbers
    out.append("## Per life\n")
    out.append("| What | Average | Median | p10 | p90 | Max |")
    out.append("|---|---|---|---|---|---|")
    for label, read in PER_LIFE:
        values = sorted(read(f) for f in lives)
        out.append(
            f"| {label} | {statistics.mean(values):.1f} | {statistics.median(values)} "
            f"| {values[n // 10]} | {values[n * 9 // 10]} | {values[-1]} |"
        )
    scores = sorted(f["score"] for f in lives if f["score"] is not None)
    if scores:
        out.append(
            f"| Life score | {statistics.mean(scores):.0f} | {statistics.median(scores)} "
            f"| {scores[len(scores) // 10]} | {scores[len(scores) * 9 // 10]} | {scores[-1]} |"
        )
    out.append("")

    # Deaths
    out.append("## How lives ended\n")
    causes = collections.Counter(f["cause"] for f in lives)
    out.append("| Cause | Lives |")
    out.append("|---|---|")
    for cause, count in causes.most_common():
        out.append(f"| {cause} | {pct(count, n)} |")
    out.append("")

    # Forms and places
    all_days = sum(f["days"] for f in lives)
    out.append("## Forms and places (share of lives, share of all days)\n")
    out.append("| Form or place | Lives | Days |")
    out.append("|---|---|---|")
    for form in engine.FORMS:
        lives_with = sum(form in f["forms"] for f in lives)
        days = sum(f["form_days"][form] for f in lives)
        out.append(
            f"| {engine.FORMS[form]['name']} | {pct(lives_with, n)} | {pct(days, all_days)} |"
        )
    for pid, place in engine.PLACES.items():
        lives_with = n if pid == engine.HOME else sum(pid in f["places"] for f in lives)
        days = sum(f["place_days"][pid] for f in lives)
        out.append(f"| {place['name']} | {pct(lives_with, n)} | {pct(days, all_days)} |")
    out.append("")

    # Outcomes
    outcomes: collections.Counter[str] = collections.Counter()
    for f in lives:
        outcomes.update(f["outcomes"])
    rolled = sum(outcomes.values())
    out.append("## Roll outcomes (share of rolled days)\n")
    out.append(", ".join(f"{name} {pct(count, rolled)}" for name, count in outcomes.most_common()))
    out.append("")

    # Wishes
    wishes: collections.Counter[str] = collections.Counter()
    for f in lives:
        wishes.update(f["wishes"])
    if wishes:
        out.append("## Wants and fears (average per life)\n")
        out.append(", ".join(f"{name} {count / n:.1f}" for name, count in sorted(wishes.items())))
        out.append("")

    # Categories
    out.append("## Event categories\n")
    out.append("| Category | Share of days | Lives that saw it |")
    out.append("|---|---|---|")
    categories: collections.Counter[str] = collections.Counter()
    for f in lives:
        categories.update(f["categories"])
    for category, count in categories.most_common():
        seen = sum(category in f["categories"] for f in lives)
        out.append(f"| {category} | {pct(count, all_days)} | {pct(seen, n)} |")
    out.append("")

    # Crossovers and reactions
    out.append("## Crossovers (share of lives where one was ever active)\n")
    out.append("| Crossover | Lives |")
    out.append("|---|---|")
    for crossover_id in engine.CROSSOVERS:
        count = sum(crossover_id in f["crossovers"] for f in lives)
        out.append(f"| {crossover_id} | {pct(count, n)} |")
    out.append("")
    out.append("## Reaction cards (share of lives that had one)\n")
    out.append("| Card | Lives |")
    out.append("|---|---|")
    for trigger in engine.REACTION_TRIGGERS:
        for event_id in engine.crossovers.REACTIONS[trigger]:
            count = sum(bool(f["reactions"][event_id]) for f in lives)
            out.append(f"| {event_id} ({trigger}) | {pct(count, n)} |")
    out.append("")

    # Events: most common and never seen
    events: collections.Counter[str] = collections.Counter()
    for f in lives:
        events.update(f["events"])
    out.append("## Most common events (share of days)\n")
    for event_id, count in events.most_common(20):
        out.append(f"- {event_id}: {pct(count, all_days)}")
    out.append("")
    drawable = [
        e["id"] for e in EVENTS if not (e.get("shop") or e.get("activity") or e.get("home"))
    ]
    never = sorted(event_id for event_id in drawable if not events[event_id])
    out.append(f"## Cards that never came up ({len(never)} of {len(drawable)})\n")
    out.append(", ".join(never) if never else "Every card came up at least once.")
    out.append("")

    # Flags
    out.extend(flag_tables(lives))

    # Achievements
    out.append("## Achievements (share of lives)\n")
    out.append("| Achievement | Lives |")
    out.append("|---|---|")
    for achievement in engine.ACHIEVEMENTS:
        count = sum(achievement["id"] in f["achievements"] for f in lives)
        out.append(f"| {achievement['name']} | {pct(count, n)} |")
    out.append("")

    return out, warnings


def flag_tables(lives: list[Facts]) -> list[str]:
    """
    The share of lives that ever had each flag, one table per concept as in
    docs/flags/. Flags no life had are listed too, at 0%.
    """

    # Imported here: it's only needed once the lives have been played, and
    # importing writer_tools makes later processes lenient about stories.
    from writer_tools.analysis import FlagUse, flag_index, game_cards
    from writer_tools.flags_doc import concept_of, meanings, title_of

    n = len(lives)
    held: collections.Counter[str] = collections.Counter()
    for f in lives:
        held.update(f["flags"])

    index = flag_index(game_cards())
    groups: dict[str, list[str]] = collections.defaultdict(list)
    for flag in set(index) | set(meanings()) | set(held):
        # "item_any", "mut_random"... are instructions to the game, not flags.
        if not flag.endswith("_any") and flag != "mut_random":
            groups[concept_of(flag, index.get(flag, FlagUse()))[0]].append(flag)

    total = sum(len(flags) for flags in groups.values())
    never = sum(not held[flag] for flags in groups.values() for flag in flags)
    out = [
        "## Every flag (share of lives that ever had it)\n",
        f"{total} flags; {never} of them in no life.\n",
    ]
    for group, flags in sorted(groups.items()):
        out.append(f"### {title_of(group)}\n")
        out.append("| Flag | Lives |")
        out.append("|---|---|")
        for flag in sorted(flags, key=lambda flag: (-held[flag], flag)):
            out.append(f"| {flag} | {pct(held[flag], n)} |")
        out.append("")
    return out


# -----------------------------------
# RUNNING IT
# -----------------------------------


def show_progress(number: int, count: int) -> None:
    """Lives done so far: on one line in a terminal, every 10% in a file."""

    if sys.stdout.isatty():
        print(f"\r  {number}/{count} lives", end="", flush=True)
    elif number % max(1, count // 10) == 0 or number == count:
        print(f"  {number}/{count} lives", flush=True)


def balance_report(
    count: int, max_days: int, policy: str, seed: int, jobs: int | None, log_path: Path | None
) -> None:
    """Play count lives over jobs processes and write the balance report."""

    jobs = max(1, min(jobs or os.cpu_count() or 1, count))
    print(
        f"Balance report: {count} lives ({policy} choices, up to {max_days} days, "
        f"seed {seed}, {jobs} processes)"
    )

    work = [(seed + i, max_days, policy) for i in range(count)]
    started = time.monotonic()
    lives = []
    today = engine.dates.TODAY

    if jobs == 1:
        setup_worker(session.VOTERS, today)
        for number, job in enumerate(work, 1):
            lives.append(play_life(job))
            show_progress(number, count)
    else:
        context = multiprocessing.get_context("spawn")
        with context.Pool(jobs, setup_worker, (session.VOTERS, today)) as pool:
            for number, facts in enumerate(pool.imap(play_life, work), 1):
                lives.append(facts)
                show_progress(number, count)
    print(f"  Done in {time.monotonic() - started:.0f}s")

    settings = {
        "Date": f"{datetime.now():%Y-%m-%d %H:%M}",
        "Code": runlog.code_version(),
        "Seeds": f"{seed} to {seed + count - 1} (one per life)",
        "Policy": policy + (f", {session.VOTERS} simulated voters" if session.VOTERS else ""),
        "Max days per life": max_days,
        "Game date": today.isoformat() if isinstance(today, date) else today,
        "Ageing": engine.ageing_text(),
        "Replay one life": f"`{replay_command(seed, policy, max_days)}` (change the seed)",
    }
    lines, warnings = build_report(lives, settings)

    print("\nOutside the targets:" if warnings else "\nEverything is inside its target.")
    for warning in warnings:
        print(f"  {warning}")

    if log_path:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"\n  Report: {log_path}")
    else:
        print("\n" + "\n".join(lines))
