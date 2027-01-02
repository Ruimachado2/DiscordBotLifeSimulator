# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_founding_day [geese/after_geese_founding_day.py]: bring_the_neighbours on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_founding_day, when "bring_the_neighbours" went badly.

EVENT = {
    "id": "then_geese_founding_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_founding_day",
        "option": "bring_the_neighbours",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Please Explain Your Neighbours",
    "description": "The **neighbours you brought to the puddle opening** embarrassed you. A goose arrives with a scroll. The committee would like to know, in your own words, what that was.",
    "options": [
        {
            "label": "Take the blame",
            "description": "They're your guests.",
            "critical_success": "Your speech is so noble that the committee weeps and gives you a ceremonial reed.",
            "success": "They accept it. The matter is closed.",
            "mild_success": "Accepted, with one long hiss, because that's the custom.",
            "mild_failure": "They ask for it again in front of the puddle.",
            "failure": "You're sentenced to sweep the puddle's edge.",
            "critical_failure": "They decide you planned the lot and every goose on the pond is told.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Blame the neighbours",
            "description": "It was entirely them.",
            "critical_success": "The geese nod seriously and agree that neighbours are hard work for everyone.",
            "success": "They believe you and cross your name off.",
            "mild_success": "They half believe you.",
            "mild_failure": "One of the neighbours is walking past and hears.",
            "failure": "The geese go round to check your story, house by house.",
            "critical_failure": "Your neighbours and the geese join forces to discuss you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "standing": {
                "critical_success": {"geese": "+1"},
                "mild_failure": {"neighbours": "-1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Hold a second opening",
            "description": "Do it again, properly.",
            "critical_success": "It's flawless. The whole street cheers as one and the geese declare the puddle twice opened.",
            "success": "A tidy, well-behaved ceremony.",
            "mild_success": "It goes well once you find a puddle.",
            "mild_failure": "It's a dry day and there's no puddle.",
            "failure": "The bin lorry comes back.",
            "critical_failure": "Somebody splashes the chief guest and nobody speaks to anybody for a week.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {
                "critical_success": {"geese": "+1", "neighbours": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
    ],
}
