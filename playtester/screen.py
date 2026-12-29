"""
The split screen of --play: the character stays in a box at the top, and
the day (the event, the results, a command's answer) has the rest.

The game keeps printing as usual. While the screen is open everything
printed is collected, and shown as a page the next time the game waits
for the player: ask() for a command, or start_page() before a new event,
which first lets them read what's there ("Press Enter to carry on").
One or two lines show as a notice above the prompt instead, so the event
stays in view.

A page longer than the screen scrolls with the arrows or Page Up/Down
(or Enter on an empty line), and left/right go back through earlier
pages. Resizing the window redraws it. Knows nothing about the game: the
box at the top comes from a function (dashboard.py).
"""

import contextlib
import io
import os
import shutil
import sys
from collections.abc import Callable, Iterator

from . import keys
from .output import HEADING_LINE, Colour, Page, bold, clip, cyan, display_width, fold, yellow

# The smallest window worth splitting: smaller ones scroll as before.
MIN_COLUMNS = 60
MIN_ROWS = 20

# The widest a line of text gets, however wide the window: long lines are hard to read.
TEXT_COLUMNS_MAX = 100

# An answer of up to this many lines is a notice, not a page of its own.
NOTICE_LINES_MAX = 2

# How many earlier pages left/right can go back to.
PAGES_KEPT = 60

# Makes the box at the top: (columns, most rows it may use) -> its lines.
Panel = Callable[[int, int], list[str]]


def can_split() -> bool:
    """Whether this terminal can show the split screen (a real, big enough window)."""

    if not Colour.on or not sys.stdin.isatty() or not sys.stdout.isatty():
        return False

    try:
        "╭█░▼".encode(sys.stdout.encoding)
    except UnicodeEncodeError:
        return False

    columns, rows = shutil.get_terminal_size()
    return columns >= MIN_COLUMNS and rows >= MIN_ROWS


