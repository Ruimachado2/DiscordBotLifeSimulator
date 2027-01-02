# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_approved_list [waiting_rooms/approved_list.py]: post_your_form_under_it on mild failure (in 2 to 6 days)
# --- End of story links ---

# Window Three Is Closing

EVENT = {
    "id": "wait_window_shut",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Window Three Is Closing",
    "description": "You reach Window Three at the council just as the clerk lowers the blind. There's a gap of about four inches left.",
    "options": [
        {
            "label": "Post your form under it",
            "description": "Four inches is plenty.",
            "critical_success": "The form is stamped, approved and returned with a chocolate coin. Unheard of.",
            "success": "A hand takes it. A thump of a stamp. Done.",
            "mild_success": "It's taken, but the blind shuts on your receipt.",
            "mild_failure": "You post your shopping list by mistake, and it's approved.",
            "failure": "The blind comes down on your fingers.",
            "critical_failure": "Your form goes into a drawer marked 'Never'. You watch it happen.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M"},
            "sets": {
                "rep": {
                    "council": "+1",
                }
            },
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wait_approved_list"}]},
                    "success": "You check twice that it isn't a shopping list. A hand takes it. A thump of a stamp. Done.",
                    "failure": "The hand pats about for eggs, finds none and brings the blind down on your fingers.",
                },
            ],
        },
        {
            "label": "Charm the clerk",
            "description": "Smile under the blind.",
            "critical_success": "The blind rises. You're invited in for tea and shown where the good biscuits are.",
            "success": "The blind goes back up for two minutes, just for you.",
            "mild_success": "The blind goes up an inch, because they feel sorry for you.",
            "mild_failure": "You're smiling at a closed blind.",
            "failure": "Someone charmed the clerk before, and they still haven't got over it.",
            "critical_failure": "A second, stronger blind comes down behind the first.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {
                "rep": {
                    "council": "+1",
                }
            },
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_ticket_number",
                                "option": "wait_it_out",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The clerk remembers you waiting so nicely that time. Up goes the blind.",
                },
            ],
        },
        {
            "label": "Lie on the floor in protest",
            "description": "You're not moving.",
            "critical_success": "Others join you. By evening the council has voted to add a Window Four.",
            "success": "They reopen the window just to make you stop.",
            "mild_success": "They step over you, but someone takes your form.",
            "mild_failure": "Someone mops around you.",
            "failure": "Someone mops right over you.",
            "critical_failure": "You're issued with a penalty for lying on council carpet without a permit.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S"},
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
                "flags": ["mood_humiliated"],
            },
            "failure_effects": {"stress": 20},
        },
    ],
}
