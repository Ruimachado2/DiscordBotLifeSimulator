"""
Terminal output helpers: colours, headings, bars, and describing
conditions, checks and stat changes.
"""

import textwrap

import engine
from engine.types import Changes, Conditions, StatChecks

WIDTH = 78


class Colour:
    on = True

    @classmethod
    def wrap(cls, code: str, text: object) -> str:
        return f"\033[{code}m{text}\033[0m" if cls.on else str(text)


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


def heading(text: str) -> None:
    print()
    print(bold(cyan(f"== {text} ".ljust(WIDTH, "="))))


def wrap(text: str, indent: str = "  ") -> None:
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            print()
            continue
        print(textwrap.fill(paragraph, WIDTH, initial_indent=indent, subsequent_indent=indent))


def bar(value: float) -> str:
    filled = max(0, min(20, round(value / 5)))
    return "[" + "#" * filled + "." * (20 - filled) + "]"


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
