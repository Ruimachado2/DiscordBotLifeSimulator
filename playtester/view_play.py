"""
--play: the day as players see it on Discord. The status, the poll and
the results, with no ids, weights, flags or other testing details.
"""

from typing import cast

import engine
from engine import EMOJI
from engine.types import Changes, Character, DayReport, Event, MenuReport, Modifier, Option

from .output import bar, bold, cyan, dim, green, heading, red, signed, wrap, yellow


def changes_text(changes: Changes) -> str:
    """Stat changes in plain words: "happiness +5, money -10"."""

    return ", ".join(f"{stat} {signed(amount)}" for stat, amount in changes.items())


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
        print(f"  {form['emoji']} {bold(form['name'])}: {form['description']}")

    for stat in engine.shown_stats(character, engine.BOUNDED_STATS):
        value = engine.stat_value(character, stat)
        print(f"  {stat:<13}{value:>4}  {bar(value)}")

    living, rent = engine.HOUSING.get(character["living"], (character["living"], 0))
    print(f"  {'money':<13}{character['money']:>4}")
    print(f"  {'home':<13}{living}, income {character['income']}/day, rent {rent}/day")
    print(f"  {'personality':<13}{engine.personality_text(character)}")

    lines = [
        ("family", engine.family_text(character)),
        ("partner", engine.partner_text(character)),
        ("momentum", engine.momentum_text(character)),
        ("mood", engine.depression_text(character)),
        ("standing", engine.reputation_text()),
    ]

    for label, text in lines:
        if text:
            print(f"  {label:<13}{text}")

    if character["tokens"]:
        print(f"  {'tokens':<13}{character['tokens']} community token(s)")

    for flag, trait in engine.traits_of(character):
        if not engine.is_mood(flag) and flag not in engine.SPELLS:
            print(f"  {'trait':<13}{trait['name']}: {trait['description']}")

    for line in engine.spells_text(character):
        print(f"  {'spell':<13}{line}")

    moods = engine.moodlets_of(character)

    if moods:
        print(
            f"  {'moods':<13}"
            + ", ".join(f"{m['emoji']} {m['name']} ({days}d)" for _, m, days in moods)
        )

    for line in engine.cast_text().splitlines():
        print(f"  {'cast':<13}{line}")

    experiences = engine.experiences_text()

    if experiences:
        print(f"  {'experiences':<13}{experiences}")


def modifier_breakdown(
    option: Option, character: Character, extra: list[Modifier], total: int
) -> str:
    """How an option's roll modifier adds up: each reason, the cap, the difficulty."""

    parts = engine.roll_modifiers(option, character) + extra
    bonus = engine.difficulty_of(option)[1]
    sections = [f"{reason} {signed(amount)}" for reason, amount in parts]

    if bonus:
        sections.append(f"{engine.difficulty_of(option)[0].lower()} {signed(bonus)}")

    if not sections:
        return "roll: no modifiers (+0)"

    capped = engine.total_modifier(parts) != sum(amount for _, amount in parts)
    note = f" (capped at ±{engine.MAX_MODIFIER} before difficulty)" if capped else ""

    return f"roll: {', '.join(sections)} = {signed(total)}{note}"


