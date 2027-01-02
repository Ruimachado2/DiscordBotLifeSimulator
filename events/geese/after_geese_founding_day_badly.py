# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_founding_day [geese/founding_day.py]: cheer_very_loudly_to_make_up_for_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_founding_day, when "cheer_very_loudly_to_make_up_for_it" went badly.

EVENT = {
    "id": "after_geese_founding_day_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_founding_day",
        "option": "cheer_very_loudly_to_make_up_for_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Formal Apology",
    "description": "Your Founding Day cheer really upset the geese. A goose messenger has brought you a scroll: you must make **a formal apology**, with watercress, before noon on a day they choose.",
    "options": [
        {
            "label": "Do it by the book",
            "description": "Bow, offer watercress, keep quiet.",
            "critical_success": "Your bow is so deep and so quiet that they decide it never happened, and give you a sprig of watercress as an honour.",
            "success": "The apology is accepted.",
            "mild_success": "Accepted, with reservations.",
            "mild_failure": "They say your watercress is too droopy.",
            "failure": "You bow, and a button flies off your clothes and hits an important goose.",
            "critical_failure": "You sneeze into the offering and have to buy a whole crate to make it up.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Bake a bread sculpture",
            "description": "A grand gesture in dough.",
            "critical_success": "A life-size founding banner in bread. They're speechless, then ravenous, and you're entirely forgiven.",
            "success": "A good-looking loaf does the job.",
            "mild_success": "They eat it and call it a start.",
            "mild_failure": "It's underbaked and they notice.",
            "failure": "It looks like a fox.",
            "critical_failure_effects": {"social": -25},
            "critical_failure": "It looks like a roast goose. The silence is very long.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Send a written apology",
            "description": "Safely through the post.",
            "critical_success": "Your letter is so well put that it's read aloud at the pond to sighs of admiration.",
            "success": "A short reply: 'Noted.' Good enough.",
            "mild_success": "No reply, which may be fine.",
            "mild_failure": "It comes back with the spelling corrected.",
            "failure": "It arrives soggy and unreadable.",
            "critical_failure": "You signed it 'Best wishes, honk'. They're outside now.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
