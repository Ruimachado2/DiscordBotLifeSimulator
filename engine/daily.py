"""
Daily life: the costs and joys of home, family and work, stats
drifting back to normal, health, old age and death.
"""

import database

from .conditional_stats import has_job, stat_is_active
from .data.constants import (
    AGE_TO_RISK_OLD_AGE_DEATH,
    AGE_WHEN_CHILDREN_LEAVE_HOME,
    BAD_DAY_FOR_FRIENDS_TO_HELP,
    CHILD_MONEY_PER_DAY,
    CHILD_STRESS_PER_DAY,
    CHILD_STRESS_PER_DAY_MAX,
    CHILDREN_JOY_PER_DAY,
    DAYS_TO_LOSE_FITNESS_POINT,
    DEBT_STRESS_CAP,
    DEEP_DEBT_TOLL_PER_DAY,
    DISTANCE_TO_DRIFT_AT_FULL_RATE,
    FIT_EXTRA_HEALTH_RECOVERY,
    FITNESS_TO_BE_FIT,
    FRIENDS_HELP_ON_BAD_DAY,
    GROWN_UP_CHILDREN_JOY_PER_DAY,
    HEALTH_RECOVERY_PER_DAY,
    HOUSING,
    JOB_FLAG,
    LIFESTYLE_SPENDING_SHARE_PER_DAY,
    LONELY_PER_DAY,
    MONEY_TO_START_LIFESTYLE_SPENDING,
    MONEY_TO_STOP_PAYING_ITEMS,
    PARENTS_HELP_PER_DAY,
    PARTNER_STATUSES,
    PET_MONEY_PER_DAY,
    PETS_JOY_PER_DAY,
    SMALL_DEBT_LIMIT,
    SMALL_DEBT_TOLL_PER_DAY,
    SOCIAL_TO_BE_LONELY,
    SOCIAL_TO_HAVE_FRIENDS,
    STAT_DRIFT,
    STAT_GAP_TO_CHANGE_WAGES,
    STAT_ON_ARRIVAL_VALUE,
    STATS_KEPT_WHEN_OFF,
    WAGE_SHARE_PER_POINT,
    WORK_STRESS_PER_DAY,
)
from .data.forms import FORMS
from .depression import depression_normals, depression_upkeep
from .effects import living_cost, max_health, traits_of
from .helpers import merge, stat_value
from .home import parents_upkeep
from .injuries import injuries_of
from .marks import mark_shifts
from .names import cast_names_of
from .partner import compatibility_upkeep, has_affair, lover_upkeep
from .personality import personality_amount, personality_normals
from .places import away_upkeep, time_passes, wages_paid, wilting
from .stages import days_per_year, form_of
from .twilight import twilight_upkeep
from .types import Character, Upkeep
from .wishes import feared_at_home


def drift_change(value: int, normal: int, rate: float) -> int:
    """Today's pull back towards normal (rounded towards no change)."""

    distance = normal - value

    gentleness = min(1, abs(distance) / DISTANCE_TO_DRIFT_AT_FULL_RATE)

    return int(distance * rate * gentleness)


def stat_wage_bonus(character: Character, stat: str) -> int:
    """Extra (or lost) wages from one stat (WAGE_SHARE_PER_POINT); 0 without a job."""

    away = stat_value(character, stat) - 50

    if not character["income"] or abs(away) < STAT_GAP_TO_CHANGE_WAGES:
        return 0

    return round(character["income"] * away * WAGE_SHARE_PER_POINT[stat])


def smart_work_bonus(character: Character) -> int:
    """Extra (or lost) wages from intelligence; 0 without a job."""

    return stat_wage_bonus(character, "intelligence")


def drive_wages(character: Character) -> int:
    """Extra (or less) pay from being driven or laid-back; 0 without a job."""

    return round(character["income"] * personality_amount(character, "wages"))


def family_upkeep(character: Character) -> list[Upkeep]:
    """The daily effects of a partner, lovers, children and pets."""

    lines: list[Upkeep] = []
    effects = PARTNER_STATUSES.get(character["partner"], ("", {}))[1]

    if effects:
        lines.append(
            ("Married life" if character["partner"] == "married" else "Dating", dict(effects))
        )

    kids = character["children"]

    if kids and character["age"] < AGE_WHEN_CHILDREN_LEAVE_HOME:
        lines.append(
            (
                "Raising the kids" if kids > 1 else "Raising your kid",
                merge(
                    {
                        "money": CHILD_MONEY_PER_DAY * kids,
                        "stress": min(CHILD_STRESS_PER_DAY_MAX, CHILD_STRESS_PER_DAY * kids),
                    },
                    CHILDREN_JOY_PER_DAY,
                ),
            )
        )
    elif kids:
        lines.append(("The grown-up kids visit", dict(GROWN_UP_CHILDREN_JOY_PER_DAY)))

    lines += compatibility_upkeep(character)
    lines += lover_upkeep(character)

    if character["pets"]:
        lines.append(
            ("Pets", merge({"money": PET_MONEY_PER_DAY * character["pets"]}, PETS_JOY_PER_DAY))
        )

    return lines


