"""
Numbers counted across a life (or many): outcomes, odds, omens,
tokens... summarised at the end of a log.
"""

import collections

import engine
from engine.types import DayReport

from .log_text import SHORT, percent, signed


class LifeStats:
    """
    Numbers about a run, collected from play_day reports: how the stats
    moved, where money went, how decisions turned out, how people voted.
    Just for reading; nothing in the game uses them.
    """

    def __init__(self) -> None:
        self.days = 0
        self.stage_days: collections.Counter[str] = collections.Counter()
        self.stat_values: collections.defaultdict[str, list[int]] = collections.defaultdict(list)
        self.debt_days = 0
        self.money_flow: collections.Counter[str] = collections.Counter()
        self.daily_life: collections.Counter[str] = collections.Counter()
        self.outcomes: collections.Counter[str] = collections.Counter()
        self.naturals: collections.Counter[int] = collections.Counter()
        # difficulty -> [times picked, times it worked]
        self.difficulty: collections.defaultdict[str, list[int]] = collections.defaultdict(
            lambda: [0, 0]
        )
        self.deadly_picked = 0
        self.fate = 0
        self.omens: collections.Counter[str] = collections.Counter()
        self.tokens_earned = 0
        self.lucky_used = 0
        self.lucky_saved = 0
        self.nobody_voted = 0
        self.voters: list[int] = []
        self.agreed = 0
        self.torn = 0
        self.best_streak = 0
        self.categories: collections.Counter[str] = collections.Counter()
        self.events: set[str] = set()
        self.followups = 0
        self.flags: collections.Counter[str] = collections.Counter()

    def add(self, report: DayReport) -> None:
        """Count one day's report."""
        before, after = report["character_before"], report["character_after"]
        result = report["result"]

        self.days += 1
        self.stage_days[engine.stage_name(before["age"])] += 1
        self.categories[report["event"]["category"]] += 1
        self.events.add(report["event"]["id"])
        self.followups += bool(report["event"].get("followup_only"))
        self.flags.update(f for f in report["flag_changes"] if not f.startswith("-"))

        for stat in engine.STATS:
            self.stat_values[stat].append(engine.stat_value(after, stat))

        if after["money"] < 0:
            self.debt_days += 1

        for reason, changes in report["upkeep"]:
            name = reason.split(" (")[0]
            self.daily_life[name] += 1

            if "money" in changes:
                self.money_flow[name] += changes["money"]

        if report["voter_count"] is not None:
            self.voters.append(report["voter_count"])
            self.best_streak = max(self.best_streak, report["streak"])

        if report["omen"]:
            self.omens[report["omen"]["name"]] += 1

        self.tokens_earned += report["token_earned"]

        if report["lucky"]:
            self.lucky_used += 1
            self.lucky_saved += bool(result and result["level"] >= engine.MIXED_SUCCESS)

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
        option = report["option"]
        self.deadly_picked += bool(option and option.get("deadly"))
        self.fate += report["fate"]

        reasons = [reason for reason, _ in result["modifiers"]]
        self.agreed += "The community agrees" in reasons
        self.torn += "The community is torn" in reasons

    def lines(self) -> list[str]:
        """The numbers as Markdown lines."""

        if not self.days:
            return ["No days played."]

        out = []
        decided = sum(self.outcomes.values())

        out.append(
            f"**Days:** {self.days} ("
            + ", ".join(f"{name} {days}" for name, days in self.stage_days.items())
            + ")\n"
        )

        out.append("| Stat | Average | Lowest | Highest |")
        out.append("|---|---|---|---|")
        for stat in (*engine.BOUNDED_STATS, "money"):
            values = self.stat_values[stat]
            out.append(
                f"| {SHORT[stat]} | {sum(values) / len(values):.0f} "
                f"| {min(values)} | {max(values)} |"
            )
        out.append("")

        out.append(
            f"**Money:** {self.debt_days} days in debt "
            f"({percent(self.debt_days, self.days)}). Where it went: "
            + ", ".join(
                f"{name} {signed(amount)}" for name, amount in self.money_flow.most_common()
            )
            + "  "
        )

        out.append(
            "**Daily life (days it happened):** "
            + ", ".join(f"{name} {count}" for name, count in self.daily_life.most_common())
            + "  "
        )

        if decided:
            out.append(
                "**Outcomes:** "
                + ", ".join(
                    f"{name} {count} ({percent(count, decided)})"
                    for name, count in self.outcomes.most_common()
                )
                + f". Natural 20s: {self.naturals[20]}, natural 1s: "
                f"{self.naturals[1]}.  "
            )

            out.append(
                "**Options picked:** "
                + ", ".join(
                    f"{level} {count} (worked {percent(worked, count)})"
                    for level, (count, worked) in sorted(self.difficulty.items())
                )
                + f". Deadly options picked: {self.deadly_picked}. "
                f"Fate decided: {self.fate}.  "
            )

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
                + (
                    " ("
                    + ", ".join(f"{name} {count}" for name, count in self.omens.most_common(3))
                    + ")"
                    if self.omens
                    else ""
                )
                + f". **Tokens:** {self.tokens_earned} earned, "
                f"{self.lucky_used} lucky rerolls ({self.lucky_saved} "
                f"turned a failure around).  "
            )

        out.append(
            f"**Events:** {len(self.events)} different, follow-ups "
            f"{self.followups}. Most common categories: "
            + ", ".join(f"{name} {count}" for name, count in self.categories.most_common(5))
            + "  "
        )

        if self.flags:
            out.append(
                "**Flags gained:** "
                + ", ".join(
                    name if count == 1 else f"{name} ×{count}"
                    for name, count in self.flags.most_common()
                )
                + "  "
            )

        return out
