import discord
from datetime import datetime, timedelta, timezone
from pathlib import Path

import database
import engine
from events import EVENTS
from engine import (
    MAX_MODIFIER,
    available_options,
    choose_event,
    format_modifier,
    pick_winner,
)


POLL_DURATION = 24

# Pictures the admin uploads for a life are kept here (Discord's own
# attachment links expire after a day or so).
IMAGE_DIR = Path("data/images")
IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".gif", ".webp")
IMAGE_MAX_BYTES = 8 * 1024 * 1024
LIFE_NAME_MAX = 80


# -----------------------------------
# A LIFE'S NAME AND PICTURE
# -----------------------------------

async def save_life_image(attachment, life):
    """
    Save an uploaded picture or GIF for a life and return its path.
    Raises ValueError with a message for the admin if it isn't usable.
    """

    suffix = Path(attachment.filename).suffix.lower()

    if suffix not in IMAGE_TYPES or not (
        attachment.content_type or "image/"
    ).startswith("image/"):
        raise ValueError("That isn't a picture. Use a PNG, JPG, GIF or WEBP.")

    if attachment.size > IMAGE_MAX_BYTES:
        raise ValueError("That picture is too big (8 MB at most).")

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    for old in IMAGE_DIR.glob(f"life_{life}.*"):
        old.unlink()

    path = IMAGE_DIR / f"life_{life}{suffix}"
    await attachment.save(path)

    return str(path)


async def set_life_identity(name=None, image=None, image_url=None):
    """
    Give the current life a name and/or picture (an uploaded attachment
    or a direct https link). Returns an error message, or None.
    """

    character = database.get_character()
    values = {}

    if name is not None:
        name = name.strip()

        if not name or len(name) > LIFE_NAME_MAX:
            return f"The name must be 1 to {LIFE_NAME_MAX} characters."

        values["life_name"] = name

    if image is not None:
        try:
            values["life_image"] = await save_life_image(
                image, character["life"]
            )
        except ValueError as error:
            return str(error)

    elif image_url:
        if not image_url.startswith("https://"):
            return "The image link must start with https://"

        values["life_image"] = image_url

    if values:
        database.set_character(**values)

    return None


def image_attachment(image):
    """(url for an embed, discord.File to send with it or None)."""

    if not image:
        return None, None

    if image.startswith("https://"):
        return image, None

    path = Path(image)

    if not path.exists():
        return None, None

    filename = "life" + path.suffix
    return f"attachment://{filename}", discord.File(path, filename=filename)


def dress_embed(embed, character, large=False):
    """
    Put the life's name on an embed and its picture as a thumbnail (or
    as a big image). Returns the keyword arguments to send it with.
    """

    embed.set_author(name=engine.life_name(character))
    url, file = image_attachment(character.get("life_image"))
    kwargs = {"embed": embed}

    if url:
        if large:
            embed.set_image(url=url)
        else:
            embed.set_thumbnail(url=url)

    if file:
        kwargs["file"] = file

    return kwargs

STAT_LABELS = {
    "happiness": "😊 Happiness",
    "health": "❤️ Health",
    "intelligence": "🧠 Intelligence",
    "social": "👥 Social",
    "money": "💰 Money",
    "stress": "😰 Stress",
}


def describe_changes(changes):
    return ", ".join(
        f"{STAT_LABELS[stat].split(' ', 1)[1]} {format_modifier(amount)}"
        for stat, amount in changes.items()
    )


def status_text(character):
    """The character sheet, shared by the results and /status."""

    living, rent = engine.LIVING.get(
        character["living"], (character["living"], 0)
    )

    lines = [
        f"{STAT_LABELS[stat]}: {character[stat]}/100"
        for stat in engine.BOUNDED_STATS
    ]

    form = engine.form_of(character)

    if character["form"] != "human":
        lines.insert(0, f"{form['emoji']} **{form['name']}**: "
                        f"{form['description']}")

    lines.append(f"{STAT_LABELS['money']}: {character['money']}")
    lines.append(
        f"🏠 {living} • 💼 Income {character['income']}/day"
        f" • 🧾 Rent {rent}/day"
    )

    family = engine.family_text(character)

    if family:
        lines.append(f"👪 {family}")

    for _, trait in engine.traits_of(character):
        lines.append(f"✨ {trait['name']}: {trait['description']}")

    return "\n".join(lines)


