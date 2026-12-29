"""
The split screen of the offline game (playtester/screen.py): the
character's box stays at the top, and pages fit and scroll under it.
"""

import os

import pytest

import database
import engine
from playtester import keys, output
from playtester.dashboard import Dashboard
from playtester.output import COLOUR_CODE, display_width, fold
from playtester.screen import PAGES_KEPT, Screen
from playtester.view_play import show_poll

COLUMNS, ROWS = 80, 24
BOX = ["the box"]


@pytest.fixture
def colours_on(monkeypatch):
    monkeypatch.setattr(output.Colour, "on", True)


@pytest.fixture
def screen(monkeypatch, colours_on):
    """A screen with a one-line box, no real terminal, and keys typed by press()."""
    screen = Screen(lambda columns, max_rows: BOX)
    monkeypatch.setattr(output.Page, "width", COLUMNS - 2)
    monkeypatch.setattr(screen, "measure", lambda: BOX)
    monkeypatch.setattr(screen, "draw", lambda box, typed, paused: None)
    screen.size = (COLUMNS, ROWS)
    return screen


@pytest.fixture
def press(monkeypatch):
    """Queue the keys the player will press. Running out of them fails the test."""

    def queue(*pressed):
        waiting = iter(pressed)
        monkeypatch.setattr(keys, "read_key", lambda: next(waiting))

    return queue


def print_lines(screen, count, word="line"):
    screen.printed.write("".join(f"{word} {n}\n" for n in range(count)))


def test_fold_keeps_the_width_the_indent_and_the_colours(colours_on):
    line = output.cyan("    " + "some words " * 30)
    rows = fold(line, 40)
    assert len(rows) > 1
    for row in rows:
        assert display_width(row) <= 40
        assert COLOUR_CODE.sub("", row).startswith("    some") or "    words" in row
        assert row.count("\033[36m") == 1
    words = " ".join(COLOUR_CODE.sub("", row).strip() for row in rows)
    assert words == ("some words " * 30).strip()


def test_typed_command_is_returned(screen, press):
    print_lines(screen, 3)
    press("s", "x", keys.BACKSPACE, "h", "o", "p", " ", "b", keys.ENTER)
    assert screen.ask() == "shop b"


def test_enter_reads_a_long_page_then_carries_on(screen, press):
    screen.starting = False
    print_lines(screen, ROWS + 5)
    # The first Enter shows the rest, the second one carries on.
    press(keys.ENTER, keys.ENTER)
    screen.start_page()
    assert not screen.more_below(BOX)


def test_scrolling_stops_at_both_ends(screen, press):
    print_lines(screen, ROWS * 2)
    press(keys.UP, *[keys.PAGE_DOWN] * 9, "q", keys.ENTER)
    screen.ask()
    assert screen.top == ROWS * 2 - screen.body_rows(BOX)
    press(*[keys.PAGE_UP] * 9, "q", keys.ENTER)
    screen.ask()
    assert screen.top == 0


def test_short_answer_leaves_the_event_in_view(screen, press):
    print_lines(screen, 5, "event")
    press("x", keys.ENTER)
    screen.ask()
    print_lines(screen, 1, "answer")
    # Raises StopIteration (no keys left) if this waited for Enter first.
    assert not screen.take_printed()
    assert screen.pages[screen.page][0] == "event 0"
    assert screen.notice == ["answer 0"]


def test_empty_enter_goes_back_to_todays_event(screen, press):
    print_lines(screen, 5, "event")
    press("h", keys.ENTER)
    screen.ask()
    print_lines(screen, 8, "help")
    press(keys.ENTER, "a", keys.ENTER)
    assert screen.ask() == "a"
    assert screen.pages[screen.page][0] == "event 0"


def test_todays_event_is_still_known_after_old_pages_are_dropped(screen, press):
    screen.starting = False
    for _ in range(PAGES_KEPT * 2):
        print_lines(screen, 5, "old")
        screen.take_printed()
    screen.starting = True
    print_lines(screen, 5, "event")
    press("a", keys.ENTER)
    screen.ask()
    assert len(screen.pages) == PAGES_KEPT
    assert screen.pages[screen.today][0] == "event 0"


@pytest.mark.parametrize("columns", [60, 80, 120, 200])
def test_box_keeps_to_the_rows_it_is_given(character, colours_on, columns):
    for rows in (3, 6, 9, 12):
        assert len(Dashboard().draw(columns, rows)) <= rows


def test_box_marks_what_changed(character, colours_on):
    dashboard = Dashboard()
    dashboard.draw(COLUMNS, ROWS)
    assert not dashboard.changes
    before = database.get_character()
    database.set_character(stress=before["stress"] + 7, day=before["day"] + 1)
    dashboard.draw(COLUMNS, ROWS)
    assert dashboard.change_text("stress") == output.red("▲7")
    # Looking again without anything happening keeps the marks.
    dashboard.draw(COLUMNS, ROWS)
    assert dashboard.changes["stress"] == 7
    # A new character hasn't changed yet.
    engine.new_life(inherit=False)
    dashboard.draw(COLUMNS, ROWS)
    assert not dashboard.changes


def test_whole_frame_fits_the_window(monkeypatch, colours_on):
    """Drawn for real: one line per row of the window, and the prompt on the last."""
    written = []
    screen = Screen(lambda columns, max_rows: BOX)
    monkeypatch.setattr(output.Page, "width", output.Page.width)
    monkeypatch.setattr(os, "get_terminal_size", lambda _: os.terminal_size((COLUMNS, ROWS)))

    class Terminal:
        write = staticmethod(written.append)

        def fileno(self):
            return 1

        def flush(self):
            pass

    screen.terminal = Terminal()
    print_lines(screen, ROWS * 2)
    screen.take_printed()
    screen.draw(screen.measure(), "", paused=False)
    assert f"\033[{ROWS};1H" in written[0]
    assert f"\033[{ROWS + 1};1H" not in written[0]


def test_poll_shows_an_option_without_a_description(character, capsys):
    event = engine.choose_event(character)
    option = {
        k: v for k, v in event["options"][0].items() if k not in ("description", "conditions")
    }
    show_poll({**event, "options": [option]}, character)
    assert option["label"] in capsys.readouterr().out
