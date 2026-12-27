# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_outranked_goose [charity_shop/outranked_goose.py]: give_it_a_sensible_order on high success (in 2 to 6 days)
# --- End of story links ---

# Follows ordering the saluting goose to fetch the milk.

EVENT = {
    "id": "thrift_milk_every_morning",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Order Still Stands",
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
            "critical_success": "You bark it so well that the geese stop, salute and take back every bottle, washed.",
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
            "label": "Run a milk round",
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
                    "success": "You already know how to run a round. Every bottle finds a home, and a few coins find you.",
                    "mild_failure": "You muddle the milk diary with the vacuum diary, and the dairy would like a word.",
                }
            ],
            "description": "Waste not.",
            "critical_success": "The street can't get enough of goose-fetched milk. You take a tidy sum before lunch.",
            "success": "Every bottle finds a home, and a few coins find you.",
            "mild_success": "You shift half and make porridge with the rest.",
            "mild_failure": "The dairy would like a word about whose milk this is.",
            "failure": "It was a warm morning. You have invented cheese.",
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
            "mild_failure": "By the sixth glass you can hear yourself slosh.",
            "failure": "The last bottle had been there since the start.",
            "critical_failure": "You can't look at anything white for a week.",
            "checks": {"health": 1},
            "effects": {"health": "+M"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
