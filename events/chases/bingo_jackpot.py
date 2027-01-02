# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_chase_bingo_jackpot [chases/after_chase_bingo_jackpot.py]: become_the_caller on a loss (in 2 to 8 days)
#   after_chase_bingo_jackpot_well [chases/after_chase_bingo_jackpot_well.py]: become_the_caller on a win (in 2 to 8 days)
#   chase_bingo_scooters_1 [chases/bingo_scooters_1.py]: grab_the_jar_and_leg_it (next day)
# --- End of story links ---

# A chase (events/chases/): grab the bingo jackpot and the regulars come
# after you on mobility scooters (chase_bingo_scooters_1, then _2).

EVENT = {
    "id": "chase_bingo_jackpot",
    "title": "The Bingo Jackpot Jar",
    "description": (
        "At the Thursday bingo, the prize jar is on the stage, stuffed with notes. Nobody has won it in eleven years, so it keeps growing. The bingo caller has popped out for a cigarette. Forty old people are looking very hard at their cards.\n\nThe fire exit is right next to the stage. Outside, forty mobility scooters are parked in a neat row."
    ),
    "options": [
        {
            "label": "Grab the jar and run",
            "key": "grab_the_jar_and_leg_it",
            "description": "They're old. You're fairly quick. What could go wrong?",
            "critical_success": "You're out of the fire exit with the whole jar before anyone looks up. Behind you, forty scooters start at once. The chase is on.",
            "success": "You've got the jar! The fire alarm goes off as you reach the door, and forty old people get on their scooters. They're coming.",
            "mild_success": "You grab a handful of notes and run. Doris sees you. Doris blows a whistle. Forty scooters start their engines.",
            "mild_failure": "The jar is glued down. You pull, it doesn't budge, and forty heads turn. You run anyway. They follow.",
            "failure": "The jar slips and smashes. Notes everywhere, and you grab none of them. They come after you for the jar.",
            "critical_failure": "You trip over a walking stick, miss the jar and fall into the tambourines from the break-time show. You run with only a tambourine round your ankle. They can hear you coming. They follow.",
            "checks": {"fitness": 1},
            "effects": {"money": "+XL", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "followup": {"event": "chase_bingo_scooters_1", "in_days": 1},
            "failure_followup": {"event": "chase_bingo_scooters_1", "in_days": 1},
        },
        {
            "label": "Play your card properly",
            "description": "Watch your numbers. You might actually win it.",
            "critical_success": "HOUSE! You win the prize that nobody has won in eleven years. Forty old people clap politely, and one of them pinches your cheek.",
            "success": "You win a line and a box of biscuits. A good night.",
            "mild_success": "You're one number off all night. So close. You enjoy the tension.",
            "mild_failure": "You miss a number and Doris tells everyone.",
            "failure": "You shout HOUSE by mistake. The silence is the worst thing you've ever heard.",
            "critical_failure": "You shout HOUSE by mistake twice. You're asked to leave.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Become the caller",
            "description": "Someone has to. Two little ducks, twenty-two!",
            "critical_success": "You're a natural. The crowd loves you. They make you the permanent Thursday caller and pay you in biscuits.",
            "success": "You call a cracking game. Doris says you've got a lovely voice.",
            "mild_success": "You get a few numbers wrong, but nobody minds.",
            "mild_failure": "You call 'legs eleven' for number 7. There's a riot, a small one.",
            "failure": "The real caller comes back and is very angry.",
            "critical_failure": "You call the same number nine times. Someone throws a bingo marker pen at you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_rules_review",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After that rules meeting, forty old people don't scare you. Doris says you've got a lovely voice.",
                },
            ],
        },
        {
            "label": "Go home before you're tempted",
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_a_chase"]},
                    "success": "You've been chased before and your legs remember it. A quiet evening in. Wise choice.",
                    "failure": "You go home, then come back, then go home again. Part of you misses the running. Doris sees all of it.",
                }
            ],
            "description": "Bingo leads to worse things.",
            "critical_success": "On the way out, someone hands you their winning ticket because they 'can't be bothered'. Nice.",
            "success": "A quiet evening in. Wise choice.",
            "mild_success": "You go home. You hear the next day someone won the jackpot. Ah well.",
            "mild_failure": "You go home and think about the jar all night.",
            "failure": "You go home, then come back, then go home again. Doris sees all of it.",
            "critical_failure": "You leave so suddenly that Doris thinks you took the jar. Rumours spread.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
