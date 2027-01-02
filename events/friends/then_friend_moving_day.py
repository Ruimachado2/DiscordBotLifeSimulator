# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_moving_day [friends/after_friend_moving_day.py]: measure_it_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_moving_day, when "measure_it_first" went badly.

EVENT = {
    "id": "then_friend_moving_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_moving_day",
        "option": "measure_it_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Saw Comes Out",
    "description": "Your **careful measurements did not get the armchair up the stairs**. Your friend has had a new idea, and has rung to say they have borrowed a saw, a rope and a very long afternoon.",
    "options": [
        {
            "label": "Try the rope and the window",
            "description": "Haul it up the outside.",
            "critical_success": "It sails up like a swan. Passers-by applaud and your mate orders two pizzas each.",
            "success": "Up and in, with only one heart-stopping swing.",
            "mild_success": "It gets in, minus one leg.",
            "mild_failure": "It hangs at the second floor while you argue about what to do.",
            "failure": "The rope slips and you get the burns to prove it.",
            "critical_failure": "The chair goes through a downstairs window and you split the bill.",
            "effects": {"social": "+M", "fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Take the legs off",
            "description": "Take it apart. Don't force it.",
            "critical_success": "The legs unscrew by hand. It glides up and you are hailed as a genius.",
            "success": "Legs off, chair up, legs back on. Lovely.",
            "mild_success": "One screw goes missing. It wobbles for ever now.",
            "mild_failure": "There are no screws. The legs are part of it.",
            "failure": "You saw off the wrong end.",
            "critical_failure": "You saw it in half. Your mate now has two very bad stools.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Declare it a ground floor chair",
            "description": "It lives at the bottom now.",
            "critical_success": "The neighbours love it so much that they make a reading corner and bring everyone tea.",
            "success": "It stays put and is sat in by all.",
            "mild_success": "It stays, as long as nobody important visits.",
            "mild_failure": "Somebody puts it out with the rubbish.",
            "failure": "The landlord wants rent for it.",
            "critical_failure": "Your mate sits in it every night, staring up the stairs and texting you.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