class Screen:
    """The split screen. Use it as `with screen.opened():`."""

    def __init__(self, panel: Panel) -> None:
        self.panel = panel
        self.printed = io.StringIO()
        self.terminal = sys.stdout
        self.size = (80, 24)
        self.pages: list[list[str]] = [[]]
        self.page = 0  # the page in view
        self.today = 0  # the page with today's event
        self.top = 0  # the first line in view
        self.notice: list[str] = []
        self.starting = True  # the next thing printed is today's event

    @contextlib.contextmanager
    def opened(self) -> Iterator[None]:
        """Take over the terminal, and give it back as it was however the game ends."""

        self.terminal = sys.stdout
        self.measure()
        # The alternate screen, with no wrapping at the edge: the player's
        # own scrollback is untouched underneath.
        self.terminal.write("\033[?1049h\033[?7l\033[2J")

        try:
            with keys.raw_keys(), contextlib.redirect_stdout(self.printed):
                yield
        finally:
            self.terminal.write("\033[0m\033[?7h\033[?25h\033[?1049l")
            self.terminal.flush()
            Page.width = Page.DEFAULT_WIDTH

    # --- What the game calls ---

    def start_page(self) -> None:
        """Before a new event: let the player read what's been printed, then start its page."""

        if self.take_printed():
            self.read_line(paused=True)

        self.starting = True

    def ask(self) -> str:
        """Show what's been printed and wait for a command."""

        if self.starting:
            # Today's event is always a page, however short.
            self.add_page(self.printed_lines())
            self.today = self.page
            self.starting = False
        else:
            self.take_printed()

        return self.read_line(paused=False)

    # --- Pages ---

    def printed_lines(self) -> list[str]:
        """What the game has printed since last time, without blank lines around it."""

        lines = self.printed.getvalue().split("\n")
        self.printed.seek(0)
        self.printed.truncate()

        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()

        return lines

    def take_printed(self) -> bool:
        """Turn what's been printed into a page or a notice. True when it's a page to read."""

        lines = self.printed_lines()

        if not lines:
            return False

        if len(lines) <= NOTICE_LINES_MAX:
            self.notice = lines
            return False

        self.add_page(lines)
        return True

    def add_page(self, lines: list[str]) -> None:
        self.pages.append(lines)
        dropped = max(0, len(self.pages) - PAGES_KEPT)
        del self.pages[:dropped]
        self.today = max(0, self.today - dropped)
        self.turn_to(len(self.pages) - 1)

    def turn_to(self, page: int) -> None:
        self.page = max(0, min(len(self.pages) - 1, page))
        self.top = 0

    # --- The keyboard ---

    def read_line(self, paused: bool) -> str:
        """
        Wait for a line, scrolling the page meanwhile. Paused: only wait
        for Enter (pressed at the end of the page).
        """

        typed = ""
        box = self.measure()

        while True:
            self.draw(box, typed, paused)
            key = keys.read_key()

            while key is None:
                # Nothing pressed for a moment: see if the window changed size.
                if self.resized():
                    box = self.measure()
                    self.draw(box, typed, paused)
                key = keys.read_key()

            if key in (keys.ENTER, " ") and not typed and self.more_below(box):
                # Read on, like Page Down.
                self.scroll(box, self.body_rows(box) - 1)
            elif key == keys.ENTER and (paused or typed.strip()):
                self.notice = []
                return typed.strip()
            elif key == keys.ENTER:
                self.turn_to(self.today)
            elif key == keys.UP:
                self.scroll(box, -1)
            elif key == keys.DOWN:
                self.scroll(box, 1)
            elif key == keys.PAGE_UP:
                self.scroll(box, 1 - self.body_rows(box))
            elif key == keys.PAGE_DOWN:
                self.scroll(box, self.body_rows(box) - 1)
            elif key == keys.LEFT:
                self.turn_to(self.page - 1)
            elif key == keys.RIGHT:
                self.turn_to(self.page + 1)
            elif key == keys.BACKSPACE:
                typed = typed[:-1]
            elif key == keys.ESCAPE:
                typed = ""
            elif len(key) == 1 and key.isprintable() and not paused and (typed or key != " "):
                typed += key

    def scroll(self, box: list[str], lines: int) -> None:
        last_top = max(0, len(self.body()) - self.body_rows(box))
        self.top = max(0, min(last_top, self.top + lines))

    def more_below(self, box: list[str]) -> int:
        """How many lines of the page are below the screen."""

        return max(0, len(self.body()) - self.top - self.body_rows(box))

    # --- Drawing ---

    def resized(self) -> bool:
        return tuple(os.get_terminal_size(self.terminal.fileno())) != self.size

    def measure(self) -> list[str]:
        """Read the window's size, and make the box at the top to fit it."""

        columns, rows = os.get_terminal_size(self.terminal.fileno())
        self.size = (columns, rows)
        Page.width = max(20, min(TEXT_COLUMNS_MAX, columns - 2))
        return self.panel(columns, max(3, rows // 2 - 3))

    def body(self) -> list[str]:
        """The page in view, folded to the window."""

        rows = []

        for line in self.pages[self.page]:
            # A heading's line was drawn for the width it was printed at.
            is_heading = HEADING_LINE in line
            rows += [clip(line, Page.width)] if is_heading else fold(line, Page.width)

        return rows

    def notice_lines(self) -> list[str]:
        return [part for line in self.notice for part in fold(line.strip(), self.size[0] - 4)]

    def body_rows(self, box: list[str]) -> int:
        """The rows left for the page: all but the box, the notice, the line under it and the prompt."""

        return max(1, self.size[1] - len(box) - len(self.notice_lines()) - 2)

    def draw(self, box: list[str], typed: str, paused: bool) -> None:
        columns, _ = self.size
        height = self.body_rows(box)
        body = self.body()
        self.top = max(0, min(self.top, len(body) - height))
        shown = body[self.top : self.top + height]
        shown += [""] * (height - len(shown))

        if paused:
            prompt = " " + bold("Press Enter to carry on")
        else:
            # A long line scrolls sideways, so the end being typed stays in view.
            while display_width(typed) > columns - 6:
                typed = typed[1:]
            prompt = " " + bold(cyan(">")) + " " + typed

        lines = [
            *box,
            *shown,
            *(yellow("▌ ") + line for line in self.notice_lines()),
            self.rule(box, paused),
            prompt,
        ]
        # One write per frame, so it doesn't flicker. Each line is cleared before
        # it's written: clearing after would take the last column with it.
        frame = "".join(
            f"\033[{row};1H\033[K{line}\033[0m" for row, line in enumerate(lines, start=1)
        )
        cursor = f"\033[{len(lines)};{display_width(prompt) + 1}H"
        self.terminal.write("\033[?25l" + frame + cursor + ("" if paused else "\033[?25h"))
        self.terminal.flush()

    def rule(self, box: list[str], paused: bool) -> str:
        """The line between the page and the prompt: what's out of view, and the keys for it."""

        columns = self.size[0]
        parts = []
        below = self.more_below(box)

        if below:
            parts.append(yellow(f"▼ {below} more line{'s' if below > 1 else ''} (Enter or ↓)"))
        elif self.top:
            parts.append("▲ ↑ to go back up")

        if self.page != self.today and not paused and not below:
            parts.append(yellow("Enter: back to today"))

        if len(self.pages) > 2:
            parts.append("← → earlier pages")

        if not paused:
            parts.append("help")

        text = clip(cyan("── ") + cyan(" ── ").join(parts), columns - 2)
        return text + " " + cyan("─" * max(0, columns - display_width(text) - 1))
