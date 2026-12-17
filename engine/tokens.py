"""
Personal tokens (data/tokens.py): each player's own tokens, earned by
playing, and how the character feels about them (favour). Players spend
tokens with /token, one action a day, always in public: kind actions
raise their favour and mean ones lower it. A disliked player's vote
counts for less and they are likelier to be possessed; a favoured one
wins ties.

The first things to spend them on are spells: blessings and curses that
work like traits for a few days. A natural 20 breaks every curse and
sends it back at whoever cast it.
"""

import random
from collections.abc import Iterable
from typing import cast

import database

from .data.constants import COMMUNITY_TOKENS_MAX, MILD_SUCCESS
from .data.emojis import EMOJI
from .data.tokens import (
    BACKFIRE_FAVOUR,
    BLESS_FAVOUR,
    BLESSINGS,
    CURSE_FAVOUR,
    CURSES,
    DISLIKED_POSSESSION_FACTOR,
    DISLIKED_VOTE_WEIGHT,
    DONATE_FAVOUR,
    EXORCISE_FAVOUR,
    FAVOUR_MAX,
    FAVOUR_MIN,
    FAVOUR_TO_BE_DISLIKED,
    FAVOUR_TO_BE_FAVOURED,
    FAVOUR_WORDS,
    INTERACTIONS_TO_GET_TOKEN,
    LOUD_BLAMED_FAVOUR,
    LOUD_VOTE_WEIGHT,
    NAME_MAX_LENGTH,
    NAMEABLE,
    PERSONAL_TOKENS_MAX,
    PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN,
    ROLL_TO_BREAK_CURSES,
    SPELLS,
    SPONSOR_BONUS,
    SPONSOR_BONUS_MAX,
    SPONSOR_FAVOUR,
)
from .effects import apply_flag_changes
from .options import available_options
from .types import Character, Event, Modifier, RollResult, Row, TokenAction, UserVotes

SPELL_ACTIONS = ("curse", "bless")


def player(user_id: int) -> Row:
    """A player's row in this life: tokens, favour, interactions, name..."""

    return cast(Row, database.get_player(user_id))


# Earning tokens


def count_interactions(user_ids: Iterable[int]) -> list[tuple[int, int]]:
    """
    Count one interaction for each of these players (a vote, opening a
    menu...). Every INTERACTIONS_TO_GET_TOKEN earns a token, up to
    PERSONAL_TOKENS_MAX. Returns (user_id, tokens now) for those who
    earned one.
    """

    earned = []

    for user_id in user_ids:
        row = player(user_id)
        interactions = row["interactions"] + 1
        tokens = row["tokens"]

        if interactions % INTERACTIONS_TO_GET_TOKEN == 0 and tokens < PERSONAL_TOKENS_MAX:
            tokens += 1
            earned.append((user_id, tokens))

        database.set_player(user_id, interactions=interactions, tokens=tokens)

    return earned


# Favour


def change_favour(user_id: int, amount: int) -> int:
    """Change how the character feels about a player; returns the new favour."""

    favour = max(FAVOUR_MIN, min(FAVOUR_MAX, player(user_id)["favour"] + amount))
    database.set_player(user_id, favour=favour)
    return favour


def favour_word(favour: int) -> str:
    """What a favour is called ("Likes you", "Wary of you"...)."""

    return next(word for limit, word in FAVOUR_WORDS if favour <= limit)


def vote_weight(user_id: int, day: int | None = None) -> float:
    """
    How much a player's vote counts: less when the character dislikes
    them, more when they used their loud voice on this day.
    """

    weight = DISLIKED_VOTE_WEIGHT if player(user_id)["favour"] <= FAVOUR_TO_BE_DISLIKED else 1.0

    if day is not None and user_id in acting_today("loud", day):
        weight *= LOUD_VOTE_WEIGHT

    return weight


