"""
The three big messages: the daily poll, the results, and the death
card.
"""

import discord

import database
import engine
from engine import EMOJI, MAX_MODIFIER, available_options, format_modifier

from .text import (
    FIELD_MAX_CHARACTERS,
    achievements_text,
    add_long_field,
    describe_changes,
    fit_embed,
    life_changes_text,
    status_text,
    trait_changes_text,
)

# How many of the last events the death card lists.
FINAL_MOMENTS_SHOWN = 3


def fit_field(text):
    """
    Cut a long list of lines to what one field holds: Discord refuses the
    whole message otherwise.
    """

    if len(text) <= FIELD_MAX_CHARACTERS:
        return text

    lines = text.split("\n")
    kept = []
    length = 0

    for line in lines:
        # Room is left for the "and N more" line.
        if length + len(line) + 1 > FIELD_MAX_CHARACTERS - 30:
            break
        kept.append(line)
        length += len(line) + 1

    return "\n".join([*kept, f"…and {len(lines) - len(kept)} more."])


def make_embed(event, day, character, omen=None, ends_at=None, crazy=None):
    description = event["description"]

    if ends_at:
        stamp = int(ends_at.timestamp())
        description += (
            f"\n\n{EMOJI.VOTING_CLOSES} Find out what happens <t:{stamp}:R>"
            if event.get("no_vote")
            else f"\n\n{EMOJI.VOTING_CLOSES} Voting closes <t:{stamp}:R>"
        )

    embed = discord.Embed(
        title=f"{EMOJI.EVENT} {event['title']}",
        description=description,
        color=(discord.Color.red() if event.get("conditions") else discord.Color.blue()),
    )

    if crazy:
        # (title, text) from game.cycle.crazy_notice
        embed.add_field(name=crazy[0], value=crazy[1], inline=False)

    if omen:
        embed.add_field(
            name=(
                f"{engine.WILD_MARK} WILD OMEN: " if omen.get("wild") else f"{omen['emoji']} Omen: "
            )
            + omen["name"],
            value=f"{omen['text']} Every roll today: "
            f"**{format_modifier(omen['modifier'])}**"
            + (" (ignores the usual limit)" if omen.get("wild") else ""),
            inline=False,
        )

    because = engine.because_text(engine.event_cause(event, character))

    if because:
        embed.add_field(
            name=f"{EMOJI.BECAUSE} Because of an earlier choice", value=because, inline=False
        )

    risk = engine.meltdown_risk_text(character)

    if event.get("meltdown"):
        embed.add_field(
            name=f"{EMOJI.MELTDOWN} Meltdown!",
            value="Stress got the better of them. No vetoes: only how to get through it.",
            inline=False,
        )
    elif risk:
        embed.add_field(
            name=f"{EMOJI.STRESS_WARNING} Stress is boiling over", value=risk, inline=False
        )

    if event.get("ambush"):
        hunter = engine.HUNTERS[event["ambush"]]
        embed.add_field(
            name=f"{EMOJI.AMBUSH} Ambush! {hunter['emoji']} {hunter['name']} caught up with them",
            value="Being wanted has consequences. Every ambush survived makes the next one likelier.",
            inline=False,
        )

    wishes = engine.wishes_text(character)

    if wishes:
        embed.add_field(name=f"{EMOJI.WISHES} On their mind", value=wishes, inline=False)

    ambition = engine.ambition_text(character)

    if ambition:
        embed.add_field(
            name=f"{EMOJI.AMBITION} What this life is for", value=ambition, inline=False
        )

    case_file = engine.poll_case_file(event, character)

    if case_file:
        embed.add_field(name=f"{EMOJI.CASE_FILE} The case file", value=case_file, inline=False)

    wager = engine.wager_text(character) if event["category"] != "wager" else None

    if wager:
        embed.add_field(name=f"{EMOJI.WAGER} The bet is on", value=wager, inline=False)

    for index, option in enumerate(available_options(event, character)):
        letter = chr(65 + index)

        if option.get("veto"):
            embed.add_field(
                name=f"{letter}. {EMOJI.VETO} {option['label']}",
                value=option["description"],
                inline=False,
            )
            continue

        if option.get("fate"):
            embed.add_field(
                name=f"{letter}. {EMOJI.ROLL} {option['label']}",
                value=option["description"],
                inline=False,
            )
            continue

        # Right or wrong whatever the dice say: showing odds would mislead.
        if "answer" in option:
            embed.add_field(
                name=f"{letter}. {option['label']}",
                value="\n".join(
                    [
                        option["description"],
                        f"{EMOJI.CASE_FILE} {engine.TRUTH_DECIDES}",
                        *engine.option_stakes(option),
                    ]
                ),
                inline=False,
            )
            continue

        modifier = engine.option_modifier(option, character, engine.omen_modifiers(omen))
        difficulty = engine.difficulty_of(option)[0]
        chance = engine.success_chance(modifier)

        lines = [
            option["description"],
            f"{EMOJI.ROLL} **{chance}%** chance it works "
            f"(roll {format_modifier(modifier)}"
            + (f", {difficulty.lower()}" if difficulty != "Normal" else "")
            + ")",
        ]

        reasons = engine.main_reasons(option, character)

        if reasons:
            lines.append(f"{EMOJI.REASONS} {reasons}")

        lines += engine.option_stakes(option)
        cost = engine.money_cost(option, character)

        if cost:
            lines.append(f"{EMOJI.COST} Costs **{cost}** money")

        if option.get("deadly"):
            lines.append(f"{EMOJI.DEADLY} **Deadly:** a natural 1 means death")

        embed.add_field(name=f"{letter}. {option['label']}", value="\n".join(lines), inline=False)

    voice = engine.voice_line(event, character, engine.omen_modifiers(omen))

    if voice:
        embed.add_field(
            name=f"{EMOJI.VOICE} {voice[0]} butts in", value=f"*{voice[1]}*", inline=False
        )

    door = engine.shut_door(event, character)

    if door:
        option, needs = door
        embed.add_field(
            name=f"{EMOJI.SHUT_DOOR} ~~{option['label']}~~",
            value=f"*{engine.shut_door_text(needs)}*",
            inline=False,
        )

    if event.get("no_vote"):
        embed.add_field(
            name=f"{EMOJI.FULL_MOON} No vote tonight",
            value="The full moon is up. Nobody gets a say in what happens next. Find out tomorrow.",
            inline=False,
        )

    if event.get("no_tokens") and character["tokens"]:
        embed.add_field(
            name=f"{EMOJI.COMMUNITY_TOKEN} Tokens don't work here",
            value="No vetoes and no lucky rerolls for this one.",
            inline=False,
        )
    elif character["tokens"] and not event.get("no_vote"):
        embed.add_field(
            name=f"{EMOJI.COMMUNITY_TOKEN} Community tokens: {character['tokens']}",
            value=f"Vote to veto this event, or press {EMOJI.LUCKY} to spend a token "
            "rerolling a failure (needs half of the voters).",
            inline=False,
        )

    streak = character["vote_streak"]
    footer = f"Day {day}"
    season = engine.current_season()

    if season:
        footer += f" • {season['emoji']} {season['name']}"

    if streak:
        footer += f" • Turnout streak: {streak} day(s)"

    footer += (
        f"\nAll agree ({engine.VOTERS_TO_GET_UNANIMOUS_BONUS}+ voters): "
        f"+{engine.UNANIMOUS_BONUS} • Close split: {engine.TORN_PENALTY} • "
        f"{engine.STREAK_DAYS_TO_GET_BONUS}+ days with {engine.VOTERS_TO_KEEP_STREAK}+ "
        f"voters: +{engine.STREAK_BONUS} • every "
        f"{engine.STREAK_DAYS_TO_GET_TOKEN} streak days: a token\n"
        "Chances are before these voting bonuses.\n"
        f"{EMOJI.POSSESSION} With {engine.VOTERS_TO_ALLOW_POSSESSION}+ voters, someone's vote may be secretly reversed."
    )

    embed.set_footer(text=footer)

    return embed


