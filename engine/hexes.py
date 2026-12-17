"""
Hexes: personal tokens spent on another player instead of the character
(data/tokens.py HEXES). Possess turns their vote round, mute throws it
away, swap trades your vote with theirs (all three when today's poll
closes), and steal tries to take one of their tokens straight away.

Each player can be hexed once a day, and whoever is hexed gets a free
revenge hex on whoever did it for REVENGE_DAYS. An exorcised player
(tokens.py) can't be possessed, by a hex or otherwise.

A hex is a token action "hex" whose target is "kind:target_id:status",
with ":free" on the end for a revenge hex. Its status is "waiting" until
the poll closes, then says how it went.
"""

import random

import database

from .data.emojis import EMOJI
from .data.tokens import HEXES, PERSONAL_TOKENS_MAX, REVENGE_DAYS, ROLL_TO_STEAL
from .possession import possessable_options, turned_vote
from .tokens import acting_today, player, spend_token, token_actions, token_problem
from .types import Option, Row, UserVotes


def hexes(day: int | None = None) -> list[Row]:
    """
    The hexes in this life (or on one day), oldest first, as {id, day,
    kind, by, by_name, target, status, free}.
    """

    found = []

    for action in token_actions("hex", day):
        kind, target, status, *rest = (action["target"] or "::").split(":")
        found.append(
            {
                "id": action["id"],
                "day": action["day"],
                "kind": kind,
                "by": action["user_id"],
                "by_name": action["player_name"] or "Someone",
                "target": int(target),
                "status": status,
                "free": bool(rest),
            }
        )

    return found


def _save_status(hex_: Row, status: str) -> None:
    free = ":free" if hex_["free"] else ""
    database.set_token_target(hex_["id"], f"{hex_['kind']}:{hex_['target']}:{status}{free}")


def name_of(user_id: int) -> str:
    return str(player(user_id)["name"] or "someone")


def revenge_owed(user_id: int, attacker: int, day: int) -> bool:
    """
    Can this player hex the attacker for free? Yes while the attacker's
    hexes on them in the last REVENGE_DAYS outnumber their free hexes back.
    """

    recent = [h for h in hexes() if day - h["day"] < REVENGE_DAYS]
    hits = sum(1 for h in recent if h["by"] == attacker and h["target"] == user_id)
    paid = sum(1 for h in recent if h["by"] == user_id and h["target"] == attacker and h["free"])

    return hits > paid


def revenge_text(user_id: int, day: int) -> str:
    """Who this player can take free revenge on, for /token status."""

    attackers = sorted({h["by"] for h in hexes() if h["target"] == user_id})
    owed = [name_of(a) for a in attackers if revenge_owed(user_id, a, day)]

    if not owed:
        return ""

    return f"{EMOJI.REVENGE} You can hex " + ", ".join(owed) + " back for free (revenge)."


def hex_player(user_id: int, target_id: int, kind: str, playtest: bool = False) -> tuple[str, str]:
    """
    A player spends a token (or a free revenge) to hex another player.
    Steal happens now; the others when today's poll closes. Returns
    (a problem or "", a line saying what happened).
    """

    character = database.get_character()
    day = character["day"]

    if kind not in HEXES:
        return "There's no such hex.", ""
    if target_id == user_id:
        return "You can't hex yourself.", ""
    if not playtest and not player(target_id)["days"]:
        return "You can only hex people who have voted in this life.", ""
    if any(h["target"] == target_id for h in hexes(day)):
        return f"{name_of(target_id)} has already been hexed today. Leave them be.", ""

    free = revenge_owed(user_id, target_id, day)
    problem = token_problem(user_id, character, playtest or free)

    if problem:
        return problem, ""

    if not free:
        spend_token(user_id, playtest)

    emoji, title, _ = HEXES[kind]
    status = "waiting"
    revenge = " (revenge, for free)" if free else ""
    me, them = name_of(user_id), name_of(target_id)
    line = f"{emoji} {me} put a {title} hex on {them}{revenge}. It lands when today's poll closes."

    if kind == "steal":
        status, line = _steal(user_id, target_id)
        line = f"{emoji} {line}{revenge}"

    database.add_token_action(
        day, user_id, "hex", f"{kind}:{target_id}:{status}" + (":free" if free else "")
    )
    return "", line


