# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_new_sign [pub_life/new_sign.py]: a_heroic_ferret on a win (in 5 to 14 days)
# May book:
#   pub_badger_feud [pub_life/badger_feud.py]: paint_him_a_heroic_badger on a big win (in 3 to 9 days)
# --- End of story links ---

# Signs and Wonders

EVENT = {
    "id": "pub_sign_commission",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Signs and Wonders",
    "description": "Word of your ferret has travelled. The landlord of the next village's pub has driven over. He wants a sign too, and it has to be better than hers.",
    "after": {
        "event": "pub_new_sign",
        "option": "a_heroic_ferret",
        "outcome": "win",
        "in_days": [
            5,
            14,
        ],
    },
    "options": [
        {
            "label": "Paint him a heroic badger",
            "description": "Bigger animal, bigger sign.",
            "critical_success": "A masterpiece. Two villages queue to see it and he pays you in cash, twice, and both times generously.",
            "success": "A handsome badger and a handsome fee.",
            "mild_success": "It's a fair badger. He pays a fair amount.",
            "mild_failure": "It's a skunk, if anything.",
            "failure": "He says the badger doesn't look like a hero and won't even pay for the paint.",
            "critical_failure": "It looks exactly like him, and not in a good way. You pay to have it covered.",
            "critical_success_effects": {"money": 600},
            "effects": {
                "happiness": "+M",
                "money": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "money_lost": {"critical_failure": -80},
        },
        {
            "label": "Stay loyal to the Ferret",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_county_darts",
                                "option": "play_your_own_game",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "A county cup winner doesn't paint for the other side. She hears, and your glass is quietly filled.",
                    "failure": "Both villages have seen you with the county cup, and both now think you're difficult.",
                },
            ],
            "description": "Some things aren't for sale.",
            "critical_success": "The landlord hears of it and stands you drinks until spring.",
            "success": "She hears, and your glass is quietly filled.",
            "mild_success": "She hears a garbled version and fills half a glass.",
            "mild_failure": "He tells her you said yes.",
            "failure": "Both villages now think you're difficult.",
            "critical_failure": "He takes her sign down in revenge and you're blamed for it.",
            "effects": {
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Charge a shocking price",
            "description": "Artists have to eat.",
            "critical_success": "He pays without blinking and asks for your autograph on the receipt.",
            "success": "He grumbles, then pays up.",
            "mild_success": "He pays half now and half never.",
            "mild_failure": "He laughs until he has to sit down.",
            "failure": "He tells both pubs what you asked for.",
            "critical_failure": "He says you're robbing him, loudly, outside the police station.",
            "effects": {
                "money": "+L",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
