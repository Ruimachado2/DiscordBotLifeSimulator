# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_outranked_goose [charity_shop/outranked_goose.py]: give_it_a_sensible_order on high success (in 2 to 6 days)
# --- End of story links ---

# Follows ordering the saluting goose to fetch the milk.

EVENT = {
    "id": "thrift_milk_every_morning",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Milk Keeps Coming",
    "description": "You told a goose to fetch the milk. Nobody has told the geese to stop. There are now thirty-one bottles on your path and one more on the way.",
    "after": {
        "event": "thrift_outranked_goose",
        "option": "give_it_a_sensible_order",
        "outcome": "success",
        "in_days": [2, 6],
    },
    "once": True,
    "options": [
        {
            "label": "Give the order to stop",
            "description": "Clearly, and with a straight back.",
            "critical_success": "You shout the order so well that the geese stop, salute and take back every bottle, washed.",
            "success": "The milk stops. A smart salute all round.",
            "mild_success": "The milk stops, mostly. One pint a day keeps arriving.",
            "mild_failure": "They take it as an order to fetch yoghurt.",
            "failure": "They take it as an order to fetch more.",
            "critical_failure": "You have somehow ordered a cow.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Deliver the milk to people",
            "key": "run_a_milk_round",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "tech_vacuum_waiting_list",
                                "option": "start_a_little_business",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You already know how to do a delivery round. Every bottle finds a home, and you get a few coins.",
                    "mild_failure": "You mix up your milk notes with your vacuum cleaner notes, and the milk company wants to talk to you.",
                }
            ],
            "description": "Don't waste it.",
            "critical_success": "The street can't get enough of goose-fetched milk. You take a tidy sum before lunch.",
            "success": "Every bottle finds a home, and you get a few coins.",
            "mild_success": "You shift half and make porridge with the rest.",
            "mild_failure": "The milk company wants to know whose milk this is.",
            "failure": "It was a warm morning. The milk has turned into cheese.",
            "critical_failure": "It was the whole street's milk. You pay them all back.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Drink as much as you can",
            "description": "Somebody has to.",
            "critical_success": "You've never had stronger bones. The geese are visibly impressed.",
            "success": "A very milky, very contented day.",
            "mild_success": "You manage four bottles and a long lie down.",
            "mild_failure": "By the sixth glass you can hear it splashing about inside you.",
            "failure": "The last bottle had been there since the first day.",
            "critical_failure": "You can't look at anything white for a week.",
            "checks": {"health": 1},
            "effects": {"health": "+M"},
            "failure_effects": {"health": -15},
        },
    ],
}
