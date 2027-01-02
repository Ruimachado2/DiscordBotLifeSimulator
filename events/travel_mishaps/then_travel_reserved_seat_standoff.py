# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_reserved_seat_standoff [travel_mishaps/after_travel_reserved_seat_standoff.py]: help_him_gather_them on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_reserved_seat_standoff, when "help_him_gather_them" went badly.

EVENT = {
    "id": "then_travel_reserved_seat_standoff",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_reserved_seat_standoff",
        "option": "help_him_gather_them",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The One That Stayed",
    "description": "**Helping the man with the briefcase went badly.** Days later, something flaps against your window: a page headed CONFIDENTIAL, with a boot print on it, that can only be his.",
    "options": [
        {
            "label": "Take it back to him",
            "description": "Clean it up first",
            "critical_success": "It's the page he's been crying over. He buys you lunch and insists you take a fat envelope of thanks.",
            "success": "He's enormously relieved and all is forgiven.",
            "mild_success": "He thanks you, and checks it for copies.",
            "mild_failure": "He thinks you've had it all along.",
            "failure": "You leave it on the bus on the way.",
            "critical_failure": "You hand it to the wrong man with a briefcase, who is delighted.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Read it",
            "description": "Just the one paragraph",
            "critical_success": "It's a marvellous report on seat cushions, and you now know exactly where to sit on any train for ever.",
            "success": "Dull, but you learn something about seat covers.",
            "mild_success": "You read it all and remember the page number.",
            "mild_failure": "It's about you and seat 42A.",
            "failure": "You get jam on it.",
            "critical_failure": "You're spotted reading it by him, from the pavement.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
        {
            "label": "Pop it in the recycling",
            "description": "What page?",
            "critical_success": "Gone, forgotten, and your conscience is surprisingly clear all week.",
            "success": "That's the end of that.",
            "mild_success": "It's gone, though you think of it at night.",
            "mild_failure": "It blows out of the bin and follows you.",
            "failure": "The bin collectors hand it back.",
            "critical_failure": "He turns up asking, and you say 'what boot print?'",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
        },
    ],
}
