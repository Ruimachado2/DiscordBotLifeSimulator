"""
The Discord side's safety rules: what may ping, which picture links are
taken, and that a poll is never closed twice at once.
"""

import asyncio
from types import SimpleNamespace

import pytest

pytest.importorskip("discord")

import database
from game import client, cycle, identity, text
from game.commands import admin


def test_the_bot_can_never_ping_everyone_or_a_role() -> None:
    mentions = client.bot.allowed_mentions

    assert mentions is not None
    assert mentions.everyone is False
    assert mentions.roles is False


@pytest.mark.parametrize(
    "nickname", ["@everyone", "@here", "<@123456789012345678>", "<@&123456789012345678>"]
)
def test_a_nickname_cannot_ping(nickname: str) -> None:
    safe = text.player_name(SimpleNamespace(display_name=nickname))

    assert "@everyone" not in safe
    assert "@here" not in safe
    assert "<@1" not in safe and "<@&" not in safe


@pytest.mark.parametrize(
    "link", ["https://example.com/goose.png", "https://cdn.example.co.uk/a.gif?size=2"]
)
def test_ordinary_picture_links_are_taken(link: str) -> None:
    assert identity.is_picture_link(link)


@pytest.mark.parametrize(
    "link",
    [
        "https://",
        "http://example.com/a.png",
        "https://localhost",
        "https://exa mple.com/a.png",
        "https://[broken",
        "javascript:alert(1)",
        "https://example.com/" + "a" * identity.IMAGE_URL_MAX,
    ],
)
def test_links_that_would_break_the_poll_are_refused(link: str) -> None:
    assert not identity.is_picture_link(link)


def test_every_admin_command_checks_for_an_administrator() -> None:
    for command in (
        admin.start,
        admin.pace,
        admin.shoplimit,
        admin.homelimit,
        admin.activitylimit,
        admin.name,
        admin.portrait,
        admin.nextday,
        admin.reset,
    ):
        assert command.checks, command.name
        assert command.default_permissions is not None, command.name
        assert command.default_permissions.administrator, command.name


def test_two_closings_at_once_play_the_day_once(monkeypatch: pytest.MonkeyPatch) -> None:
    state = {"message_id": 1}
    played = []

    async def slow_finish(bot: object) -> None:
        played.append(state["message_id"])
        await asyncio.sleep(0.01)  # posting the results
        state["message_id"] = None

    monkeypatch.setattr(database, "get_game_state", lambda: dict(state))
    monkeypatch.setattr(database, "current_game", lambda: 1)
    monkeypatch.setattr(cycle, "_finish_day", slow_finish)
    cycle._closing.clear()

    async def both() -> None:
        await asyncio.gather(cycle.finish_day(None), cycle.finish_day(None))

    asyncio.run(both())

    assert played == [1]
