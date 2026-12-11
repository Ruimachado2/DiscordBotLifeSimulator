"""
Readable logs of playtest runs, written as Markdown files in logs/.

Each day is a short block: the event, the options (with the chosen one
marked), the dice, what happened and how the stats moved. Open a log in
any editor, or in a Markdown preview for nicer formatting.
"""

import collections
from datetime import datetime
from pathlib import Path

import database
import engine


LOG_DIR = Path(__file__).resolve().parent / "logs"

SHORT = {
    "happiness": "Happiness",
    "health": "Health",
    "intelligence": "Intelligence",
    "social": "Social",
    "stress": "Stress",
    "money": "Money",
}


def timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H%M%S")


def signed(n):
    return engine.format_modifier(n)


def changes_text(changes):
    return ", ".join(
        f"{SHORT.get(stat, stat)} {signed(amount)}"
        for stat, amount in changes.items()
    ) or "nothing"


def stats_line(before, after):
    """Health 80 (-5) · Money 31 (+6) ... changed values get a (+n)."""

    parts = []

    for stat in engine.BOUNDED_STATS + ("money",):
        value = after[stat]
        delta = after[stat] - before[stat]
        parts.append(
            f"{SHORT[stat]} {value} ({signed(delta)})" if delta
            else f"{SHORT[stat]} {value}"
        )

    return " · ".join(parts)


def living_text(character):
    living, rent = engine.LIVING.get(character["living"], ("?", 0))
    return (f"{living}, income {character['income']}/day, "
            f"rent {rent}/day")


class RunLog:
    """One Markdown log file for one life (or one interactive session)."""

    def __init__(self, path, title, details):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.outcomes = collections.Counter()
        self.days = 0
        self.file = open(self.path, "w", encoding="utf-8")

        self.write(f"# {title}\n")
        for key, value in details.items():
            self.write(f"- **{key}:** {value}")
        self.write("")

        start = database.get_character()
        self.write(f"**Starting character:** age {start['age']} · "
                   f"{stats_line(start, start)} · {living_text(start)}\n")
        self.write("---\n")

    def write(self, line=""):
        self.file.write(line + "\n")

    def note(self, text):
        """Something the tester did by hand (e.g. changed a stat)."""

        self.write(f"> 🛠️ *{text}*\n")

    def day(self, report, votes=None):
        """Log one day from engine.play_day's report."""

        self.days += 1
        event = report["event"]
        before, after = report["before"], report["after"]
        result = report["result"]

        self.write(f"## Day {before['day']} · Age {before['age']} · "
                   f"{event['title']}")
        source = " · follow-up" if event.get("followup_only") else ""
        self.write(f"`{event['id']}` · {event['category']}{source} · "
                   f"{living_text(before)}\n")

        # The options, as they appeared in the poll.
        options = engine.available_options(event, before)

        for index, option in enumerate(options):
            if option.get("fate"):
                line = f"{chr(65 + index)}. 🎲 {option['label']}"
                if report["chosen"] is option:
                    line = f"**{line}  ← chosen**"
                    if votes:
                        line += f" with {votes.get(index, 0)} votes"
                self.write(f"- {line}")
                continue

            modifier = engine.option_modifier(option, before)
            tags = [f"roll {signed(modifier)}"]
            difficulty = option.get("difficulty", "normal")

            if difficulty != "normal":
                tags.append(difficulty)

            cost = engine.money_cost(option, before)

            if cost:
                tags.append(f"costs {cost}")
            if option.get("deadly"):
                tags.append("☠️ deadly")

            line = f"{chr(65 + index)}. {option['label']} ({', '.join(tags)})"

            if report["chosen"] is option:
                line = f"**{line}  ← chosen**"
                if votes:
                    line += f" with {votes.get(index, 0)} votes"

            self.write(f"- {line}")

        for option in event["options"]:
            if option not in options:
                reasons = engine.option_blockers(option, before)
                self.write(f"- ~~{option['label']}~~ "
                           f"(locked: {', '.join(reasons)})")

        self.write("")

        # The decision and the dice.
        if result:
            self.outcomes[result["outcome"]] += 1

            mods = ", ".join(
                f"{reason} {signed(amount)}"
                for reason, amount in result["modifiers"]
            ) or "no modifiers"

            if result["modifier_capped"]:
                mods += f", capped at ±{engine.MAX_MODIFIER}"

            if report["fate"]:
                self.write(f"Fate picked **{report['option']['label']}**.\n")

            self.write(f"🎲 **{result['roll']} {signed(result['modifier'])} "
                       f"= {result['total']}** → **{result['outcome']}** "
                       f"({mods})\n")
            self.write(f"> {result['narrative']}\n")

            effects = changes_text(result["effects"])
            if result["sets"]:
                effects += " · sets " + ", ".join(
                    f"{k} = {v}" for k, v in result["sets"].items()
                )
            if report["flag_changes"]:
                effects += " · flags " + ", ".join(report["flag_changes"])
            for event_id, day in report["scheduled"]:
                effects += f" · follow-up `{event_id}` on day {day}"
            self.write(f"**Effects:** {effects}  ")
        else:
            self.outcomes["Nobody voted"] += 1
            self.write("*Nobody voted. No decision was made.*\n")

        if report["upkeep"]:
            upkeep = "; ".join(
                f"{reason.split(' (')[0]} {changes_text(changes)}"
                for reason, changes in report["upkeep"]
            )
            self.write(f"**Daily life:** {upkeep}  ")

        self.write(f"**Now:** {stats_line(before, after)}")

        if after["living"] != before["living"] or \
                after["income"] != before["income"]:
            self.write(f"**Life change:** {living_text(after)}")

        if report["birthday"]:
            stage = ""
            if engine.stage_of(after["age"]) != engine.stage_of(before["age"]):
                stage = f" A new stage of life: {engine.stage_name(after['age'])}."
            self.write(f"\n🎂 *Birthday! Now {after['age']}.{stage}*")

        for achievement in report["achievements"]:
            self.write(f"\n🏆 **{achievement['name']}**: "
                       f"{achievement['description']}")

        if report["died"]:
            life = report["life"]
            self.write(f"\n# 🪦 {report['cause']}")
            self.write(f"Died at age {after['age']} on day {after['day']}. "
                       f"**Life score {life['score']}.** Passes on: "
                       f"{engine.TRAITS[life['heirloom']]['name']} and "
                       f"{life['inheritance']} money.")

        self.write("")

    def close(self, extra=None):
        end = database.get_character()

        self.write("---\n")
        self.write("## Summary\n")
        if not end["alive"]:
            self.write(f"- **Ended:** {end['cause_of_death']} "
                       f"(age {end['age']}, day {end['day']})")
        else:
            self.write(f"- **Still alive** at age {end['age']}, "
                       f"day {end['day']}")
        self.write(f"- **Days logged:** {self.days}")
        unlocked = [engine.ACHIEVEMENTS_BY_ID[a]["name"]
                    for a in database.get_unlocked()
                    if a in engine.ACHIEVEMENTS_BY_ID]
        self.write(f"- **Achievements:** {', '.join(unlocked) or 'none'}")
        self.write(f"- **Final:** {stats_line(end, end)} · {living_text(end)}")
        self.write("- **Outcomes:** " + ", ".join(
            f"{k} {v}" for k, v in self.outcomes.most_common()
        ))
        for key, value in (extra or {}).items():
            self.write(f"- **{key}:** {value}")

        self.file.close()
        return end
