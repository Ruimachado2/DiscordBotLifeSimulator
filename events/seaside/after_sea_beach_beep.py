# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_beach_beep [seaside/beach_beep.py]: make_friends_with_the_rival on a loss (in 2 to 8 days)
# May book:
#   then_sea_beach_beep [seaside/then_sea_beach_beep.py]: bury_a_decoy on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sea_beach_beep, when "make_friends_with_the_rival" went badly.

EVENT = {
    "id": "after_sea_beach_beep",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_beach_beep",
        "option": "make_friends_with_the_rival",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Man with the Big Detector",
    "description": "You tried to make friends with the man with the big detector, and he **turned out to be no friend at all**. This morning he is back on the sand, and he has marked out your patch with string.",
    "options": [
        {
            "label": "Beat him to the good spots",
            "description": "Early alarm. Sharp ears.",
            "critical_success": "You unearth a fine old brooch before he has his socks on, and a collector snaps it up.",
            "success": "A good haul of coins while he sleeps.",
            "mild_success": "You get there first and find a spoon.",
            "mild_failure": "He got there earlier.",
            "failure": "You detect your own shoe buckle for an hour.",
            "critical_failure": "The tide takes your borrowed headphones and you must replace them.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bury a decoy",
            "description": "A biscuit tin of bottle tops.",
            "critical_success": "He digs for hours, finally gets the joke, can't help laughing and packs up for good.",
            "success": "He digs it up and goes very pink.",
            "mild_success": "He digs it up and keeps the tin.",
            "mild_failure": "He walks straight past it.",
            "failure": "You forget where you put it and dig all day.",
            "critical_failure": "You bury your own keys with it.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Leave him the beach",
            "description": "Go for a paddle instead.",
            "critical_success": "The paddle is glorious, and you find a banknote bobbing round your ankles.",
            "success": "Cool feet, clear head.",
            "mild_success": "Nice, if a bit cold.",
            "mild_failure": "A crab does not like it.",
            "failure": "He shouts that you're paddling on his patch.",
            "critical_failure": "A wave soaks you to the neck.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
