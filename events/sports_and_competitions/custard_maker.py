# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_custard_crossing [sports_and_competitions/custard_crossing.py]: judge_the_custard on mild failure (in 2 to 8 days)
# --- End of story links ---

# The Silent Custard Maker

EVENT = {
    "id": "sport_custard_maker",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "A Jug on the Step",
    "description": "Since you called the custard 'a bit lumpy', the custard maker has not spoken a word to you. This morning there is a jug on your step, under a cloth.",
    "followup_only": True,
    "after": {
        "event": "sport_custard_crossing",
        "option": "judge_the_custard",
        "outcome": "mild_failure",
        "in_days": [2, 8],
    },
    "options": [
        {
            "label": "Taste it and be honest",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_crocodile_recalls",
                                "option": "hear_both_sides",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've judged custard before, for a crocodile. You say it is as smooth as silk, and get a nod from behind the wheelie bin.",
                    "failure": "Settling a crocodile's custard claim was easier. You spill this one down your front.",
                },
            ],
            "description": "Spoon at the ready.",
            "critical_success": "It is perfect. You say so, and the custard maker steps out of the hedge in tears and embraces you.",
            "success": "Smooth as silk. You say so, and get a nod from behind the wheelie bin.",
            "mild_success": "Very nearly smooth. You say 'much better' and are very nearly forgiven.",
            "mild_failure": "One lump. You mention it. The jug is taken back.",
            "failure": "You spill it down your front before you can decide what you think.",
            "critical_failure": "It has set solid. So has your spoon, in it, and so has the silence.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Lie beautifully",
            "conduct": "shifty",
            "description": "Lumps? What lumps?",
            "critical_success": "Your praise is so fine that it is printed on the tins.",
            "success": "The custard maker forgives everything and brings a second jug.",
            "mild_success": "A small smile. You are partly forgiven, but still being watched.",
            "mild_failure": "You say far too much and the custard maker narrows their eyes.",
            "failure": "You praise the skin, but the skin was a mistake.",
            "critical_failure": "You are made to finish the whole jug to prove it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Leave it on the step",
            "description": "Say nothing back.",
            "critical_success": "A goose takes the jug, returns it washed and leaves five stars.",
            "success": "It's gone by evening. Somehow everyone is happy.",
            "mild_success": "It stays there a few days, being looked at.",
            "mild_failure": "A second jug appears beside it.",
            "failure": "You tread in it on the way out.",
            "critical_failure": "The jugs now line the path to the road.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"geese": "+1"}},
        },
    ],
}
