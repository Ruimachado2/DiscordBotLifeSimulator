# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_brendas_noodle [swimming_baths/brendas_noodle.py]: teach_it_exactly_her_way on a win (in 3 to 12 days)
# --- End of story links ---

# Forty Chads in the Shallow End

EVENT = {
    "id": "gym_chads_aqua_day",
    "stages": ["adult", "senior"],
    "once": True,
    "title": "The Chads Have Heard About Brenda",
    "description": "Winston has been told that you took Brenda's aqua aerobics class. He is standing in the shallow end with every chad there is, each holding a very small pool noodle.",
    "followup_only": True,
    "after": {
        "event": "swim_brendas_noodle",
        "option": "teach_it_exactly_her_way",
        "outcome": "win",
        "in_days": [3, 12],
    },
    "conditions": {"flags": ["item_gym"]},
    "options": [
        {
            "label": "Put them through it",
            "description": "Nobody gets to leave.",
            "critical_success": "They weep at the Jolly Frog, lift you out of the pool on their shoulders and name the noodle.",
            "success": "A magnificent hour with very big waves. Bernadette says she felt something.",
            "mild_success": "They do it, but so enthusiastically that the pool loses a third of its water.",
            "mild_failure": "They sink. Muscle does that.",
            "failure": "The waves they make wash you into the flip-flops.",
            "critical_failure": "Every chad hugs you at once, in the deep end.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"rep": {"gym_chads": "+2"}},
        },
        {
            "label": "Let Bernadette lead",
            "description": "Seventy-one and ready.",
            "critical_success": "Two great powers meet. Bernadette is magnificent and gives you all the credit.",
            "success": "You float at the back while she terrifies them, lovingly.",
            "mild_success": "Fine, until she and the noodle have a disagreement.",
            "mild_failure": "She snaps the noodle with her elbow. It was Brenda's.",
            "failure": "She makes you demonstrate everything.",
            "critical_failure": "Brenda hears that something has happened to her noodle again. There are two phone calls.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Cancel for chlorine reasons",
            "description": "Think of the pool.",
            "critical_success": "They understand completely and bring flapjacks to console you.",
            "success": "They do squats in the foyer instead and go home happy.",
            "mild_success": "Their lips tremble, but they cope.",
            "mild_failure": "They wait in the water anyway.",
            "failure": "They're gently disappointed, all of them, dripping.",
            "critical_failure": "Winston cries into a towel until the pool closes.",
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"rep": {"gym_chads": "-1"}},
        },
    ],
}