def family_text(character: Character) -> str:
    """
    e.g. "Married (Sam), 1 secret lover (Kit), 2 children (Remy, Lou),
    1 pet (Toast)" (empty for a single with no lovers, kids or pets).
    """

    names = cast_names_of(character)
    parts = []

    if character["partner"] != "single":
        partner = PARTNER_STATUSES[character["partner"]][0]
        parts.append(partner + (f" ({names['partner']})" if names.get("partner") else ""))

        if "open_relationship" in character["flags"]:
            parts.append("open relationship")

    lovers = character.get("lovers", 0)

    if lovers:
        word = "secret lover" if has_affair(character) else "lover"
        who = names.get("lovers", [])[:lovers]
        parts.append(
            f"{lovers} {word}{'' if lovers == 1 else 's'}" + (f" ({', '.join(who)})" if who else "")
        )

    for field, word in (("children", "child"), ("pets", "pet")):
        count = stat_value(character, field)

        if count:
            plural = "children" if word == "child" else "pets"
            text = f"{count} {word if count == 1 else plural}"
            who = names.get(field, [])[:count]
            parts.append(text + (f" ({', '.join(who)})" if who else ""))

    return ", ".join(parts)


def daily_upkeep(character: Character) -> list[Upkeep]:
    """
    What happens at the end of every day, besides the event, as a list
    of (reason, {stat: change}).
    """

    lines: list[Upkeep] = []
    form = form_of(character)

    if not time_passes(character):
        # Nothing at home moves: only the place itself and health.
        return item_upkeep(character) + health_upkeep(character)

    if not wages_paid(character):
        # Away from the job at home: no wages, and no work to stress about.
        character = character.copy()
        character["income"] = 0
        character["flags"] = [flag for flag in character["flags"] if flag != JOB_FLAG]

    if form.get("daily"):
        lines.append((f"Life as a {form['name'].lower()}", dict(form["daily"])))

    if form.get("no_money"):
        # No job, no rent, no shopping: skip straight to health.
        return (
            lines
            + family_upkeep(character)
            + away_upkeep(character)
            + twilight_upkeep(character)
            + health_upkeep(character)
        )

    if character["income"]:
        lines.append(("Wages", {"money": character["income"]}))

    work_bonus = smart_work_bonus(character)

    if work_bonus > 0:
        lines.append(("Clever at work", {"money": work_bonus}))
    elif work_bonus < 0:
        lines.append(("Struggling at work", {"money": work_bonus}))

    qualified_bonus = stat_wage_bonus(character, "academics")

    if qualified_bonus > 0:
        lines.append(("Well qualified", {"money": qualified_bonus}))
    elif qualified_bonus < 0:
        lines.append(("Under-qualified", {"money": qualified_bonus}))

    performance_bonus = stat_wage_bonus(character, "job_performance")

    if performance_bonus > 0:
        lines.append(("Star performer", {"money": performance_bonus}))
    elif performance_bonus < 0:
        lines.append(("Underperforming", {"money": performance_bonus}))

    work_bonus += qualified_bonus + performance_bonus

    drive_bonus = drive_wages(character)

    if drive_bonus > 0:
        lines.append(("Driven at work", {"money": drive_bonus}))
    elif drive_bonus < 0:
        lines.append(("Laid-back at work", {"money": drive_bonus}))

    work_bonus += drive_bonus

    rent = living_cost(character)

    if rent:
        name = HOUSING[character["living"]][0].lower()
        lines.append((f"Rent and bills ({name})", {"money": -rent}))

    money_after = character["money"] + character["income"] + work_bonus - rent

    if money_after > MONEY_TO_START_LIFESTYLE_SPENDING:
        habit = max(0, 1 + personality_amount(character, "lifestyle"))
        spending = int(
            (money_after - MONEY_TO_START_LIFESTYLE_SPENDING)
            * LIFESTYLE_SPENDING_SHARE_PER_DAY
            * habit
        )
        joy = int(max(0, personality_amount(character, "treat_joy")))

        if spending:
            lines.append(
                (
                    "Treats and lifestyle",
                    merge({"money": -spending}, {"happiness": joy} if joy else {}),
                )
            )

    lines += debt_upkeep(character, money_after)

    if has_job(character):
        lines.append(("Work", {"stress": WORK_STRESS_PER_DAY}))

    lines += family_upkeep(character)
    lines += away_upkeep(character)
    lines += item_upkeep(character)
    lines += feared_at_home(character)
    lines += twilight_upkeep(character)
    lines += parents_upkeep(character)
    lines += health_upkeep(character)
    return lines


