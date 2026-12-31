"""
Menu votes players start themselves: /shop (buy an item or save up for
one), /home (move house) and /activity
(the gym, a job hunt, a course, a night out...). Anyone can start one, a
few times a day each (admins set how many with /shoplimit,
/homelimit and /activitylimit). Everyone votes, and the choice only happens if more
than half of the votes agree. A menu vote runs alongside the day's poll
and doesn't use up a day. The rules are in engine/menus.py.

Each kind keeps its own state in game_state columns named after it:
<kind>_limit, _date, _uses, _visit, _items, _message, _ends_at.
"""

from datetime import UTC, datetime, timedelta

import discord

import database
import engine
from engine import EMOJI, format_modifier

from .channel import find_channel
from .games import GameView
from .identity import dress_embed
from .text import (
    add_long_field,
    describe_changes,
    earned_text,
    fit_embed,
    player_name,
    status_text,
)

# How many times a day each menu can be opened (/shoplimit,
# /activitylimit); 0 turns it off. A "day" is the computer's local date,
# so the count starts again at midnight.
MENU_VISITS = (0, 1, 2, 3)

DEFAULT_MENU_VISITS = 1

# With more options than this, each is shown in less detail.
MENU_OPTIONS_TO_SHOW_BRIEFLY = 8

# How long a menu vote stays open.
MENU_MINUTES = 60

# What each menu says on Discord.
MENU_TEXT = {
    "shop": {
        "emoji": EMOJI.SHOP,
        "name": "shop",
        "command": "/shop",
        "open": f"{EMOJI.SHOP} The shop is open!",
        "pick": "Vote for one thing to buy",
        "always": "Whatever the dice say, you get the item; the roll decides how well it goes.",
        "nothing": "There's nothing in the shop you can buy: everything costs more than the money in the bank, or is already owned.",
        "done": EMOJI.BOUGHT + " Bought: {label}",
        "chose_leave": "The community decided to **buy nothing** and keep the money.",
    },
    "home": {
        "emoji": EMOJI.HOME_MENU,
        "name": "house hunting",
        "command": "/home",
        "open": f"{EMOJI.HOME_MENU} Where shall we live?",
        "pick": "Vote for a move",
        "always": "Whatever the dice say, the move happens; the roll decides how well it goes.",
        "nothing": "There's nowhere to move to right now.",
        "done": EMOJI.HOME_MENU + " {label}",
        "chose_leave": "The community decided to **stay put**.",
    },
    "activity": {
        "emoji": EMOJI.ACTIVITY,
        "name": "activity",
        "command": "/activity",
        "open": f"{EMOJI.ACTIVITY} What shall we do?",
        "pick": "Vote for something to do",
        "always": "The dice decide how well it goes.",
        "nothing": "There's nothing to do right now that the character can manage.",
        "done": EMOJI.ACTIVITY + " {label}",
        "chose_leave": "The community decided to **do nothing** and put their feet up.",
    },
}

MENU_KINDS = tuple(MENU_TEXT)


def today():
    return datetime.now().astimezone().date().isoformat()


def menu_limit(state, kind):
    """How many visits a day the game allows for this menu."""

    limit = state[f"{kind}_limit"]
    return DEFAULT_MENU_VISITS if limit is None else limit


def visits_used(state, kind):
    """How many times this menu has been opened today."""

    if state[f"{kind}_date"] != today():
        return 0

    return state[f"{kind}_uses"] or 0


def visits_left(state, kind):
    return max(0, menu_limit(state, kind) - visits_used(state, kind))


def menu_open(state, kind):
    """Is a vote for this menu open?"""

    return bool(state[f"{kind}_ends_at"])


def menu_due(state, kind, now=None):
    """Is this menu's open vote past its closing time?"""

    if not menu_open(state, kind):
        return False

    now = now or datetime.now(UTC)
    return datetime.fromisoformat(state[f"{kind}_ends_at"]) <= now + timedelta(minutes=1)


def saved_options(state, kind, character):
    """The open menu vote's options, as they were when it opened."""

    keys = [key for key in (state[f"{kind}_items"] or "").split(",") if key]
    return engine.menu_options(kind, character, keys)