def show_poll(event: Event, character: Character) -> list[Option]:
    """The day's poll, as the Discord poll shows it. Returns the options."""

    event = engine.personalise_event(event, character)
    omen = engine.omen_for(character)

    heading(f"{EMOJI.EVENT} {event['title']}")
    wrap(event["description"])

    if omen:
        print(
            yellow(
                f"\n  {omen['emoji']} Omen: {omen['name']}. {omen['text']} "
                f"Every roll today: {signed(omen['modifier'])}"
            )
        )

    because = engine.because_text(engine.event_cause(event, character))

    if because:
        print(cyan(f"\n  {EMOJI.BECAUSE} {because.replace('*', '')}"))

    risk = engine.meltdown_risk_text(character)

    if event.get("meltdown"):
        print(red(f"\n  {EMOJI.MELTDOWN} Meltdown! Stress got the better of them. No vetoes."))
    elif risk:
        print(red(f"\n  {EMOJI.STRESS_WARNING} {risk}"))

    if event.get("ambush"):
        hunter = engine.HUNTERS[event["ambush"]]
        print(
            red(
                f"\n  {EMOJI.AMBUSH} Ambush! {hunter['emoji']} {hunter['name']} caught up with them."
            )
        )

    wishes = engine.wishes_text(character)

    if wishes:
        print()
        for line in wishes.replace("*", "").splitlines():
            print(cyan(f"  {line}"))

    ambition = engine.ambition_text(character)

    if ambition:
        print()
        for line in ambition.replace("*", "").splitlines():
            print(cyan(f"  {line}"))

    case_file = engine.poll_case_file(event, character)

    if case_file:
        print()
        for line in case_file.replace("*", "").splitlines():
            print(cyan(f"  {line}"))

    wager = engine.wager_text(character) if event["category"] != "wager" else None

    if wager:
        print(cyan(f"\n  {EMOJI.WAGER} {wager.replace('*', '')}"))

    options = engine.available_options(event, character)
    print()

    for index, option in enumerate(options):
        letter = chr(65 + index)

        if option.get("veto") or option.get("fate"):
            emoji = EMOJI.VETO if option.get("veto") else EMOJI.ROLL
            print(bold(f"  {letter}. {emoji} {option['label']}"))
            print(dim(f"     {option['description']}"))
            continue

        if "answer" in option:
            print(bold(f"  {letter}. {option['label']}"))
            print(dim(f"     {option['description']}"))
            print(cyan(f"     {EMOJI.CASE_FILE} {engine.TRUTH_DECIDES}"))
            continue

        omen_mods = engine.omen_modifiers(omen)
        modifier = engine.option_modifier(option, character, omen_mods)
        difficulty = engine.difficulty_of(option)[0]
        extras = ""

        if difficulty != "Normal":
            extras += f", {difficulty.lower()}"

        cost = engine.money_cost(option, character)

        print(
            bold(f"  {letter}. {option['label']}")
            + f"   {EMOJI.ROLL} {engine.success_chance(modifier)}% (roll {signed(modifier)}{extras})"
            + (yellow(f"   {EMOJI.COST} costs {cost}") if cost else "")
            + (red(f"   {EMOJI.DEADLY} deadly on a natural 1") if option.get("deadly") else "")
        )
        print(dim(f"     {option['description']}"))

        for line in engine.option_stakes(option):
            print(cyan(f"     {line.replace('**', '')}"))

        print(dim(f"     {modifier_breakdown(option, character, omen_mods, modifier)}"))

    if event.get("no_vote"):
        print(cyan(f"\n  {EMOJI.FULL_MOON} No vote tonight: the full moon decides."))
    elif event.get("no_tokens") and character["tokens"]:
        print(cyan(f"\n  {EMOJI.COMMUNITY_TOKEN} Tokens don't work here."))
    elif character["tokens"]:
        print(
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

    print(dim(f"\n  {footer}"))

    return options


def show_results(report: DayReport, votes_text: str | None = None) -> None:
    """How the day went, as the Discord results message shows it."""

    after = report["character_after"]
    result = report["result"]

    if report["vetoed"]:
        heading(f"{EMOJI.VETO} Vetoed")
        print(cyan(f"  The community spent a token to skip {report['event']['title']}."))
        return

    if not result:
        heading("Nobody voted")
        print(yellow("  No decision was made."))
    else:
        option = report["option"]
        assert option is not None  # a result always has its option
        heading(f"{EMOJI.RESULTS} The Results Are In!")

        if report["fate"]:
            print(f"  Decision: {EMOJI.FATE} Let fate decide... fate chose {bold(option['label'])}")
        else:
            print(f"  Decision: {bold(option['label'])}")

        if votes_text:
            print(f"  Votes:    {votes_text}")

        if report["stakes"] != 1:
            print(
                cyan(f"  {EMOJI.HIGH_STAKES} High stakes: everything counted ×{report['stakes']:g}")
            )

        if report["lucky"]:
            first, second = report["lucky"]
            print(cyan(f"  {EMOJI.LUCKY} Lucky token: rolled {first}, rerolled {second}"))

        print(
            f"  Dice:     {result['roll']} {signed(result['modifier'])} = "
            f"{bold(result['total'])}/20"
        )

        colour = green if result["level"] >= engine.HIGH_SUCCESS else yellow
        print(f"  Outcome:  {colour(bold(result['outcome']))}")
        decided = engine.deciding_text(report)

        if decided:
            print(f"  {EMOJI.DECIDED_BY} {decided.replace('*', '')}")

        print()
        wrap(result["narrative"])
        hint = engine.memory_hint(report)

        if hint:
            print(cyan(f"\n  {EMOJI.REMEMBERED} {hint}"))

        if result["modifiers"]:
            print()
            print(f"  {EMOJI.MODIFIERS} Roll modifiers")
            for reason, amount in result["modifiers"]:
                print(f"    {reason}: {signed(amount)}")

        if result["effects"]:
            print(f"\n  {EMOJI.EFFECTS} Effects: {changes_text(result['effects'])}")

    if report["form_change"]:
        new = engine.FORMS[report["form_change"][1]]
        if report["form_change"][1] == "human":
            print(green("\n  The character is human again!"))
        else:
            print(green(f"\n  {new['emoji']} Transformation! Now a {new['name'].lower()}."))

    for line in engine.rep_change_text(report["rep_changes"]):
        print(cyan(f"  {EMOJI.STANDING} {line}"))

    for line in trait_lines(report):
        print(cyan(f"  {line}"))

    for wish_change in report["wish_changes"]:
        print(cyan(f"  {EMOJI.WISHES} " + engine.wish_line(wish_change).replace("*", "")))

    for line in life_lines(report):
        print(cyan(f"  {EMOJI.LIFE_CHANGES} {line}"))

    for name in report["backfires"]:
        print(
            yellow(
                f"  {EMOJI.CURSE_BACKFIRE} The natural 20 broke {name}'s curse: it backfired on them"
            )
        )

    for flag in report["spells_ended"]:
        print(dim(f"  {engine.SPELLS[flag]['name']} wore off"))

    if report["birthday"]:
        print(green(f"\n  {EMOJI.BIRTHDAY} Birthday! Now {after['age']}."))

    if report["token_earned"]:
        print(
            green(
                f"  {EMOJI.COMMUNITY_TOKEN} Token earned! The community now has {after['tokens']}."
            )
        )

    for achievement in report["achievements"]:
        print(green(f"\n  {EMOJI.ACHIEVEMENT} {achievement['name']}: {achievement['description']}"))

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
    print(red(bold(f"  {report['cause']}.")))
    print(f"  They lived to {after['age']}, surviving {after['day']} days of decisions.")
    ending = engine.ambition_ending(after)

    if ending:
        print(f"  {ending.replace('*', '')}")

    mystery = engine.mystery_ending(after)

    if mystery:
        print(f"  {EMOJI.CASE_FILE} {mystery.replace('*', '')}")

    story = engine.turning_points_text()

    if story:
        print(f"  {EMOJI.TURNING_POINTS} The choices that shaped this life")
        for line in story.replace("*", "").splitlines():
            print(f"    {line}")

    print(f"  {EMOJI.LIFE_SCORE} Life score: {bold(life['score'])}")

    note = engine.death_note(report["cause"], life["life"])

    if note:
        print(f"  {EMOJI.GRAVE} {note}")

    inheritance = f" and {life['inheritance']} money" if life["inheritance"] else ""
    print(f"  {EMOJI.INHERITANCE} The next character inherits the {heirloom}{inheritance}.")
    print("  Epitaph choices: " + " / ".join(f'"{text}"' for text in report["epitaphs"] or []))
    print(dim("  Type 'new' to start a new life."))