def deciding_line(report):
    """The modifier that made the difference, as a line of the results (may be empty)."""

    decided = engine.deciding_text(report)
    return f"{EMOJI.DECIDED_BY} {decided}\n" if decided else ""


def results_embed(report, votes):
    option = report["option"]
    result = report["result"]
    level = result["level"]

    roll_line = (
        f"**Dice roll:** {result['roll']} "
        f"{format_modifier(result['modifier'])} = **{result['total']}**/20"
    )

    decision = option["label"]

    if report["fate"]:
        decision = f"{EMOJI.FATE} Let fate decide... fate chose **{option['label']}**"
    elif report["no_vote"]:
        decision = f"{EMOJI.FULL_MOON} Nobody had a say. **{option['label']}**"

    vote_line = (
        "" if report["no_vote"] else f"**Votes:** {votes.get(report['option_index'], 0)}\n\n"
    )

    if report.get("stakes", 1) != 1:
        roll_line = (
            f"{EMOJI.HIGH_STAKES} **High stakes:** everything counted ×{report['stakes']:g}\n"
            + roll_line
        )

    if report["lucky"]:
        first, second = report["lucky"]
        roll_line = (
            f"{EMOJI.LUCKY} **Lucky token used:** rolled {first}, rerolled {second} (the better one counts)\n"
        ) + roll_line

    embed = discord.Embed(
        title=f"{EMOJI.RESULTS} The Results Are In!",
        description=(
            f"**Community decision:** {decision}\n\n"
            f"{vote_line}"
            f"{roll_line}\n\n"
            f"**Outcome:** {result['outcome']}\n"
            f"{deciding_line(report)}\n"
            f"**What happened:**\n{result['narrative']}"
        ),
        color=(discord.Color.green() if level >= engine.HIGH_SUCCESS else discord.Color.orange()),
    )

    hint = engine.memory_hint(report)

    if hint:
        embed.add_field(name=f"{EMOJI.REMEMBERED} To be continued", value=hint, inline=False)

    # Explain where the modifier came from.
    if result["modifiers"]:
        modifier_text = "\n".join(
            f"{reason}: {format_modifier(amount)}" for reason, amount in result["modifiers"]
        )

        if result["modifier_capped"]:
            modifier_text += f"\n(capped at ±{MAX_MODIFIER})"

        embed.add_field(name=f"{EMOJI.MODIFIERS} Roll modifiers", value=modifier_text, inline=False)

    if report.get("possession"):
        embed.add_field(
            name=f"{EMOJI.POSSESSION} A voter was possessed",
            value=report["possession"],
            inline=False,
        )

    if report.get("tokens_earned"):
        embed.add_field(
            name=f"{EMOJI.PERSONAL_TOKEN} Personal tokens",
            value=fit_field(report["tokens_earned"]),
            inline=False,
        )

    if result["effects"]:
        embed.add_field(
            name=f"{EMOJI.EFFECTS} Effects", value=describe_changes(result["effects"]), inline=False
        )

    if report["form_change"]:
        new = engine.FORMS[report["form_change"][1]]
        embed.add_field(
            name=f"{new['emoji']} Transformation!",
            value=(
                f"The character is now a **{new['name'].lower()}**: {new['description'].lower()}."
                if report["form_change"][1] != "human"
                else "The character is human again!"
            ),
            inline=False,
        )

    standing = engine.rep_change_text(report["rep_changes"])

    if standing:
        embed.add_field(name=f"{EMOJI.STANDING} Standing", value="\n".join(standing), inline=False)

    traits = trait_changes_text(report)

    if traits:
        embed.add_field(name=f"{EMOJI.TRAIT} Traits", value=traits, inline=False)

    wishes = "\n".join(engine.wish_line(wish_change) for wish_change in report["wish_changes"])

    if wishes:
        embed.add_field(name=f"{EMOJI.WISHES} Wants and fears", value=wishes, inline=False)

    changes = life_changes_text(report)

    if changes:
        embed.add_field(name=f"{EMOJI.LIFE_CHANGES} Life is changing", value=changes, inline=False)

    if report["token_earned"]:
        embed.add_field(
            name=f"{EMOJI.COMMUNITY_TOKEN} Token earned!",
            value=f"{report['streak']} days of great turnout. The community "
            f"now has {report['character_after']['tokens']} token(s).",
            inline=False,
        )

    if report["achievements"]:
        embed.add_field(
            name=f"{EMOJI.ACHIEVEMENT} Achievement unlocked!",
            value=achievements_text(report["achievements"]),
            inline=False,
        )

    # Show voting statistics.
    options = available_options(report["event"], report["character_before"])

    vote_text = "\n".join(
        f"{chr(65 + index)}. {choice['label']}: **{votes.get(index, 0)} votes**"
        for index, choice in enumerate(options)
    )

    if not report["no_vote"]:
        embed.add_field(
            name=f"{EMOJI.VOTING_RESULTS} Voting results", value=vote_text, inline=False
        )

    return embed


