# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_reaction_face [internet_fame/after_net_reaction_face.py]: give_them_your_wisdom on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_reaction_face, when "give_them_your_wisdom" went well.

EVENT = {
    "id": "then_net_reaction_face",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_reaction_face",
        "option": "give_them_your_wisdom",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Face Support Group",
    "description": "Your advice did the new reaction face some good. They've passed your name on, and there is now **a small queue of famous faces** on your step.",
    "options": [
        {
            "label": "Run a support group",
            "description": "Biscuits and a circle of chairs",
            "critical_success": "Every one of them leaves cured of worry, and together they collect a very generous sum of money for you.",
            "success": "A warm evening. You're good at this.",
            "mild_success": "It helps most of them.",
            "mild_failure": "They compare faces all night.",
            "failure": "One of them films the circle.",
            "critical_failure": "The whole group gets turned into one reaction picture, with you in the middle.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Write them a leaflet",
            "description": "One page, then goodbye",
            "critical_success": "Your leaflet is so wise that a print shop asks to stock it and pays you for the rights.",
            "success": "They each take a copy and go home happy.",
            "mild_success": "It's useful, apart from the typo.",
            "mild_failure": "They ask you to read it aloud.",
            "failure": "The printer chews the whole stack and then gives up.",
            "critical_failure": "Your leaflet goes online with your old face on the front.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Shut the door gently",
            "description": "You've done your share",
            "critical_success": "They take the hint beautifully and help each other instead. You get a quiet, delicious evening.",
            "success": "Peace at last.",
            "mild_success": "They go, a little sadly.",
            "mild_failure": "They talk through the letterbox.",
            "failure": "They say fame has changed you.",
            "critical_failure": "They pull the face at your door, all together, and it goes everywhere.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20, "social": "-S"},
        },
    ],
}
