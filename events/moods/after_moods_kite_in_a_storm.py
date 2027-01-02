# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   moods_kite_in_a_storm [moods/kite_in_a_storm.py]: run_home on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows moods_kite_in_a_storm, when "run_home" went badly.

EVENT = {
    "id": "after_moods_kite_in_a_storm",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "moods_kite_in_a_storm",
        "option": "run_home",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Remedy Queue",
    "description": "Running home in that storm ended badly, and now you have a bit of a cold. The neighbours have heard you sneeze through the wall. Each of them has **a cure they are sure will work**.",
    "options": [
        {
            "label": "Try Doreen's hot drink",
            "key": "try_doreen_s_hot_posset",
            "description": "Milk, honey and opinions",
            "critical_success": "It's magic in a mug. You're cured by supper and feel better than before.",
            "success": "Warm, sweet and it works.",
            "mild_success": "Your nose clears, though you must listen to what she thinks about hats.",
            "mild_failure": "It has a skin on it.",
            "failure": "She stays to see you drink every drop, all four pints.",
            "critical_failure": "There was rather a lot of something in it. You sleep for a day and miss your own dinner.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Try Mr Pemberton's plan",
            "key": "try_mr_pemberton_s_regime",
            "description": "Measured exercise in the fresh air",
            "critical_success": "After forty careful steps and a quick rub with a towel, you feel like a new person.",
            "success": "It is cold and fresh, and it helps.",
            "mild_success": "You feel better and very cold.",
            "mild_failure": "He makes you do any short step again.",
            "failure": "The fresh air is mostly drizzle.",
            "critical_failure": "He times your sneezes and reports the figures to the council.",
            "effects": {"fitness": "+S", "health": "+S"},
            "failure_effects": {"health": "-M", "stress": 15},
            "checks": {"health": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Lock the door and rest",
            "key": "lock_the_door_and_hibernate",
            "description": "Duvet, telly, silence",
            "critical_success": "Three days of soup and old films. Bliss, and not a sniff at the end of it.",
            "success": "Rest does the trick.",
            "mild_success": "Better, though they push leaflets on colds through the door.",
            "mild_failure": "They take it in turns to peer through the letterbox.",
            "failure": "They think you've fainted and break a windowpane to check.",
            "critical_failure": "Lots of people queue with hot food and someone calls the fire brigade.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
