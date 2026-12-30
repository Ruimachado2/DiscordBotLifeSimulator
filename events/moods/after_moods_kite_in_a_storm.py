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
    "description": "That dash home from the storm ended badly, and now you've got a sniffle to show for it. The neighbours have heard you sneeze through the wall. Each of them has **a sure-fire cure**.",
    "options": [
        {
            "label": "Try Doreen's hot posset",
            "description": "Milk, honey and opinions",
            "critical_success": "It's magic in a mug. You're cured by supper and feel better than before.",
            "success": "Warm, sweet and it works.",
            "mild_success": "Your nose clears, though you must hear her views on hats.",
            "mild_failure": "It has a skin on it.",
            "failure": "She stays to see you drink every drop, all four pints.",
            "critical_failure": "There was rather a lot of something in it. You sleep for a day and miss your own dinner.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Try Mr Pemberton's regime",
            "description": "Measured exercise in the fresh air",
            "critical_success": "Forty measured paces and a brisk rub-down later, you're a new person.",
            "success": "It's bracing and it helps.",
            "mild_success": "You feel better and very cold.",
            "mild_failure": "He makes you redo any pace that's short.",
            "failure": "The fresh air is mostly drizzle.",
            "critical_failure": "He times your sneezes and reports the figures to the council.",
            "effects": {"fitness": "+S", "health": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "checks": {"health": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Lock the door and hibernate",
            "description": "Duvet, telly, silence",
            "critical_success": "Three days of soup and old films. Bliss, and not a sniff at the end of it.",
            "success": "Rest does the trick.",
            "mild_success": "Better, though they push leaflets on colds through the door.",
            "mild_failure": "They take it in turns to peer through the letterbox.",
            "failure": "They think you've fainted and break a windowpane to check.",
            "critical_failure": "A casserole queue forms and someone calls out the fire brigade.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
