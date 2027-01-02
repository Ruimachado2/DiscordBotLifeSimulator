# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_picket_line [geese/picket_line.py]: join_them_for_ten_minutes on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_picket_line, when "join_them_for_ten_minutes" went badly.

EVENT = {
    "id": "after_geese_picket_line",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_picket_line",
        "option": "join_them_for_ten_minutes",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Pigeons Would Like a Word",
    "description": "People at work noticed your day on strike with the geese, and so did the birds on the roofs. Five pigeons are on your doorstep with a blank sign. **Why do the geese get all the help?**",
    "options": [
        {
            "label": "Write their signs",
            "key": "write_their_placards",
            "description": "Everyone deserves a slogan",
            "critical_success": "'WE ARE NOT SMALL GEESE' is an instant classic. The pigeons win a bench, and a printer pays you for the slogan.",
            "success": "Your slogans are short and strong. The pigeons march off thrilled.",
            "mild_success": "The slogans are fine, though one says 'MORE CRUMS'. They don't mind.",
            "mild_failure": "They can't agree on a slogan and leave the argument with you.",
            "failure": "The geese see your handwriting and take it as a betrayal.",
            "critical_failure": "Your sign uses the geese's own slogan about crusts. Both sides come to protest at your front door.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Tell them you've retired",
            "description": "One strike is enough",
            "critical_success": "They're so touched by your honesty that they sweep your step before leaving.",
            "success": "They coo sadly, understand and go.",
            "mild_success": "They go, leaving the sign for you to deal with.",
            "mild_failure": "They don't believe you and settle on the windowsill to wait.",
            "failure": "They follow you to the shops, softly chanting something annoying.",
            "critical_failure": "They sit down in your porch and refuse to move until the weekend, and they make a mess.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Feed them crumbs and listen",
            "description": "Maybe they just need hearing",
            "critical_success": "They talk, you listen, and they leave feeling like a proud people. You feel unexpectedly wise.",
            "success": "A crust and a kind ear do the trick.",
            "mild_success": "They eat the crumbs and list their grievances. It's a long list.",
            "mild_failure": "More pigeons hear there are crumbs.",
            "failure": "You run out of bread halfway through grievance four. Uproar.",
            "critical_failure": "A goose walks past, sees you feeding the other side and writes something down.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {"critical_failure": {"geese": "-1"}},
        },
    ],
}