def trait_changes_text(report):
    """Traits gained or lost today (other flags stay hidden)."""

    lines = []

    for change in report["flag_changes"]:
        trait = engine.TRAITS.get(change.lstrip("-"))

        if trait:
            verb = "Lost" if change.startswith("-") else "New trait"
            lines.append(
                f"{verb}: **{trait['name']}** ({trait['description']})"
            )

    return "\n".join(lines)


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

        if option.get("fate"):
            embed.add_field(
                name=f"{letter}. 🎲 {option['label']}",
                value=option["description"],
                inline=False
            )
            continue

        modifier = engine.option_modifier(option, character)
        difficulty = engine.difficulty_of(option)[0]

        lines = [
            option["description"],
            f"🎲 Roll modifier: **{format_modifier(modifier)}**"
            + (f" ({difficulty.lower()})" if difficulty != "Normal" else ""),
        ]

        cost = engine.money_cost(option, character)

        if cost:
            lines.append(f"💸 Costs **{cost}** money")

        if option.get("deadly"):
            lines.append("☠️ **Deadly:** a natural 1 means death")

        embed.add_field(
            name=f"{letter}. {option['label']}",
            value="\n".join(lines),
            inline=False
        )

    if event.get("no_vote"):
        embed.add_field(
            name="🌕 No vote tonight",
            value="The full moon is up. Nobody gets a say in what happens "
                  "next. Find out tomorrow.",
            inline=False
        )

    streak = character["vote_streak"]
    footer = f"Day {day} • Voting closes in {POLL_DURATION} hours"

    if streak:
        footer += f" • Turnout streak: {streak} day(s)"

    footer += (
        f"\nAll agree ({engine.UNANIMOUS_MIN_VOTERS}+ voters): "
        f"+{engine.UNANIMOUS_BONUS} • Close split: {engine.TORN_PENALTY} • "
        f"{engine.STREAK_DAYS}+ days with {engine.STREAK_MIN_VOTERS}+ "
        f"voters: +{engine.STREAK_BONUS}"
    )

    embed.set_footer(text=footer)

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

    character = database.get_character()

    if not character["alive"]:
        return False

    event = choose_event(character)
    day = character["day"]

    end_time = datetime.now(timezone.utc) + timedelta(hours=POLL_DURATION)

    database.update_game_state(
        active=1,
        current_event=event["id"],
        channel_id=channel.id,
        ends_at=end_time.isoformat()
    )

    embed = make_embed(event, day, character)

    send = dress_embed(embed, character)

    if not event.get("no_vote"):
        # Nobody gets a say on a no-vote night: no buttons then.
        send["view"] = VotingView(event, day, character)

    message = await channel.send(**send)

    database.update_game_state(
        message_id=message.id
    )

    return True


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
        decision = f"🎲 Let fate decide... fate chose **{option['label']}**"
    elif report["no_vote"]:
        decision = f"🌕 Nobody had a say. **{option['label']}**"

    vote_line = (
        "" if report["no_vote"]
        else f"**Votes:** {votes.get(report['option_index'], 0)}\n\n"
    )

    embed = discord.Embed(
        title="🎲 The Results Are In!",
        description=(
            f"**Community decision:** {decision}\n\n"
            f"{vote_line}"
            f"{roll_line}\n\n"
            f"**Outcome:** {result['outcome']}\n\n"
            f"**What happened:**\n{result['narrative']}"
        ),
        color=(
            discord.Color.green()
            if level >= engine.SUCCESS
            else discord.Color.orange()
        )
    )

    # Explain where the modifier came from.
    if result["modifiers"]:
        modifier_text = "\n".join(
            f"{reason}: {format_modifier(amount)}"
            for reason, amount in result["modifiers"]
        )

        if result["modifier_capped"]:
            modifier_text += f"\n(capped at ±{MAX_MODIFIER})"

        embed.add_field(
            name="🎯 Roll modifiers",
            value=modifier_text,
            inline=False
        )

    if result["effects"]:
        embed.add_field(
            name="📊 Effects",
            value=describe_changes(result["effects"]),
            inline=False
        )

    if report["form_change"]:
        new = engine.FORMS[report["form_change"][1]]
        embed.add_field(
            name=f"{new['emoji']} Transformation!",
            value=(f"The character is now a **{new['name'].lower()}**: "
                   f"{new['description'].lower()}."
                   if report["form_change"][1] != "human"
                   else "The character is human again!"),
            inline=False
        )

    traits = trait_changes_text(report)

    if traits:
        embed.add_field(name="✨ Traits", value=traits, inline=False)

    if report["achievements"]:
        embed.add_field(
            name="🏆 Achievement unlocked!",
            value=achievements_text(report["achievements"]),
            inline=False
        )

    # Show voting statistics.
    options = available_options(report["event"], report["before"])

    vote_text = "\n".join(
        f"{chr(65 + index)}. {choice['label']}: **{votes.get(index, 0)} votes**"
        for index, choice in enumerate(options)
    )

    if not report["no_vote"]:
        embed.add_field(
            name="🗳️ Voting results", value=vote_text, inline=False
        )

    return embed


