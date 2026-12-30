"""
What the tester prints about the game: the character, the draw, the
list of events, the hall and the story.
"""

import collections

import database
import engine
from engine import EMOJI
from engine.types import Character
from events import EVENTS

from .output import (
    bar,
    bold,
    coloured_signed,
    describe_conditions,
    dim,
    green,
    heading,
    red,
    signed,
    yellow,
)


def show_stats(character: Character) -> None:
    status = (
        f"{engine.life_name(character)}  |  "
        f"Day {character['day']}  |  Age {character['age']} "
        f"({engine.stage_name(character['age'])}, "
        f"day {character['year_day'] + 1} of "
        f"{engine.days_per_year(character['age'])} this year)"
    )
    if not character["alive"]:
        status += "  |  DECEASED"
    heading(status)

    for stat in engine.shown_stats(character, engine.BOUNDED_STATS):
        value = engine.stat_value(character, stat)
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
        elif stat == "fitness" and value >= engine.FITNESS_TO_BE_FIT:
            note = green("  in great shape: +1 to health rolls, heals faster")
        elif stat == "fitness" and value <= engine.FITNESS_TO_BE_UNFIT:
            note = red("  out of shape: -1 to health rolls")
        print(f"  {stat:<13}{value:>4}  {bar(value, stat)}{note}")

    living, rent = engine.HOUSING.get(character["living"], ("?", 0))
    net = character["income"] - rent
    money_note = dim(f"  (roll score {signed(engine.money_score(character['money']))})")
    print(f"  {'money':<13}{character['money']:>4}{money_note}")
    print(f"  {'living':<13}{living} ({character['living']})")
    print(f"  {'family':<13}{engine.family_text(character) or 'single'}")
    print(f"  {'personality':<13}{engine.personality_text(character)}")
    if engine.partner_text(character):
        print(f"  {'partner':<13}{engine.partner_text(character)}")
    if engine.momentum_text(character):
        print(f"  {'momentum':<13}{engine.momentum_text(character)}")
    if engine.depression_text(character):
        print(f"  {'mood':<13}{engine.depression_text(character)}")
    items = [t["name"] for f, t in engine.traits_of(character) if f.startswith("item_")]
    if items:
        print(f"  {'items':<13}{', '.join(items)}")
    if engine.reputation_text():
        print(f"  {'standing':<13}{engine.reputation_text()}")
    if character["tokens"]:
        print(f"  {'tokens':<13}{character['tokens']} (veto an event or reroll a failure)")
    for line in engine.spells_text(character):
        print(f"  {'spell':<13}{line}")
    risk = engine.meltdown_risk_text(character)
    if risk:
        print(red(f"  {'meltdown':<13}{risk}"))
    wanted = engine.wanted_text(character)
    if wanted:
        print(red(f"  {'wanted':<13}{wanted}"))
    disasters = engine.disasters_text(character)
    if disasters:
        print(red(f"  {'disasters':<13}{disasters}"))
    investments = engine.investments_text()
    if investments:
        print(f"  {'invested':<13}{investments}")
    for line in engine.cast_text().splitlines():
        print(f"  {'cast':<13}{line}")
    experiences = engine.experiences_text()
    if experiences:
        print(f"  {'experiences':<13}{experiences}")
    for kind, _, wish, days in engine.current_wishes(character):
        left = f" ({days}d left)" if kind == "want" else ""
        print(f"  {kind:<13}{wish['text']}{left}")
    season = engine.current_season()
    omen = engine.omen_for(character)
    print(
        dim(
            f"  date {engine.today()}"
            + (f"   season: {season['name']}" if season else "")
            + (
                f"   omen today: {omen['name']} ({signed(omen['modifier'])} to every roll)"
                if omen
                else ""
            )
        )
    )
    print(
        f"  {'income':<13}{character['income']}/day   rent {rent}/day"
        f"   net {coloured_signed(net, 'money')}/day"
    )
    form = engine.form_of(character)
    print(
        f"  {'form':<13}{form['emoji']} {form['name']}"
        + (
            f"  ({form['description']}, for {engine.days_in_form(character)} days)"
            if character["form"] != "human"
            else ""
        )
    )
    print(
        dim(
            f"  max health at this age: "
            f"{engine.max_health(character['age'], character['form'], len(engine.injuries_of(character)))}"
            f"   old-age death chance: "
            f"{engine.old_age_death_chance(character['age'], character['form']) * engine.old_age_factor(character) * 100:.1f}%/day"
            f"   health scare chance: {engine.health_scare_chance(character) * 100:.0f}%/night"
        )
    )
    moods = engine.moodlets_of(character)
    if moods:
        print(
            f"  {'moods':<13}"
            + ", ".join(f"{m['emoji']} {m['name']} ({days}d)" for _, m, days in moods)
        )
    flags = [f for f in character["flags"] if not engine.is_mood(f)]
    if flags:
        names = [engine.TRAITS[f]["name"] + " (trait)" if f in engine.TRAITS else f for f in flags]
        print(f"  {'flags':<13}{', '.join(names)}")
    unlocked = database.get_unlocked()
    print(
        f"  {'achievements':<13}{len(unlocked)} of {len(engine.ACHIEVEMENTS)}"
        + (
            ": "
            + ", ".join(
                engine.ACHIEVEMENTS_BY_ID[a]["name"]
                for a in unlocked
                if a in engine.ACHIEVEMENTS_BY_ID
            )
            if unlocked
            else ""
        )
    )
    print(
        f"  {'vote streak':<13}{character['vote_streak']} day(s)"
        f" (+{engine.STREAK_BONUS} to rolls from {engine.STREAK_DAYS_TO_GET_BONUS})"
    )
    scheduled = database.get_scheduled()
    if scheduled:
        print(
            f"  {'follow-ups':<13}"
            + ", ".join(f"{event_id} on day {day}" for event_id, day in scheduled)
        )