def weigh_votes(user_votes: UserVotes, day: int | None = None) -> dict[int, float]:
    """{option_index: weighted votes} from {user_id: option_index} on this day."""

    weighted: dict[int, float] = {}

    for user_id, index in user_votes.items():
        weighted[index] = weighted.get(index, 0) + vote_weight(user_id, day)

    return weighted


def pick_poll_winner(user_votes: UserVotes, day: int | None = None) -> tuple[int, list[int]]:
    """
    The winning option from {user_id: option_index}, with votes weighed
    by favour and loud voices, and the options that tied. A tie goes to
    an option a favoured player voted for, if there is one; otherwise
    it's random.
    """

    weighted = weigh_votes(user_votes, day)
    highest = max(weighted.values())
    tied = [index for index, count in weighted.items() if count == highest]
    favoured = [
        index
        for index in tied
        if any(
            user_votes[user] == index and player(user)["favour"] >= FAVOUR_TO_BE_FAVOURED
            for user in user_votes
        )
    ]

    return random.choice(favoured or tied), tied


def possession_weights(user_ids: Iterable[int], day: int | None = None) -> dict[int, float]:
    """
    How likely each voter is to be the possessed one: disliked players
    more, and never someone who exorcised themselves on this day.
    """

    safe = acting_today("exorcise", day) if day is not None else set()

    return {
        user_id: 0.0
        if user_id in safe
        else DISLIKED_POSSESSION_FACTOR
        if player(user_id)["favour"] <= FAVOUR_TO_BE_DISLIKED
        else 1.0
        for user_id in user_ids
    }


# Spending tokens


def acting_today(action: str, day: int) -> set[int]:
    """The players who spent a token on this action on this day."""

    return {row["user_id"] for row in token_actions(action, day)}


def acted_today(user_id: int, day: int) -> bool:
    """Has this player already spent a token today?"""

    return any(action["user_id"] == user_id for action in token_actions(day=day))


def token_problem(user_id: int, character: Character, playtest: bool = False) -> str:
    """
    Why this player can't spend a token now, or "" if they can. playtest
    skips the rules about having a token and having voted.
    """

    row = player(user_id)

    if not character["alive"]:
        return "The character is dead. Tokens can't help now."
    if acted_today(user_id, character["day"]):
        return "You've already used a token today. One a day."
    if playtest:
        return ""
    if not row["days"]:
        return "Only people who have voted in this life can use tokens."
    if row["tokens"] < 1:
        left = INTERACTIONS_TO_GET_TOKEN - row["interactions"] % INTERACTIONS_TO_GET_TOKEN
        return f"You have no tokens. Your next one comes in {left} more vote(s)."

    return ""


def spend_token(user_id: int, playtest: bool = False) -> None:
    """Take one of a player's tokens (none in the playtester)."""

    if not playtest:
        database.set_player(user_id, tokens=player(user_id)["tokens"] - 1)


def token_actions(action: str | None = None, day: int | None = None) -> list[TokenAction]:
    """What players spent tokens on this life, oldest first."""

    return cast(list[TokenAction], database.get_token_actions(action, day))


# Spells: blessings and curses


def active_spells(character: Character) -> list[TokenAction]:
    """The blessings and curses on the character now."""

    return [
        action
        for kind in SPELL_ACTIONS
        for action in token_actions(kind)
        if (action["until_day"] or -1) >= character["day"]
    ]


def cast_spell(spell: str, user_id: int, playtest: bool = False) -> str:
    """
    A player spends a token on a blessing or a curse: it lasts its days,
    changes their favour and is counted for the voter awards. Returns a
    problem, or "" if it worked.
    """

    character = database.get_character()

    if spell not in SPELLS:
        return "There's no such spell."

    problem = token_problem(user_id, character, playtest)

    if problem:
        return problem

    if any(action["target"] == spell for action in active_spells(character)):
        return f"The character already has {SPELLS[spell]['name']}."

    cursed = spell in CURSES
    row = player(user_id)
    spend_token(user_id, playtest)
    change_favour(user_id, CURSE_FAVOUR if cursed else BLESS_FAVOUR)
    counter = "curses" if cursed else "blessings"
    database.set_player(user_id, **{counter: row[counter] + 1})

    database.set_character(flags=apply_flag_changes(character["flags"], [spell]))
    database.add_token_action(
        character["day"],
        user_id,
        "curse" if cursed else "bless",
        spell,
        character["day"] + SPELLS[spell]["days"] - 1,
    )

    return ""