def life_story_embed(report):
    """The written life story, posted after the death card."""

    name = engine.life_name(report["character_after"])

    return discord.Embed(
        title=f"{EMOJI.LIFE_STORY} The Life of {name}",
        description="\n\n".join(report["life_story"]),
        color=discord.Color.gold(),
    )


def death_embed(report):
    character = report["character_after"]
    history = database.get_history()

    highlights = (
        "\n".join(
            f"Day {row['day']}: {row['event_title']} ({row['outcome']})"
            for row in history[:FINAL_MOMENTS_SHOWN]
        )
        or "Nothing much happened."
    )
    story = engine.turning_points_text()

    embed = discord.Embed(
        title=f"{EMOJI.GRAVE} Rest in Peace",
        description=(
            f"**{report['cause']}.**\n\n"
            f"They lived to the age of **{character['age']}**, "
            f"surviving {character['day']} days of community decisions."
        ),
        color=discord.Color.dark_grey(),
    )

    life = report["life"]

    ending = engine.ambition_ending(character)

    if ending:
        embed.add_field(name=f"{EMOJI.AMBITION} What this life was for", value=ending, inline=False)

    mystery = engine.mystery_ending(character)

    if mystery:
        embed.add_field(
            name=f"{EMOJI.CASE_FILE} The case that puzzled the police", value=mystery, inline=False
        )

    if story:
        embed.add_field(
            name=f"{EMOJI.TURNING_POINTS} The choices that shaped this life",
            value=story[:FIELD_MAX_CHARACTERS],
            inline=False,
        )

    embed.add_field(name="Final moments", value=highlights, inline=False)
    add_long_field(embed, "Final stats", status_text(character))

    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a] for a in life["achievements"] if a in engine.ACHIEVEMENTS_BY_ID
    ]
    embed.add_field(
        name=f"{EMOJI.LIFE_SCORE} Life score: {life['score']}",
        value=(
            f"{life['days']} days lived, {len(unlocked)} achievement(s)"
            + (": " + ", ".join(a["name"] for a in unlocked) if unlocked else "")
        )[:FIELD_MAX_CHARACTERS],
        inline=False,
    )

    note = engine.death_note(report["cause"], life["life"])

    if note:
        embed.add_field(
            name=f"{EMOJI.GRAVE} Death collection", value=note + " (see /deaths)", inline=False
        )

    heirloom = engine.TRAITS[life["heirloom"]]
    embed.add_field(
        name=f"{EMOJI.INHERITANCE} Passed on",
        value=(
            f"The next character inherits the **{heirloom['name']}**"
            + (f" and {life['inheritance']} money" if life["inheritance"] else "")
            + "."
        ),
        inline=False,
    )
    awards = engine.voter_awards(database.get_voter_stats())

    if awards:
        embed.add_field(
            name=f"{EMOJI.VOTER_AWARDS} Voter awards",
            value="\n".join(f"{title}: **{name}** ({text})" for title, name, text in awards),
            inline=False,
        )

    embed.set_footer(text="Vote on an epitaph below. An admin can use /start to begin a new life.")

    return fit_embed(embed)