def achievements_text(achievements):
    return "\n".join(
        f"**{a['name']}**: {a['description']}" for a in achievements
    )


def legacy_text(legacy):
    """What a new character inherited, for the /start message."""

    trait = engine.TRAITS[legacy["heirloom"]]
    text = (
        f"They inherit the **{trait['name']}** from life "
        f"#{legacy['from_life']}"
    )

    if legacy["inheritance"]:
        text += f" and **{legacy['inheritance']}** money"

    return text + "."


def upkeep_text(report):
    return "\n".join(
        f"{reason}: {describe_changes(changes)}"
        for reason, changes in report["upkeep"]
    )


def death_embed(report):
    character = report["after"]
    history = database.get_history()

    highlights = "\n".join(
        f"Day {row['day']}: {row['event_title']} ({row['outcome']})"
        for row in history[:5]
    ) or "Nothing much happened."

    embed = discord.Embed(
        title="🪦 Rest in Peace",
        description=(
            f"**{report['cause']}.**\n\n"
            f"They lived to the age of **{character['age']}**, "
            f"surviving {character['day']} days of community decisions."
        ),
        color=discord.Color.dark_grey()
    )

    life = report["life"]

    embed.add_field(name="Final moments", value=highlights, inline=False)
    embed.add_field(
        name="Final stats", value=status_text(character), inline=False
    )

    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a] for a in life["achievements"]
        if a in engine.ACHIEVEMENTS_BY_ID
    ]
    embed.add_field(
        name=f"🏆 Life score: {life['score']}",
        value=(
            f"{life['days']} days lived, {len(unlocked)} achievement(s)"
            + (": " + ", ".join(a["name"] for a in unlocked) if unlocked else "")
        ),
        inline=False
    )

    heirloom = engine.TRAITS[life["heirloom"]]
    embed.add_field(
        name="🎁 Passed on",
        value=(
            f"The next character inherits the **{heirloom['name']}**"
            + (f" and {life['inheritance']} money" if life["inheritance"]
               else "")
            + "."
        ),
        inline=False
    )
    embed.set_footer(text="An admin can use /start to begin a new life.")

    return embed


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

    if event.get("no_vote"):
        votes = {}
        winning_option = engine.no_vote_choice(event, character)
        report = engine.play_day(event, winning_option)
    else:
        votes = database.get_votes(day)

        if votes:
            winning_option, _ = pick_winner(votes)
        else:
            winning_option = None

        report = engine.play_day(event, winning_option, votes=votes)
    report["option_index"] = winning_option

    if report["result"]:
        await channel.send(**dress_embed(
            results_embed(report, votes), report["before"]
        ))
    elif report["achievements"]:
        await channel.send(
            "🏆 " + achievements_text(report["achievements"])
        )
    else:
        await channel.send(
            "Nobody voted today! The day passes without a decision."
        )

    if report["died"]:
        await channel.send(**dress_embed(
            death_embed(report), report["after"], large=True
        ))
    else:
        embed = discord.Embed(
            title=f"🌙 End of day {day}",
            color=discord.Color.blurple()
        )

        if report["upkeep"]:
            embed.add_field(
                name="🧾 Daily life",
                value=upkeep_text(report),
                inline=False
            )

        if report["birthday"]:
            age = report["after"]["age"]
            text = f"The character is now {age}."

            if engine.stage_of(age) != engine.stage_of(age - 1):
                text += f" A new chapter begins: **{engine.stage_name(age)}**."

            embed.add_field(
                name="🎂 Happy birthday!", value=text, inline=False
            )

        embed.add_field(
            name="📈 Character status",
            value=status_text(report["after"]),
            inline=False
        )

        await channel.send(**dress_embed(embed, report["after"]))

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
