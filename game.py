import random
import discord
from datetime import datetime, timedelta, timezone

import database
from events import EVENTS


POLL_DURATION = 24


# -----------------------------------
# CHARACTER STATE RULES
# -----------------------------------

# Largest bonus or penalty the character's state can add to a roll.
MAX_MODIFIER = 6


def meets_conditions(conditions, character):
    """True when every stat is within its {"min": x, "max": y} range."""

    for stat, bounds in (conditions or {}).items():
        value = character[stat]

        if "min" in bounds and value < bounds["min"]:
            return False

        if "max" in bounds and value > bounds["max"]:
            return False

    return True


def available_options(event, character):
    """
    The options offered for this event given the character's state.

    The character doesn't change while a poll is open, so this returns
    the same list (and the same vote indexes) for the whole poll.
    """

    return [
        option for option in event["options"]
        if meets_conditions(option.get("conditions"), character)
    ]


def roll_modifiers(option, character):
    """
    The bonuses and penalties added to the D20 for this option,
    as a list of (reason, amount).
    """

    modifiers = []

    # Stats relevant to this option: each 10 points away from 50
    # is worth 1, averaged over the stats checked.
    checks = option.get("checks", {})

    if checks:
        total = sum(
            (character[stat] - 50) * direction
            for stat, direction in checks.items()
        )
        skill = round(total / len(checks) / 10)

        if skill:
            names = ", ".join(stat.capitalize() for stat in checks)
            modifiers.append((names, skill))

    # General state that affects everything you do.
    if character["stress"] >= 80:
        modifiers.append(("Overwhelmed by stress", -2))

    if character["health"] <= 25:
        modifiers.append(("Poor health", -2))

    if character["happiness"] <= 20:
        modifiers.append(("Feeling low", -1))
    elif character["happiness"] >= 80:
        modifiers.append(("In high spirits", 1))

    return modifiers


def total_modifier(modifiers):
    total = sum(amount for _, amount in modifiers)
    return max(-MAX_MODIFIER, min(MAX_MODIFIER, total))


def format_modifier(amount):
    return f"+{amount}" if amount >= 0 else str(amount)


def past_event_ids():
    """Ids of every event that has already happened."""

    ids = set()

    for event_id, title in database.get_past_events():
        if event_id:
            ids.add(event_id)
        else:
            # Saved before ids were recorded: match by title.
            ids.update(e["id"] for e in EVENTS if e["title"] == title)

    return ids


def choose_event():
    character = database.get_character()
    history = database.get_history()
    happened = past_event_ids()

    recent_titles = {
        item["event_title"] for item in history[:5]
    }

    def possible(event):
        return (
            event["min_age"] <= character["age"] <= event["max_age"]
            and meets_conditions(event.get("conditions"), character)
            and len(available_options(event, character)) >= 2
            and all(r in happened for r in event.get("requires", []))
            and not (event.get("once") and event["id"] in happened)
        )

    eligible = [
        event for event in EVENTS
        if possible(event) and event["title"] not in recent_titles
    ]

    if not eligible:
        eligible = [event for event in EVENTS if possible(event)]

    if not eligible:
        # Nothing fits the age range: fall back to any ordinary event
        # (no state conditions, story requirements or one-time rule).
        eligible = [
            event for event in EVENTS
            if not event.get("conditions")
            and not event.get("requires")
            and not event.get("once")
        ]

    weights = [event.get("weight", 1) for event in eligible]

    return random.choices(eligible, weights=weights)[0]


def make_embed(event, day, character):
    embed = discord.Embed(
        title=f"📖 {event['title']}",
        description=event["description"],
        color=(
            discord.Color.red()
            if event.get("conditions")
            else discord.Color.blue()
        )
    )

    for index, option in enumerate(available_options(event, character)):
        letter = chr(65 + index)
        modifier = total_modifier(roll_modifiers(option, character))

        embed.add_field(
            name=f"{letter}. {option['label']}",
            value=(
                f"{option['description']}\n"
                f"🎲 Roll modifier: **{format_modifier(modifier)}**"
            ),
            inline=False
        )

    embed.set_footer(
        text=f"Day {day} • Voting closes in {POLL_DURATION} hours"
    )

    return embed


class VoteButton(discord.ui.Button):

    def __init__(self, day, index, option):
        super().__init__(
            label=f"{chr(65 + index)}. {option['label']}",
            style=discord.ButtonStyle.primary,
            custom_id=f"life_vote_{day}_{index}"
        )

        self.day = day
        self.index = index

    async def callback(self, interaction: discord.Interaction):
        state = database.get_game_state()

        if not state["active"]:
            await interaction.response.send_message(
                "This poll has already ended!",
                ephemeral=True
            )
            return

        character = database.get_character()

        if character["day"] != self.day:
            await interaction.response.send_message(
                "This is an old poll!",
                ephemeral=True
            )
            return

        database.save_vote(
            self.day,
            interaction.user.id,
            self.index
        )

        await interaction.response.send_message(
            "Your vote has been recorded! You can change your vote "
            "until the poll closes.",
            ephemeral=True
        )


class VotingView(discord.ui.View):

    def __init__(self, event, day, character):
        super().__init__(timeout=None)

        for index, option in enumerate(available_options(event, character)):
            self.add_item(
                VoteButton(day, index, option)
            )


