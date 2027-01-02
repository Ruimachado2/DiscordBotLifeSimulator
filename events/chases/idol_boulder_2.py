# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_idol_boulder_1 [chases/idol_boulder_1.py]: any option except give_the_idol_back on a loss (next day)
# --- End of story links ---

# The idol chase, last chance (after chase_idol_boulder_1).

EVENT = {
    "id": "chase_idol_boulder_2",
    "title": "Trapped by the Giant Rock",
    "description": (
        "CHASE. Two days. No sleep. You've run through three towns. The giant rock has picked up a lot of leaves and a traffic cone on the way, and it's bigger now. You're at the edge of the quarry (a very deep hole), and it's rolling straight at you.\n\nThe chase ends here, one way or another."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Dive aside at the last second",
            "description": "Like in the films. Timing is everything.",
            "critical_success": "You jump aside, the rock flies over the edge of the quarry, and you hear a very satisfying CRUNCH far below. You did it. You actually did it.",
            "success": "You roll clear just in time. The boulder goes over the edge. You lie on your back laughing at the sky.",
            "mild_success": "You dive, scrape both knees, and the boulder goes over without you. You win, bleeding a bit.",
            "mild_failure": "You dive a bit late. The boulder catches your leg on the way past and goes over. It's over, but you're hurt.",
            "failure": "The boulder catches you full on before it goes over the edge. You wake in hospital. It's over.",
            "critical_failure": "The boulder doesn't go over the edge. You do.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"health": "-XL"},
            "sets": {"flags": ["escaped_a_chase"]},
            "deadly": "Flattened by a boulder over a golden idol",
        },
        {
            "label": "Talk to the giant rock",
            "key": "talk_to_the_boulder",
            "description": "Maybe it just wants to be understood.",
            "critical_success": "You talk to the rock for an hour. It stops. It listens. It rolls off to start a new life as a garden decoration. You keep the idol and the lucky glow that comes with it. You keep your life.",
            "success": "You apologise to the boulder. It thinks about it and stops. Somehow, that works.",
            "mild_success": "The boulder stops, mostly out of confusion. It's over.",
            "mild_failure": "The boulder doesn't speak English. It flattens your shoes before rolling away bored.",
            "failure": "The boulder isn't listening. It runs you over, slowly, then rolls off.",
            "critical_failure": "The boulder takes your words very personally.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["escaped_a_chase"]},
            "deadly": "Tried to reason with a boulder",
            "critical_success_sets": {"flags": ["item_golden_idol"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "chase_idol_temptation",
                                "option": "swap_it_for_a_bag_of_sand",
                                "outcome": "loss",
                                "within_days": 3,
                            }
                        ]
                    },
                    "critical_success": "You talk to the rock for an hour. It stops. It listens. It rolls off to start a new life as a garden decoration. In the leaves where it stood is the golden idol, which it had been carrying all along. You keep the idol, and your life.",
                }
            ],
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Throw the idol into the quarry",
            "description": "It wants the idol, not you. Probably.",
            "conditions": {
                "happened": [
                    {
                        "event": "chase_idol_temptation",
                        "option": "swap_it_for_a_bag_of_sand",
                        "outcome": "win",
                        "within_days": 3,
                    }
                ]
            },
            "critical_success": "You throw the idol. The boulder swerves after it and over the edge. You're free, and you even find a few gold flakes on your hands.",
            "success": "The idol goes over. The boulder follows it like a dog after a ball. It's over.",
            "mild_success": "The idol bounces off a rock, but the boulder follows it anyway. It's over.",
            "mild_failure": "Your throw is weak. The boulder clips you going after the idol. It's over, painfully.",
            "failure": "You throw your phone by mistake. The boulder ignores it. You throw the idol, too late. It's over, but you're hurt.",
            "critical_failure": "You throw the idol straight up. It lands on your head, then the boulder catches up. Ow. It's over.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": -20},
            "money_lost": {"failure": "-M"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Throw a bag of sand into the quarry",
            "description": "Same weight as the idol. Probably. It nearly worked last time.",
            "conditions": {
                "happened": [
                    {
                        "event": "chase_idol_temptation",
                        "option": "swap_it_for_a_bag_of_sand",
                        "outcome": "loss",
                        "within_days": 3,
                    }
                ]
            },
            "critical_success": "You throw the sand. The boulder swerves after it and over the edge. You're free, and there was a pound coin at the bottom of the bag.",
            "success": "The sand goes over. The boulder follows it like a dog after a ball. It's over.",
            "mild_success": "The bag splits on a rock, but the boulder follows it anyway. It's over.",
            "mild_failure": "Your throw is weak. The boulder clips you going after the sand. It's over, painfully.",
            "failure": "You throw your phone by mistake. The boulder ignores it. You throw the sand, too late. It's over, but you're hurt.",
            "critical_failure": "You throw the sand straight up. It lands on your head, then the boulder catches up. Ow. It's over.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": "-M"},
            "money_lost": {"failure": "-M"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
