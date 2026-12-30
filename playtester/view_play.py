"""
--play: the day as players see it on Discord. The status, the poll and
the results, with no ids, weights, flags or other testing details.
"""

from typing import cast

import engine
from engine import EMOJI
from engine.types import Changes, Character, DayReport, Event, MenuReport, Modifier, Option

from . import session
from .output import (
    bar,
    bold,
    coloured_signed,
    cyan,
    dim,
    green,
    heading,
    red,
    say,
    signed,
    wrap,
    yellow,
)

# The character sheet's labels take this many columns, so what follows lines up.
LABEL_WIDTH = 17

# An option at least this likely to work is shown in green, and one under
# the second number in red.
GOOD_CHANCE_PERCENT = 60
POOR_CHANCE_PERCENT = 35


def changes_text(changes: Changes) -> str:
    """Stat changes in plain words: "happiness +5, money -10"."""

    return ", ".join(
        f"{stat.replace('_', ' ')} {coloured_signed(amount, stat)}"
        for stat, amount in changes.items()
    )


def sheet_line(label: str, text: object) -> None:
    """A line of the character sheet, with long texts lined up after the label."""

    say(
        "  " + dim(label.replace("_", " ").capitalize().ljust(LABEL_WIDTH)) + str(text),
        LABEL_WIDTH + 2,
    )


def chance_text(chance: int) -> str:
    """An option's chance: green when it's good, red when it's poor."""

    colour = (
        green if chance >= GOOD_CHANCE_PERCENT else red if chance < POOR_CHANCE_PERCENT else yellow
    )
    return colour(bold(f"{chance}%"))


def show_status(character: Character) -> None:
    """The character sheet, much like /status."""

    status = (
        f"{engine.life_name(character)}  |  Day {character['day']}  |  "
        f"Age {character['age']} ({engine.stage_name(character['age'])})"
    )

    if not character["alive"]:
        status += "  |  DECEASED"

    heading(status)

    form = engine.form_of(character)

    if character["form"] != "human":
        say(f"  {form['emoji']} {bold(form['name'])}: {form['description']}")

    for stat in engine.shown_stats(character, engine.BOUNDED_STATS):
        value = engine.stat_value(character, stat)
        sheet_line(stat, f"{value:>3}  {bar(value, stat)}")

    living, rent = engine.HOUSING.get(character["living"], (character["living"], 0))
    sheet_line("money", f"{character['money']:>3}")
    sheet_line("home", f"{living}, income {character['income']}/day, rent {rent}/day")
    sheet_line("personality", engine.personality_text(character))

    lines = [
        ("family", engine.family_text(character)),
        ("partner", engine.partner_text(character)),
        ("momentum", engine.momentum_text(character)),
        ("mood", engine.depression_text(character)),
        ("marks", engine.marks_text()),
        ("standing", engine.reputation_text()),
    ]

    for label, text in lines:
        if text:
            sheet_line(label, text)

    if character["tokens"]:
        sheet_line("tokens", f"{character['tokens']} community token(s)")

    for flag, trait in engine.traits_of(character):
        if not engine.is_mood(flag) and flag not in engine.SPELLS:
            sheet_line("trait", f"{trait['name']}: {trait['description']}")

    for line in engine.spells_text(character):
        sheet_line("spell", line)

    moods = engine.moodlets_of(character)

    if moods:
        sheet_line(
            "moods", ", ".join(f"{m['emoji']} {m['name']} ({days}d)" for _, m, days in moods)
        )

    for line in engine.cast_text().splitlines():
        sheet_line("cast", line)

    experiences = engine.experiences_text()

    if session.SCREEN:
        # The poll leaves these to the box at the top, which can run out of room.
        for line in engine.wishes_text(character).splitlines():
            sheet_line("wishes", line.replace("*", ""))
        for line in (engine.ambition_text(character) or "").splitlines():
            sheet_line("ambition", line.replace("*", ""))

    if experiences:
        sheet_line("experiences", experiences)


def modifier_breakdown(
    option: Option, character: Character, extra: list[Modifier], total: int
) -> str:
    """How an option's roll modifier adds up: each reason, the cap, the difficulty (empty with none)."""

    parts = engine.roll_modifiers(option, character) + extra
    bonus = engine.difficulty_of(option)[1]
    sections = [f"{reason} {signed(amount)}" for reason, amount in parts]

    if bonus:
        sections.append(f"{engine.difficulty_of(option)[0].lower()} {signed(bonus)}")

    if not sections:
        return ""

    capped = engine.total_modifier(parts) != sum(amount for _, amount in parts)
    note = f" (capped at ±{engine.MAX_MODIFIER} before difficulty)" if capped else ""

    return f"roll: {', '.join(sections)} = {signed(total)}{note}"


