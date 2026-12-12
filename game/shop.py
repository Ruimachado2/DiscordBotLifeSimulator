"""
The shop poll: anyone can open the shop with /shop, a few times a day
(an admin sets how many with /shoplimit). Everyone votes on one thing to
buy, and it's only bought if more than half of the votes agree. It runs
alongside the day's poll and doesn't use up a day.
"""

from datetime import UTC, datetime, timedelta

import discord

import database
import engine
from engine import format_modifier

from .channel import find_channel
from .identity import dress_embed
from .text import describe_changes, status_text

# How many times a day the shop can be opened (/shoplimit); 0 closes it.
# A "day" is the computer's local date, so the count starts again at
# midnight.
SHOP_VISITS = (0, 1, 2, 3)

DEFAULT_SHOP_VISITS = 1

# How long a shop poll stays open.
SHOP_MINUTES = 60


def today():
    return datetime.now().astimezone().date().isoformat()


def shop_limit(state):
    """How many shop visits a day the game allows."""

    limit = state["shop_limit"]
    return DEFAULT_SHOP_VISITS if limit is None else limit


def visits_used(state):
    """How many times the shop has been opened today."""

    if state["shop_date"] != today():
        return 0

    return state["shop_uses"] or 0


def visits_left(state):
    return max(0, shop_limit(state) - visits_used(state))


def shop_open(state):
    """Is a shop poll open?"""

    return bool(state["shop_ends_at"])


def shop_due(state, now=None):
    """Is the open shop poll past its closing time?"""

    if not shop_open(state):
        return False

    now = now or datetime.now(UTC)
    return datetime.fromisoformat(state["shop_ends_at"]) <= now + timedelta(minutes=1)


def saved_options(state, character):
    """The open shop poll's choices, as they were when it opened."""

    keys = [key for key in (state["shop_items"] or "").split(",") if key]
    return engine.shop_options(character, keys)


def shop_problem(state, character):
    """Why the shop can't be opened right now, or None if it can."""

    if not state["channel_id"]:
        return "The game hasn't started yet: an admin can use /start."

    if not character["alive"]:
        return "The character has died. The shop is closed until a new life starts."

    if shop_open(state):
        return "The shop is already open! Vote in the shop poll."

    if not shop_limit(state):
        return "The shop is closed: an admin has turned it off with /shoplimit."

    if not visits_left(state):
        return (
            f"The shop has already been opened {visits_used(state)} time(s) today "
            f"(the limit is {shop_limit(state)}). It opens again tomorrow."
        )

    if not engine.shop_items(character):
        return (
            f"There's nothing in the shop you can buy: everything costs more than "
            f"the {character['money']} money in the bank, or is already owned."
        )

    return None


async def open_shop(bot, user):
    """
    Post a shop poll in the game's channel, opened by this user. Returns
    (problem, ends_at): a reason it couldn't open, or when it closes.
    """

    state = database.get_game_state()
    character = database.get_character()
    problem = shop_problem(state, character)

    if problem:
        return problem, None

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return "I can't find the game's channel.", None

    options = engine.shop_options(character)
    keys = [option["item_key"] for option in options if not option.get("leave")]
    visit = (state["shop_visit"] or 0) + 1
    ends_at = datetime.now().astimezone() + timedelta(minutes=SHOP_MINUTES)

    # Saved before posting, so two /shop at once can't open two polls.
    database.update_game_state(
        shop_visit=visit,
        shop_items=",".join(keys),
        shop_ends_at=ends_at.astimezone(UTC).isoformat(),
        shop_date=today(),
        shop_uses=visits_used(state) + 1,
    )

    state = database.get_game_state()
    embed = shop_embed(options, character, ends_at, user.display_name, state)

    try:
        message = await channel.send(**dress_embed(embed, character), view=ShopView(visit, options))
    except discord.HTTPException:
        # Nothing was posted: give the visit back.
        database.update_game_state(
            shop_items=None, shop_ends_at=None, shop_uses=visits_used(state) - 1
        )
        return "I couldn't post the shop in the game's channel.", None

    database.update_game_state(shop_message=message.id)

    return None, ends_at


async def close_shop(bot):
    """Count the shop poll's votes, buy what won (if anything) and close it."""

    state = database.get_game_state()

    if not shop_open(state):
        return

    # Closed first, so a second call (a restart, the hourly check) does nothing.
    database.update_game_state(shop_items=None, shop_message=None, shop_ends_at=None)

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return

    await remove_buttons(channel, state["shop_message"])

    character = database.get_character()
    options = saved_options(state, character)
    votes = database.get_shop_votes(state["shop_visit"])
    winner = engine.shop_winner(votes)

    if not character["alive"]:
        await channel.send("🛒 The shop has closed: there's nobody left to shop for.")
    elif not votes:
        await channel.send("🛒 The shop has closed. Nobody voted, so nothing was bought.")
    elif winner is None or winner >= len(options):
        await channel.send(
            f"🛒 The shop has closed. {votes_text(votes, options)}\n"
            "Nothing got more than half of the votes, so nothing was bought."
        )
    elif options[winner].get("leave"):
        await channel.send(
            f"🛒 The shop has closed. {votes_text(votes, options)}\n"
            "The community decided to **buy nothing** and keep the money."
        )
    else:
        report = engine.buy_item(options[winner], votes, winner)

        if report["blocked"]:
            await channel.send(
                f"🛒 The community voted for **{options[winner]['label']}**, but it "
                f"can't be bought any more ({'; '.join(report['blocked'])})."
            )
        else:
            await channel.send(**dress_embed(purchase_embed(report), report["after"]))


