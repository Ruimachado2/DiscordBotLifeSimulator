"""
All life events, loaded from the subfolders of this package.

Each subfolder is a category (school, work, ...) and each .py file inside
it holds one event as a dictionary named EVENT. To add an event, drop a new
file in the right folder; it is picked up automatically. To add a category,
create a new folder with an empty __init__.py.

Event fields
------------
id           Unique name, used to save the game state. Don't rename it once
             the event has been played.
title, description
min_age, max_age
options      The choices players vote on (see below).

conditions   (optional) Character state needed for the event to appear,
             e.g. {"happiness": {"max": 20}} or {"money": {"min": 60}}.
weight       (optional, default 1) How likely the event is to be picked
             among the eligible ones. Crisis and follow-up events use a
             higher weight, rare events (aliens!) a lower one.
requires     (optional) Ids of events that must have happened before,
             e.g. ["alien_abduction"]. Used for story chains.
once         (optional, default False) The event can only happen once.

Option fields
-------------
label, description, success, failure
effects      Stat changes on a success. A failed roll reduces or reverses
             them.
conditions   (optional) Same format as above; the option is only offered
             when the character meets it. Every event keeps at least two
             options without conditions.
checks       (optional) Stats that help or hurt the dice roll. 1 means a
             higher stat helps, -1 means a lower stat helps.
             e.g. {"intelligence": 1, "stress": -1}
"""

import importlib
from pathlib import Path


REQUIRED_KEYS = {
    "id", "title", "description", "min_age", "max_age", "options"
}


def _load_events():
    events = []
    seen = {}
    package_dir = Path(__file__).parent

    folders = sorted(
        path for path in package_dir.iterdir()
        if path.is_dir() and not path.name.startswith(("_", "."))
    )

    for folder in folders:
        for file in sorted(folder.glob("*.py")):
            if file.name.startswith("_"):
                continue

            module = importlib.import_module(
                f"{__name__}.{folder.name}.{file.stem}"
            )

            event = getattr(module, "EVENT", None)

            if event is None:
                raise ValueError(f"{file} does not define EVENT")

            missing = REQUIRED_KEYS - event.keys()

            if missing:
                raise ValueError(
                    f"{file} is missing: {', '.join(sorted(missing))}"
                )

            if event["id"] in seen:
                raise ValueError(
                    f"Event id '{event['id']}' is used by both "
                    f"{seen[event['id']]} and {file}"
                )

            seen[event["id"]] = file
            event["category"] = folder.name
            events.append(event)

    for event in events:
        for required in event.get("requires", []):
            if required not in seen:
                raise ValueError(
                    f"Event '{event['id']}' requires unknown "
                    f"event '{required}'"
                )

    return events


EVENTS = _load_events()


def get_event(event_id):
    return next((e for e in EVENTS if e["id"] == event_id), None)
