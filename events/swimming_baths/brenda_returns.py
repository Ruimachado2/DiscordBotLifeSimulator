# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_brendas_noodle [swimming_baths/brendas_noodle.py]: teach_it_exactly_her_way on a win (in 3 to 9 days)
# May book:
#   swim_brendas_pupil [swimming_baths/swim_brendas_pupil.py]: challenge_her_for_it on a win (in 4 to 10 days)
# --- End of story links ---

# Follows teaching Brenda's class exactly her way.

EVENT = {
    "id": "swim_brenda_returns",
    "stages": ["adult", "senior"],
    "title": "Brenda Is Back",
    "description": "Brenda's hip has been seen to. She has also seen to it that she heard exactly how you ran her class. She's waiting poolside, holding out one hand for the noodle.",
    "after": {
        "event": "swim_brendas_noodle",
        "option": "teach_it_exactly_her_way",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Hand it back with a bow",
            "description": "Long may she reign.",
            "critical_success": "She knights you with it and names you deputy for life, with free coffee.",
            "success": "She takes it with a nod that you will treasure.",
            "mild_success": "She takes it and checks it for damage.",
            "mild_failure": "She says it has gone soft.",
            "failure": "She makes you do the whole class as a penalty.",
            "critical_failure": "You bow too far and take you both into the deep end.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Challenge her for it",
            "description": "One song. Winner keeps the noodle.",
            "critical_success": "You outkick a brand new hip. Brenda is so proud she cries, and tells everyone she taught you.",
            "success": "A close thing. She lets you keep Tuesdays.",
            "mild_success": "A draw. You'll share.",
            "mild_failure": "She wins, barely looking.",
            "failure": "She wins and has a chat at the same time.",
            "critical_failure": "You pull something while she does her nails.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Suggest she takes it easy",
            "description": "With that hip.",
            "critical_success": "She thinks it over, agrees, and you spend a lovely morning in the cafe hearing about 1971.",
            "success": "She allows you one more week.",
            "mild_success": "She sits down, loudly.",
            "mild_failure": "She says her hip is younger than you are.",
            "failure": "You're made to tow her deckchair about.",
            "critical_failure": "She has the whole class vote on you. It is not close.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