def calculate_outcome(roll, total):
    """
    A natural 1 or 20 is always a critical. Otherwise the roll plus the
    character's modifier decides, kept between 2 and 19 so only the
    natural roll can produce a critical.
    """

    if roll == 1:
        return "Critical failure", 0

    if roll == 20:
        return "Critical success", 5

    total = max(2, min(19, total))

    if total <= 5:
        return "Failure", 1

    if total <= 9:
        return "Partial failure", 2

    if total <= 14:
        return "Mixed success", 3

    return "Success", 4


def apply_effects(effects, outcome_level):
    """
    0 = Critical failure
    1 = Failure
    2 = Partial failure
    3 = Mixed success
    4 = Success
    5 = Critical success
    """

    if outcome_level == 5:
        multiplier = 1.5
    elif outcome_level == 4:
        multiplier = 1
    elif outcome_level == 3:
        multiplier = 0.5
    elif outcome_level == 2:
        multiplier = -0.25
    elif outcome_level == 1:
        multiplier = -0.5
    else:
        multiplier = -1

    final_effects = {
        stat: int(amount * multiplier)
        for stat, amount in effects.items()
    }

    database.update_character(final_effects)


async def start_day(bot, channel):
    state = database.get_game_state()

    if state["active"]:
        return False

    event = choose_event()
    character = database.get_character()
    day = character["day"]

    end_time = datetime.now(timezone.utc) + timedelta(hours=POLL_DURATION)

    database.update_game_state(
        active=1,
        current_event=event["id"],
        channel_id=channel.id,
        ends_at=end_time.isoformat()
    )

    embed = make_embed(event, day, character)
    view = VotingView(event, day, character)

    message = await channel.send(
        embed=embed,
        view=view
    )

    database.update_game_state(
        message_id=message.id
    )

    return True


async def finish_day(bot):
    state = database.get_game_state()

    if not state["active"]:
        return

    channel = bot.get_channel(state["channel_id"])

    if channel is None:
        try:
            channel = await bot.fetch_channel(state["channel_id"])
        except discord.HTTPException:
            return

    character = database.get_character()
    day = character["day"]

    event = next(
        (e for e in EVENTS if e["id"] == state["current_event"]),
        None
    )

    if event is None:
        return

    votes = database.get_votes(day)

    if not votes:
        await channel.send(
            "Nobody voted today! The day passes without a decision."
        )

        database.update_game_state(
            active=0,
            current_event=None,
            message_id=None,
            ends_at=None
        )

        database.advance_day()
        return

    highest_votes = max(votes.values())

    winners = [
        index for index, count in votes.items()
        if count == highest_votes
    ]

    # A tie is settled randomly.
    winning_option = random.choice(winners)

    options = available_options(event, character)
    option = options[winning_option]

    # Roll the D20, adjusted by the character's state.
    modifiers = roll_modifiers(option, character)
    modifier = total_modifier(modifiers)

    roll = random.randint(1, 20)
    total = roll + modifier

    outcome, outcome_level = calculate_outcome(roll, total)

    apply_effects(option["effects"], outcome_level)

    # Select the narrative based on the roll.
    if outcome_level >= 3:
        narrative = option["success"]
    else:
        narrative = option["failure"]

    # Save the event.
    database.save_history(
        day,
        event["id"],
        event["title"],
        option["label"],
        highest_votes,
        roll,
        outcome
    )

    # Build the results message.
    embed = discord.Embed(
        title="🎲 The Results Are In!",
        description=(
            f"**Community decision:** {option['label']}\n\n"
            f"**Votes:** {highest_votes}\n\n"
            f"**Dice roll:** {roll} {format_modifier(modifier)} "
            f"= **{total}**/20\n\n"
            f"**Outcome:** {outcome}\n\n"
            f"**What happened:**\n{narrative}"
        ),
        color=(
            discord.Color.green()
            if outcome_level >= 4
            else discord.Color.orange()
        )
    )

    # Explain where the modifier came from.
    if modifiers:
        modifier_text = "\n".join(
            f"{reason}: {format_modifier(amount)}"
            for reason, amount in modifiers
        )

        if total_modifier(modifiers) != sum(a for _, a in modifiers):
            modifier_text += f"\n(capped at ±{MAX_MODIFIER})"

        embed.add_field(
            name="🎯 Roll modifiers",
            value=modifier_text,
            inline=False
        )

    # Show voting statistics.
    vote_text = ""

    for index, choice in enumerate(options):
        count = votes.get(index, 0)
        vote_text += (
            f"{chr(65 + index)}. {choice['label']}: "
            f"**{count} votes**\n"
        )

    embed.add_field(
        name="📊 Voting results",
        value=vote_text,
        inline=False
    )

    # Show updated character statistics.
    updated = database.get_character()

    embed.add_field(
        name="📈 Character status",
        value=(
            f"😊 Happiness: {updated['happiness']}/100\n"
            f"❤️ Health: {updated['health']}/100\n"
            f"🧠 Intelligence: {updated['intelligence']}/100\n"
            f"👥 Social: {updated['social']}/100\n"
            f"💰 Money: {updated['money']}/100\n"
            f"😰 Stress: {updated['stress']}/100"
        ),
        inline=False
    )

    await channel.send(embed=embed)

    # Close the poll.
    if state["message_id"]:
        try:
            poll_message = await channel.fetch_message(
                state["message_id"]
            )

            await poll_message.edit(view=None)

        except discord.HTTPException:
            pass

    database.update_game_state(
        active=0,
        current_event=None,
        message_id=None,
        ends_at=None
    )

    database.advance_day()