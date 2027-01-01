# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_leak [hedge_war/battle_leak.py]: any option (next day)
# Always books:
#   battle_siege [hedge_war/battle_siege.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part eight: the Committee's big push.
# A failure sets battle_overrun.

EVENT = {
    "id": "battle_counter_attack",
    "title": "The Advance of the Bins",
    "description": "At nine sharp they come: fourteen wheelie bins abreast, lids up, rolling slowly down the middle of the road with a Committee member behind each one. Mr Pemberton walks in front in his ceremonial hat, blowing a whistle.\n\nThey're heading for your gate.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_leak",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Hold the gate",
            "description": "They shall not pass. Probably.",
            "critical_success": "You plant your feet and stare. The front bin stops, the rest pile into it and the whistle goes quiet.",
            "success": "You hold the line, and the bins back up all the way to the corner.",
            "mild_success": "You keep the gate. They've got the wall, but you've got the gate.",
            "mild_failure": "You hold them for a bit, then there's a bin on your foot.",
            "failure": "Fourteen bins beat one person. The front garden is theirs.",
            "critical_failure_effects": {"health": -18},
            "critical_failure": "The gate comes off. You ride it backwards into the flowerbed.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "battle_overrun",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_armour",
                        ],
                    },
                    "success": "The first bin hits your armour and bounces. So does the second. They back up all the way to the corner.",
                },
            ],
        },
        {
            "label": "Open fire from the window",
            "description": "Whatever you've got, let them have it.",
            "critical_success": "Every shot goes in an open bin and slams the lid. They retreat, shut.",
            "success": "The front rank breaks. Mr Pemberton's hat takes a direct hit.",
            "mild_success": "You drive them back to the pavement, mostly by being surprising.",
            "mild_failure": "You get one lid down. Thirteen to go.",
            "failure": "You miss fourteen bins. That takes doing. They reach the step.",
            "critical_failure": "You shoot your own window out from the inside. The bins roll over the glass.",
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_sets": {
                "flags": [
                    "battle_overrun",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_catapult",
                        ],
                    },
                    "success": "Sue's catapult lands a soaking sponge in every third bin. The front rank breaks and runs.",
                },
                {
                    "conditions": {
                        "flags": [
                            "battle_scones",
                        ],
                    },
                    "success": "The first scone dents a lid and the whole street hears it. They retreat very fast.",
                },
                {
                    "conditions": {
                        "flags": [
                            "battle_hose",
                        ],
                    },
                    "success": "Your hose battery opens up. The bins fill, get heavy and roll back the way they came.",
                },
            ],
        },
        {
            "label": "Send your double agent to blow the whistle",
            "description": "Three blasts means go home.",
            "critical_success": "They march home, and take Mr Pemberton with them, protesting from inside a recycling box.",
            "success": "Three blasts and they all march home for elevenses.",
            "mild_success": "Half the line turns round, and you see off the rest.",
            "mild_failure": "The whistle squeaks. Half of them stop to ask what that was.",
            "failure": "She blows too hard and swallows something. The bins arrive.",
            "critical_failure": "She's changed sides again. Three blasts means charge.",
            "conditions": {
                "flags": [
                    "battle_double_agent",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "battle_overrun",
                ],
            },
        },
        {
            "label": "Pull the drain covers and fall back",
            "description": "Small wheels hate a gap.",
            "critical_success": "It's the finest tactical withdrawal in the history of the road. Not one bin gets within a yard.",
            "success": "Bins topple like skittles. The Committee wades home through yoghurt pots.",
            "mild_success": "The front wheels catch and the advance stops short of your step.",
            "mild_failure": "Two bins go in. Twelve go round.",
            "failure": "The cover won't lift. Your back does something instead.",
            "critical_failure": "You're the one who falls in the gap. The bins roll past, over your hat.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "battle_overrun",
                ],
            },
        },
    ],
}