def show_description(option: Option) -> None:
    """The line under an option's label (a few cards' options have none)."""

    if option.get("description"):
        say(dim(f"     {option['description']}"))


def show_poll(event: Event, character: Character) -> list[Option]:
    """The day's poll, as the Discord poll shows it. Returns the options."""

    event = engine.personalise_event(event, character)
    omen = engine.omen_for(character)

    heading(f"{EMOJI.EVENT} {event['title']}")
    wrap(event["description"])

    if omen:
        say(
            yellow(
                f"\n  {omen['emoji']} Omen: {omen['name']}. {omen['text']} "
                f"Every roll today: {signed(omen['modifier'])}"
            )
        )

    because = engine.because_text(engine.event_cause(event, character))

    if because:
        say(cyan(f"\n  {EMOJI.BECAUSE} {because.replace('*', '')}"))

    risk = engine.meltdown_risk_text(character)

    if event.get("meltdown"):
        say(red(f"\n  {EMOJI.MELTDOWN} Meltdown! Stress got the better of them. No vetoes."))
    elif risk:
        say(red(f"\n  {EMOJI.STRESS_WARNING} {risk}"))

    if event.get("ambush"):
        hunter = engine.HUNTERS[event["ambush"]]
        say(
            red(
                f"\n  {EMOJI.AMBUSH} Ambush! {hunter['emoji']} {hunter['name']} caught up with them."
            )
        )

    # On the split screen, these are always in view at the top.
    wishes = "" if session.SCREEN else engine.wishes_text(character)

    if wishes:
        say()
        for line in wishes.replace("*", "").splitlines():
            say(cyan(f"  {line}"))

    ambition = None if session.SCREEN else engine.ambition_text(character)

    if ambition:
        say()
        for line in ambition.replace("*", "").splitlines():
            say(cyan(f"  {line}"))

    case_file = engine.poll_case_file(event, character)

    if case_file:
        say()
        for line in case_file.replace("*", "").splitlines():
            say(cyan(f"  {line}"))

    wager = engine.wager_text(character) if event["category"] != "wager" else None

    if wager:
        say(cyan(f"\n  {EMOJI.WAGER} {wager.replace('*', '')}"))

    options = engine.available_options(event, character)
    say()

    for index, option in enumerate(options):
        letter = chr(65 + index) + "."

        if option.get("veto") or option.get("fate"):
            emoji = EMOJI.VETO if option.get("veto") else EMOJI.ROLL
            say(f"  {bold(cyan(letter))} {emoji} {bold(option['label'])}")
            show_description(option)
            continue

        if "answer" in option:
            say(f"  {bold(cyan(letter))} {bold(option['label'])}")
            show_description(option)
            say(cyan(f"     {EMOJI.CASE_FILE} {engine.TRUTH_DECIDES}"))
            continue

        omen_mods = engine.omen_modifiers(omen)
        modifier = engine.option_modifier(option, character, omen_mods)
        difficulty = engine.difficulty_of(option)[0]
        extras = ""

        if difficulty != "Normal":
            extras += f", {difficulty.lower()}"

        cost = engine.money_cost(option, character)

        say(
            f"  {bold(cyan(letter))} {bold(option['label'])}"
            f"   {EMOJI.ROLL} {chance_text(engine.success_chance(modifier))}"
            f" (roll {signed(modifier)}{extras})"
            + (yellow(f"   {EMOJI.COST} costs {cost}") if cost else "")
            + (red(f"   {EMOJI.DEADLY} deadly on a natural 1") if option.get("deadly") else ""),
            indent=5,
        )
        show_description(option)

        for line in engine.option_stakes(option):
            say(cyan(f"     {line.replace('**', '')}"))

        breakdown = modifier_breakdown(option, character, omen_mods, modifier)

        if breakdown:
            say(dim(f"     {breakdown}"))

    voice = engine.voice_line(event, character, engine.omen_modifiers(omen))

    if voice:
        say(cyan(f"\n  {EMOJI.VOICE} {voice[0]}: {voice[1]}"))

    door = engine.shut_door(event, character)

    if door:
        option, needs = door
        say(dim(f"\n  {EMOJI.SHUT_DOOR} {option['label']}: {engine.shut_door_text(needs)}"))

    if event.get("no_vote"):
        say(cyan(f"\n  {EMOJI.FULL_MOON} No vote tonight: the full moon decides."))
    elif event.get("no_tokens") and character["tokens"]:
        say(cyan(f"\n  {EMOJI.COMMUNITY_TOKEN} Tokens don't work here."))
    elif character["tokens"]:
        say(
            cyan(
                f"\n  {EMOJI.COMMUNITY_TOKEN} Community tokens: {character['tokens']} ('lucky' arms a reroll)"
            )
        )

    season = engine.current_season()
    footer = f"Day {character['day']}"

    if season:
        footer += f" • {season['emoji']} {season['name']}"

    if character["vote_streak"]:
        footer += f" • Turnout streak: {character['vote_streak']} day(s)"

    say(dim(f"\n  {footer}"))

    return options