def update_spells(result: RollResult | None) -> tuple[list[str], list[str]]:
    """
    At the end of the day: spells past their last day wear off, and a
    natural 20 breaks every curse and sends it back (the caster loses
    all their tokens and some favour). Returns (spells ended, names of
    the players it backfired on).
    """

    character = database.get_character()
    broken = result is not None and result["roll"] == ROLL_TO_BREAK_CURSES
    lasting = {action["target"] for action in active_spells(character)}
    backfires = []

    for action in active_spells(character):
        if broken and action["target"] in CURSES:
            database.end_token_action(action["id"])
            lasting.discard(action["target"])
            row = player(action["user_id"])
            database.set_player(action["user_id"], tokens=0, backfired=row["backfired"] + 1)
            change_favour(action["user_id"], BACKFIRE_FAVOUR)
            backfires.append(action["player_name"] or "someone")

    ended = [flag for flag in character["flags"] if flag in SPELLS and flag not in lasting]

    if ended:
        database.set_character(
            flags=apply_flag_changes(character["flags"], [f"-{flag}" for flag in ended])
        )

    return ended, backfires


def spells_text(character: Character) -> list[str]:
    """The spells on the character, one line each, with who cast them."""

    lines = []

    for action in active_spells(character):
        spell = SPELLS[action["target"] or ""]
        left = (action["until_day"] or 0) - character["day"] + 1
        verb = "cursed" if action["action"] == "curse" else "blessed"
        lines.append(
            f"{spell['emoji']} {spell['name']} ({spell['description']}), "
            f"{verb} by {action['player_name'] or 'someone'}: {left} day(s) left"
        )

    return lines


def player_text(user_id: int, character: Character) -> str:
    """A player's own tokens and favour, for /token status."""

    row = player(user_id)
    left = INTERACTIONS_TO_GET_TOKEN - row["interactions"] % INTERACTIONS_TO_GET_TOKEN
    lines = [
        f"{EMOJI.PERSONAL_TOKEN} **Tokens:** {row['tokens']} of {PERSONAL_TOKENS_MAX}"
        + (f" (next one in {left} vote(s))" if row["tokens"] < PERSONAL_TOKENS_MAX else ""),
        f"{EMOJI.FAVOUR} **The character:** {favour_word(row['favour'])} ({row['favour']:+d})",
    ]

    if row["favour"] <= FAVOUR_TO_BE_DISLIKED:
        lines.append(
            f"Your vote counts {DISLIKED_VOTE_WEIGHT:g}, and spirits find you easy to possess."
        )
    elif row["favour"] >= FAVOUR_TO_BE_FAVOURED:
        lines.append("You win ties: the character listens to you.")

    if acted_today(user_id, character["day"]):
        lines.append("You've used your token action for today.")

    return "\n".join(lines)


# Loud voice


def use_loud_voice(user_id: int, playtest: bool = False) -> str:
    """
    A player spends a token so their vote counts LOUD_VOTE_WEIGHT times in
    today's poll. Returns a problem, or "" if it worked.
    """

    character = database.get_character()
    problem = token_problem(user_id, character, playtest)

    if problem:
        return problem

    spend_token(user_id, playtest)
    database.add_token_action(character["day"], user_id, "loud")
    return ""


