# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_goose_invitation [weddings/goose_invitation.py]: lay_them_extra_places on a win (in 5 to 12 days)
# --- End of story links ---

# Uninvited, With Beaks

EVENT = {
    "id": "wed_beaks_at_the_reception",
    "faction": "geese",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Uninvited, With Beaks",
    "description": "Nine geese have walked into the marquee and sat down at the top table. One is holding a place card. As a helpful guest, you've been sent to deal with it.",
    "options": [
        {
            "label": "Ask to see their invitation",
            "description": "Firm but polite.",
            "critical_success": "They produce one, in order, and then a very generous present. You're thanked by both families.",
            "success": "They study you, rise and move to a spare table.",
            "mild_success": "Four leave. Five stay for the soup.",
            "mild_failure": "They ask to see yours. You've left it at the door.",
            "failure": "You are escorted out of the marquee by the elbows, which they do not have.",
            "critical_failure": "They take your details. All of them.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_goose_at_the_bar",
                                "option": "serve_it_politely",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Word of your service at the Ferret has reached them. They give you a nod, rise and move to a spare table.",
                    "mild_success": "They've heard about your service at the Ferret, so four leave. Five stay for the soup.",
                    "failure": "Your good name at the Ferret counts for nothing here. You are escorted out of the marquee by the elbows, which they do not have.",
                },
            ],
        },
        {
            "label": "Lay them extra places",
            "description": "Guests are guests.",
            "critical_success": "The geese toast the couple. It is, everyone agrees, the finest honour the town can offer.",
            "success": "They dine quietly and leave a small polished stone as a gift.",
            "mild_success": "They dine loudly but break very little.",
            "mild_failure": "They send the soup back.",
            "failure": "They want the wedding cake and they get it.",
            "critical_failure": "They invite friends. The bill for the extra chairs comes to you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_goose_invitation",
                                "option": "go_in_your_best_hat",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "They know you from the service on the pond. They dine quietly and leave a "
                    "small polished stone as a gift.",
                    "failure": "Having had you at a goose wedding, they expect better than these seats. "
                    "They want the cake and they get it.",
                }
            ],
        },
        {
            "label": "Charge with a tablecloth",
            "description": "Look large.",
            "critical_success": "Magnificent. They retreat, and the best man asks you to teach him.",
            "success": "They leave, offended but leaving.",
            "mild_success": "They leave with the tablecloth.",
            "mild_failure": "They do not move. You feel silly inside your tablecloth.",
            "failure": "You get pecked from one end of the marquee to the other.",
            "critical_failure": "The geese take the marquee. Just take it, poles and all.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-M"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_goose_at_the_bar",
                                "option": "challenge_it_at_darts",
                            },
                        ],
                    },
                    "failure": "They remember the darts match. You get pecked from one end of the marquee to the other.",
                    "mild_failure": "They do not move. One mimes throwing a dart. You feel silly inside your tablecloth.",
                },
            ],
        },
        {
            "label": "Mention your manners at the Drowned Ferret",
            "description": "Geese talk. Surely they've heard.",
            "critical_success": "They confer, agree you're the one who serves geese properly, and all nine leave with deep bows. Both families think you're a wizard.",
            "success": "The name of the Drowned Ferret does it. They finish one drink and go.",
            "mild_success": "They've heard of you, and leave as far as the car park.",
            "mild_failure": "They've heard of you, and also of a slice of lemon.",
            "failure": "They've heard all about you, and sit down again to discuss it.",
            "critical_failure": "You've mistaken them for a different crowd entirely. Feathers are ruffled.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "pub_goose_at_the_bar",
                        "option": "serve_it_politely",
                        "outcome": "win",
                    },
                ],
            },
        },
        {
            "label": "Show them the polished stone",
            "description": "A goose gave you one. That must count.",
            "critical_success": "They inspect it, bow very low and leave at once, taking nothing. "
            "Both families are astonished.",
            "success": "The stone does it. They nod and go and sit quietly by the pond.",
            "mild_success": "Four are convinced by the stone. Five want to see it again.",
            "mild_failure": "One of them says it's last season's stone.",
            "failure": "They think you're returning it, and are offended.",
            "critical_failure": "You drop it in the soup, and they all go in after it.",
            "conditions": {
                "happened": [
                    {
                        "event": "wed_beaks_at_the_reception",
                        "option": "lay_them_extra_places",
                        "outcome": "success",
                    }
                ]
            },
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
