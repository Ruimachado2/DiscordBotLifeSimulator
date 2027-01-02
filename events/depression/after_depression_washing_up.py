# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   depression_washing_up [depression/washing_up_mountain.py]: paper_plates_for_a_week on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows depression_washing_up, when "paper_plates_for_a_week" went badly.

EVENT = {
    "id": "after_depression_washing_up",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "depression_washing_up",
        "option": "paper_plates_for_a_week",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["depressed"]},
    "title": "The Mountain Sends a Messenger",
    "description": "The **paper plates didn't save you** from the washing-up mountain. This morning a single teaspoon is sitting on your pillow, bright and clean on one side, as if it has come to make a deal.",
    "options": [
        {
            "label": "Wash the teaspoon",
            "description": "Just the one. That's the deal.",
            "critical_success": "You wash the spoon, then a mug, then somehow the lot, humming. The sink gleams.",
            "success": "One spoon leads to a few plates. That feels like something.",
            "mild_success": "You wash the spoon. It counts.",
            "mild_failure": "You wash it and drop it straight back in.",
            "failure": "The tap is cold and so is your enthusiasm.",
            "critical_failure": "The plug hole takes the spoon and keeps it.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask a neighbour for help",
            "description": "Show someone the mountain.",
            "critical_success": "They arrive with rubber gloves and a casserole, and you laugh for the first time in a while.",
            "success": "They wash while you dry. It's done before the kettle's boiled twice.",
            "mild_success": "They do half and tell you about their hip.",
            "mild_failure": "You can't quite bring yourself to open the door.",
            "failure": "They're kind, but their sigh at the sight of it is very loud.",
            "critical_failure": "They faint, gently, onto your recycling.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Leave the spoon waiting",
            "key": "leave_the_envoy_waiting",
            "description": "Talk about it later.",
            "critical_success": "You roll over, sleep well and wake with the energy to begin.",
            "success": "You give yourself the morning off, and that's allowed.",
            "mild_success": "You ignore it until lunch, then put it on the side.",
            "mild_failure": "You lie there thinking about spoons.",
            "failure": "A fork joins it by teatime.",
            "critical_failure": "You roll onto it in the night.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-XS", "stress": "+XS"},
        },
    ],
}
