"""
Readable logs of playtest runs, written as Markdown files in logs/.

Each day is a short block: the event, the options (with the chosen one
marked), the dice, what happened and how the stats moved. Open a log in
any editor, or in a Markdown preview for nicer formatting.
"""

import collections
import functools
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import database
import engine
from engine import EMOJI
from engine.types import Character, DayReport, MenuReport, VoteCounts

from .life_stats import LifeStats
from .log_text import changes_text, living_text, signed, stats_line
from .view_event import life_change_lines

# In the packaged exe, saves and logs sit beside the exe, not in its temporary folder.
PROJECT_ROOT = (
    Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False)
    else Path(__file__).resolve().parent.parent
)
LOG_DIR = PROJECT_ROOT / "logs"


def timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H%M%S")


def _git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=PROJECT_ROOT, capture_output=True, text=True, check=True
    )
    return result.stdout.strip()


@functools.cache
def code_version() -> str:
    """
    The git commit the run used, for the log header. A seed only replays
    a run on the same code, so check out this commit to replay an old log.
    Edits to tracked files that aren't committed yet are flagged, since
    the commit alone won't bring those back.
    """

    try:
        commit = _git("rev-parse", "--short", "HEAD")
        edited = _git("status", "--porcelain", "--untracked-files=no")
    except (OSError, subprocess.CalledProcessError):
        return "unknown (not a git checkout)"

    return f"`{commit}`" + (" plus uncommitted changes" if edited else "")


