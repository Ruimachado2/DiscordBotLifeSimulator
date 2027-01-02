"""
An event card with its options and odds, and the report of how the
day went.
"""

from typing import cast

import engine
from engine import EMOJI
from engine.types import Character, DayReport, Event, Option, Row

from .output import (
    bold,
    coloured_signed,
    cyan,
    describe_changes,
    describe_checks,
    describe_conditions,
    dim,
    green,
    heading,
    red,
    signed,
    wrap,
    yellow,
)


def show_event(event: Event, character: Character) -> list[Option]:
    """Print the event card with every option's odds and details, and return the options."""

    event = engine.personalise_event(event, character)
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
        meta.append(
            f"followup: {event['followup']['event']} in {event['followup']['in_days']} days"
        )
    if event.get("followup_only"):
        meta.append("follow-up only")
    print(dim("  " + "  |  ".join(meta)))
    print()
    wrap(event["description"])
    because = engine.because_text(engine.event_cause(event, character))
    if because:
        print(cyan(f"\n  This links to your past: {because.replace('*', '')}"))
    if omen:
        print(
            yellow(
                f"\n  Omen: {omen['name']} ({omen['text']}) "
                f"{signed(omen['modifier'])} to every roll today"
            )
        )

    options = engine.available_options(event, character)
    print()
    for index, option in enumerate(options):
        if option.get("veto"):
            print(
                bold(f"  {chr(65 + index)}. {option['label']}")
                + cyan(f"   spends a token ({character['tokens']} left), draws a new event")
            )
            continue
        if option.get("fate"):
            print(
                bold(f"  {chr(65 + index)}. {option['label']}")
                + cyan(f"   a random option above, +{engine.FATE_BONUS} to the roll")
            )
            continue
        mods = engine.roll_modifiers(option, character)
        total = engine.option_modifier(option, character, engine.omen_modifiers(omen))
        name, bonus, reward_scale = engine.difficulty_of(option)
        letter = chr(65 + index)

        extras = ""
        if bonus:
            extras += cyan(f"   {name.lower()} ({signed(bonus)}, rewards x{reward_scale:g})")
        cost = engine.money_cost(option, character)
        if cost:
            extras += yellow(f"   costs {cost}")
        if option.get("deadly"):
            extras += red("   DEADLY on a natural 1")

        print(
            bold(f"  {letter}. {option['label']}")
            + (
                f"   ({engine.TRUTH_DECIDES}) "
                if "answer" in option
                else f"   {engine.success_chance(total)}% "
            )
            + f"(modifier {coloured_signed(total)}){extras}"
        )
        if option.get("description"):
            print(dim(f"     {option['description']}"))

        effects = engine.resolve_effects(option["effects"], character)
        rewards = {s: v for s, v in effects.items() if engine.is_good(s, v)}
        costs = {s: v for s, v in effects.items() if not engine.is_good(s, v)}
        detail = [f"rewards: {describe_changes(rewards)}"]
        if costs:
            detail.append(f"always: {describe_changes(costs)}")
        if option.get("failure_effects"):
            detail.append(
                "on failure: "
                + describe_changes(engine.resolve_effects(option["failure_effects"], character))
            )
        print("     " + "  |  ".join(detail))

        detail = []
        if option.get("checks"):
            detail.append(f"checks: {describe_checks(option['checks'])}")
        if option.get("conditions"):
            detail.append(f"needs: {describe_conditions(option['conditions'])}")
        if option.get("conduct"):
            detail.append(f"conduct: {option['conduct']}")

        if option.get("choice_sets"):
            detail.append(f"always sets: {option['choice_sets']}")
        if option.get("sets"):
            detail.append(f"success sets: {option['sets']}")
        if option.get("failure_sets"):
            detail.append(f"failure sets: {option['failure_sets']}")
        if option.get("mild_success_sets"):
            detail.append(f"mild success sets: {option['mild_success_sets']}")
        if option.get("high_failure_sets"):
            detail.append(f"plain failure sets: {option['high_failure_sets']}")
        if option.get("standing"):
            detail.append(f"standing: {option['standing']}")
        for key in ("followup", "failure_followup"):
            if option.get(key):
                detail.append(f"{key}: {option[key]['event']} in {option[key]['in_days']} days")
        if mods:
            parts = ", ".join(f"{r} {signed(a)}" for r, a in mods)
            capped = " (capped)" if total - bonus != sum(a for _, a in mods) else ""
            detail.append(f"modifier from: {parts}{capped}")
        if detail:
            print(dim("     " + "  |  ".join(detail)))

    locked = [o for o in event["options"] if o not in options]
    for option in locked:
        reasons = engine.option_blockers(option, character)
        print(red(f"  [locked] {option['label']}: {', '.join(reasons)}"))

    return options