async def remove_buttons(channel, message_id):
    if not message_id:
        return

    try:
        message = await channel.fetch_message(message_id)
        await message.edit(view=None)
    except discord.HTTPException:
        pass


def votes_text(votes, options):
    """The votes, e.g. "Votes: A 3, B 2, C 1"."""

    parts = [
        f"{chr(65 + index)} {votes[index]}" for index in range(len(options)) if votes.get(index)
    ]
    return "**Votes:** " + ", ".join(parts)


def item_trait(item):
    """The trait an item gives (from its "sets" flags), or None."""

    for flag in item.get("sets", {}).get("flags", []):
        if flag in engine.TRAITS:
            return engine.TRAITS[flag]

    return None


def shop_embed(options, character, ends_at, opener, state):
    """The shop poll: each item with its price, what it gives and the odds."""

    stamp = int(ends_at.timestamp())
    majority = round(engine.SHOP_MAJORITY * 100)

    embed = discord.Embed(
        title="🛒 The shop is open!",
        description=(
            f"**{opener}** opened the shop. Vote for one thing to buy: it's "
            f"only bought if **more than {majority}%** of the votes pick it.\n"
            f"Whatever the dice say, you get the item; the roll decides how "
            f"well it goes.\n\n⏰ Voting closes <t:{stamp}:R>"
        ),
        color=discord.Color.gold(),
    )

    for index, option in enumerate(options):
        letter = chr(65 + index)

        if option.get("leave"):
            embed.add_field(
                name=f"{letter}. 🚪 {option['label']}", value=option["description"], inline=False
            )
            continue

        modifier = engine.option_modifier(option, character)
        lines = [
            option["description"],
            f"💸 Costs **{engine.money_cost(option, character)}** money",
        ]
        trait = item_trait(option)

        if trait:
            lines.append(f"✨ {trait['description']}")

        lines.append(
            f"🎲 **{engine.success_chance(modifier)}%** chance it goes well "
            f"(roll {format_modifier(modifier)})"
        )

        embed.add_field(name=f"{letter}. {option['label']}", value="\n".join(lines), inline=False)

    embed.set_footer(
        text=f"💰 {character['money']} money • Shop visits left today: "
        f"{visits_left(state)} of {shop_limit(state)}"
    )

    return embed


def purchase_embed(report):
    """What the shop poll bought, and how it went."""

    item = report["item"]
    result = report["result"]
    votes = report["votes"]

    embed = discord.Embed(
        title=f"🛍️ Bought: {item['label']}",
        description=(
            f"**Votes:** {max(votes.values())} of {report['voters']}\n\n"
            f"**Dice roll:** {result['roll']} {format_modifier(result['modifier'])} "
            f"= **{result['total']}**/20\n\n"
            f"**Outcome:** {result['outcome']}\n\n"
            f"**What happened:**\n{result['narrative']}"
        ),
        color=(
            discord.Color.green() if result["level"] >= engine.SUCCESS else discord.Color.orange()
        ),
    )

    if result["effects"]:
        embed.add_field(name="📊 Effects", value=describe_changes(result["effects"]), inline=False)

    trait = item_trait(item)

    if trait:
        embed.add_field(name=f"✨ New: {trait['name']}", value=trait["description"], inline=False)

    embed.add_field(name="📈 Character status", value=status_text(report["after"]), inline=False)

    return embed


class ShopButton(discord.ui.Button):
    def __init__(self, visit, index, option):
        super().__init__(
            label=f"{chr(65 + index)}. {option['label']}"[:80],
            style=(
                discord.ButtonStyle.secondary
                if option.get("leave")
                else discord.ButtonStyle.primary
            ),
            custom_id=f"life_shop_{visit}_{index}",
        )

        self.visit = visit
        self.index = index

    async def callback(self, interaction: discord.Interaction):
        state = database.get_game_state()

        if not shop_open(state) or state["shop_visit"] != self.visit:
            await interaction.response.send_message("This shop has closed!", ephemeral=True)
            return

        database.save_shop_vote(self.visit, interaction.user.id, self.index, interaction.user.name)

        await interaction.response.send_message(
            "Your shop vote has been recorded! You can change it until the shop closes. "
            "It's only bought if more than half of the votes agree.",
            ephemeral=True,
        )


class ShopView(discord.ui.View):
    def __init__(self, visit, options):
        super().__init__(timeout=None)

        for index, option in enumerate(options):
            self.add_item(ShopButton(visit, index, option))