class RunLog:
    """One Markdown log file for one life (or one interactive session)."""

    def __init__(self, path: str | Path, title: str, details: dict[str, object]) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.outcomes: collections.Counter[str] = collections.Counter()
        self.stats = LifeStats()
        self.days = 0
        self.file = open(self.path, "w", encoding="utf-8")  # noqa: SIM115 -- kept open for the whole life

        self.write(f"# {title}\n")
        for key, value in details.items():
            self.write(f"- **{key}:** {value}")
        self.write(f"- **Code:** {code_version()}")
        self.write("")

        start = database.get_character()
        self.write(
            f"**Starting character:** age {start['age']} · "
            f"{stats_line(start, start)} · {living_text(start)}\n"
        )
        self.write(f"**Personality:** {engine.personality_text(start)}\n")
        self.write("---\n")

    def write(self, line: str = "") -> None:
        self.file.write(line + "\n")

    def note(self, text: str) -> None:
        """Something the tester did by hand (e.g. changed a stat)."""

        self.write(f"> {EMOJI.TESTER_COMMAND} *{text}*\n")

    def menu(self, report: MenuReport) -> None:
        """Log a shop visit or activity from engine.take_choice's report."""

        choice = report["choice"]
        title = engine.MENUS[report["kind"]]["title"]

        if report["blocked"]:
            self.write(
                f"{EMOJI.SHOP} *{title}: couldn't do {choice['label']} ({'; '.join(report['blocked'])}).*\n"
            )
            return

        result = report["result"]
        assert result is not None  # only a blocked choice has no result
        votes = report["votes"]
        voted = f" with {max(votes.values())} of {report['voter_count']} votes" if votes else ""
        effects = changes_text(result["effects"])

        if result["sets"]:
            effects += " · sets " + ", ".join(f"{k} = {v}" for k, v in result["sets"].items())
        if report["flag_changes"]:
            effects += " · flags " + ", ".join(report["flag_changes"])
        for line in engine.rep_change_text(report["rep_changes"]):
            effects += " · " + line
        for change in report["experience_changes"]:
            effects += " · " + engine.experience_change_text(change)
        for combo in report["combos"]:
            effects += f" · {EMOJI.MOOD_COMBO} " + engine.combo_text(combo)
        for event_id, day in report["scheduled"]:
            effects += f" · follow-up `{event_id}` on day {day}"

        emoji = EMOJI.SHOP if report["kind"] == "shop" else EMOJI.ACTIVITY
        self.write(
            f"{emoji} **{title}: {choice['label']}**{voted} · {EMOJI.ROLL} {result['roll']} "
            f"{signed(result['modifier'])} = {result['total']} → {result['outcome']}  "
        )
        self.write(f"> {result['narrative']}\n")
        self.write(f"**Effects:** {effects}\n")

    def day(self, report: DayReport, votes: VoteCounts | None = None) -> None:
        """Log one day from engine.play_day's report."""

        event = report["event"]
        before, after = report["character_before"], report["character_after"]
        result = report["result"]

        if report["vetoed"]:
            self.write(f"## Day {before['day']} · Vetoed: {event['title']}")
            self.write(
                f"{EMOJI.VETO} *The community spent a token to skip "
                f"`{event['id']}`. {after['tokens']} left.*\n"
            )
            return

        self.days += 1
        self.stats.add(report)

        self.write(f"## Day {before['day']} · Age {before['age']} · {event['title']}")
        source = " · follow-up" if event.get("followup_only") else ""
        self.write(f"`{event['id']}` · {event['category']}{source} · {living_text(before)}\n")

        if report["omen"]:
            omen = report["omen"]
            self.write(
                f"{omen['emoji']} *Omen: {omen['name']} "
                f"({signed(omen['modifier'])} to every roll)*\n"
            )

        # The options, as they appeared in the poll.
        options = engine.available_options(event, before)
        omen_mods = engine.omen_modifiers(report["omen"])

        for index, option in enumerate(options):
            if option.get("veto"):
                self.write(f"- {chr(65 + index)}. {EMOJI.VETO} {option['label']}")
                continue

            if option.get("fate"):
                line = f"{chr(65 + index)}. {EMOJI.ROLL} {option['label']}"
                if report["chosen"] is option:
                    line = f"**{line}  ← chosen**"
                    if votes:
                        line += f" with {votes.get(index, 0)} votes"
                self.write(f"- {line}")
                continue

            modifier = engine.option_modifier(option, before, omen_mods)
            tags = [f"{engine.success_chance(modifier)}%", f"roll {signed(modifier)}"]
            difficulty = option.get("difficulty", "normal")

            if difficulty != "normal":
                tags.append(difficulty)

            cost = engine.money_cost(option, before)

            if cost:
                tags.append(f"costs {cost}")
            if option.get("deadly"):
                tags.append(f"{EMOJI.DEADLY} deadly")

            line = f"{chr(65 + index)}. {option['label']} ({', '.join(tags)})"

            if report["chosen"] is option:
                line = f"**{line}  ← chosen**"
                if report["no_vote"]:
                    line += " by the full moon (no vote)"
                elif votes:
                    line += f" with {votes.get(index, 0)} votes"

            self.write(f"- {line}")

        for option in event["options"]:
            if option not in options:
                reasons = engine.option_blockers(option, before)
                self.write(f"- ~~{option['label']}~~ (locked: {', '.join(reasons)})")

        self.write("")

        # The decision and the dice.
        if result:
            self.outcomes[result["outcome"]] += 1

            mods = (
                ", ".join(f"{reason} {signed(amount)}" for reason, amount in result["modifiers"])
                or "no modifiers"
            )

            if result["modifier_capped"]:
                mods += f", capped at ±{engine.MAX_MODIFIER}"

            if report["fate"] and report["option"]:
                self.write(f"Fate picked **{report['option']['label']}**.\n")

            if report["lucky"]:
                self.write(
                    f"{EMOJI.LUCKY} Lucky token: rolled {report['lucky'][0]}, rerolled {report['lucky'][1]}.\n"
                )

            self.write(
                f"{EMOJI.ROLL} **{result['roll']} {signed(result['modifier'])} "
                f"= {result['total']}** → **{result['outcome']}** "
                f"({mods})\n"
            )
            self.write(f"> {result['narrative']}\n")

            effects = changes_text(result["effects"])
            if result["sets"]:
                effects += " · sets " + ", ".join(f"{k} = {v}" for k, v in result["sets"].items())
            if report["flag_changes"]:
                effects += " · flags " + ", ".join(report["flag_changes"])
            for line in engine.rep_change_text(report["rep_changes"]):
                effects += " · " + line
            for change in report["cast_changes"]:
                effects += " · " + engine.cast_change_text(*change)
            for experience in report["experience_changes"]:
                effects += " · " + engine.experience_change_text(experience)
            for combo in report["combos"]:
                effects += f" · {EMOJI.MOOD_COMBO} " + engine.combo_text(combo)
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

        if report["wish_changes"]:
            wishes = "; ".join(
                engine.wish_line(wish_change) for wish_change in report["wish_changes"]
            )
            self.write(f"**On their mind:** {wishes}  ")
        if report["moods_ended"]:
            ended = ", ".join(engine.MOODLETS[flag]["name"] for flag in report["moods_ended"])
            self.write(f"**Wore off:** {ended}  ")

        self.write(f"**Now:** {stats_line(before, after)}")

        if any(
            after[f] != before[f]
            for f in ("living", "income", "partner", "lovers", "children", "pets", "form")
        ):
            self.write(f"**Life change:** {living_text(after)}")

        if report["birthday"]:
            stage = ""
            if engine.stage_of(after["age"]) != engine.stage_of(before["age"]):
                stage = f" A new stage of life: {engine.stage_name(after['age'])}."
            self.write(f"\n{EMOJI.BIRTHDAY} *Birthday! Now {after['age']}.{stage}*")

        if report["token_earned"]:
            self.write(f"\n{EMOJI.COMMUNITY_TOKEN} *Token earned ({after['tokens']} now).*")

        for line in life_change_lines(report):
            self.write(f"\n{EMOJI.LIFE_CHANGES} *{line}*")

        for achievement in report["achievements"]:
            self.write(
                f"\n{EMOJI.ACHIEVEMENT} **{achievement['name']}**: {achievement['description']}"
            )

        if report["died"]:
            life = report["life"]
            assert life is not None  # a death always records the life
            self.write(f"\n# {EMOJI.GRAVE} {report['cause']}")
            note = engine.death_note(report["cause"], life["life"])
            if note:
                self.write(f"*{note}*  ")
            self.write(
                f"Died at age {after['age']} on day {after['day']}. "
                f"**Life score {life['score']}.** Passes on: "
                f"{engine.TRAITS[life['heirloom']]['name']} and "
                f"{life['inheritance']} money."
            )
            self.write(
                "Epitaph choices: " + " / ".join(f"*“{text}”*" for text in report["epitaphs"] or [])
            )

        self.write("")

    def close(self, extra: dict[str, object] | None = None) -> Character:
        """Write the summary at the end, close the file and return the character as it ended."""

        end = database.get_character()

        self.write("---\n")
        self.write("## Summary\n")
        if not end["alive"]:
            self.write(f"- **Ended:** {end['cause_of_death']} (age {end['age']}, day {end['day']})")
        else:
            self.write(f"- **Still alive** at age {end['age']}, day {end['day']}")
        self.write(f"- **Days logged:** {self.days}")
        unlocked = [
            engine.ACHIEVEMENTS_BY_ID[a]["name"]
            for a in database.get_unlocked()
            if a in engine.ACHIEVEMENTS_BY_ID
        ]
        self.write(f"- **Achievements:** {', '.join(unlocked) or 'none'}")
        self.write(f"- **Final:** {stats_line(end, end)} · {living_text(end)}")
        self.write(
            "- **Outcomes:** " + ", ".join(f"{k} {v}" for k, v in self.outcomes.most_common())
        )
        for key, value in (extra or {}).items():
            self.write(f"- **{key}:** {value}")

        self.write("\n## Life in numbers\n")
        for line in self.stats.lines():
            self.write(line)

        self.file.close()
        return end
