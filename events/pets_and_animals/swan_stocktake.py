# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_swan_bridge [pets_and_animals/swan_bridge.py]: get_a_job_in_the_gift_shop on a win (in 4 to 12 days)
# --- End of story links ---

# Stocktaking for a Swan

EVENT = {
    "id": "pet_swan_stocktake",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "Stocktaking for a Swan",
    "after": {
        "event": "pet_swan_bridge",
        "option": "get_a_job_in_the_gift_shop",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "description": "The swan wants a count of everything in the footbridge gift shop. There are tiny swans on every shelf, and it has counted them already. It would like to see if you agree.",
    "options": [
        {
            "label": "Count honestly",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_bingo_regulars",
                                "option": "give_them_the_full_patter",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You count in bingo calls. You're one out, and it turns out 'two little ducks', which means 22, are under the swan's foot.",
                    "mild_failure": "You reach 'two fat ladies', which is bingo for 88, lose your place and count the same shelf again.",
                }
            ],
            "description": "Every tiny swan.",
            "critical_success": "Your total matches to the swan. It is so pleased it pays you a bonus from the till.",
            "success": "One out, and the swan finds it under its own foot. Good work.",
            "mild_success": "Close enough. The swan sighs.",
            "mild_failure": "You count the same shelf twice.",
            "failure": "You knock over a display and lose count for ever.",
            "critical_failure": "You find a shortfall, and it turns out to be the swan's cousin's doing. Nobody thanks you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+XS",
            },
        },
        {
            "label": "Just agree with the swan",
            "description": "It's usually right, it says.",
            "critical_success": "It takes you for the finest mind it has ever employed and gives you a tiny swan in gold paint.",
            "success": "A nod from each side. Done by lunch.",
            "mild_success": "It suspects you didn't look.",
            "mild_failure": "It gave a false number to test you.",
            "failure": "You agree to a figure that means you owe it thirty swans.",
            "critical_failure": "Someone comes to check the numbers. It's a goose, and your name is on the paper.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Quit your job",
            "key": "hand_in_your_notice",
            "description": "Before the counting starts.",
            "critical_success": "The swan is so sorry to lose you that it adds a goodbye crust, buttered, and a coin.",
            "success": "A formal bow. You're free.",
            "mild_success": "You're free after one more shift.",
            "mild_failure": "It asks for the apron back, and you're wearing it under your coat.",
            "failure": "Your notice is eaten.",
            "critical_failure": "It honks the news to the whole river.",
            "effects": {
                "stress": "-M",
            },
            "difficulty": "easy",
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
