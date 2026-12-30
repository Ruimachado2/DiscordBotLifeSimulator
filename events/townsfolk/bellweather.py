# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_town_bellweather_machine [townsfolk/after_town_bellweather_machine.py]: help_her_finish_it on a win (in 2 to 8 days)
#   after_town_bellweather_machine_badly [townsfolk/after_town_bellweather_machine_badly.py]: help_her_finish_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The crazy neighbour.

EVENT = {
    "id": "town_bellweather_machine",
    "once": True,
    "weight": 12,
    "title": "Mrs Bellweather's Machine",
    "description": "**Mrs Bellweather** over the road is building something out of prams. It's now taller than her house and it points at yours.",
    "options": [
        {
            "label": "Help her finish it",
            "description": "Hold the other pram.",
            "critical_success": "It works. It makes toast for the whole street, and she gives you the patent.",
            "success": "It does something with lights, and the street claps.",
            "mild_success": "It moves a bit.",
            "mild_failure": "A wheel comes off.",
            "failure": "It flattens your fence.",
            "critical_failure": "It goes off.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Ask her to point it elsewhere",
            "description": "Politely.",
            "critical_success": "She turns it on the council offices and thanks you for the idea with a jar of coins.",
            "success": "She obliges.",
            "mild_success": "She moves it an inch.",
            "mild_failure": "She moves it closer.",
            "failure": "She takes offence and adds a second one.",
            "critical_failure": "She presses the button while you're talking.",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Draw the curtains",
            "description": "It can't aim at what it can't see.",
            "critical_success": "Whatever it was misses you and lands a crate of tinned peaches on the step.",
            "success": "Nothing happens.",
            "mild_success": "A humming, all night.",
            "mild_failure": "The curtains catch a spark.",
            "failure": "She knocks to ask why you're hiding.",
            "critical_failure": "It comes through the curtains.",
            "money_gained": {"critical_success": "+XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
