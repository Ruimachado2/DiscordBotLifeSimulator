"""
Poll buttons: one per option, plus the lucky-token button. They
survive restarts (persistent views).
"""

import math

import discord

import database
from engine import available_options


class VoteButton(discord.ui.Button):

    def __init__(self, day, index, option):
        super().__init__(
            label=f"{chr(65 + index)}. {option['label']}"[:80],
            style=(discord.ButtonStyle.danger if option.get("veto")
                   else discord.ButtonStyle.primary),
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

        # Voters are kept by their user id, which never changes; the
        # username is saved alongside for display.
        database.save_vote(
            self.day,
            interaction.user.id,
            self.index,
            interaction.user.name
        )

        await interaction.response.send_message(
            "Your vote has been recorded! You can change your vote "
            "until the poll closes.",
            ephemeral=True
        )


class LuckyButton(discord.ui.Button):
    """Press to spend a token rerolling a failed roll (press again: undo)."""

    def __init__(self, day):
        super().__init__(
            label="Lucky token",
            emoji="🍀",
            style=discord.ButtonStyle.success,
            custom_id=f"life_lucky_{day}"
        )

        self.day = day

    async def callback(self, interaction: discord.Interaction):
        state = database.get_game_state()

        if not state["active"] or database.get_character()["day"] != self.day:
            await interaction.response.send_message(
                "This poll has already ended!", ephemeral=True
            )
            return

        on = database.toggle_lucky(
            self.day, interaction.user.id, interaction.user.name
        )
        count = database.get_lucky_votes(self.day)

        await interaction.response.send_message(
            (f"🍀 You want to use a lucky token if the roll fails. "
             if on else "You no longer want to use a lucky token. ")
            + f"{count} so far; it needs half of the day's voters.",
            ephemeral=True
        )


class VotingView(discord.ui.View):

    def __init__(self, event, day, character):
        super().__init__(timeout=None)

        for index, option in enumerate(available_options(event, character)):
            self.add_item(
                VoteButton(day, index, option)
            )

        if character["tokens"] and not event.get("no_tokens"):
            self.add_item(LuckyButton(day))


def lucky_armed(day, votes):
    """Did at least half of the voters (and at least one) press 🍀?"""

    lucky = database.get_lucky_votes(day)
    return lucky >= max(1, math.ceil(sum(votes.values()) / 2))
