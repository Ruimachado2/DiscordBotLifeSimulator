# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_town_made [ambitions/fulfilled_town.py]: ask_for_a_zebra_crossing_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_town_made, when "ask_for_a_zebra_crossing_instead" went badly.

EVENT = {
    "id": "after_ambition_town_made",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_town_made",
        "option": "ask_for_a_zebra_crossing_instead",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["fulfilled_town"]},
    "title": "The Crossing Committee",
    "description": "You asked for a zebra crossing instead of a bench, and it went badly wrong. The council has now formed a **Crossing Committee**, and it would like the pride of the town to explain.",
    "options": [
        {
            "label": "Explain yourself",
            "description": "Stand up with a diagram.",
            "critical_success": "Your diagram is so clear that they fix the whole business by lunch and thank you in the minutes.",
            "success": "You speak well and they agree it's nobody's fault, especially not yours.",
            "mild_success": "They accept half the diagram.",
            "mild_failure": "You hold it upside down for most of the meeting.",
            "failure": "The committee votes that it was your idea all along. It was.",
            "critical_failure": "The goose in the public gallery objects, and the meeting ends under the table.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"success": {"council": "+1"}},
        },
        {
            "label": "Repaint it yourself",
            "description": "A tin, a roller and a free Saturday.",
            "critical_success": "Your stripes are perfect, traffic stops out of pure admiration and a driver tips you.",
            "success": "A neat job. People cross, and live to tell of it.",
            "mild_success": "Four good stripes and one that wanders.",
            "mild_failure": "A goose walks through the wet paint and goes to see a lawyer.",
            "failure": "You paint yourself to the kerb.",
            "critical_failure": "You paint it on the mayor's parked car, and the council sends the bill.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Blame the Parks people",
            "description": "It was probably them.",
            "critical_success": "It turns out it really was them. You're cleared, and given a voucher for your trouble.",
            "success": "The committee happily turns on the Parks people and forgets you.",
            "mild_success": "Some of the blame sticks to them, some to you.",
            "mild_failure": "The Parks people have kept every letter.",
            "failure": "You're overheard rehearsing it in the corridor.",
            "critical_failure": "You're made Head of the Parks people, as a punishment.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
