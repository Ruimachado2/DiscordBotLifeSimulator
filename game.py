import json
import math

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


# The first poll of the day is posted at this hour (the computer's local
# time). With a faster pace (/pace), the others are spread evenly
# through the day from there.
POST_HOUR = 9
PACES = (1, 2, 3, 4)


def poll_hours(pace):
    """The hours of the day polls change over at, for this many a day."""

    return sorted((POST_HOUR + k * 24 // pace) % 24 for k in range(pace))


def next_tick(pace, now=None):
    """When the next poll change-over is (an aware local datetime)."""

    now = now or datetime.now().astimezone()
    hours = poll_hours(pace)

    for days in range(2):
        for hour in hours:
            when = (now + timedelta(days=days)).replace(
                hour=hour, minute=0, second=0, microsecond=0
            )

            if when > now:
                return when

    return now + timedelta(days=1)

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

    if character.get("tokens"):
        lines.append(f"🎟️ Community tokens: {character['tokens']}")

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


def make_embed(event, day, character, omen=None, ends_at=None):
    description = event["description"]

    if ends_at:
        stamp = int(ends_at.timestamp())
        description += (
            f"\n\n⏰ Find out what happens <t:{stamp}:R>"
            if event.get("no_vote")
            else f"\n\n⏰ Voting closes <t:{stamp}:R>"
        )

    embed = discord.Embed(
        title=f"📖 {event['title']}",
        description=description,
        color=(
            discord.Color.red()
            if event.get("conditions")
            else discord.Color.blue()
        )
    )

    if omen:
        embed.add_field(
            name=f"{omen['emoji']} Omen: {omen['name']}",
            value=f"{omen['text']} Every roll today: "
                  f"**{format_modifier(omen['modifier'])}**",
            inline=False
        )

    for index, option in enumerate(available_options(event, character)):
        letter = chr(65 + index)

        if option.get("veto"):
            embed.add_field(
                name=f"{letter}. 🎟️ {option['label']}",
                value=option["description"],
                inline=False
            )
            continue

        if option.get("fate"):
            embed.add_field(
                name=f"{letter}. 🎲 {option['label']}",
                value=option["description"],
                inline=False
            )
            continue

        modifier = engine.option_modifier(
            option, character, engine.omen_modifiers(omen)
        )
        difficulty = engine.difficulty_of(option)[0]
        chance = engine.success_chance(modifier)

        lines = [
            option["description"],
            f"🎲 **{chance}%** chance it works "
            f"(roll {format_modifier(modifier)}"
            + (f", {difficulty.lower()}" if difficulty != "Normal" else "")
            + ")",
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

    if event.get("no_tokens") and character["tokens"]:
        embed.add_field(
            name="🎟️ Tokens don't work here",
            value="No vetoes and no lucky rerolls for this one.",
            inline=False
        )
    elif character["tokens"] and not event.get("no_vote"):
        embed.add_field(
            name=f"🎟️ Community tokens: {character['tokens']}",
            value="Vote to veto this event, or press 🍀 to spend a token "
                  "rerolling a failure (needs half of the voters).",
            inline=False
        )

    streak = character["vote_streak"]
    footer = f"Day {day}"
    season = engine.current_season()

    if season:
        footer += f" • {season['emoji']} {season['name']}"

    if streak:
        footer += f" • Turnout streak: {streak} day(s)"

    footer += (
        f"\nAll agree ({engine.UNANIMOUS_MIN_VOTERS}+ voters): "
        f"+{engine.UNANIMOUS_BONUS} • Close split: {engine.TORN_PENALTY} • "
        f"{engine.STREAK_DAYS}+ days with {engine.STREAK_MIN_VOTERS}+ "
        f"voters: +{engine.STREAK_BONUS} • every "
        f"{engine.TOKEN_EVERY} streak days: a token\n"
        "Chances are before these voting bonuses."
    )

    embed.set_footer(text=footer)

    return embed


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


# -----------------------------------
# EPITAPH VOTE
# -----------------------------------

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


async def find_channel(bot, channel_id):
    if not channel_id:
        return None

    channel = bot.get_channel(channel_id)

    if channel is None:
        try:
            channel = await bot.fetch_channel(channel_id)
        except discord.HTTPException:
            return None

    return channel


# -----------------------------------
# THE POLL CYCLE
# -----------------------------------

async def tick(bot):
    """
    A poll change-over (at the times /pace sets): close the open poll,
    close an epitaph vote, and post the next poll.
    """

    state = database.get_game_state()

    if state["active"]:
        await finish_day(bot)

    if pending_epitaph():
        await settle_epitaph(bot)

    state = database.get_game_state()
    channel = await find_channel(bot, state["channel_id"])

    if channel and not state["active"]:
        await start_day(bot, channel)


async def start_day(bot, channel):
    state = database.get_game_state()

    if state["active"]:
        return False

    character = database.get_character()

    if not character["alive"]:
        return False

    vetoed = [e for e in (state["vetoed"] or "").split(",") if e]
    event = choose_event(character, exclude=vetoed)
    shown = engine.personalise(event, character)
    day = character["day"]
    omen = engine.omen_for(character)

    end_time = next_tick(state["pace"] or 1)

    database.update_game_state(
        active=1,
        current_event=event["id"],
        channel_id=channel.id,
        ends_at=end_time.astimezone(timezone.utc).isoformat(),
        omen=omen["id"] if omen else None
    )

    embed = make_embed(shown, day, character, omen, end_time)

    send = dress_embed(embed, character)

    if not event.get("no_vote"):
        # Nobody gets a say on a no-vote night: no buttons then.
        send["view"] = VotingView(shown, day, character)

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

    if report["lucky"]:
        first, second = report["lucky"]
        roll_line = (f"🍀 **Lucky token used:** rolled {first}, rerolled "
                     f"{second} (the better one counts)\n") + roll_line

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

    if report["token_earned"]:
        embed.add_field(
            name="🎟️ Token earned!",
            value=f"{report['streak']} days of great turnout. The community "
                  f"now has {report['after']['tokens']} token(s).",
            inline=False
        )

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
    awards = engine.voter_awards(database.get_voter_stats())

    if awards:
        embed.add_field(
            name="🏅 Voter awards",
            value="\n".join(f"{title}: **{name}** ({text})"
                            for title, name, text in awards),
            inline=False
        )

    embed.set_footer(text="Vote on an epitaph below. An admin can use "
                          "/start to begin a new life.")

    return embed


async def finish_day(bot):
    state = database.get_game_state()

    if not state["active"]:
        return

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return

    character = database.get_character()
    day = character["day"]

    event = next(
        (e for e in EVENTS if e["id"] == state["current_event"]),
        None
    )

    if event is None:
        return

    event = engine.personalise(event, character)
    options = available_options(event, character)
    omen = engine.omen_by_id(state["omen"])

    if event.get("no_vote"):
        votes = {}
        winning_option = engine.no_vote_choice(event, character)
        report = engine.play_day(event, winning_option, omen=omen)
    else:
        votes = database.get_votes(day)

        if votes:
            winning_option, _ = pick_winner(votes)
        else:
            winning_option = None

        report = engine.play_day(
            event, winning_option, votes=votes, omen=omen,
            lucky=lucky_armed(day, votes)
        )

        if not report["vetoed"]:
            database.add_voter_credit(engine.credit_voters(
                database.get_user_votes(day), options, winning_option,
                report["result"]
            ))

    report["option_index"] = winning_option

    if report["vetoed"]:
        await veto(channel, state, event, day)
        await start_day(bot, channel)
        return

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
        await start_epitaph_vote(channel, report)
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

    await close_poll(channel, state)
    database.update_game_state(vetoed="")


async def close_poll(channel, state):
    """Take the buttons off the poll and mark it closed."""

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
        ends_at=None,
        omen=None
    )


async def veto(channel, state, event, day):
    """The community spent a token to throw today's event away."""

    tokens = database.get_character()["tokens"]

    await channel.send(
        f"🎟️ **Vetoed!** The community spent a token to skip "
        f"*{event['title']}*. Here's something else instead. "
        f"({tokens} token(s) left)"
    )

    await close_poll(channel, state)
    database.clear_votes(day)
    vetoed = [e for e in (state["vetoed"] or "").split(",") if e]
    database.update_game_state(vetoed=",".join(vetoed + [event["id"]]))
