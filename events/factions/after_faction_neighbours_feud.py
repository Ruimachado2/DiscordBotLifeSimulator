# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_neighbours_feud [factions/neighbours_feud.py]: put_up_a_really_tall_fence on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows faction_neighbours_feud, when "put_up_a_really_tall_fence" went badly.

EVENT = {
    "id": "after_faction_neighbours_feud",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_neighbours_feud",
        "option": "put_up_a_really_tall_fence",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Fence Committee",
    "description": "Your **very tall fence** caused more trouble than it blocked. A residents' committee has been formed to discuss it. They meet on the pavement, in folding chairs, directly outside your window.",
    "options": [
        {
            "label": "Take them tea",
            "description": "It's cold out there.",
            "critical_success": "By the third pot they're laughing with you, and somebody starts tearing up the petition to light a fire.",
            "success": "They become friendlier, and agree the fence can stay if it's painted.",
            "mild_success": "They drink the tea and keep frowning.",
            "mild_failure": "Someone says there's too much milk.",
            "failure": "The tray goes over the chairman.",
            "critical_failure": "They decide the tea is a bribe and add it to the petition.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+3"},
                "success": {"neighbours": "+2"},
                "mild_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Lower the fence",
            "description": "A saw, and admitting you were wrong.",
            "critical_success": "A neat job. You sell the leftover wood for a tidy sum and the committee disbands.",
            "success": "The committee packs up its chairs.",
            "mild_success": "It's a bit wobbly now, but acceptable.",
            "mild_failure": "You cut it unevenly and they debate that instead.",
            "failure": "The saw jams and so does your shoulder.",
            "critical_failure": "The whole thing comes down on the committee's biscuits, and you're replacing several chairs.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Join the committee",
            "description": "Vote against yourself.",
            "critical_success": "You're elected chair and rule in your own favour, to general applause.",
            "success": "You talk them round from the inside.",
            "mild_success": "The matter is put off until spring.",
            "mild_failure": "You're made secretary and have to type the complaints.",
            "failure": "You're outvoted by everyone, including yourself.",
            "critical_failure": "The committee expands to cover your bins, your hedge and your hat.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
