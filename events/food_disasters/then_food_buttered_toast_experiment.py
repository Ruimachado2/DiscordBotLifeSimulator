# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_buttered_toast_experiment [food_disasters/after_food_buttered_toast_experiment.py]: present_your_findings on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_buttered_toast_experiment, when "present_your_findings" went badly.

EVENT = {
    "id": "then_food_buttered_toast_experiment",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_buttered_toast_experiment",
        "option": "present_your_findings",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "One Fan",
    "description": "Your **talk at the Breakfast Physics symposium** went wrong in front of everybody. But one quiet person at the back has written to you. 'I saw what happened,' says the letter, 'and I think you're on to something.'",
    "options": [
        {
            "label": "Meet your one fan",
            "description": "Over breakfast, naturally.",
            "critical_success": "They turn out to fund odd research, and write you a cheque on a napkin.",
            "success": "A long, happy breakfast with somebody who truly gets it.",
            "mild_success": "Nice enough company, although they are mostly interested in jam.",
            "mild_failure": "They want to talk about their own theory of porridge.",
            "failure": "You knock the toast rack over while explaining, and so does your confidence.",
            "critical_failure": "It's the crumpet professor in a hat, taking notes.",
            "effects": {"happiness": "+M", "social": "+S", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Redo the experiment properly",
            "description": "A thousand slices, carefully.",
            "critical_success": "The results are beyond doubt. A breakfast journal prints them with your name in bold.",
            "success": "Clean results. You know what you know.",
            "mild_success": "Six hundred slices in, you have a very likely answer.",
            "mild_failure": "The butter runs out halfway.",
            "failure": "The dog next door has been helping itself to the data.",
            "critical_failure": "You slip on a test slice and hurt your pride and your elbow.",
            "effects": {"intelligence": "+L", "stress": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Retire from science",
            "description": "Toast is for eating.",
            "critical_success": "Breakfast has never tasted so good. You feel a great weight lift off your plate.",
            "success": "You eat your toast without watching how it lands.",
            "mild_success": "You retire, but still glance at the floor when you drop one.",
            "mild_failure": "Every slice now falls in a way that begs to be written down.",
            "failure": "Your fan posts you a diagram every morning.",
            "critical_failure": "The church hall sends a bill for the butter stains, just as you were forgetting.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
