# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_tasting_menu_tiny [dating_disasters/tasting_menu_tiny.py]: admit_you_are_starving on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_tasting_menu_tiny, when "admit_you_are_starving" went well.

EVENT = {
    "id": "after_date_tasting_menu_tiny",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_tasting_menu_tiny",
        "option": "admit_you_are_starving",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "The Fifteenth Course",
    "description": "Your confession of **being starving** at the fourteen-course journey ended in proper food, shared. The restaurant has now written to you. Word got round, and they want your help with a new course for hungry people.",
    "options": [
        {
            "label": "Propose a mountain of chips",
            "description": "Be bold. Be potato.",
            "critical_success": "The chef weeps with relief. 'The Mountain' goes on the menu and you get a fee.",
            "success": "They serve real chips, with salt, and the diners cheer.",
            "mild_success": "They agree to chips, though only seven of them, arranged by height.",
            "mild_failure": "The chef serves your chips as a foam.",
            "failure": "The chef takes offence and serves you a single bean as a warning.",
            "critical_failure": "You demonstrate with a fryer and set off every alarm in the street.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Taste their ideas",
            "description": "Bring an empty stomach and an open mind.",
            "critical_success": "Every course is delicious and filling, and they send you home with a pie.",
            "success": "You eat well and give useful notes about portions.",
            "mild_success": "Most of it is small, but the bread is excellent.",
            "mild_failure": "It is nine courses of mist.",
            "failure": "You doze off during the story of the turnip.",
            "critical_failure": "You bite a decorative pebble and need a visit to the dentist.",
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"health": "-XS", "stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Open a chip van outside",
            "description": "Catch them on the way out.",
            "critical_success": "Your queue is longer than theirs. By midnight the waiters are in it.",
            "success": "You sell out, and several diners call you a lifesaver.",
            "mild_success": "You make a small profit and smell of vinegar.",
            "mild_failure": "Your oil never gets hot.",
            "failure": "A diner returns a chip for being too large.",
            "critical_failure": "The council moves you on and keeps your sign, and there's a fine.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
