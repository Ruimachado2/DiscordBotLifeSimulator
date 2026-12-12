"""
The epitaph vote after a death: its buttons, posting it and settling
it at the next poll time.
"""

import json

import discord

import database
import engine
from engine import pick_winner
from .channel import find_channel


class EpitaphButton(discord.ui.Button):

    def __init__(self, life, index, text):
        super().__init__(
            label=f"{chr(65 + index)}. {text}"[:80],
            style=discord.ButtonStyle.secondary,
            custom_id=f"life_epitaph_{life}_{index}"
        )

        self.life = life
        self.index = index

    async def callback(self, interaction: discord.Interaction):
        pending = pending_epitaph()

        if not pending or pending["life"] != self.life:
            await interaction.response.send_message(
                "This vote has already ended!", ephemeral=True
            )
            return

        database.save_epitaph_vote(
            self.life, interaction.user.id, self.index, interaction.user.name
        )

        await interaction.response.send_message(
            "Your epitaph vote has been recorded!", ephemeral=True
        )


class EpitaphView(discord.ui.View):

    def __init__(self, life, options):
        super().__init__(timeout=None)

        for index, text in enumerate(options):
            self.add_item(EpitaphButton(life, index, text))


def pending_epitaph():
    """{"life", "name", "options"} while an epitaph vote is open, or None."""

    state = database.get_game_state()
    return json.loads(state["epitaph"]) if state["epitaph"] else None


async def start_epitaph_vote(channel, report):
    life = report["life"]
    options = report["epitaphs"]
    name = engine.life_name(report["after"])

    database.update_game_state(epitaph=json.dumps({
        "life": life["life"], "name": name, "options": options
    }))

    embed = discord.Embed(
        title=f"🪦 Choose an epitaph for {name}",
        description="\n".join(
            f"**{chr(65 + i)}.** {text}" for i, text in enumerate(options)
        ) + "\n\nThe vote closes when the next life begins, or at the "
            "next poll time.",
        color=discord.Color.dark_grey()
    )

    message = await channel.send(
        embed=embed, view=EpitaphView(life["life"], options)
    )
    database.update_game_state(epitaph_message=message.id)


async def settle_epitaph(bot):
    """Close the epitaph vote, save the winner and announce it."""

    pending = pending_epitaph()

    if not pending:
        return None

    votes = database.get_epitaph_votes(pending["life"])
    winner = pick_winner(votes)[0] if votes else 0
    text = pending["options"][winner]
    database.set_epitaph(pending["life"], text)

    state = database.get_game_state()
    database.update_game_state(epitaph=None, epitaph_message=None)

    channel = await find_channel(bot, state["channel_id"])

    if channel:
        await channel.send(
            f"🪦 **Here lies {pending['name']}.** *“{text}”*"
        )

        if state["epitaph_message"]:
            try:
                message = await channel.fetch_message(state["epitaph_message"])
                await message.edit(view=None)
            except discord.HTTPException:
                pass

    return text
