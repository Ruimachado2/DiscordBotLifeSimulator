import discord
from datetime import datetime, timedelta, timezone

import database
from events import EVENTS
from engine import (
    MAX_MODIFIER,
    available_options,
    choose_event,
    format_modifier,
    pick_winner,
    resolve_option,
    roll_modifiers,
    total_modifier,
)


POLL_DURATION = 24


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

    winning_option, _ = pick_winner(votes)
    highest_votes = votes[winning_option]

    options = available_options(event, character)
    option = options[winning_option]

    # Roll the D20, adjusted by the character's state.
    result = resolve_option(option, character)

    roll = result["roll"]
    total = result["total"]
    modifier = result["modifier"]
    modifiers = result["modifiers"]
    outcome = result["outcome"]
    outcome_level = result["level"]
    narrative = result["narrative"]

    database.update_character(result["effects"])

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