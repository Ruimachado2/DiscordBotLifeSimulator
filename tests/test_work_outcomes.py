"""Boss and workplace outcomes are for characters with a job."""

import engine
from engine.types import Character, Event, Option


def earplugs() -> Option:
    events = {event["id"]: event for event in engine.EVENTS}
    card: Event = events["alien_noise_complaint"]
    return next(option for option in card["options"] if option["label"] == "Buy earplugs")


def test_missing_work_hurts_job_performance(character: Character) -> None:
    character["flags"] = ["has_job"]

    result = engine.resolve_option(earplugs(), character, roll=1)

    assert result["effects"]["job_performance"] < 0
    assert "boss" in result["narrative"]


def test_without_a_job_there_is_no_boss(character: Character) -> None:
    character["income"] = 10  # money coming in, but no job

    result = engine.resolve_option(earplugs(), character, roll=1)

    assert "job_performance" not in result["effects"]
    assert "boss" not in result["narrative"]


def test_trouble_at_work_is_never_told_to_someone_without_a_job() -> None:
    """A result that costs performance needs a job, or other words for those without."""

    def needs_a_job(part: Event | Option) -> bool:
        return "has_job" in part.get("conditions", {}).get("flags", [])

    for card in engine.EVENTS:
        for option in card["options"]:
            if needs_a_job(card) or needs_a_job(option):
                continue

            for result in option.get("performance_lost", {}):
                assert any(
                    variant["conditions"].get("flags") == ["-has_job"] and result in variant
                    for variant in option.get("text_variants", [])
                ), f"{card['id']}: {option['label']} ({result})"
