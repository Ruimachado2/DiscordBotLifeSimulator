"""
/predict: guess how the open poll's roll will go (engine/moments.py).
"""

import discord
from discord import app_commands

import database
import engine
from engine import EMOJI
from events import get_event

from ..client import bot


@bot.tree.command(
    name="predict", description="Guess how today's roll will go. Right guesses earn token progress."
)
@app_commands.describe(guess="How do you think the dice will land?")
@app_commands.choices(
    guess=[
        app_commands.Choice(name=text.capitalize(), value=key)
        for key, text in engine.PREDICTIONS.items()
    ]
)
async def predict(interaction: discord.Interaction, guess: app_commands.Choice[str]):

    state = database.get_game_state()
    event = get_event(state["current_event"]) if state["active"] else None

    if event is None or event.get("no_vote"):
        await interaction.response.send_message(
            "There's no poll to guess on right now.", ephemeral=True
        )
        return

    day = database.get_character()["day"]
    database.save_prediction(day, interaction.user.id, guess.value)

    await interaction.response.send_message(
        f"{EMOJI.PREDICTION} You've called **{engine.PREDICTIONS[guess.value]}**. You can change your mind "
        f"until the poll closes. A right success or failure counts "
        f"{engine.PREDICTION_INTERACTIONS} towards your next token; a right natural 20 or 1 "
        f"gives you a token.",
        ephemeral=True,
    )
