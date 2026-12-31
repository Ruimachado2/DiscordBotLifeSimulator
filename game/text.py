"""
Text pieces shared by the embeds: stat changes, the status block,
achievements, the legacy and daily upkeep.
"""

import discord

import engine
from engine import EMOJI, format_modifier

STAT_LABELS = {
    "happiness": f"{EMOJI.HAPPINESS} Happiness",
    "health": f"{EMOJI.HEALTH} Health",
    "fitness": f"{EMOJI.FITNESS} Fitness",
    "intelligence": f"{EMOJI.INTELLIGENCE} Intelligence",
    "academics": f"{EMOJI.ACADEMICS} Academics",
    "job_performance": f"{EMOJI.JOB_PERFORMANCE} Job performance",
    "social": f"{EMOJI.SOCIAL} Social",
    "money": f"{EMOJI.MONEY} Money",
    "stress": f"{EMOJI.STRESS} Stress",
}

# Discord's limit for the text of one field.
FIELD_MAX_CHARACTERS = 1024

# Discord's limit for a whole embed is 6000: room is left for the life's
# name, which is put on top afterwards.
EMBED_MAX_CHARACTERS = 5900
SHORTEST_CUT_FIELD = 200


def describe_changes(changes):
    return ", ".join(
        f"{STAT_LABELS[stat].split(' ', 1)[1]} {format_modifier(amount)}"
        for stat, amount in changes.items()
    )


def add_long_field(embed, name, text):
    """
    Add text of any length to an embed, running on into more fields:
    Discord refuses the whole message if one is too long.
    """

    parts = [""]

    for line in text.split("\n"):
        line = line[:FIELD_MAX_CHARACTERS]

        if len(parts[-1]) + len(line) + 1 > FIELD_MAX_CHARACTERS:
            parts.append(line)
        else:
            parts[-1] = f"{parts[-1]}\n{line}" if parts[-1] else line

    for number, part in enumerate(parts):
        # A field must have a name: this one looks empty.
        embed.add_field(name=name if number == 0 else "\u200b", value=part, inline=False)


def fit_embed(embed):
    """
    Shorten the longest fields until the whole embed is small enough to
    send. Call it last, once everything has been added.
    """

    while embed.fields and len(embed) > EMBED_MAX_CHARACTERS:
        index = max(range(len(embed.fields)), key=lambda i: len(embed.fields[i].value))
        field = embed.fields[index]
        keep = len(field.value) - (len(embed) - EMBED_MAX_CHARACTERS) - 1
        # No one field loses everything while others can still give.
        keep = max(keep, SHORTEST_CUT_FIELD)

        if len(field.value) <= SHORTEST_CUT_FIELD + 1:
            embed.remove_field(index)
        else:
            embed.set_field_at(
                index, name=field.name, value=field.value[:keep] + "…", inline=field.inline
            )

    return embed


def status_text(character):
    """The character sheet, shared by the results and /status."""

    living, rent = engine.HOUSING.get(character["living"], (character["living"], 0))
    rent = engine.living_cost(character)

    if "home_owner" in character["flags"]:
        living = "Own house"

    lines = [
        f"{STAT_LABELS[stat]}: {character[stat]}/100"
        for stat in engine.shown_stats(character, engine.BOUNDED_STATS)
    ]

    form = engine.form_of(character)

    if character["form"] != "human":
        lines.insert(0, f"{form['emoji']} **{form['name']}**: {form['description']}")

    lines.append(f"{STAT_LABELS['money']}: {character['money']}")
    lines.append(f"{EMOJI.PERSONALITY} {engine.personality_text(character)}")

    momentum = engine.momentum_text(character)

    if momentum:
        lines.append(momentum)

    marks = engine.marks_text()

    if marks:
        lines.append(f"{EMOJI.MARK} {marks}")

    mood = engine.depression_text(character)

    if mood:
        lines.append(mood)
    lines.append(
        f"{EMOJI.HOME} {living} • {EMOJI.JOB} Income {character['income']}/day • {EMOJI.RENT} Rent {rent}/day"
    )

    if goal := engine.savings_text(character):
        lines.append(goal)

    family = engine.family_text(character)

    if family:
        lines.append(f"{EMOJI.FAMILY} {family}")

    partner = engine.partner_text(character)

    if partner:
        lines.append(f"{EMOJI.PARTNER} {partner}")

    if character.get("tokens"):
        lines.append(f"{EMOJI.COMMUNITY_TOKEN} Community tokens: {character['tokens']}")

    standing = engine.reputation_text()

    if standing:
        lines.append(f"{EMOJI.STANDING} Standing: {standing}")

    risk = engine.meltdown_risk_text(character)

    if risk:
        lines.append(risk)

    wanted = engine.wanted_text(character)

    if wanted:
        lines.append(wanted)

    disasters = engine.disasters_text(character)

    if disasters:
        lines.append(disasters)

    investments = engine.investments_text()

    if investments:
        lines.append(investments)

    ambition = engine.ambition_text(character)

    if ambition:
        lines.append(ambition)

    wishes = engine.wishes_text(character)

    if wishes:
        lines.append(wishes)

    for flag, trait in engine.traits_of(character):
        if not engine.is_mood(flag) and flag not in engine.SPELLS:
            emoji = EMOJI.MUTATION if flag in engine.MUTATIONS else EMOJI.TRAIT
            lines.append(f"{emoji} {trait['name']}: {trait['description']}")

    lines += engine.spells_text(character)

    moods = moods_text(character)

    if moods:
        lines.append(moods)

    cast = engine.cast_text()

    if cast:
        lines.append(cast)

    experiences = engine.experiences_text()

    if experiences:
        lines.append(f"{EMOJI.EXPERIENCE} {experiences}")

    return "\n".join(lines)


