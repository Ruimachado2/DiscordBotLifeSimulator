"""
Terminal output helpers: colours, headings, bars, and describing
conditions, checks and stat changes.
"""

import textwrap

import engine


WIDTH = 78


class Colour:
    on = True

    @classmethod
    def wrap(cls, code, text):
        return f"\033[{code}m{text}\033[0m" if cls.on else str(text)


def bold(t): return Colour.wrap("1", t)


def dim(t): return Colour.wrap("2", t)


def red(t): return Colour.wrap("31", t)


def green(t): return Colour.wrap("32", t)


def yellow(t): return Colour.wrap("33", t)


def cyan(t): return Colour.wrap("36", t)


def signed(n):
    return engine.format_modifier(n)


def coloured_signed(n, stat=None):
    text = signed(n)
    if n == 0:
        return dim(text)
    return green(text) if engine.is_good(stat, n) else red(text)


def heading(text):
    print()
    print(bold(cyan(f"== {text} ".ljust(WIDTH, "="))))


def wrap(text, indent="  "):
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            print()
            continue
        print(textwrap.fill(
            paragraph, WIDTH,
            initial_indent=indent, subsequent_indent=indent
        ))


def bar(value):
    filled = max(0, min(20, round(value / 5)))
    return "[" + "#" * filled + "." * (20 - filled) + "]"


def describe_conditions(conditions):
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
            parts.append(f"{field} in {'/'.join(rule)}")
        else:
            parts.append(f"{field}={rule}")
    return ", ".join(parts)


def describe_checks(checks):
    return ", ".join(
        f"{stat}{'+' if d > 0 else '-'}" for stat, d in (checks or {}).items()
    )


def describe_changes(changes):
    return ", ".join(
        f"{stat} {coloured_signed(v, stat)}" for stat, v in changes.items()
    ) or dim("nothing")