def menu_problem(state, kind, character):
    """Why this menu can't be opened right now, or None if it can."""

    text = MENU_TEXT[kind]
    limit = menu_limit(state, kind)

    if not state["channel_id"]:
        return "The game hasn't started yet: an admin can use /start."

    if not character["alive"]:
        return "The character has died. Nothing more can happen until a new life starts."

    if menu_open(state, kind):
        return f"There's already a {text['name']} vote open! Vote in that one."

    if not limit:
        return f"The {text['name']} is turned off: an admin can change that with {text['command']}limit."

    if not visits_left(state, kind):
        return (
            f"{text['command']} has already been used {visits_used(state, kind)} time(s) "
            f"today (the limit is {limit}). Try again tomorrow."
        )

    if not engine.is_home(character):
        place = engine.place_of(character)
        return f"{place['emoji']} {place['name']}: the {text['name']} has to wait until the character is home."

    closed = engine.closed_menu(kind, character)

    if closed:
        return closed

    if len(engine.menu_options(kind, character)) < 2:
        return text["nothing"]

    return None


async def open_menu(bot, kind, user):
    """
    Post a menu vote in the game's channel, started by this user.
    Returns (problem, ends_at): a reason it couldn't open, or when it closes.
    """

    state = database.get_game_state()
    character = database.get_character()
    problem = menu_problem(state, kind, character)

    if problem:
        return problem, None

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return "I can't find the game's channel.", None

    options = engine.menu_options(kind, character)
    keys = [option["choice_key"] for option in options if not option.get("leave")]
    visit = (state[f"{kind}_visit"] or 0) + 1
    ends_at = datetime.now().astimezone() + timedelta(minutes=MENU_MINUTES)
    used = visits_used(state, kind)

    # Saved before posting, so two at once can't open two votes.
    database.update_game_state(
        **{
            f"{kind}_visit": visit,
            f"{kind}_items": ",".join(keys),
            f"{kind}_ends_at": ends_at.astimezone(UTC).isoformat(),
            f"{kind}_date": today(),
            f"{kind}_uses": used + 1,
        }
    )

    state = database.get_game_state()
    embed = menu_embed(kind, options, character, ends_at, player_name(user), state)

    try:
        message = await channel.send(
            **dress_embed(embed, character), view=MenuView(kind, visit, options)
        )
    except discord.HTTPException:
        # Nothing was posted: give the visit back.
        database.update_game_state(
            **{f"{kind}_items": None, f"{kind}_ends_at": None, f"{kind}_uses": used}
        )
        return "I couldn't post the vote in the game's channel.", None

    database.update_game_state(**{f"{kind}_message": message.id})

    # Opening a menu counts towards the opener's next personal token.
    database.remember_player_name(user.id, user.name)
    earned = earned_text(engine.count_interactions([user.id]))

    if earned:
        await channel.send(earned)

    return None, ends_at


async def close_menu(bot, kind):
    """Count a menu vote, do what won (if anything) and close it."""

    state = database.get_game_state()
    text = MENU_TEXT[kind]

    if not menu_open(state, kind):
        return

    # Closed first, so a second call (a restart, the hourly check) does nothing.
    database.update_game_state(
        **{f"{kind}_items": None, f"{kind}_message": None, f"{kind}_ends_at": None}
    )

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return

    await remove_buttons(channel, state[f"{kind}_message"])

    character = database.get_character()
    options = saved_options(state, kind, character)
    votes = database.get_menu_votes(kind, state[f"{kind}_visit"])
    winner = engine.menu_winner(votes)
    closed = f"{text['emoji']} The {text['name']} vote has closed."

    # Every menu vote counts towards the voter's next personal token.
    earned = earned_text(
        engine.count_interactions(database.get_user_menu_votes(kind, state[f"{kind}_visit"]))
    )

    if earned:
        await channel.send(earned)

    if not character["alive"]:
        await channel.send(f"{closed} There's nobody left to do it.")
    elif not votes:
        await channel.send(f"{closed} Nobody voted, so nothing happened.")
    elif winner is None or winner >= len(options):
        await channel.send(
            f"{closed} {votes_text(votes, options)}\n"
            "Nothing got more than half of the votes, so nothing happened."
        )
    elif options[winner].get("leave"):
        await channel.send(f"{closed} {votes_text(votes, options)}\n{text['chose_leave']}")
    elif options[winner].get("save_for"):
        news = engine.start_saving(options[winner])
        await channel.send(
            f"{closed} {votes_text(votes, options)}\n{news}\n{engine.savings_text(character)}"
        )
    else:
        report = engine.take_choice(kind, options[winner], votes, winner)

        if report["blocked"]:
            await channel.send(
                f"{closed} The community voted for **{options[winner]['label']}**, but "
                f"it can't happen any more ({'; '.join(report['blocked'])})."
            )
        else:
            await channel.send(**dress_embed(result_embed(report), report["character_after"]))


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