def moods_text(character):
    """The moods (moodlets) the character is in, with the days they have left."""

    return " • ".join(
        f"{mood['emoji']} {mood['name']} ({days}d)"
        for _, mood, days in engine.moodlets_of(character)
    )


def personality_block(character):
    """The personality, one scale per line with what it means."""

    traits = engine.personality_traits(character)

    if not traits:
        return f"{EMOJI.PERSONALITY} Perfectly balanced: no strong leanings either way."

    return "\n".join(f"{emoji} **{label}**: {description}" for emoji, label, description in traits)


def life_changes_text(report):
    """Places, momentum, depression, personality, a new partner and the cast, as lines (may be empty)."""

    lines = (
        ([report["phoenix"]] if report.get("phoenix") else [])
        + ([report["hench"]] if report.get("hench") else [])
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
        lines.append(f"{EMOJI.PERSONALITY} {engine.growth_text(scale, old, new)}")

    if report.get("new_partner"):
        lines.append(f"{EMOJI.PARTNER} Meet {report['new_partner']}")

    lines += [engine.cast_change_text(*change) for change in report.get("cast_changes", [])]
    lines += [engine.experience_change_text(c) for c in report.get("experience_changes", [])]

    return "\n".join(lines)


def trait_changes_text(report):
    """Traits and moods gained or lost today (other flags stay hidden)."""

    lines = []

    for change in report["flag_changes"]:
        # Depression has its own lines (life_changes_text).
        if change.lstrip("-") == "depressed":
            continue

        trait = engine.TRAITS.get(change.lstrip("-"))
        mood = engine.MOODLETS.get(change.lstrip("-"))

        if trait:
            verb = "Lost" if change.startswith("-") else "New trait"

            if change.lstrip("-") in engine.MUTATIONS:
                verb = "Lost a mutation" if change.startswith("-") else f"{EMOJI.MUTATION} Mutated"

            lines.append(f"{verb}: **{trait['name']}** ({trait['description']})")
        elif mood:
            verb = "No longer" if change.startswith("-") else "Now"
            lines.append(f"{mood['emoji']} {verb} **{mood['name']}** ({mood['description']})")

    lines += [
        f"{EMOJI.MOOD_COMBO} {engine.combo_text(combo)}" for combo in report.get("combos", [])
    ]

    for flag in report.get("moods_ended", []):
        mood = engine.MOODLETS[flag]
        lines.append(f"{mood['emoji']} No longer {mood['name'].lower()}")

    return "\n".join(lines)


def achievements_text(achievements):
    return "\n".join(f"**{a['name']}**: {a['description']}" for a in achievements)


def legacy_text(legacy):
    """What a new character inherited, for the /start message."""

    trait = engine.TRAITS[legacy["heirloom"]]
    text = f"They inherit the **{trait['name']}** from life #{legacy['from_life']}"

    if legacy["inheritance"]:
        text += f" and **{legacy['inheritance']}** money"

    return text + "."


def upkeep_text(report):
    return "\n".join(
        f"{reason}: {describe_changes(changes)}" for reason, changes in report["upkeep"]
    )


def earned_text(earned):
    """Who earned a personal token, as lines (empty if nobody did)."""

    lines = []

    for user_id, tokens in earned:
        lines.append(
            f"{EMOJI.PERSONAL_TOKEN} <@{user_id}> earned a personal token ({tokens} now). Spend it with /token."
        )

    return "\n".join(lines)


def player_name(user):
    """
    A player's server nickname, safe to put in a message: players choose
    it, so it mustn't ping anyone or change how the message looks.
    """

    return discord.utils.escape_markdown(discord.utils.escape_mentions(user.display_name))
