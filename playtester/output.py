"""
Terminal output helpers: colours, headings, bars, fitting text to a
width, and describing conditions, checks and stat changes.
"""

import re
import unicodedata

import engine
from engine.types import Changes, Conditions, StatChecks

WIDTH = 78

# What a heading starts with.
HEADING_LINE = "━━"

# A colour code, and the pieces fold() works with: codes, spaces and words.
COLOUR_CODE = re.compile(r"\033\[[0-9;]*m")
PIECES = re.compile(r"\033\[[0-9;]*m|\s+|[^\s\033]+")


class Page:
    """How wide text is printed: the split screen changes it to fit the window."""

    DEFAULT_WIDTH = WIDTH
    width = WIDTH


class Colour:
    on = True

    @classmethod
    def wrap(cls, code: str, text: object) -> str:
        if not cls.on:
            return str(text)

        # Line by line, so each line can be shown on its own (screen.py).
        return "\n".join(
            f"\033[{code}m{line}\033[0m" if line else "" for line in str(text).split("\n")
        )


def bold(t: object) -> str:
    return Colour.wrap("1", t)


def dim(t: object) -> str:
    return Colour.wrap("2", t)


def red(t: object) -> str:
    return Colour.wrap("31", t)


def green(t: object) -> str:
    return Colour.wrap("32", t)


def yellow(t: object) -> str:
    return Colour.wrap("33", t)


def cyan(t: object) -> str:
    return Colour.wrap("36", t)


def signed(n: int) -> str:
    return engine.format_modifier(n)


def coloured_signed(n: int, stat: str | None = None) -> str:
    text = signed(n)
    if n == 0:
        return dim(text)
    return green(text) if engine.is_good(stat or "", n) else red(text)


def character_width(character: str) -> int:
    """How many columns a character takes in a terminal."""

    if character == "\ufe0f":
        return 1  # turns a narrow symbol into a wide emoji
    if character == "\u200d" or unicodedata.combining(character):
        return 0

    return 2 if unicodedata.east_asian_width(character) in "WF" else 1


def display_width(text: str) -> int:
    """How many columns a text takes in a terminal, ignoring its colours."""

    return sum(character_width(c) for c in COLOUR_CODE.sub("", text))


def clip(text: str, width: int) -> str:
    """The text cut to a width, ending in "…" if anything was lost. Keeps its colours."""

    if display_width(text) <= width:
        return text

    kept = ""
    left = width - 1

    for piece in re.split(r"(\033\[[0-9;]*m)", text):
        if COLOUR_CODE.fullmatch(piece):
            kept += piece
            continue
        for character in piece:
            left -= character_width(character)
            if left < 0:
                return kept + "…" + ("\033[0m" if "\033" in kept else "")
            kept += character

    return kept


def fold(line: str, width: int, indent: int | None = None) -> list[str]:
    """
    A line split to fit a width, between words. The lines after the first
    are indented like it (or by `indent`) and keep its colours.
    """

    if display_width(line) <= width:
        return [line]

    if indent is None:
        text = COLOUR_CODE.sub("", line)
        indent = len(text) - len(text.lstrip(" "))

    indent = min(indent, width // 2)
    rows: list[str] = []
    row = ""
    used = 0  # columns taken in this row
    gap = ""  # the spaces before the next word, dropped at the end of a row
    colours: list[str] = []

    for piece in PIECES.findall(line):
        if COLOUR_CODE.fullmatch(piece):
            colours = [] if piece == "\033[0m" else [*colours, piece]
            row += gap + piece
            used += len(gap)
            gap = ""
        elif piece.isspace():
            gap += piece
        else:
            if used + len(gap) + display_width(piece) > width and used > indent:
                rows.append(row + ("\033[0m" if colours else ""))
                row = " " * indent + "".join(colours)
                used = indent
                gap = ""
            row += gap + piece
            used += len(gap) + display_width(piece)
            gap = ""

    return [*rows, row]


def say(text: str = "", indent: int | None = None) -> None:
    """Print text, folded so no line is wider than the page."""

    for line in text.split("\n"):
        for part in fold(line, Page.width, indent):
            print(part)


def heading(text: str) -> None:
    print()

    if not Colour.on:
        # Plain output is often a file or a pipe, which may not have the nicer line.
        print(f"== {text} ".ljust(Page.width, "="))
        return

    text = clip(text, Page.width - 6)
    line = "━" * (Page.width - display_width(text) - 4)
    print(cyan(f"{HEADING_LINE} ") + bold(cyan(text)) + " " + cyan(line))


def wrap(text: str, indent: str = "  ") -> None:
    """Print a card's text, with each of its paragraphs indented."""

    for paragraph in text.split("\n"):
        say(indent + paragraph if paragraph.strip() else "")


def bar(value: float, stat: str = "", width: int = 20) -> str:
    """A stat out of 100 as a bar: green when it's going well, red when it isn't."""

    filled = max(0, min(width, round(value * width / 100)))

    if not Colour.on:
        return "[" + "#" * filled + "." * (width - filled) + "]"

    well = 100 - value if stat == "stress" else value
    colour = green if well >= 60 else yellow if well >= 30 else red
    return colour("█" * filled) + dim("░" * (width - filled))


def describe_conditions(conditions: Conditions | None) -> str:
    parts = []
    for field, rule in (conditions or {}).items():
        if field == "flags":
            parts.append("flags " + ",".join(rule))
        elif isinstance(rule, dict):
            if "min" in rule:
                parts.append(f"{field}>={rule['min']}")
            if "max" in rule:
                parts.append(f"{field}<={rule['max']}")
        elif isinstance(rule, (list, tuple)):
            names = [r["event"] if isinstance(r, dict) else str(r) for r in rule]
            parts.append(f"{field} in {'/'.join(names)}")
        else:
            parts.append(f"{field}={rule}")
    return ", ".join(parts)


def describe_checks(stat_checks: StatChecks | None) -> str:
    """An option's checks in short: "intelligence+, stress-"."""

    return ", ".join(
        f"{stat}{'+' if direction > 0 else '-'}" for stat, direction in (stat_checks or {}).items()
    )


def describe_changes(changes: Changes) -> str:
    return ", ".join(f"{stat} {coloured_signed(v, stat)}" for stat, v in changes.items()) or dim(
        "nothing"
    )