def show_report(report: DayReport, votes_text: str | None = None) -> None:
    """Print how the day went, with every modifier, change and note."""

    before = report["character_before"]
    after = report["character_after"]
    result = report["result"]

    if report["vetoed"]:
        heading("Vetoed")
        print(
            cyan(
                f"  The community spent a token to skip "
                f"{report['event']['title']}. ({after['tokens']} left)"
            )
        )
        return

    if result:
        option = report["option"]
        assert option is not None  # a result always has its option
        heading("Result")
        if report["fate"]:
            print(f"  Chosen: {bold('Let fate decide')} -> fate picked {bold(option['label'])}")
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

        if report["stakes"] != 1:
            print(cyan(f"  High stakes: everything counted x{report['stakes']:g}"))

        if report["lucky"]:
            print(
                cyan(
                    f"  Lucky token: rolled {report['lucky'][0]}, "
                    f"rerolled {report['lucky'][1]} (better one counts)"
                )
            )
        print(
            f"  Dice:   {bold(roll)} {signed(result['modifier'])} = "
            f"{bold(result['total'])}{clamp_note}{natural}"
        )

        colour = (
            green
            if result["level"] >= engine.HIGH_SUCCESS
            else (yellow if result["level"] == engine.MILD_SUCCESS else red)
        )
        source = "failure_effects" if result["uses_failure_effects"] else "rewards"
        print(
            f"  Outcome: {colour(bold(result['outcome']))} "
            f"(level {result['level']}, {source} x{result['multiplier']:g})"
        )

        decided = engine.deciding_text(report)
        if decided:
            print(f"  Decided by: {decided.replace('*', '')}")

        print()
        wrap(result["narrative"])

        print()
        print(f"  Always applied: {describe_changes(result['costs'])}")
        print(f"  From the roll:  {describe_changes(result['roll_changes'])}")
        if result["sets"]:
            print(f"  Sets:           {result['sets']}")
        if report["flag_changes"]:
            print(f"  Flags:          {', '.join(report['flag_changes'])}")
        for line in engine.rep_change_text(report["rep_changes"]):
            print(cyan(f"  Standing:       {line}"))
        for combo in report["combos"]:
            print(cyan(f"  Moods fused:    {engine.combo_text(combo).replace('**', '')}"))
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

    for change in report["cast_changes"]:
        print(cyan("  " + engine.cast_change_text(*change)))
    for experience in report["experience_changes"]:
        print(cyan("  " + engine.experience_change_text(experience)))
    for wish_change in report["wish_changes"]:
        print(cyan("  " + engine.wish_line(wish_change).replace("*", "")))
    for flag in report["moods_ended"]:
        print(dim(f"  {engine.MOODLETS[flag]['name']} wore off"))
    for line in report["sponsors"]:
        print(cyan("  " + line))
    for name in report["backfires"]:
        print(
            yellow(
                f"  {EMOJI.CURSE_BACKFIRE} The natural 20 broke {name}'s curse: it backfired on them"
            )
        )
    for flag in report["spells_ended"]:
        print(dim(f"  {engine.SPELLS[flag]['name']} wore off"))

    print()
    print("  Day summary")
    for stat in (*engine.STATS, "income"):
        old, new = engine.stat_value(before, stat), engine.stat_value(after, stat)
        if new != old:
            print(f"    {stat:<13} {old:>4} -> {new:<4} ({coloured_signed(new - old, stat)})")
    for field in ("living", "partner", "lovers", "children", "pets", "form"):
        was, now = cast(Row, before)[field], cast(Row, after)[field]
        if now != was:
            print(f"    {field:<13} {was} -> {now}")

    if report["birthday"]:
        print(green(f"\n  Birthday! The character is now {after['age']}."))
        if engine.stage_of(after["age"]) != engine.stage_of(before["age"]):
            print(green(f"  New life stage: {engine.stage_name(after['age'])}"))

    if report["voter_count"] is not None:
        print(
            dim(f"\n  Voters: {report['voter_count']}   turnout streak: {report['streak']} day(s)")
        )
    if report["token_earned"]:
        print(green(f"  Token earned! Now {after['tokens']}."))

    for line in life_change_lines(report):
        print(cyan(f"  {line}"))

    for achievement in report["achievements"]:
        print(
            green(f"\n  Achievement unlocked: {achievement['name']} ({achievement['description']})")
        )

    if report["died"]:
        life = report["life"]
        assert life is not None  # a death always records the life
        heirloom = engine.TRAITS[life["heirloom"]]["name"]
        heading("GAME OVER")
        print(red(bold(f"  {report['cause']}.")))
        print(f"  Died at age {after['age']} on day {after['day']}.")
        note = engine.death_note(report["cause"], life["life"])
        if note:
            print(f"  {note}")
        print(f"  Life score: {bold(life['score'])}   achievements: {len(life['achievements'])}")
        print(f"  Next character inherits: {heirloom} and {life['inheritance']} money")
        print("  Epitaph choices: " + " / ".join(f'"{text}"' for text in report["epitaphs"] or []))
        print(dim("  Type 'new' to start a new life."))


def life_change_lines(report: DayReport) -> list[str]:
    """Places, momentum, depression, personality and a new partner, as plain lines."""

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
    momentum = engine.momentum_change_text(report.get("momentum"))

    if momentum:
        lines.append(momentum)

    mood = engine.depression_change_text(report.get("depression"))

    if mood:
        lines.append(mood)

    for scale, old, new in report.get("personality_changes", []):
        lines.append(f"Personality: {engine.growth_text(scale, old, new)}")

    if report.get("new_partner"):
        lines.append(f"Meet {report['new_partner']}")

    return lines
