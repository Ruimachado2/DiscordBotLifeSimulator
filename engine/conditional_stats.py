"""
Stats that only exist some of the time: academics while the character
is in school or college, job performance while they have a job.

Academics keeps its value after school as qualifications: pay, job
offers and interviews use it, courses can still raise it, and it is
shown once it has moved off 50. Job performance is hidden without a job,
ignored by effects and roll checks, and resets to STAT_ON_ARRIVAL_VALUE
each night, so a new job starts fresh.
"""

from .data.constants import CONDITIONAL_STATS, JOB_FLAG, STAT_ON_ARRIVAL_VALUE, STATS_KEPT_WHEN_OFF
from .helpers import stat_value
from .stages import stage_of
from .types import Character


def has_job(character: Character) -> bool:
    return JOB_FLAG in character["flags"]


def in_education(character: Character) -> bool:
    """Teens are at school; young adults are at college until they take a job."""

    stage = stage_of(character["age"]).id

    return stage == "teen" or (stage == "young_adult" and not has_job(character))


def stat_is_active(stat: str, character: Character) -> bool:
    """Does the stat apply to the character right now? Most always do."""

    if stat == "academics":
        return in_education(character)

    if stat == "job_performance":
        return has_job(character)

    return True


def stat_counts(stat: str, character: Character) -> bool:
    """
    Can effects change the stat and do roll checks use it? Qualifications
    always count (an evening course, an interview); a job stat without a
    job doesn't.
    """

    return stat in STATS_KEPT_WHEN_OFF or stat_is_active(stat, character)


def stat_is_shown(stat: str, character: Character) -> bool:
    """Active stats are shown, and so are qualifications once they've moved off 50."""

    return stat_is_active(stat, character) or (
        stat in STATS_KEPT_WHEN_OFF and stat_value(character, stat) != STAT_ON_ARRIVAL_VALUE
    )


def inactive_stats(character: Character) -> list[str]:
    """The conditional stats that aren't shown today."""

    return [stat for stat in CONDITIONAL_STATS if not stat_is_shown(stat, character)]


def shown_stats(character: Character, stats: tuple[str, ...]) -> list[str]:
    """The stats from the list that are shown for the character, in order."""

    return [stat for stat in stats if stat_is_shown(stat, character)]


def stat_or_none(stat: str, character: Character) -> int | None:
    """The stat's value, or None while it doesn't apply."""

    return stat_value(character, stat) if stat_is_active(stat, character) else None
