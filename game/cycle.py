"""
The poll cycle: posting the day's poll, finishing it (votes, dice,
results), vetoes, and the scheduled change-over (tick).
"""

import asyncio
from collections import defaultdict
from datetime import UTC, datetime, timedelta

import discord

import database
import engine
from engine import EMOJI, available_options, choose_event
from events import EVENTS

from .channel import find_channel
from .embeds import death_embed, life_story_embed, make_embed, results_embed
from .epitaph import pending_epitaph, settle_epitaph, start_epitaph_vote
from .identity import dress_embed, show_portrait
from .schedule import crazy_hours_text, crazy_on, next_tick
from .text import (
    achievements_text,
    add_long_field,
    earned_text,
    fit_embed,
    status_text,
    upkeep_text,
)
from .views import VotingView, lucky_armed

# How many names the "Voted for this" message has room for.
BLAMED_SHOWN = 60

# One lock per game, so a poll is never posted and closed at the same
# time: see start_day() and finish_day().
_poll_locks: defaultdict[int, asyncio.Lock] = defaultdict(asyncio.Lock)


async def tick(bot):
    """
    A poll change-over (at the hours /pace and crazy days set): close
    the open poll, close an epitaph vote, and post the next poll.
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


def crazy_notice(state, day):
    """
    What a poll posted on this date says about crazy days, as (title,
    text), or None: that today is one, or a warning that tomorrow is.
    """

    today = crazy_on(day, state)

    if today:
        return (
            f"{today['emoji']} CRAZY DAY: {today['name']}",
            f"{today['text']} A new poll {crazy_hours_text()}!",
        )

    tomorrow = crazy_on(day + timedelta(days=1), state)

    if tomorrow:
        return (
            f"{tomorrow['emoji']} Crazy Day tomorrow: {tomorrow['name']}",
            f"{tomorrow['text']} Tomorrow there's a new poll {crazy_hours_text()}.",
        )

    return None


def poll_lock():
    """
    The current game's lock. Held while a poll is posted or closed: take
    it for anything that mustn't happen in the middle of either.
    """

    return _poll_locks[database.current_game()]


async def start_day(bot, channel):
    """Post a new poll, unless one is open. False if none was posted."""

    async with poll_lock():
        return await post_poll(bot, channel)


async def post_poll(bot, channel):
    """start_day() for a caller that already holds poll_lock()."""

    state = database.get_game_state()

    if state["active"]:
        return False

    character = database.get_character()

    if not character["alive"]:
        return False

    vetoed = [e for e in (state["vetoed"] or "").split(",") if e]
    event = choose_event(character, exclude=vetoed)
    shown = engine.personalise_event(event, character)
    day = character["day"]
    omen = engine.omen_for(character)

    # The first poll of a game is posted before the channel is saved.
    channel_before = state["channel_id"]
    state = {**state, "channel_id": channel.id}
    end_time = next_tick(state)
    crazy = crazy_notice(state, datetime.now().astimezone().date())

    database.update_game_state(
        active=1,
        current_event=event["id"],
        channel_id=channel.id,
        ends_at=end_time.astimezone(UTC).isoformat(),
        omen=omen["id"] if omen else None,
    )

    embed = make_embed(shown, day, character, omen, end_time, crazy)

    if mark_high_stakes(day):
        embed.add_field(
            name=f"{EMOJI.HIGH_STAKES} High stakes",
            value=(
                f"This week's big decision: whatever happens counts "
                f"×{engine.HIGH_STAKES_MULTIPLIER:g}, good and bad."
            ),
            inline=False,
        )

    send = show_portrait(dress_embed(embed, character), event, character)

    if not event.get("no_vote"):
        # Nobody gets a say on a no-vote night: no buttons then.
        send["view"] = VotingView(shown, day, character)

    try:
        message = await channel.send(**send)

    except BaseException:
        # Nobody saw this poll, so it mustn't stay open and be played.
        mark_poll_closed()
        database.update_game_state(channel_id=channel_before)
        raise

    database.update_game_state(message_id=message.id)

    return True


def mark_high_stakes(day):
    """
    Is the poll for this day high stakes? The first poll posted on the
    high-stakes weekday becomes it (engine/moments.py).
    """

    today = datetime.now().astimezone().date()
    last = database.get_high_stakes()

    if last and last["day"] == day:
        return True

    if engine.is_high_stakes_date(today) and (not last or last["date"] != today.isoformat()):
        database.set_high_stakes(day, today.isoformat())
        return True

    return False


def poll_stakes(day):
    last = database.get_high_stakes()
    return engine.HIGH_STAKES_MULTIPLIER if last and last["day"] == day else 1


def predictions_text(right):
    """Who guessed the roll right with /predict, and what they earned."""

    if not right:
        return ""

    lines = []

    for user_id, guess, earned in right:
        reward = f" and earned a personal token {EMOJI.PERSONAL_TOKEN}" if earned else ""
        lines.append(f"{EMOJI.PREDICTION} <@{user_id}> called {engine.PREDICTIONS[guess]}{reward}.")

    return "\n".join(lines)


async def finish_day(bot):
    """
    Close the open poll and post the results. Posting takes a moment, so
    a second call in the meantime (/nextday twice, or with the hourly
    check) waits, then leaves alone: it must never play a day twice.
    """

    asked_for = database.get_game_state()["message_id"]

    async with poll_lock():
        # Closed, or replaced by a new poll (a veto), while waiting.
        if database.get_game_state()["message_id"] == asked_for:
            await _finish_day(bot)


async def _finish_day(bot):
    state = database.get_game_state()

    if not state["active"]:
        return

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return

    character = database.get_character()
    day = character["day"]

    event = next((e for e in EVENTS if e["id"] == state["current_event"]), None)

    if event is None:
        return

    event = engine.personalise_event(event, character)
    options = available_options(event, character)
    omen = engine.omen_by_id(state["omen"])

    stakes = poll_stakes(day)
    user_votes = {}

    if event.get("no_vote"):
        votes = {}
        winning_option = engine.no_vote_choice(event, character)
        report = engine.play_day(event, winning_option, omen=omen, stakes=stakes)
    else:
        # Credit goes by how people really voted, before hexes and possession.
        user_votes = database.get_user_votes(day)

        # Players' hexes on each other (possess, mute, swap), then maybe
        # a random possession on top.
        hexed = engine.apply_hexes(day, options)
        current = database.get_user_votes(day)
        possession = engine.possess(current, options, engine.possession_weights(current, day))

        if possession:
            database.move_vote(day, possession["voter"], possession["now"])

        votes = database.get_votes(day)

        # Votes are weighed by how the character feels about each player.
        if votes:
            winning_option, _ = engine.pick_poll_winner(database.get_user_votes(day), day)
        else:
            winning_option = None

        report = engine.play_day(
            event,
            winning_option,
            votes=votes,
            omen=omen,
            lucky=lucky_armed(day, votes),
            stakes=stakes,
        )

        if not report["vetoed"]:
            database.add_voter_credit(
                engine.credit_voters(user_votes, options, winning_option, report["result"])
            )

        if possession:
            report["possession"] = possession_text(
                possession,
                options,
                votes,
                winning_option,
                pib=engine.DEMON_FLAG in database.get_character()["flags"],
            )

        # Loud voices are settled, and every vote counts towards the
        # voter's next personal token.
        final = database.get_user_votes(day)
        loud = engine.settle_loud_voices(day, final, winning_option, report["result"])
        earned = earned_text(engine.count_interactions(user_votes))

        # Players who guessed how the roll would go (/predict).
        guessed = ""

        if report["result"]:
            guessed = predictions_text(
                engine.settle_predictions(database.get_predictions(day), report["result"])
            )

        report["tokens_earned"] = "\n".join(
            line for line in (*hexed, *report["sponsors"], *loud, earned, guessed) if line
        )

    report["option_index"] = winning_option

    if report["vetoed"]:
        database.clear_predictions()  # guesses were for the event thrown away
        await veto(channel, state, event, day)
        await post_poll(bot, channel)
        return

    # The day has been played, so the poll is closed before anything is
    # posted: a message that fails must never get the day played again.
    mark_poll_closed()
    database.clear_predictions()
    database.update_game_state(vetoed="")
    await remove_buttons(channel, state)

    if report["result"]:
        await channel.send(**dress_embed(results_embed(report, votes), report["character_before"]))
    elif report["achievements"]:
        await channel.send(f"{EMOJI.ACHIEVEMENT} " + achievements_text(report["achievements"]))
    else:
        await channel.send("Nobody voted today! The day passes without a decision.")

    if report["died"]:
        await channel.send(
            **dress_embed(death_embed(report), report["character_after"], large=True)
        )

        await channel.send(embed=life_story_embed(report))

        # A deadly option that killed: the channel sees who voted for it.
        blamed = engine.blamed_voters(user_votes, winning_option)

        if report["result"] and report["result"]["deadly"] and blamed:
            await channel.send(blamed_text(blamed), allowed_mentions=discord.AllowedMentions.none())

        await start_epitaph_vote(channel, report)
    else:
        embed = discord.Embed(
            title=f"{EMOJI.END_OF_DAY} End of day {day}", color=discord.Color.blurple()
        )

        if report["upkeep"]:
            embed.add_field(
                name=f"{EMOJI.DAILY_LIFE} Daily life", value=upkeep_text(report), inline=False
            )

        spells = spells_ended_text(report)

        if spells:
            embed.add_field(name=f"{EMOJI.SPELLS} Spells", value=spells, inline=False)

        if report["birthday"]:
            age = report["character_after"]["age"]
            text = f"The character is now {age}."

            if engine.stage_of(age) != engine.stage_of(age - 1):
                text += f" A new chapter begins: **{engine.stage_name(age)}**."

            embed.add_field(name=f"{EMOJI.BIRTHDAY} Happy birthday!", value=text, inline=False)

        add_long_field(
            embed,
            f"{EMOJI.STATUS_UPDATE} Character status",
            status_text(report["character_after"]),
        )

        await channel.send(**dress_embed(fit_embed(embed), report["character_after"]))


def blamed_text(blamed):
    """Who voted for a deadly option, short enough for one message."""

    names = ", ".join(f"<@{user}>" for user in blamed[:BLAMED_SHOWN])

    if len(blamed) > BLAMED_SHOWN:
        names += f" and {len(blamed) - BLAMED_SHOWN} more"

    return f"{EMOJI.BLAMED} **Voted for this:** {names}"


def mark_poll_closed():
    database.update_game_state(
        active=0, current_event=None, message_id=None, ends_at=None, omen=None
    )


async def remove_buttons(channel, state):
    if state["message_id"]:
        try:
            poll_message = await channel.fetch_message(state["message_id"])

            await poll_message.edit(view=None)

        except discord.HTTPException:
            pass


async def veto(channel, state, event, day):
    """The community spent a token to throw today's event away."""

    tokens = database.get_character()["tokens"]

    # Saved before anything is posted, as in _finish_day().
    mark_poll_closed()
    database.clear_votes(day)
    vetoed = [e for e in (state["vetoed"] or "").split(",") if e]
    database.update_game_state(vetoed=",".join([*vetoed, event["id"]]))
    await remove_buttons(channel, state)

    await channel.send(
        f"{EMOJI.VETO} **Vetoed!** The community spent a token to skip "
        f"*{event['title']}*. Here's something else instead. "
        f"({tokens} token(s) left)"
    )


def possession_text(possession, options, votes, winner, pib=False):
    """The reveal of the day's possessed voter, for the results."""

    def name(index):
        return f"**{chr(65 + index)}. {options[index]['label']}**"

    text = (
        f"{'Pib did it! ' if pib else ''}<@{possession['voter']}> was possessed! Their vote for {name(possession['was'])} "
        f"was secretly turned into a vote for {name(possession['now'])}."
    )

    if engine.possession_changed_result(votes, possession, winner):
        return text + " **It changed the community's decision.**"

    return text + " Luckily, it didn't change the result."


def spells_ended_text(report):
    """Blessings and curses that ended overnight, and curses that backfired."""

    lines = []

    if report["backfires"]:
        names = ", ".join(f"**{name}**" for name in report["backfires"])
        lines.append(
            f"{EMOJI.CURSE_BACKFIRE} The natural {engine.ROLL_TO_BREAK_CURSES} broke the curse and sent it back: "
            f"{names} lost every token they had, and the character trusts them a bit less."
        )

    ended = [engine.SPELLS[flag]["name"] for flag in report["spells_ended"]]

    if ended:
        lines.append("Wore off: " + ", ".join(ended))

    return "\n".join(lines)
