# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_haunted_treadmill [fitness/haunted_treadmill.py]: hold_a_s_ance_on_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_haunted_treadmill, when "hold_a_s_ance_on_it" went badly.

EVENT = {
    "id": "after_fitness_haunted_treadmill_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_haunted_treadmill",
        "option": "hold_a_s_ance_on_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Seance Follow-Up",
    "description": "Your seance on the leisure centre's treadmill went badly wrong, and the centre has not forgotten. The receptionist slides a form across the desk: it wants you back to **finish what you started**, because the treadmill now says HELLO AGAIN to everybody.",
    "options": [
        {
            "label": "Run it out with them",
            "description": "Get on and keep pace until it's satisfied.",
            "critical_success": "You run until the display says LOVELY, THANK YOU and powers down for good. The centre gives you a month free.",
            "success": "You jog beside an invisible partner and the machine settles down happily.",
            "mild_success": "It stops greeting strangers, but still says goodbye to you.",
            "mild_failure": "It wears you out completely and then asks for another go.",
            "failure": "You fly off the back into the stretching mats.",
            "critical_failure": "The speed climbs until your shoes smoke, and you're carried to the first aid room.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Read it the membership rules",
            "description": "Explain, firmly, that its membership has ended.",
            "critical_success": "It accepts that rules are rules, thanks you and switches itself off with great dignity. The manager is deeply impressed.",
            "success": "It beeps sadly and goes quiet.",
            "mild_success": "It agrees to stick to weekdays.",
            "mild_failure": "It asks to see the small print, which takes all evening.",
            "failure": "It says the fee is wrong and you end up paying a month to keep the peace.",
            "critical_failure": "It takes out a family membership in your name, billed at once.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": -180},
        },
        {
            "label": "Unplug it and leave",
            "description": "Pull the plug and walk out whistling.",
            "critical_success": "The plug comes out, the screen says FAIR ENOUGH and that's that. Everyone cheers.",
            "success": "It goes dark, and the queue for the rowing machine thanks you.",
            "mild_success": "It goes dark, though the little light stays on.",
            "mild_failure": "It carries on unplugged and everyone looks at you.",
            "failure": "The receptionist charges you for tampering with equipment.",
            "critical_failure": "You pull the wrong plug and the whole centre goes dark halfway through aqua aerobics.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
