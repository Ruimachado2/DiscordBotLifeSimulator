# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_busking_licence [bureaucracy/after_council_busking_licence.py]: lead_a_whistle_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_busking_licence, when "lead_a_whistle_in" went badly.

EVENT = {
    "id": "then_council_busking_licence",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_busking_licence",
        "option": "lead_a_whistle_in",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Whistling Practice",
    "description": "The **group whistle you led** did not go to plan. The whistlers aren't giving up, but they agree they need to practise somewhere nobody will mind.",
    "options": [
        {
            "label": "Try the end of the pier",
            "description": "Only the gulls can complain.",
            "critical_success": "The wind carries it to the shore, sounding as sweet as a flute. Everyone on the sea front applauds and drops coins in your hat.",
            "success": "A fine practice in the sea air.",
            "mild_success": "Half the tune blows away.",
            "mild_failure": "The gulls join in and drown you out.",
            "failure": "Somebody's hat goes over the side.",
            "critical_failure": "The gulls take it as a challenge and follow you home.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Teach them one tune",
            "description": "Start with four notes.",
            "critical_success": "By evening they're so good that the town hall clerk asks to hear it again and drops the whole complaint.",
            "success": "They get through it together. A triumph.",
            "mild_success": "They manage three of the four notes.",
            "mild_failure": "They each learn a different four.",
            "failure": "Your own lips give out.",
            "critical_failure": "One whistles so hard that a window cracks, and you're billed.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Hand out kazoos",
            "description": "Change the problem.",
            "critical_success": "The kazoo band is the hit of the year and nobody has a rule against it.",
            "success": "A happy noise. The whistlers now love kazoos.",
            "mild_success": "Some prefer the kazoo. Some are offended.",
            "mild_failure": "The whistlers say you have betrayed whistling.",
            "failure": "The kazoos are cheap and they get stuck.",
            "critical_failure": "The kazoos set off every dog the whistles missed.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