def _steal(user_id: int, target_id: int) -> tuple[str, str]:
    """Try to take a token from the target: a D20 of ROLL_TO_STEAL or more works."""

    me, them = name_of(user_id), name_of(target_id)
    target_tokens = player(target_id)["tokens"]

    if not target_tokens:
        return "empty", f"{me} picked {them}'s pocket and found nothing. The token is wasted."

    roll = random.randint(1, 20)
    mine = player(user_id)["tokens"]

    if roll >= ROLL_TO_STEAL:
        database.set_player(target_id, tokens=target_tokens - 1)
        database.set_player(user_id, tokens=min(PERSONAL_TOKENS_MAX, mine + 1))
        return "stole", f"{me} rolled {roll} and stole one of {them}'s tokens!"

    database.set_player(target_id, tokens=min(PERSONAL_TOKENS_MAX, target_tokens + 1))
    return "caught", f"{me} rolled {roll} and got caught: {them} keeps the token as payback."


def apply_hexes(day: int, options: list[Option]) -> list[str]:
    """
    As the poll closes: possess, mute and swap hexes change the saved
    votes. Returns a line for each, saying how it went.
    """

    lines = []

    for hex_ in hexes(day):
        if hex_["status"] != "waiting":
            continue

        user_votes = database.get_user_votes(day)
        emoji, title, _ = HEXES[hex_["kind"]]
        me, them = hex_["by_name"], name_of(hex_["target"])
        target_vote = user_votes.get(hex_["target"])

        if target_vote is None:
            status, text = "fizzled", f"{me}'s {title} hex fizzled: {them} didn't vote."
        elif hex_["kind"] == "mute":
            database.remove_vote(day, hex_["target"])
            status, text = "muted", f"{me} muted {them}: their vote didn't count."
        elif hex_["kind"] == "possess":
            status, text = _possess(day, hex_, target_vote, options)
        else:
            status, text = _swap(day, hex_, user_votes, target_vote)

        _save_status(hex_, status)
        lines.append(f"{emoji} {text}")

    return lines


def _possess(day: int, hex_: Row, was: int, options: list[Option]) -> tuple[str, str]:
    me, them = hex_["by_name"], name_of(hex_["target"])

    if hex_["target"] in acting_today("exorcise", day):
        return (
            "bounced",
            f"{me} sent a spirit after {them}, but they were exorcised. It bounced off.",
        )
    if len(possessable_options(options)) < 2:
        return "fizzled", f"{me}'s spirit had nowhere to push {them}'s vote."

    now = turned_vote(was, options)
    database.move_vote(day, hex_["target"], now)
    return (
        "turned",
        f"{me} had {them} possessed: their vote for {chr(65 + was)} became {chr(65 + now)}.",
    )


def _swap(day: int, hex_: Row, user_votes: UserVotes, target_vote: int) -> tuple[str, str]:
    me, them = hex_["by_name"], name_of(hex_["target"])
    my_vote = user_votes.get(hex_["by"])

    if my_vote is None:
        return "fizzled", f"{me} tried to swap votes with {them}, but had no vote left to swap."
    if my_vote == target_vote:
        return "same", f"{me} swapped votes with {them}... they'd both voted {chr(65 + my_vote)}."

    database.move_vote(day, hex_["by"], target_vote)
    database.move_vote(day, hex_["target"], my_vote)
    return (
        "swapped",
        f"{me} swapped votes with {them}: {me} now backs {chr(65 + target_vote)}, "
        f"{them} backs {chr(65 + my_vote)}.",
    )
