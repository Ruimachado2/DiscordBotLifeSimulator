"""
Whole-life simulations (--lives): many lives in a row, with a summary
for balance checks.
"""

import collections
import random
import statistics
from datetime import datetime
from pathlib import Path

import database
import engine

from . import runlog, session
from .autopilot import replay_command, simulated_day
from .life_stats import LifeStats
from .output import bold, dim, heading


def simulate_lives(lives: int, max_days: int, policy: str, seed: int, log_dir: Path | None) -> None:
    """Play many whole lives with simulated choices and summarise them."""

    print(
        bold(
            f"Simulating {lives} lives ({policy} choices, up to {max_days} days each, seed {seed})"
        )
    )

    ages, days_lived = [], []
    causes: collections.Counter[str] = collections.Counter()
    samples: collections.defaultdict[str, list[int]] = collections.defaultdict(
        list
    )  # stat -> values sampled daily
    in_debt_days = 0
    depressed_days = depressions = 0
    total_days = 0
    life_rows: list[tuple[int, int, int, int, str]] = []
    scores: list[int] = []
    achievement_counts: collections.Counter[str] = collections.Counter()
    all_lives = LifeStats()  # numbers across every life

    for number in range(1, lives + 1):
        # Each life gets its own seed so it can be replayed on its own.
        life_seed = seed + number - 1
        random.seed(life_seed)
        engine.new_life(inherit=False)

        log = None
        if log_dir:
            log = runlog.RunLog(
                log_dir / f"life_{number:03d}.md",
                f"Life {number} of {lives} (seed {life_seed})",
                {
                    "Seed": life_seed,
                    "Policy": policy,
                    "Ageing": engine.ageing_text(),
                    "Replay": f"`{replay_command(life_seed, policy, max_days)}`",
                },
            )

        for _ in range(max_days):
            report = simulated_day(policy)
            after = report["character_after"]
            total_days += 1
            all_lives.add(report)

            if log:
                log.day(report)

                for done in report["menus"]:
                    log.menu(done)

            for stat in engine.STATS:
                samples[stat].append(engine.stat_value(after, stat))
            if after["money"] < 0:
                in_debt_days += 1
            if engine.is_depressed(after):
                depressed_days += 1
            if report.get("depression") == "started":
                depressions += 1

            if report["died"]:
                break

        end = log.close() if log else database.get_character()
        if report["life"]:
            scores.append(report["life"]["score"])
        achievement_counts.update(database.get_unlocked())
        ages.append(end["age"])
        days_lived.append(end["day"])
        cause = end["cause_of_death"] or "still alive at the end"
        causes[cause] += 1
        life_rows.append((number, life_seed, end["age"], end["day"], cause))

    heading("Lifespan")
    print(f"  Age at end:   median {statistics.median(ages)}, min {min(ages)}, max {max(ages)}")
    print(
        f"  Days played:  median {statistics.median(days_lived)}, "
        f"min {min(days_lived)}, max {max(days_lived)}"
    )

    heading("How lives ended")
    for cause, count in causes.most_common(15):
        print(f"  {count:>4}  {cause}")

    heading("Stats across every day played")
    stat_rows: list[tuple[str, int, float, int]] = []
    print(f"  {'stat':<13}{'p10':>6}{'median':>8}{'p90':>6}{'% at 0':>8}{'% at 100':>10}")
    for stat in engine.STATS:
        values = sorted(samples[stat])
        p10 = values[len(values) // 10]
        p90 = values[len(values) * 9 // 10]
        median = statistics.median(values)
        at0 = sum(v <= 0 for v in values) / len(values) * 100
        at100 = sum(v >= 100 for v in values) / len(values) * 100
        top = "" if stat == "money" else f"{at100:>9.1f}%"
        print(f"  {stat:<13}{p10:>6}{median:>8}{p90:>6}{at0:>7.1f}%{top}")
        stat_rows.append((stat, p10, median, p90))
    debt = in_debt_days / total_days * 100
    print(f"\n  Days spent in debt: {debt:.1f}%")
    print(
        f"  Days depressed:     {depressed_days / total_days * 100:.1f}%"
        f"  ({depressions} depressions in {lives} lives)"
    )

    heading("Score and achievements")
    if scores:
        print(
            f"  Life score:   median {statistics.median(scores)}, "
            f"min {min(scores)}, max {max(scores)}"
        )
    for achievement in engine.ACHIEVEMENTS:
        count = achievement_counts[achievement["id"]]
        print(
            f"  {count / lives * 100:5.0f}%  {achievement['name']:<20}"
            f"{dim(achievement['description'])}"
        )

    if log_dir:
        with open(log_dir / "summary.md", "w", encoding="utf-8") as f:
            f.write(f"# Simulation of {lives} lives\n\n")
            f.write(f"- **Date:** {datetime.now():%Y-%m-%d %H:%M}\n")
            f.write(f"- **Seeds:** {seed} to {seed + lives - 1} (one per life)\n")
            f.write(f"- **Code:** {runlog.code_version()}\n")
            f.write(
                f"- **Policy:** {policy}"
                + (f", {session.VOTERS} simulated voters" if session.VOTERS else "")
                + "\n"
            )
            if scores:
                f.write(
                    f"- **Life score:** median "
                    f"{statistics.median(scores)}, min {min(scores)}, "
                    f"max {max(scores)}\n"
                )
            f.write(f"- **Ageing:** {engine.ageing_text()}\n")
            f.write(
                f"- **Age at end:** median {statistics.median(ages)}, "
                f"min {min(ages)}, max {max(ages)}\n"
            )
            f.write(f"- **Days in debt:** {debt:.1f}%\n\n")

            f.write(
                "## Lives\n\n| Life | Seed | Age | Days | How it ended |\n|---|---|---|---|---|\n"
            )
            for number, life_seed, age, days, cause in life_rows:
                f.write(
                    f"| [Life {number}](life_{number:03d}.md) | "
                    f"{life_seed} | {age} | {days} | {cause} |\n"
                )

            f.write("\n## How lives ended\n\n")
            for cause, count in causes.most_common():
                f.write(f"- {count} × {cause}\n")

            f.write("\n## All lives in numbers\n\n")
            f.write("\n".join(all_lives.lines()) + "\n")

            f.write("\n## Achievements (share of lives)\n\n")
            for achievement in engine.ACHIEVEMENTS:
                count = achievement_counts[achievement["id"]]
                f.write(
                    f"- {count / lives * 100:.0f}% {achievement['name']}"
                    f" ({achievement['description']})\n"
                )

            f.write(
                "\n## Stats across every day played\n\n"
                "| Stat | p10 | Median | p90 |\n|---|---|---|---|\n"
            )
            for stat, p10, median, p90 in stat_rows:
                f.write(f"| {stat} | {p10} | {median} | {p90} |\n")

        print(f"\n  Logs: {log_dir}")