def settle_loud_voices(
    day: int, user_votes: UserVotes, winner: int | None, result: RollResult | None
) -> list[str]:
    """
    After a poll: loud voices behind the winner are remembered (for the
    Kingmaker award), and if the winner then failed, the character
    blames them. Returns a line for each loud voice.
    """

    lines = []

    for action in token_actions("loud", day):
        player_name = action["player_name"] or "Someone"
        vote = user_votes.get(action["user_id"])

        if vote is None:
            lines.append(
                f"{EMOJI.LOUD_VOICE} {player_name} warmed up their loud voice, then didn't vote."
            )
        elif vote != winner:
            database.set_token_target(action["id"], "lost")
            lines.append(
                f"{EMOJI.LOUD_VOICE} {player_name} shouted, but the others drowned them out."
            )
        elif result is not None and result["level"] < MILD_SUCCESS:
            database.set_token_target(action["id"], "won")
            change_favour(action["user_id"], LOUD_BLAMED_FAVOUR)
            lines.append(
                f"{EMOJI.LOUD_VOICE} {player_name} shouted loudest for it, and it went wrong. They're being blamed."
            )
        else:
            database.set_token_target(action["id"], "won")
            lines.append(f"{EMOJI.LOUD_VOICE} {player_name}'s loud voice carried the day.")

    return lines


# Sponsoring an option


def sponsor_option(user_id: int, event: Event, option_index: int, playtest: bool = False) -> str:
    """
    A player spends a token to back one option of today's event: if it
    wins, its roll gets SPONSOR_BONUS, and the sponsor's favour goes up
    or down with how it turns out. Returns a problem, or "" if it worked.
    """

    character = database.get_character()
    problem = token_problem(user_id, character, playtest)

    if problem:
        return problem

    options = available_options(event, character)

    if not 0 <= option_index < len(options):
        return "Today's event doesn't have that option."

    if options[option_index].get("veto") or options[option_index].get("fate"):
        return "You can only sponsor a real option, not a veto or fate."

    spend_token(user_id, playtest)
    database.add_token_action(character["day"], user_id, "sponsor", f"{event['id']}:{option_index}")
    return ""


def sponsors_of(day: int, event: Event, option_index: int) -> list[TokenAction]:
    """The players who sponsored this option of this event today."""

    target = f"{event['id']}:{option_index}"
    return [action for action in token_actions("sponsor", day) if action["target"] == target]


def sponsor_modifiers(day: int, event: Event, option_index: int) -> list[Modifier]:
    """The roll bonus from the players who sponsored this option."""

    sponsors = sponsors_of(day, event, option_index)

    if not sponsors:
        return []

    names = ", ".join(action["player_name"] or "someone" for action in sponsors)
    return [(f"Sponsored by {names}", min(SPONSOR_BONUS_MAX, SPONSOR_BONUS * len(sponsors)))]


def settle_sponsors(day: int, event: Event, option_index: int, result: RollResult) -> list[str]:
    """
    After the roll: the winner's sponsors gain favour if the outcome was a success and
    lose it in case of failure. Returns a line for each sponsor.
    """

    lines = []
    was_success = result["level"] >= MILD_SUCCESS

    for action in sponsors_of(day, event, option_index):
        player_name = action["player_name"] or "Someone"
        change_favour(action["user_id"], SPONSOR_FAVOUR if was_success else -SPONSOR_FAVOUR)
        database.set_token_target(action["id"], "worked" if was_success else "failed")
        lines.append(
            f"{EMOJI.SPONSOR} {player_name} sponsored it, and it worked: the character is grateful."
            if was_success
            else f"{EMOJI.SPONSOR} {player_name} sponsored it, and it went wrong: the character holds it against them."
        )

    return lines


# Name it


def pending_names() -> dict[str, tuple[str, str]]:
    """Names players picked that aren't used yet: {key: (name, player's name)}."""

    pending = {}

    for action in token_actions("name"):
        kind, _, name = (action["target"] or "").partition(":")

        if kind in NAMEABLE:
            pending[kind] = (name, action["player_name"] or "someone")

    return pending