def choice_trait(choice):
    """The trait a choice gives (from its "sets" flags), or None."""

    for flag in choice.get("sets", {}).get("flags", []):
        if flag in engine.TRAITS:
            return engine.TRAITS[flag]

    return None


def menu_embed(kind, options, character, ends_at, opener, state):
    """The menu vote: each choice with its cost, what it does and the odds."""

    text = MENU_TEXT[kind]
    stamp = int(ends_at.timestamp())
    majority = round(engine.VOTE_SHARE_TO_PICK_MENU_CHOICE * 100)

    embed = discord.Embed(
        title=text["open"],
        description=(
            f"**{opener}** used {text['command']}. {text['pick']}: it only "
            f"happens if **more than {majority}%** of the votes pick it.\n"
            f"{text['always']}\n\n{EMOJI.VOTING_CLOSES} Voting closes <t:{stamp}:R>"
        ),
        color=discord.Color.gold() if kind == "shop" else discord.Color.green(),
    )

    # A long shop gets two lines a thing, to fit Discord's limits.
    compact = len(options) > MENU_OPTIONS_TO_SHOW_BRIEFLY

    for index, option in enumerate(options):
        letter = chr(65 + index)

        if option.get("leave"):
            embed.add_field(
                name=f"{letter}. {EMOJI.MENU_LEAVE} {option['label']}",
                value=option["description"],
                inline=False,
            )
            continue

        if option.get("save_for"):
            embed.add_field(
                name=f"{letter}. {option['label']}"[:256],
                value=f"{EMOJI.COST} **{option['save_for']}** money needed",
                inline=compact,
            )
            continue

        modifier = engine.option_modifier(option, character)
        effects = engine.resolve_effects(option["effects"], character)
        rewards = {s: v for s, v in effects.items() if engine.is_good(s, v)}
        costs = {s: v for s, v in effects.items() if not engine.is_good(s, v) and s != "money"}
        lines = [option["description"]]
        price = engine.money_cost(option, character)

        if price:
            lines.append(f"{EMOJI.COST} Costs **{price}** money")

        trait = choice_trait(option)

        if trait and kind == "shop":
            lines.append(f"{EMOJI.TRAIT} {trait['description']}")
        elif rewards:
            lines.append(f"{EMOJI.TRAIT} If it goes well: {describe_changes(rewards)}")

        if costs:
            lines.append(f"{EMOJI.ALWAYS_COSTS} Always: {describe_changes(costs)}")

        lines.append(
            f"{EMOJI.ROLL} **{engine.success_chance(modifier)}%** chance it goes well "
            f"(roll {format_modifier(modifier)})"
        )

        if compact:
            lines = [line for line in lines[1:] if not line.startswith(EMOJI.ALWAYS_COSTS)]

        embed.add_field(name=f"{letter}. {option['label']}", value="\n".join(lines), inline=False)

    locked = [
        f"• {entry['label']}: {'; '.join(reasons)}"
        for entry, reasons in engine.menu_locked(kind, character)
    ]

    if locked and kind != "activity" and len(embed.fields) < 25:
        embed.add_field(name="Not yet", value="\n".join(locked)[:1024], inline=False)

    if goal := engine.savings_text(character):
        embed.description = f"{embed.description}\n\n{goal}"

    embed.set_footer(
        text=f"{EMOJI.MONEY} {character['money']} money • {text['command']} left today: "
        f"{visits_left(state, kind)} of {menu_limit(state, kind)}"
    )

    return embed