def debt_upkeep(character: Character, money_after: int) -> list[Upkeep]:
    """
    What debt does today: parents chip in for a broke character still
    at home (housing benefit pays the rent of one who has moved out), and
    what's left owing weighs on them, more the deeper it is
    (but debt alone never pushes stress past DEBT_STRESS_CAP).
    """

    if money_after >= 0:
        return []

    lines: list[Upkeep] = []

    if not character["income"]:
        if character["living"] == "parents":
            reason, most = "Parents help out", PARENTS_HELP_PER_DAY
        else:
            # Housing benefit: the rent is covered, so a jobless life
            # doesn't sink deeper on rent alone.
            reason, most = "Housing benefit", living_cost(character)

        help_out = min(most, -money_after)
        lines.append((reason, {"money": help_out}))
        money_after += help_out

    if money_after < -SMALL_DEBT_LIMIT:
        reason, toll = "In debt", dict(DEEP_DEBT_TOLL_PER_DAY)
    elif money_after < 0:
        reason, toll = "A little in debt", dict(SMALL_DEBT_TOLL_PER_DAY)
    else:
        return lines

    if character["stress"] >= DEBT_STRESS_CAP:
        toll.pop("stress", None)

    lines.append((reason, toll))
    return lines


def item_upkeep(character: Character) -> list[Upkeep]:
    """
    What owned items (and other traits) do every day: running costs and
    small joys. Deep in debt, shop items with running costs stop their
    direct debits, so they cost nothing and give nothing until the debt is
    smaller.
    """

    unpaid = character["money"] < MONEY_TO_STOP_PAYING_ITEMS
    wilted = wilting(character)
    return [
        (trait["name"], dict(trait["daily"]))
        for flag, trait in traits_of(character)
        if trait.get("daily")
        and flag not in wilted
        and not (
            unpaid
            and flag.startswith(("item_", "club_", "paying_board"))
            and trait["daily"].get("money", 0) < 0
        )
    ]


def health_upkeep(character: Character) -> list[Upkeep]:
    """Health and the stats settling back, at the end of each day."""

    lines: list[Upkeep] = []
    health = character["health"]
    top = max_health(character["age"], character["form"], len(injuries_of(character)))
    wilted = wilting(character)
    healing = not form_of(character).get("no_healing") and not wilted

    for cost in wilted.values():
        lines.append(("Wilting without any sun", dict(cost)))

    if character["stress"] >= 80:
        lines.append(("Stress is taking its toll", {"health": -3}))
    elif character["happiness"] <= 10:
        lines.append(("Not looking after yourself", {"health": -2}))
    elif health < top and healing:
        recovery = form_of(character).get("healing", HEALTH_RECOVERY_PER_DAY)

        if character["fitness"] >= FITNESS_TO_BE_FIT:
            recovery += FIT_EXTRA_HEALTH_RECOVERY

        lines.append(("Rest and recovery", {"health": min(recovery, top - health)}))

    if health > top:
        lines.append(("Getting older", {"health": -1}))

    if character["social"] >= SOCIAL_TO_HAVE_FRIENDS and (
        character["happiness"] <= BAD_DAY_FOR_FRIENDS_TO_HELP["happiness"]
        or character["stress"] >= BAD_DAY_FOR_FRIENDS_TO_HELP["stress"]
    ):
        lines.append(("Friends cheer you up", dict(FRIENDS_HELP_ON_BAD_DAY)))
    elif character["social"] < SOCIAL_TO_BE_LONELY + personality_amount(character, "lonely_below"):
        lines.append(("Lonely", dict(LONELY_PER_DAY)))

    lines += depression_upkeep(character)

    drift: dict[str, int] = {}
    shifts = merge(personality_normals(character), depression_normals(character), mark_shifts())

    for stat, (normal, rate) in STAT_DRIFT.items():
        normal = max(0, min(100, normal + shifts.get(stat, 0)))

        if stat_is_active(stat, character):
            change = drift_change(stat_value(character, stat), normal, rate)
        elif stat in STATS_KEPT_WHEN_OFF:
            change = 0
        else:
            change = STAT_ON_ARRIVAL_VALUE - stat_value(character, stat)

        if change:
            drift[stat] = change

    # Fitness fades a little even when it's only just above normal.
    normal = STAT_DRIFT["fitness"][0] + shifts.get("fitness", 0)

    if (
        "fitness" not in drift
        and character["fitness"] > normal
        and character["day"] % DAYS_TO_LOSE_FITNESS_POINT == 0
    ):
        drift["fitness"] = -1

    if drift:
        lines.append(("Everyday life (stats settle back)", drift))

    return lines


def old_age_death_chance(age: int, form: str = "human") -> float:
    """
    Daily chance of dying of old age. It's set per year of age (9% at
    75, 18% at 76, ...) and spread over that year's days, so it doesn't
    depend on how fast the character ages.
    """

    if age < AGE_TO_RISK_OLD_AGE_DEATH or FORMS[form].get("ageless"):
        return 0

    per_year = min(0.95, 0.09 * (age - AGE_TO_RISK_OLD_AGE_DEATH + 1))

    return 1 - (1 - per_year) ** (1 / days_per_year(age))


def kill(cause: str) -> None:
    database.set_character(alive=0, cause_of_death=cause, health=0)
