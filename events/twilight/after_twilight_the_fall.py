# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_the_fall [twilight/the_fall.py]: crawl_to_the_phone on a loss (in 2 to 8 days)
# May book:
#   then_twilight_the_fall [twilight/then_twilight_the_fall.py]: join_a_balance_class on a win (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_the_fall, when "crawl_to_the_phone" went badly.

EVENT = {
    "id": "after_twilight_the_fall",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_the_fall",
        "option": "crawl_to_the_phone",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "About That Hallway",
    "description": "**Your crawl to the phone after that tumble did not go smoothly.** The neighbours have been talking, kindly and at length, and somebody has arrived with a catalogue of grab rails.",
    "options": [
        {
            "label": "Have the rails fitted",
            "description": "Sensible, but boring.",
            "critical_success": "The rails are superb and the fitter won't take a penny for such a polite customer.",
            "success": "Up they go. You feel much steadier.",
            "mild_success": "They help, although one is at head height.",
            "mild_failure": "The fitter drills into the only pipe.",
            "failure": "You catch your sleeve on every single one.",
            "critical_failure": "A rail comes off in your hand, with some wall.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Join a balance class",
            "description": "Stand on one leg with others.",
            "critical_success": "You become the steadiest in the hall and make a whole row of friends.",
            "success": "Good exercise and better gossip.",
            "mild_success": "You can now wobble with style.",
            "mild_failure": "You wobble into the tea urn.",
            "failure": "You're sore in places new to you.",
            "critical_failure": "You bring down the class like dominoes.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Insist you're perfectly fine",
            "description": "Never better.",
            "critical_success": "You do a little dance to prove it, and they leave convinced and impressed.",
            "success": "They take your word for it.",
            "mild_success": "They leave, but the catalogue stays.",
            "mild_failure": "They make a list to take turns checking on you.",
            "failure": "Your knee gives way halfway to the door, and they see.",
            "critical_failure": "You show off and end up flat on your back again, with people watching.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"health": 1},
            "conduct": "shifty",
        },
    ],
}