def show_event_draw(character: Character) -> None:
    happened = engine.past_event_ids()
    recent = engine.recent_event_titles()
    eligible, rule = engine.eligible_events(character, happened, recent, database.get_scheduled())
    state = engine.draw_state(character)
    weights = {e["id"]: engine.event_weight(e, character, state) for e in eligible}
    total_weight = sum(weights.values())

    heading("Event draw")
    print(
        f"  Rule used: {bold(rule)}   "
        f"Eligible: {len(eligible)} of {len(EVENTS)}   "
        f"Total weight: {total_weight:g}"
    )
    if recent:
        print(dim(f"  Blocked as recent: {', '.join(sorted(recent))}"))
    if happened:
        print(dim(f"  Events already happened: {', '.join(sorted(happened))}"))
    print()

    ordered = sorted(eligible, key=lambda e: -weights[e["id"]])
    for event in ordered:
        weight = weights[event["id"]]
        chance = weight / total_weight * 100
        tags = []
        if event.get("conditions"):
            tags.append("state:" + describe_conditions(event["conditions"]))
        if event.get("once"):
            tags.append("once")
        print(
            f"  {chance:5.1f}%  w={weight:<4g} {event['id']:<32}"
            f"{dim(event['category'])} {yellow(' '.join(tags))}"
        )


def show_event_list(character: Character) -> None:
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


def show_achievements(character: Character) -> None:
    """Like /achievements: what this life has earned and what's closest."""

    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a]
        for a in database.get_unlocked()
        if a in engine.ACHIEVEMENTS_BY_ID
    ]
    heading(f"Achievements ({len(unlocked)} of {len(engine.ACHIEVEMENTS)})")
    print("  Earned: " + (", ".join(a["name"] for a in unlocked) or "none yet"))

    for achievement in engine.achievement_progress(character):
        line = f"  {achievement['name']}: {achievement['description']}"
        if "goal" in achievement:
            line += f" ({max(0, achievement['now'])}/{achievement['goal']})"
        if achievement.get("hint"):
            line += dim(f"  hint: {achievement['hint']}")
        print(line)


def show_hall() -> None:
    heading("Hall of past lives (best first)")
    lives = database.get_lives(order="score", limit=10)
    if not lives:
        print(dim("  No life has ended yet."))
    for life in lives:
        names = ", ".join(
            engine.ACHIEVEMENTS_BY_ID[a]["name"]
            for a in life["achievements"]
            if a in engine.ACHIEVEMENTS_BY_ID
        )
        print(f"  #{life['id']:<3} {life['score']:>5} pts  age {life['age']:<3} {life['cause']}")
        if life.get("personality"):
            print(dim(f"        {life['personality']}"))
        if names:
            print(dim(f"        {names}"))

    collection = engine.death_collection()

    if collection:
        known, total, one_offs = engine.collection_count()
        heading(f"Death collection: {known} of {total} found, {one_offs} one-off disaster(s)")
        for cause, found in collection.items():
            times = f" x{found['times']}" if found["times"] > 1 else ""
            source = found["source"] or "one-off"
            print(f"  {cause}{times}" + dim(f"  ({source}, life #{found['first_life']})"))


def show_history() -> None:
    heading("History (most recent first)")
    rows = database.get_history()
    if not rows:
        print(dim("  Nothing yet."))
    for row in rows:
        print(
            f"  Day {row['day']:>3}  {row['event_title']:<34} "
            f"{row['chosen_option']:<30} d{row['dice']:<3} {row['outcome']}"
        )


def show_gallery() -> None:
    """Like /gallery: everyone who has appeared in this life."""

    heading("Gallery: who has appeared in this life")
    seen = engine.gallery()

    if not seen:
        print(dim("  Nobody yet."))

    pictures = database.get_pictures()

    for person in seen:
        picture = dim("  (has a picture)") if person["portrait"] in pictures else ""
        print(
            f"  {person['emoji']} {person['name']}, {person['title']}: "
            f"since day {person['first_day']}, seen x{person['times']}{picture}"
        )


def show_case() -> None:
    """Like /casefile: everything there is to work out."""

    heading(f"{EMOJI.CASE_FILE} The case file")
    character = database.get_character()
    text = "\n\n".join(engine.case_files(character))

    for line in (text or "There's nothing to work out at the moment.").splitlines():
        print(f"  {line.replace('*', '')}")


def show_recap() -> None:
    """The recap of the whole life so far, as the weekly post shows it."""

    data = engine.recap(0)
    heading("Recap of this life so far")

    if not data:
        print(dim("  No day has been played yet."))
        return

    print(
        f"  Days {data['first_day']}-{data['last_day']}: "
        f"{data['decisions']} decisions, {data['successes']} went well"
    )

    for stat, (first, last, spark) in data["stats"].items():
        print(f"  {stat:<13}{first:>5} -> {last:<5} {spark}")

    for label, row in (("best", data["best"]), ("worst", data["worst"])):
        if row:
            print(
                f"  {label:<13}Day {row['day']}: {row['event_title']}, "
                f"{row['outcome'].lower()} ({row['chosen_option']})"
            )

    if data["achievements"]:
        print(f"  {'achievements':<13}{', '.join(data['achievements'])}")