def show_results(report: DayReport, votes_text: str | None = None) -> None:
    """How the day went, as the Discord results message shows it."""

    after = report["character_after"]
    result = report["result"]

    if report["vetoed"]:
        heading(f"{EMOJI.VETO} Vetoed")
        say(cyan(f"  The community spent a token to skip {report['event']['title']}."))
        return

    if not result:
        heading("Nobody voted")
        say(yellow("  No decision was made."))
    else:
        option = report["option"]
        assert option is not None  # a result always has its option
        heading(f"{EMOJI.RESULTS} The Results Are In!")

        if report["fate"]:
            say(f"  Decision: {EMOJI.FATE} Let fate decide... fate chose {bold(option['label'])}")
        else:
            say(f"  Decision: {bold(option['label'])}")

        if votes_text:
            say(f"  Votes:    {votes_text}")

        if report["stakes"] != 1:
            say(
                cyan(f"  {EMOJI.HIGH_STAKES} High stakes: everything counted ×{report['stakes']:g}")
            )

        if report["lucky"]:
            first, second = report["lucky"]
            say(cyan(f"  {EMOJI.LUCKY} Lucky token: rolled {first}, rerolled {second}"))

        say(
            f"  Dice:     {result['roll']} {signed(result['modifier'])} = "
            f"{bold(result['total'])}/20"
        )

        level = result["level"]
        colour = (
            green
            if level >= engine.HIGH_SUCCESS
            else red
            if level <= engine.HIGH_FAILURE
            else yellow
        )
        say(f"  Outcome:  {colour(bold(result['outcome']))}")
        decided = engine.deciding_text(report)

        if decided:
            say(f"  {EMOJI.DECIDED_BY} {decided.replace('*', '')}")

        say()
        wrap(result["narrative"])
        hint = engine.memory_hint(report)

        if hint:
            say(cyan(f"\n  {EMOJI.REMEMBERED} {hint}"))

        if result["modifiers"]:
            reasons = ", ".join(
                f"{reason} {coloured_signed(amount)}" for reason, amount in result["modifiers"]
            )
            say(f"\n  {EMOJI.MODIFIERS} Roll modifiers: {reasons}", indent=5)

        if result["effects"]:
            say(f"\n  {EMOJI.EFFECTS} Effects: {changes_text(result['effects'])}", indent=5)

    if report["form_change"]:
        new = engine.FORMS[report["form_change"][1]]
        if report["form_change"][1] == "human":
            say(green("\n  The character is human again!"))
        else:
            say(green(f"\n  {new['emoji']} Transformation! Now a {new['name'].lower()}."))

    for line in engine.rep_change_text(report["rep_changes"]):
        say(cyan(f"  {EMOJI.STANDING} {line}"))

    for line in trait_lines(report):
        say(cyan(f"  {line}"))

    for wish_change in report["wish_changes"]:
        say(cyan(f"  {EMOJI.WISHES} " + engine.wish_line(wish_change).replace("*", "")))

    for line in life_lines(report):
        say(cyan(f"  {EMOJI.LIFE_CHANGES} {line}"))

    for name in report["backfires"]:
        say(
            yellow(
                f"  {EMOJI.CURSE_BACKFIRE} The natural 20 broke {name}'s curse: it backfired on them"
            )
        )

    for flag in report["spells_ended"]:
        say(dim(f"  {engine.SPELLS[flag]['name']} wore off"))

    if report["birthday"]:
        say(green(f"\n  {EMOJI.BIRTHDAY} Birthday! Now {after['age']}."))

    if report["token_earned"]:
        say(
            green(
                f"  {EMOJI.COMMUNITY_TOKEN} Token earned! The community now has {after['tokens']}."
            )
        )

    for achievement in report["achievements"]:
        say(green(f"\n  {EMOJI.ACHIEVEMENT} {achievement['name']}: {achievement['description']}"))

    if report["died"]:
        show_death(report)


