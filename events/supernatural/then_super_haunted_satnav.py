# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_haunted_satnav [supernatural/after_super_haunted_satnav.py]: let_him_plan_the_route on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_haunted_satnav, when "let_him_plan_the_route" went well.

EVENT = {
    "id": "then_super_haunted_satnav",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_haunted_satnav",
        "option": "let_him_plan_the_route",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Pembleton Guide",
    "description": "**Mr Pembleton's route got you there**, and it has gone to his head. Your Victorian sat nav now wishes to publish a walking guide to the town and requires a secretary. You.",
    "options": [
        {
            "label": "Take dictation",
            "description": "All forty chapters",
            "critical_success": "The guide is a delight. The newsagent sells out and your half of the money is splendid.",
            "success": "A slim, charming booklet. People actually follow it.",
            "mild_success": "You get as far as chapter two, 'Kerbs'.",
            "mild_failure": "He revises the first sentence all afternoon.",
            "failure": "Your hand seizes up somewhere in 'Drains'.",
            "critical_failure": "He's printed it with your name on the errors and his on the rest, and the printer wants paying.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Test the walks first",
            "description": "Someone has to",
            "critical_success": "Every walk is glorious, you've never been fitter and he names one after you.",
            "success": "Good walks, good air, one old water pump nobody uses.",
            "mild_success": "The walks are fine, if damp.",
            "mild_failure": "Walk three goes through an allotment.",
            "failure": "Walk six ends in a canal, nearly.",
            "critical_failure": "You lead a trial party into a bog and they're not speaking to you.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Suggest a gentle pamphlet",
            "description": "Think smaller",
            "critical_success": "He produces one perfect page and is so pleased that he lets you have a whole quiet week.",
            "success": "A neat leaflet. Everyone is happy.",
            "mild_success": "He agrees, then adds a fold-out appendix.",
            "mild_failure": "He calls pamphlets 'vulgar' all evening.",
            "failure": "He sulks and gives directions in Latin.",
            "critical_failure": "He refuses to speak to you except to announce wrong turns in public.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
