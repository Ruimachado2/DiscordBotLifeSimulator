# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_forty_two [pub_life/forty_two.py]: buy_a_long_strip on a big win (in 2 days)
# --- End of story links ---

# What to Do with All That Meat

EVENT = {
    "id": "pub_meat_mountain",
    "stages": ["young_adult", "adult", "senior"],
    "title": "What to Do with All That Meat",
    "description": "Your raffle winnings are home. There is more meat than you remembered, and it is not going to keep.",
    "after": {
        "event": "pub_forty_two",
        "option": "buy_a_long_strip",
        "outcome": "big_win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Throw a barbecue",
            "description": "Invite the whole road.",
            "critical_success": "The finest barbecue anyone's known. Your neighbours speak of it in hushed tones.",
            "success": "Everyone's fed and happy, and the road likes you more.",
            "mild_success": "Burnt outside, fine inside, and most people stay.",
            "mild_failure": "It rains. You barbecue under an ironing board.",
            "failure": "The smoke gets into everyone's washing.",
            "critical_failure": "The fence goes up with the sausages and you're replacing both.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Eat the lot",
            "description": "It's a matter of honour.",
            "critical_success": "Every last chop. You feel like a champion and, oddly, very healthy.",
            "success": "A heroic effort over one long evening.",
            "mild_success": "You manage most of it and sit very still afterwards.",
            "mild_failure": "Halfway through, the chops start winning.",
            "failure": "You're laid out on the floor for a day.",
            "critical_failure": "You reach the final sausage and it reaches you.",
            "difficulty": "hard",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-L"},
            "deadly": "Lost a one-sitting contest with a raffle tray",
        },
        {
            "label": "Sell it on",
            "description": "Door to door with chops.",
            "critical_success": "You sell out in minutes and take orders for next week.",
            "success": "A brisk trade in the car park.",
            "mild_success": "You shift half and eat the rest.",
            "mild_failure": "Nobody buys meat from a stranger's coat.",
            "failure": "The sun gets to it before the customers do.",
            "critical_failure": "An inspector with a clipboard fines you on the spot.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+XS"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Lay a street supper",
            "description": "You've done this before.",
            "critical_success": "The finest supper yet. A hat goes round and comes back heavy.",
            "success": "Every plate is filled and every plate comes back clean.",
            "mild_success": "It all gets eaten, eventually.",
            "mild_failure": "Everybody brought meat as well.",
            "failure": "The tables are up before the food is cooked.",
            "critical_failure": "The street has a funny night and remembers whose supper it was.",
            "conditions": {
                "happened": [
                    {
                        "event": "radio_empty_dishes",
                        "option": "hold_a_second_street_supper",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
    ],
}
