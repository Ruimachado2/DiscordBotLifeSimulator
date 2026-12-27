"""
Shared by the three cards that ask what the life is for (not a card: files
starting with "_" are skipped). Picking a dream gives its ambition flag and
drops the others, whatever the roll: the dice only decide how it starts.
"""

DREAMS = ("fortune", "family", "town", "weird", "adventure")

# What each dream's roll looks at, and what a good start is worth.
STARTS = {
    "fortune": ({"intelligence": 1}, {"money": "+S"}),
    "family": ({"social": 1}, {"happiness": "+S"}),
    "town": ({"social": 1}, {"social": "+S"}),
    "weird": ({"intelligence": 1}, {"intelligence": "+S"}),
    "adventure": ({"fitness": 1}, {"fitness": "+S"}),
}


def dream_option(
    dream: str,
    label: str,
    description: str,
    texts: list[str],
    standing: dict[str, dict[str, str]] | None = None,
) -> dict[str, object]:
    """
    One dream as an option. texts are its six outcomes, best to worst;
    standing is the option's "standing" field, when a text needs one.
    """

    checks, effects = STARTS[dream]
    names = (
        "critical_success",
        "success",
        "mild_success",
        "mild_failure",
        "failure",
        "critical_failure",
    )

    return {
        "key": dream,
        "label": label,
        "description": description,
        **dict(zip(names, texts, strict=True)),
        "checks": dict(checks),
        "effects": dict(effects),
        "failure_effects": {"stress": "+XS"},
        "standing": standing or {},
        "choice_sets": {
            "flags": [f"ambition_{dream}"]
            + [f"-ambition_{other}" for other in DREAMS if other != dream]
        },
    }
