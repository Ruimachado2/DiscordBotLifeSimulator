"""
The Discord side's safety rules: what may ping, which picture links are
taken, and that a poll is never closed twice at once.
"""

import asyncio
from types import SimpleNamespace

import pytest

pytest.importorskip("discord")

import discord

import database
import engine
from engine.types import Character
from game import client, cycle, embeds, identity, text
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
    cycle._poll_locks.clear()

    async def both() -> None:
        await asyncio.gather(cycle.finish_day(None), cycle.finish_day(None))

    asyncio.run(both())

    assert played == [1]


class FakeChannel:
    """A channel that takes messages, fails, or takes its time."""

    id = 555

    def __init__(self) -> None:
        self.sent = 0
        self.broken = False
        self.delay = 0.0

    async def send(self, *args: object, **kwargs: object) -> SimpleNamespace:
        await asyncio.sleep(self.delay)

        if self.broken:
            raise RuntimeError("Discord said no")

        self.sent += 1
        return SimpleNamespace(id=1000 + self.sent)

    async def fetch_message(self, message_id: int) -> SimpleNamespace:
        async def edit(**kwargs: object) -> None:
            pass

        return SimpleNamespace(edit=edit)


@pytest.fixture
def channel(character: Character, monkeypatch: pytest.MonkeyPatch) -> FakeChannel:
    fake = FakeChannel()

    async def find(bot: object, channel_id: int) -> FakeChannel:
        return fake

    monkeypatch.setattr(cycle, "find_channel", find)
    database.update_game_state(active=0, message_id=None, channel_id=None, vetoed="")
    cycle._poll_locks.clear()
    return fake


def test_results_that_fail_to_post_do_not_replay_the_day(channel: FakeChannel) -> None:
    day = database.get_character()["day"]

    async def run() -> None:
        await cycle.start_day(None, channel)
        channel.broken = True

        with pytest.raises(RuntimeError):
            await cycle.finish_day(None)

        await cycle.finish_day(None)  # the next hour's check

    asyncio.run(run())

    assert database.get_character()["day"] == day + 1
    assert not database.get_game_state()["active"]


def test_a_poll_that_fails_to_post_is_not_left_open(channel: FakeChannel) -> None:
    channel.broken = True

    with pytest.raises(RuntimeError):
        asyncio.run(cycle.start_day(None, channel))

    state = database.get_game_state()
    assert not state["active"]
    assert state["channel_id"] is None


def test_a_poll_still_being_posted_cannot_be_closed(channel: FakeChannel) -> None:
    day = database.get_character()["day"]
    channel.delay = 0.02

    async def run() -> None:
        posting = asyncio.create_task(cycle.start_day(None, channel))
        await asyncio.sleep(0.005)  # /nextday arrives mid-post
        await cycle.finish_day(None)
        await posting

    asyncio.run(run())

    assert database.get_character()["day"] == day
    assert database.get_game_state()["active"]


def test_a_long_list_of_players_still_fits_one_field() -> None:
    text = "\n".join(f"<@{100000000000000000 + n}> called it right." for n in range(200))

    fitted = embeds.fit_field(text)

    assert len(fitted) <= embeds.FIELD_MAX_CHARACTERS
    assert fitted.endswith("more.")
    assert len(cycle.blamed_text([100000000000000000 + n for n in range(200)])) <= 2000


def test_a_capital_letter_in_https_still_shows_the_picture() -> None:
    link = asyncio.run(identity.picture_from(image_url="Https://example.com/goose.png"))

    assert identity.image_attachment(link) == ("https://example.com/goose.png", None)


def test_start_waits_for_the_last_results_to_finish(
    channel: FakeChannel, monkeypatch: pytest.MonkeyPatch
) -> None:
    order = []

    async def reply(*args: object, **kwargs: object) -> None:
        order.append("start answered")

    interaction = SimpleNamespace(
        channel=channel,
        response=SimpleNamespace(defer=reply, send_message=reply),
        followup=SimpleNamespace(send=reply),
    )

    async def run() -> None:
        async with cycle.poll_lock():  # a death is still being posted
            starting = asyncio.create_task(admin.start.callback(interaction))
            await asyncio.sleep(0.01)
            order.append("results posted")

        await starting

    asyncio.run(run())

    assert order.index("results posted") == 1  # after the defer, before the rest
    assert database.get_game_state()["active"]


def test_a_very_long_status_runs_on_into_more_fields() -> None:
    embed = discord.Embed()
    lines = [f"line {n} " + "x" * 100 for n in range(30)]

    text.add_long_field(embed, "Status", "\n".join(lines))

    assert len(embed.fields) > 1
    assert all(len(field.value or "") <= text.FIELD_MAX_CHARACTERS for field in embed.fields)
    assert "\n".join(field.value or "" for field in embed.fields) == "\n".join(lines)


def test_a_disaster_past_its_last_place_can_still_be_described(character: Character) -> None:
    disaster, data = next(iter(engine.DISASTERS.items()))
    database.set_disaster(disaster, len(data["spreads_to"]) + 1)
    character["flags"] = [f"disaster_{disaster}"]

    assert data["spreads_to"][-1] in (engine.disasters_text(character) or "")


def test_an_embed_too_big_to_send_is_shortened() -> None:
    embed = discord.Embed(title="The end")
    for number in range(8):
        embed.add_field(name=f"Part {number}", value="x" * text.FIELD_MAX_CHARACTERS)

    text.fit_embed(embed)

    assert len(embed) <= text.EMBED_MAX_CHARACTERS
    assert len(embed.fields) == 8
