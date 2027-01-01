# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_robot_vacuum [gadgets/robot_vacuum.py]: let_it_clean on a win (in 3 to 8 days)
# May book:
#   tech_vacuum_waiting_list [gadgets/vacuum_waiting_list.py]: let_it_expand on a big win (in 3 to 9 days)
# --- End of story links ---

# The Map Grows

EVENT = {
    "id": "tech_vacuum_next_door",
    "title": "The Map Grows",
    "description": "The robot vacuum has finished mapping your floor. It has spread the map out in the hall, and there's a dotted line going under the front door towards next door.",
    "after": {
        "event": "tech_robot_vacuum",
        "option": "let_it_clean",
        "outcome": "win",
        "in_days": [
            3,
            8,
        ],
    },
    "stages": ["adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Let it expand",
            "description": "Who are you to stop progress?",
            "critical_success": "It does the whole street by dusk. People come round with envelopes.",
            "success": "Next door are thrilled and slip you something for the loan of it.",
            "mild_success": "It does their hall and comes home grumbling about their rug.",
            "mild_failure": "It gets stuck in their porch and you have to go round in your slippers.",
            "failure": "It tells next door what it found under your bed.",
            "critical_failure": "It eats their doormat, and you're the one who replaces it.",
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Draw a line it may not cross",
            "description": "With masking tape.",
            "critical_success": "It respects the line so deeply that it polishes it daily.",
            "success": "It bumps the tape once, sighs and turns back.",
            "mild_success": "It stays indoors, but stares at the door.",
            "mild_failure": "It hoovers up the tape.",
            "failure": "It goes round the back.",
            "critical_failure": "It draws its own line, and you're on the wrong side of it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Go with it",
            "description": "Carry its bag.",
            "critical_success": "You spend a glorious day as a cleaner's assistant and are offered tea at every door.",
            "success": "A nice long walk, stopping at every skirting board.",
            "mild_success": "You manage two houses before your knees give out.",
            "mild_failure": "It makes you wait outside.",
            "failure": "It blames every missed crumb on you.",
            "critical_failure": "You go with it, over it and down the whole flight of somebody's stairs. It hoovers round you politely.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "deadly": "Tripped over next door's robot vacuum",
        },
    ],
}
