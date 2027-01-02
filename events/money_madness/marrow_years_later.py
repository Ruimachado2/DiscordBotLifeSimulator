# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_senior_marrow_questions [money_madness/after_senior_marrow_questions.py]: blame_the_geese on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Old age, and the marrow that got away with you.

EVENT = {
    "id": "senior_marrow_questions",
    "stages": ["senior"],
    "title": "Young People and Their Questions",
    "description": "A young reporter from the church newsletter is writing about the great marrow theft, which was never solved. She has been told you might remember it.\n\nYou remember it very well. It is why you are still so careful when you get up near vegetables.",
    "conditions": {"flags": ["heist_pulled_off"]},
    "weight": 2,
    "once": True,
    "options": [
        {
            "label": "Tell her everything",
            "description": "It has been long enough.",
            "critical_success": "She prints every word. The town decides it is the best thing that ever happened here, and people buy you drinks for a month.",
            "success": "She is enthralled, and writes it up as 'a local legend'. You are delighted to be one.",
            "mild_success": "She writes it up, smaller than you hoped.",
            "mild_failure": "She thinks you're muddled and writes about your cardigan instead.",
            "failure": "Lord Throgmorton's family read it and send you a very unfriendly card.",
            "critical_failure": "She prints it beside your address. People come to look at your vegetable patch.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Blame the geese",
            "conduct": "shifty",
            "description": "The geese can cope with it.",
            "critical_success": "It is so convincing that the case is closed, and the geese, flattered, do not object.",
            "success": "She believes you entirely. It makes the front page.",
            "mild_success": "She half believes you.",
            "mild_failure": "She asks a goose. The goose looks at you.",
            "failure": "The geese write a letter to the editor.",
            "critical_failure": "The geese arrive during the interview.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "mild_failure": {"geese": "-1"},
                "critical_success": {"geese": "+1"},
            },
        },
        {
            "label": "Say you never cared for marrows",
            "description": "With a perfectly straight face.",
            "critical_success": "You are so boring about it that she falls asleep, and your secret stays safe for another lifetime.",
            "success": "She gives up and asks about food shortages in the old days, which you did not cause either.",
            "mild_success": "She looks at your marrow-shaped doorstop, then lets it go.",
            "mild_failure": "You say 'courgette' far too quickly.",
            "failure": "She notices the photo on your mantelpiece.",
            "critical_failure": "You start to deny it and end up drawing her a map of the building.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