def reserve_name(user_id: int, key: str, name: str, playtest: bool = False) -> str:
    """
    A player spends a token to name the next partner, baby or pet (key
    "partner", "children" or "pets"). Returns a problem, or "" if it worked.
    """

    character = database.get_character()
    problem = token_problem(user_id, character, playtest)
    name = " ".join(name.split())

    if problem:
        return problem
    if key not in NAMEABLE:
        return "You can name the next partner, baby or pet."
    if not name or len(name) > NAME_MAX_LENGTH:
        return f"A name needs 1 to {NAME_MAX_LENGTH} characters."
    if not all(letter.isalpha() or letter in " -'." for letter in name):
        return "Names can only have letters, spaces, hyphens, dots and apostrophes."
    if key in pending_names():
        picked, by = pending_names()[key]
        return f"{by} already picked the next {NAMEABLE[key]}'s name: {picked}."

    spend_token(user_id, playtest)
    database.add_token_action(character["day"], user_id, "name", f"{key}:{name}")
    return ""


# Exorcise


def exorcise(user_id: int, playtest: bool = False) -> tuple[str, str | None]:
    """
    A player spends a token so they can't be possessed today, and the
    newest curse on the character is lifted (the character is grateful).
    Returns (a problem or "", the name of the curse lifted or None).
    """

    character = database.get_character()
    problem = token_problem(user_id, character, playtest)

    if problem:
        return problem, None

    spend_token(user_id, playtest)
    curses = [action for action in active_spells(character) if action["action"] == "curse"]
    lifted = None

    if curses:
        newest = curses[-1]
        flag = newest["target"] or ""
        database.end_token_action(newest["id"])
        database.set_character(flags=apply_flag_changes(character["flags"], [f"-{flag}"]))
        change_favour(user_id, EXORCISE_FAVOUR)
        lifted = SPELLS[flag]["name"]

    database.add_token_action(
        character["day"], user_id, "exorcise", f"lifted:{lifted}" if lifted else None
    )
    return "", lifted


# Donate


def donate(user_id: int, playtest: bool = False) -> str:
    """
    A player turns PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN of their tokens into one community token
    (for vetoes and lucky rerolls, spent by vote). Returns a problem, or
    "" if it worked.
    """

    character = database.get_character()
    problem = token_problem(user_id, character, playtest)

    if problem:
        return problem
    if character["tokens"] >= COMMUNITY_TOKENS_MAX:
        return f"The community already has {COMMUNITY_TOKENS_MAX} tokens, the most it can hold."
    if not playtest and player(user_id)["tokens"] < PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN:
        return f"Donating takes {PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN} of your tokens."

    if not playtest:
        database.set_player(
            user_id, tokens=player(user_id)["tokens"] - PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN
        )

    database.set_character(tokens=character["tokens"] + 1)
    change_favour(user_id, DONATE_FAVOUR)
    database.add_token_action(character["day"], user_id, "donate")
    return ""


# Awards counted from token actions: {stat: (action, how its target starts)}.
TOKEN_AWARD_STATS = {
    "kingmaker": ("loud", "won"),
    "patron": ("sponsor", "worked"),
    "godparent": ("name", "used:"),
    "exorcist": ("exorcise", "lifted:"),
    "donated": ("donate", ""),
    "troublemaker": ("hex", ""),
}


def with_token_stats(stats: list[Row]) -> list[Row]:
    """Each voter's stats with the counts the token awards need added."""

    actions = token_actions()

    for row in stats:
        for stat, (kind, target) in TOKEN_AWARD_STATS.items():
            row[stat] = sum(
                1
                for action in actions
                if action["user_id"] == row["user_id"]
                and action["action"] == kind
                and (action["target"] or "").startswith(target)
            )

        # Hexes on other players (hexes.py): target is "kind:user_id:status".
        row["punching_bag"] = sum(
            1
            for action in actions
            if action["action"] == "hex"
            and (action["target"] or "").split(":")[1:2] == [str(row["user_id"])]
        )

    return stats


# Names for the spells, for commands and the playtester.
CURSE_IDS = list(CURSES)
BLESSING_IDS = list(BLESSINGS)
