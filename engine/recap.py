"""
The weekly recap: how the stats moved, the best and worst moments, the
achievements and the most active voters since the last recap.
"""

from collections.abc import Sequence

import database

from .data.achievements import ACHIEVEMENTS_BY_ID
from .data.constants import MILD_SUCCESS, OUTCOME_NAMES
from .types import Recap, Row

SPARKS = "▁▂▃▄▅▆▇█"

# A sparkline never gets longer than this; longer stretches are averaged.
SPARK_WIDTH = 14

# Outcome names saved in older history rows.
OLD_OUTCOME_NAMES = {
    "Critical failure": 0,
    "Failure": 1,
    "Partial failure": 2,
    "Mixed success": 3,
    "Success": 4,
    "Critical success": 5,
}
LEVELS = {name: level for level, name in OUTCOME_NAMES.items()}


def sparkline(values: Sequence[float], low: float | None = None, high: float | None = None) -> str:
    """e.g. "▂▃▅▇▆" for a list of numbers, at most SPARK_WIDTH long."""

    if not values:
        return ""

    if len(values) > SPARK_WIDTH:
        size = len(values) / SPARK_WIDTH
        values = [
            sum(chunk) / len(chunk)
            for chunk in (
                values[round(i * size) : round((i + 1) * size)] for i in range(SPARK_WIDTH)
            )
            if chunk
        ]

    low = min(values) if low is None else low
    high = max(values) if high is None else high
    span = (high - low) or 1

    return "".join(
        SPARKS[min(len(SPARKS) - 1, max(0, int((v - low) / span * (len(SPARKS) - 1) + 0.5)))]
        for v in values
    )


def outcome_level(outcome: str) -> int:
    return LEVELS.get(outcome, OLD_OUTCOME_NAMES.get(outcome, 2))


def successful(row: Row) -> bool:
    return outcome_level(row["outcome"]) >= MILD_SUCCESS


def recap(after_day: int) -> Recap | None:
    """
    Everything since after_day (0 = the whole life):
    {"first_day", "last_day", "stats": {stat: (first, last, sparkline)},
     "best", "worst" (history rows), "decisions", "successes",
     "achievements": [names], "voters": [(name, days)]}.
    Returns None if no day has been played since.
    """

    days = database.get_daily_stats(after_day)

    if not days:
        return None

    stats: dict[str, tuple[int, int, str]] = {}

    for stat in (
        "happiness",
        "health",
        "fitness",
        "intelligence",
        "academics",
        "job_performance",
        "social",
        "stress",
        "money",
    ):
        # Days saved before a stat existed have no value for it.
        series = [day[stat] for day in days if day.get(stat) is not None]

        if not series:
            continue

        bounds = (None, None) if stat == "money" else (0, 100)
        stats[stat] = (series[0], series[-1], sparkline(series, *bounds))

    history = database.get_history_since(after_day)
    ranked = sorted(history, key=lambda row: (outcome_level(row["outcome"]), row["day"]))

    return {
        "first_day": days[0]["day"],
        "last_day": days[-1]["day"],
        "stats": stats,
        "best": ranked[-1] if ranked and successful(ranked[-1]) else None,
        "worst": ranked[0] if ranked and not successful(ranked[0]) else None,
        "decisions": len(history),
        "successes": sum(successful(row) for row in history),
        "achievements": [
            ACHIEVEMENTS_BY_ID[a]["name"]
            for a in database.get_unlocked_since(after_day)
            if a in ACHIEVEMENTS_BY_ID
        ],
        "voters": database.get_voter_days_since(after_day)[:3],
    }