def trait_lines(report: DayReport | MenuReport) -> list[str]:
    """Traits and moods gained or lost (a day or a menu choice); other flags stay hidden."""

    lines: list[str] = []

    for change in report["flag_changes"]:
        name = change.lstrip("-")
        lost = change.startswith("-")

        if name == "depressed":
            continue

        if name in engine.TRAITS:
            trait = engine.TRAITS[name]
            verb = "Lost" if lost else "New trait"
            lines.append(f"{EMOJI.TRAIT} {verb}: {trait['name']} ({trait['description']})")
        elif name in engine.MOODLETS:
            mood = engine.MOODLETS[name]
            verb = "No longer" if lost else "Now"
            lines.append(f"{mood['emoji']} {verb} {mood['name']}")

    lines += [
        f"{EMOJI.MOOD_COMBO} {engine.combo_text(combo).replace('**', '')}"
        for combo in report["combos"]
    ]

    # A day's report lists the moods that wore off; a menu choice's has none.
    moods_ended = cast(list[str], report.get("moods_ended", []))

    for flag in moods_ended:
        mood = engine.MOODLETS[flag]
        lines.append(f"{mood['emoji']} No longer {mood['name'].lower()}")

    return lines


def life_lines(report: DayReport) -> list[str]:
    """Places, momentum, depression, personality, a new partner and the cast."""

    lines = (
        [text for text in (report.get("phoenix"), report.get("hench")) if text]
        + list(report.get("conduct_news", []))
        + list(report.get("mark_news", []))
        + list(report.get("close_shave", []))
        + list(report.get("story_news", []))
        + list(report.get("ambition_news", []))
        + list(report.get("place_news", []))
        + list(report.get("demon_news", []))
        + list(report.get("disaster_news", []))
    )

    for text in (
        engine.momentum_change_text(report.get("momentum")),
        engine.depression_change_text(report.get("depression")),
    ):
        if text:
            lines.append(text)

    for scale, old, new in report.get("personality_changes", []):
        lines.append(engine.growth_text(scale, old, new))

    if report.get("new_partner"):
        lines.append(f"Meet {report['new_partner']}")

    lines += [engine.cast_change_text(*change) for change in report["cast_changes"]]
    lines += [engine.experience_change_text(change) for change in report["experience_changes"]]

    return lines


def show_death(report: DayReport) -> None:
    """The Rest in Peace message, as posted when the character dies."""

    after = report["character_after"]
    life = report["life"]
    assert life is not None  # a death always records the life
    heirloom = engine.TRAITS[life["heirloom"]]["name"]

    heading(f"{EMOJI.GRAVE} Rest in Peace")
    say(red(bold(f"  {report['cause']}.")))
    say(f"  They lived to {after['age']}, surviving {after['day']} days of decisions.")
    ending = engine.ambition_ending(after)

    if ending:
        say(f"  {ending.replace('*', '')}")

    mystery = engine.mystery_ending(after)

    if mystery:
        say(f"  {EMOJI.CASE_FILE} {mystery.replace('*', '')}")

    story = engine.turning_points_text()

    if story:
        say(f"  {EMOJI.TURNING_POINTS} The choices that shaped this life")
        for line in story.replace("*", "").splitlines():
            say(f"    {line}")

    heading(f"{EMOJI.LIFE_STORY} The Life of {engine.life_name(after)}")

    for paragraph in report["life_story"]:
        wrap(paragraph)
        say()

    say(f"  {EMOJI.LIFE_SCORE} Life score: {bold(life['score'])}")

    note = engine.death_note(report["cause"], life["life"])

    if note:
        say(f"  {EMOJI.GRAVE} {note}")

    inheritance = f" and {life['inheritance']} money" if life["inheritance"] else ""
    say(f"  {EMOJI.INHERITANCE} The next character inherits the {heirloom}{inheritance}.")
    say("  Epitaph choices: " + " / ".join(f'"{text}"' for text in report["epitaphs"] or []))
    say(dim("  Type 'new' to start a new life."))
