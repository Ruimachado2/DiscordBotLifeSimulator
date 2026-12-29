"""
The box at the top of the split screen: the character at a glance, with
how much each stat has just changed. The "stats" command shows the rest.
"""

import database
import engine
from engine import EMOJI
from engine.types import Character

from .output import bar, bold, clip, cyan, dim, display_width, green, red

# The stats' emojis and names, in the order they're shown.
STAT_LABELS = {
    "happiness": (EMOJI.HAPPINESS, "Happiness"),
    "health": (EMOJI.HEALTH, "Health"),
    "fitness": (EMOJI.FITNESS, "Fitness"),
    "intelligence": (EMOJI.INTELLIGENCE, "Intelligence"),
    "academics": (EMOJI.ACADEMICS, "Academics"),
    "job_performance": (EMOJI.JOB_PERFORMANCE, "Job performance"),
    "social": (EMOJI.SOCIAL, "Social"),
    "stress": (EMOJI.STRESS, "Stress"),
}

# From this many columns, the facts go beside the stats instead of under them.
COLUMNS_TO_SHOW_FACTS_BESIDE = 112
STAT_COLUMN_WIDTH = 39

# The parts of a stat's cell that aren't its bar: emoji, name, value and change.
STAT_CELL_TEXT_WIDTH = 29

# A row of the box: each cell's column in the window, and its text.
Row = list[tuple[int, str]]


class Dashboard:
    """Draws the box, and remembers the stats it last showed to mark what changed."""

    def __init__(self) -> None:
        self.life = 0
        self.day = 0
        self.values: dict[str, int] = {}
        self.changes: dict[str, int] = {}

    def draw(self, columns: int, max_rows: int) -> list[str]:
        """The box, as wide as the window. The least important rows go first if it's too tall."""

        character = database.get_character()
        self.note_changes(character)
        inside = columns - 4
        beside = columns >= COLUMNS_TO_SHOW_FACTS_BESIDE

        stat_width = STAT_COLUMN_WIDTH if beside else inside // 2
        rows = self.stat_rows(character, stat_width)
        facts = self.facts(character)

        if beside:
            column = 3 + 2 * stat_width
            short = [fact for fact in facts if display_width(fact) < columns - column]
            for row, fact in zip(rows, short, strict=False):
                row.append((column, fact))
                facts.remove(fact)

        # Two short facts share a row; a long one gets its own.
        while facts:
            first = facts.pop(0)
            half = inside // 2
            if facts and display_width(first) < half and display_width(facts[0]) <= half:
                rows.append([(3, first), (3 + half, facts.pop(0))])
            else:
                rows.append([(3, first)])

        rows = rows[: max(1, max_rows - 2)]
        return [
            self.top_edge(character, columns),
            *(box_row(row, columns) for row in rows),
            cyan("╰" + "─" * (columns - 2) + "╯"),
        ]

    def note_changes(self, character: Character) -> None:
        """Work out how each stat changed since the box last showed something different."""

        values = {stat: engine.stat_value(character, stat) for stat in (*STAT_LABELS, "money")}

        if (character["life"], character["day"], values) == (self.life, self.day, self.values):
            return

        # A life ended early keeps its number, but starts again from day 1.
        same_life = character["life"] == self.life and character["day"] >= self.day
        self.changes = (
            {stat: value - self.values[stat] for stat, value in values.items()} if same_life else {}
        )
        self.life, self.day, self.values = character["life"], character["day"], values

    def change_text(self, stat: str) -> str:
        """e.g. "▲5" in green, or red when the change is bad news."""

        change = self.changes.get(stat, 0)

        if not change:
            return ""

        text = f"{'▲' if change > 0 else '▼'}{abs(change)}"
        return green(text) if engine.is_good(stat, change) else red(text)

    def top_edge(self, character: Character, columns: int) -> str:
        age = f"Age {character['age']} ({engine.stage_name(character['age'])})"
        title = f"{bold(engine.life_name(character))} · Day {character['day']} · {age}"

        if character["form"] != "human":
            form = engine.form_of(character)
            title += f" · {form['emoji']} {form['name']}"

        if not character["alive"]:
            title += " · " + red(bold("DECEASED"))

        title = clip(title, columns - 8)
        line = cyan("╭" + "─" * (columns - 2) + "╮")
        # Written over the line, so an emoji of an odd width can't push the corner out.
        return f"{line}\033[4G {title} "

    def stat_rows(self, character: Character, width: int) -> list[Row]:
        """The stats with their bars, in two columns read downwards."""

        cells = []
        bar_width = max(4, min(12, width - STAT_CELL_TEXT_WIDTH))

        for stat in engine.shown_stats(character, tuple(STAT_LABELS)):
            emoji, name = STAT_LABELS[stat]
            value = engine.stat_value(character, stat)
            cells.append(
                (
                    emoji,
                    f"{name:<16}{bar(value, stat, bar_width)} {value:>3} {self.change_text(stat)}",
                )
            )

        half = (len(cells) + 1) // 2
        rows: list[Row] = [[] for _ in range(half)]

        for index, (emoji, text) in enumerate(cells):
            column = 3 + (index // half) * width
            rows[index % half] += [(column, emoji), (column + 3, text)]

        return rows

    def facts(self, character: Character) -> list[str]:
        """Everything else worth keeping in view, the most important first."""

        money = character["money"]
        amount = red(money) if money < 0 else bold(money)
        facts = [f"{EMOJI.MONEY} Money {amount} {self.change_text('money')}".rstrip()]

        living, rent = engine.HOUSING.get(character["living"], (character["living"], 0))

        if engine.is_home(character):
            wages = [f"earns {character['income']}"] if character["income"] else []
            costs = [f"rent {rent}"] if rent else []
            facts.append(" · ".join([f"{EMOJI.HOME} {living}", *wages, *costs]))
        else:
            place = engine.place_of(character)
            facts.append(f"{place['emoji']} {place['name']}")

        facts += [
            plain(line).replace("d left)", "d)")
            for line in engine.wishes_text(character).splitlines()
        ]

        ambition = engine.ambition_text(character)
        if ambition:
            facts.append(dim(" · ").join(plain(line) for line in ambition.splitlines()))

        depression = engine.depression_text(character)
        if depression:
            facts.append(depression.splitlines()[0])

        moods = [
            f"{m['emoji']} {m['name']} ({days}d)" for _, m, days in engine.moodlets_of(character)
        ]
        if moods:
            facts.append("  ".join(moods))

        momentum = engine.momentum_text(character)
        if momentum:
            facts.append(momentum)

        family = engine.family_text(character)
        if family:
            facts.append(f"{EMOJI.FAMILY} {family}")

        if character["tokens"]:
            facts.append(f"{EMOJI.COMMUNITY_TOKEN} {character['tokens']} community token(s)")

        traits = [
            trait["name"] for flag, trait in engine.traits_of(character) if not engine.is_mood(flag)
        ]
        if traits:
            facts.append(f"{EMOJI.TRAIT} {', '.join(traits)}")

        return facts


def plain(text: str) -> str:
    """The text without Discord's bold marks."""

    return text.replace("*", "")


def box_row(row: Row, columns: int) -> str:
    """
    One row between the box's sides. Every cell starts at an exact column
    (\\033[<n>G), since terminals disagree on how wide some emojis are.
    """

    line = cyan("│")

    for index, (column, text) in enumerate(row):
        end = row[index + 1][0] if index + 1 < len(row) else columns
        line += f"\033[{column}G" + clip(text, end - column - 1)

    return line + f"\033[{columns}G" + cyan("│")