def result_embed(report):
    """What a menu vote did, and how it went."""

    choice = report["choice"]
    result = report["result"]
    votes = report["votes"]

    embed = discord.Embed(
        title=MENU_TEXT[report["kind"]]["done"].format(label=choice["label"]),
        description=(
            f"**Votes:** {max(votes.values())} of {report['voter_count']}\n\n"
            f"**Dice roll:** {result['roll']} {format_modifier(result['modifier'])} "
            f"= **{result['total']}**/20\n\n"
            f"**Outcome:** {result['outcome']}\n\n"
            f"**What happened:**\n{result['narrative']}"
        ),
        color=(
            discord.Color.green()
            if result["level"] >= engine.HIGH_SUCCESS
            else discord.Color.orange()
        ),
    )

    if result["effects"]:
        embed.add_field(
            name=f"{EMOJI.EFFECTS} Effects", value=describe_changes(result["effects"]), inline=False
        )

    for flag in report["flag_changes"]:
        if flag in engine.TRAITS:
            trait = engine.TRAITS[flag]
            embed.add_field(
                name=f"{EMOJI.TRAIT} New: {trait['name']}", value=trait["description"], inline=False
            )
        elif flag in engine.MOODLETS:
            mood = engine.MOODLETS[flag]
            embed.add_field(
                name=f"{mood['emoji']} Now: {mood['name']}",
                value=f"{mood['description']} ({mood['days']} days)",
                inline=False,
            )

    standing = engine.rep_change_text(report["rep_changes"])

    if standing:
        embed.add_field(
            name=f"{EMOJI.STANDING_AFTER_MENU} Standing", value="\n".join(standing), inline=False
        )

    if report.get("goal_reached"):
        embed.add_field(
            name=f"{EMOJI.MONEY} Savings goal reached",
            value=f"Saved up and bought: **{choice['label']}**. What a feeling!",
            inline=False,
        )

    if report.get("place_news"):
        embed.add_field(
            name=f"{EMOJI.PLACE_NEWS} Away", value="\n".join(report["place_news"]), inline=False
        )

    if report["money_news"]:
        embed.add_field(
            name=f"{EMOJI.MONEY_NEWS} Investments",
            value="\n".join(report["money_news"]),
            inline=False,
        )

    if report["mark_news"]:
        embed.add_field(
            name=f"{EMOJI.MARK} Marks", value="\n".join(report["mark_news"]), inline=False
        )

    if report["experience_changes"]:
        embed.add_field(
            name=f"{EMOJI.EXPERIENCE} Life experience",
            value="\n".join(engine.experience_change_text(c) for c in report["experience_changes"]),
            inline=False,
        )

    for combo in report["combos"]:
        embed.add_field(
            name=f"{EMOJI.MOOD_COMBO} Moods fused", value=engine.combo_text(combo), inline=False
        )

    if result["sets"].get("income") is not None:
        embed.add_field(
            name=f"{EMOJI.JOB} Work",
            value=f"Now earning **{report['character_after']['income']}** a day.",
            inline=False,
        )

    add_long_field(
        embed, f"{EMOJI.STATUS_UPDATE} Character status", status_text(report["character_after"])
    )

    return fit_embed(embed)


class MenuButton(discord.ui.Button):
    def __init__(self, kind, visit, index, option):
        super().__init__(
            label=f"{chr(65 + index)}. {option['label']}"[:80],
            style=(
                discord.ButtonStyle.secondary
                if option.get("leave")
                else discord.ButtonStyle.primary
            ),
            custom_id=f"life_{kind}_{visit}_{index}",
        )

        self.kind = kind
        self.visit = visit
        self.index = index

    async def callback(self, interaction: discord.Interaction):
        state = database.get_game_state()
        name = MENU_TEXT[self.kind]["name"]

        if not menu_open(state, self.kind) or state[f"{self.kind}_visit"] != self.visit:
            await interaction.response.send_message(f"This {name} vote has closed!", ephemeral=True)
            return

        database.save_menu_vote(
            self.kind, self.visit, interaction.user.id, self.index, interaction.user.name
        )

        await interaction.response.send_message(
            f"Your {name} vote has been recorded! You can change it until the vote closes. "
            "It only happens if more than half of the votes agree.",
            ephemeral=True,
        )


class MenuView(GameView):
    def __init__(self, kind, visit, options):
        super().__init__(timeout=None)

        for index, option in enumerate(options):
            self.add_item(MenuButton(kind, visit, index, option))
