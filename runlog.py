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
    family = engine.family_text(character)
    form = engine.form_of(character)
    creature = (f"{form['emoji']} {form['name']}, "
                if character["form"] != "human" else "")
    return (f"{creature}{living}, income {character['income']}/day, "
            f"rent {rent}/day" + (f", {family}" if family else ""))


def percent(part, whole):
    return f"{part / whole * 100:.0f}%" if whole else "-"


class LifeStats:
    """
    Numbers about a run, collected from play_day reports: how the stats
    moved, where money went, how decisions turned out, how people voted.
    Just for reading; nothing in the game uses them.
    """

    def __init__(self):
        self.days = 0
        self.stage_days = collections.Counter()
        self.stat_values = collections.defaultdict(list)
        self.debt_days = 0
        self.money_flow = collections.Counter()
        self.daily_life = collections.Counter()
        self.outcomes = collections.Counter()
        self.naturals = collections.Counter()
        self.difficulty = collections.defaultdict(lambda: [0, 0])
        self.deadly_picked = 0
        self.fate = 0
        self.omens = collections.Counter()
        self.tokens_earned = 0
        self.lucky_used = 0
        self.lucky_saved = 0
        self.nobody_voted = 0
        self.voters = []
        self.agreed = 0
        self.torn = 0
        self.best_streak = 0
        self.categories = collections.Counter()
        self.events = set()
        self.followups = 0
        self.flags = collections.Counter()

    def add(self, report):
        before, after = report["before"], report["after"]
        result = report["result"]

        self.days += 1
        self.stage_days[engine.stage_name(before["age"])] += 1
        self.categories[report["event"]["category"]] += 1
        self.events.add(report["event"]["id"])
        self.followups += bool(report["event"].get("followup_only"))
        self.flags.update(f for f in report["flag_changes"]
                          if not f.startswith("-"))

        for stat in engine.STATS:
            self.stat_values[stat].append(after[stat])

        if after["money"] < 0:
            self.debt_days += 1

        for reason, changes in report["upkeep"]:
            name = reason.split(" (")[0]
            self.daily_life[name] += 1

            if "money" in changes:
                self.money_flow[name] += changes["money"]

        if report["voters"] is not None:
            self.voters.append(report["voters"])
            self.best_streak = max(self.best_streak, report["streak"])

        if report["omen"]:
            self.omens[report["omen"]["name"]] += 1

        self.tokens_earned += report["token_earned"]

        if report["lucky"]:
            self.lucky_used += 1
            self.lucky_saved += bool(result and result["level"]
                                     >= engine.MIXED_SUCCESS)

        if not result:
            self.nobody_voted += 1
            return

        if result["effects"].get("money"):
            self.money_flow["Events"] += result["effects"]["money"]

        self.outcomes[result["outcome"]] += 1
        self.naturals[result["roll"]] += result["roll"] in (1, 20)
        picked = self.difficulty[result["difficulty"]]
        picked[0] += 1
        picked[1] += result["level"] >= engine.MIXED_SUCCESS
        self.deadly_picked += bool(report["option"].get("deadly"))
        self.fate += report["fate"]

        reasons = [reason for reason, _ in result["modifiers"]]
        self.agreed += "The community agrees" in reasons
        self.torn += "The community is torn" in reasons

    def lines(self):
        """The numbers as Markdown lines."""

        if not self.days:
            return ["No days played."]

        out = []
        decided = sum(self.outcomes.values())

        out.append(f"**Days:** {self.days} ("
                   + ", ".join(f"{name} {days}"
                               for name, days in self.stage_days.items())
                   + ")\n")

        out.append("| Stat | Average | Lowest | Highest |")
        out.append("|---|---|---|---|")
        for stat in engine.BOUNDED_STATS + ("money",):
            values = self.stat_values[stat]
            out.append(f"| {SHORT[stat]} | {sum(values) / len(values):.0f} "
                       f"| {min(values)} | {max(values)} |")
        out.append("")

        out.append(f"**Money:** {self.debt_days} days in debt "
                   f"({percent(self.debt_days, self.days)}). Where it went: "
                   + ", ".join(f"{name} {signed(amount)}" for name, amount
                               in self.money_flow.most_common()) + "  ")

        out.append("**Daily life (days it happened):** " + ", ".join(
            f"{name} {count}" for name, count in self.daily_life.most_common()
        ) + "  ")

        if decided:
            out.append("**Outcomes:** " + ", ".join(
                f"{name} {count} ({percent(count, decided)})"
                for name, count in self.outcomes.most_common()
            ) + f". Natural 20s: {self.naturals[20]}, natural 1s: "
                f"{self.naturals[1]}.  ")

            out.append("**Options picked:** " + ", ".join(
                f"{level} {count} (worked {percent(worked, count)})"
                for level, (count, worked) in sorted(self.difficulty.items())
            ) + f". Deadly options picked: {self.deadly_picked}. "
                f"Fate decided: {self.fate}.  ")

        if self.voters:
            out.append(
                f"**Voting:** average {sum(self.voters) / len(self.voters):.1f}"
                f" voters, all agreed {self.agreed} times, torn "
                f"{self.torn} times, best turnout streak {self.best_streak} "
                f"days, nobody voted {self.nobody_voted} days.  "
            )
        elif self.nobody_voted:
            out.append(f"**Nobody voted:** {self.nobody_voted} days.  ")

        if self.omens or self.tokens_earned:
            out.append(
                f"**Omens:** {sum(self.omens.values())} days"
                + (" (" + ", ".join(f"{name} {count}" for name, count
                                    in self.omens.most_common(3)) + ")"
                   if self.omens else "")
                + f". **Tokens:** {self.tokens_earned} earned, "
                f"{self.lucky_used} lucky rerolls ({self.lucky_saved} "
                f"turned a failure around).  "
            )

        out.append(
            f"**Events:** {len(self.events)} different, follow-ups "
            f"{self.followups}. Most common categories: "
            + ", ".join(f"{name} {count}"
                        for name, count in self.categories.most_common(5))
            + "  "
        )

        if self.flags:
            out.append("**Flags gained:** " + ", ".join(
                name if count == 1 else f"{name} ×{count}"
                for name, count in self.flags.most_common()
            ) + "  ")

        return out


