# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_tomorrows_complaint [charity_shop/tomorrows_complaint.py]: buy_the_warm_one on extreme failure (next day)
# --- End of story links ---

# The Fifty Pence Box

EVENT = {
    "id": "thrift_fifty_p_records",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Fifty Pence Box",
    "description": "There's a box of records by the door, fifty pence each. Most are pan pipe music. One has no label and is warm.",
    "options": [
        {
            "label": "Buy the warm one",
            "description": "What could it be?",
            "critical_success": "It's a lost recording. A collector pays a small fortune for it and lets you keep a copy, which plays your favourite song even though you hadn't picked one yet.",
            "success": "It's gorgeous music, and you hum it all week.",
            "mild_success": "Side one is lovely. Side two is a man reading bus times.",
            "mild_failure": "It's pan pipes after all.",
            "failure": "It melts over your shelf and takes the varnish with it.",
            "critical_failure": "It plays a recording of you, complaining, from tomorrow.",
            "critical_success_effects": {"money": 1000},
            "effects": {"money": "-XS", "happiness": "+M"},
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Dig through the lot",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_tomorrows_complaint",
                                "option": "take_it_back_to_the_box",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "You learn a great deal about brass bands, and stay well away from the warm record, which is still humming.",
                    "failure": "Your fingers meet something warm and you jump so hard the box scatters across the pavement.",
                },
            ],
            "description": "Patience of a collector.",
            "critical_success": "At the very bottom is a rare pressing. A dealer takes it off you for a splendid sum.",
            "success": "You emerge dusty and triumphant with three good ones you swap with a friendly dealer for a fiver.",
            "mild_success": "You learn a great deal about brass bands.",
            "mild_failure": "You put your back out bending.",
            "failure": "You sneeze so hard the box scatters across the pavement.",
            "critical_failure": "You're still there at closing and get locked in with the pan pipes.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"intelligence": 1, "fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
        },
        {
            "label": "Put one on in the shop",
            "description": "Dance as if nobody is watching.",
            "critical_success": "The whole shop joins in, everyone dances in a line and buys something on the way past. The woman in charge slips you some money from the till.",
            "success": "You and two pensioners have the best ten minutes of the week.",
            "mild_success": "You dance alone, but with commitment.",
            "mild_failure": "The record gets stuck on one loud note.",
            "failure": "You swing your hip into the glass things.",
            "critical_failure": "Your moves are filmed and set to the pan pipes.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1, "happiness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "You tell two pensioners what's wrong with the bass line, then dance to it anyway. The best ten minutes of the week.",
                    "failure": "A real recording artist, they say, should know where his hips are. The glass things agree.",
                }
            ],
        },
    ],
}
