# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_secret_admirer [affairs/secret_admirer.py]: bin_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows affair_secret_admirer, when "bin_it" went badly.

EVENT = {
    "id": "after_affair_secret_admirer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "affair_secret_admirer",
        "option": "bin_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Admirer at the Duck Pond",
    "description": "You threw away the note about your lovely elbows, but that was far from the end of it. Today a duck delivers a message: **'Six o'clock. Last chance. Bring the elbows.'**",
    "options": [
        {
            "label": "Go and say no",
            "description": "Kindly, clearly, in long sleeves.",
            "critical_success": "You're so kind about it that the admirer cheers up, takes up poetry about knees and never bothers you again.",
            "success": "You say a clear no by the pond. They nod, sadly, and that's the end of it.",
            "mild_success": "They accept it, but ask to see an elbow one last time.",
            "mild_failure": "They didn't hear you over the ducks and you have to say it all again.",
            "failure": "They cry so much that you're there until eight, patting them with a long sleeve.",
            "critical_failure": "Half the town is feeding the ducks. By morning it's all round the street.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Send a stand-in",
            "description": "A shop dummy, two elbows.",
            "critical_success": "The admirer falls head over heels for the dummy and they are very happy together.",
            "success": "From a distance it fools them completely, and they go home content.",
            "mild_success": "It fools them until the head falls off, by which time they've lost interest.",
            "mild_failure": "They see through it and leave a note about your manners.",
            "failure": "The dummy goes in the pond and you have to wade in after it.",
            "critical_failure": "They take the dummy home and accuse you of kidnapping when you ask for it back.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
        },
        {
            "label": "Tell Inspector Dimmock",
            "description": "Surely elbows are a matter for the police.",
            "critical_success": "He solves it in one afternoon, mostly by accident, and there are no more notes.",
            "success": "He takes it very seriously and stands by the pond until the admirer gives up.",
            "mild_success": "He examines your elbows at length, then agrees to keep an eye out.",
            "mild_failure": "He wants a full statement, with diagrams.",
            "failure": "He arrests the duck.",
            "critical_failure": "He reads the note aloud at the station, then to the local paper.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