class RunLog:
    """One Markdown log file for one life (or one interactive session)."""

    def __init__(self, path, title, details):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.outcomes = collections.Counter()
        self.stats = LifeStats()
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

        event = report["event"]
        before, after = report["before"], report["after"]
        result = report["result"]

        if report["vetoed"]:
            self.write(f"## Day {before['day']} · Vetoed: {event['title']}")
            self.write(f"🎟️ *The community spent a token to skip "
                       f"`{event['id']}`. {after['tokens']} left.*\n")
            return

        self.days += 1
        self.stats.add(report)

        self.write(f"## Day {before['day']} · Age {before['age']} · "
                   f"{event['title']}")
        source = " · follow-up" if event.get("followup_only") else ""
        self.write(f"`{event['id']}` · {event['category']}{source} · "
                   f"{living_text(before)}\n")

        if report["omen"]:
            omen = report["omen"]
            self.write(f"{omen['emoji']} *Omen: {omen['name']} "
                       f"({signed(omen['modifier'])} to every roll)*\n")

        # The options, as they appeared in the poll.
        options = engine.available_options(event, before)
        omen_mods = engine.omen_modifiers(report["omen"])

        for index, option in enumerate(options):
            if option.get("veto"):
                self.write(f"- {chr(65 + index)}. 🎟️ {option['label']}")
                continue

            if option.get("fate"):
                line = f"{chr(65 + index)}. 🎲 {option['label']}"
                if report["chosen"] is option:
                    line = f"**{line}  ← chosen**"
                    if votes:
                        line += f" with {votes.get(index, 0)} votes"
                self.write(f"- {line}")
                continue

            modifier = engine.option_modifier(option, before, omen_mods)
            tags = [f"{engine.success_chance(modifier)}%",
                    f"roll {signed(modifier)}"]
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
                if report["no_vote"]:
                    line += " by the full moon (no vote)"
                elif votes:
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

            if report["lucky"]:
                self.write(f"🍀 Lucky token: rolled {report['lucky'][0]}, "
                           f"rerolled {report['lucky'][1]}.\n")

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

        if any(after[f] != before[f] for f in
               ("living", "income", "partner", "children", "pets",
                "form")):
            self.write(f"**Life change:** {living_text(after)}")

        if report["birthday"]:
            stage = ""
            if engine.stage_of(after["age"]) != engine.stage_of(before["age"]):
                stage = f" A new stage of life: {engine.stage_name(after['age'])}."
            self.write(f"\n🎂 *Birthday! Now {after['age']}.{stage}*")

        if report["token_earned"]:
            self.write(f"\n🎟️ *Token earned ({after['tokens']} now).*")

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
            self.write("Epitaph choices: " + " / ".join(
                f"*“{text}”*" for text in report["epitaphs"]))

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

        self.write("\n## Life in numbers\n")
        for line in self.stats.lines():
            self.write(line)

        self.file.close()
        return end
