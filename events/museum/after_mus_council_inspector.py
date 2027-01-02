# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_council_inspector [museum/council_inspector.py]: stall_with_tea on a win (in 2 to 8 days)
# --- End of story links ---

# Follows mus_council_inspector, when "stall_with_tea" went well.

EVENT = {
    "id": "after_mus_council_inspector",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mus_council_inspector",
        "option": "stall_with_tea",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "He's Back for More",
    "description": "Your tea made the man from the council work very slowly, and he has been thinking about it ever since. Now he is at your door after work, holding his own cup and **hoping there's tea in the pot**.",
    "options": [
        {
            "label": "Put the kettle on",
            "description": "He's a sad man with a clipboard",
            "critical_success": "He tells you that nobody has ever made him welcome, and quietly loses three old fines that had your name near them.",
            "success": "A nice chat. He goes home cheered.",
            "mild_success": "He stays a bit long, but he's pleasant.",
            "mild_failure": "He talks about the letters on labels until dark.",
            "failure": "He finds your house number is the wrong size.",
            "critical_failure": "He accidentally starts an audit of your teapot.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Ask for something in return",
            "description": "Tea isn't free",
            "critical_success": "He gets you a resident's parking space, a free bin and a grant you didn't know about.",
            "success": "He sorts out your bin collection on the spot.",
            "mild_success": "He gives you a council pencil.",
            "mild_failure": "He says that would be improper, and drinks faster.",
            "failure": "He writes a note about 'gifts to change his mind'.",
            "critical_failure": "He fines you for trying to bribe an officer with ginger cake.",
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
        },
        {
            "label": "Teach him to brew his own",
            "description": "Then he need never come back",
            "critical_success": "He masters it, weeps and leaves you a fine tin of leaf tea.",
            "success": "He goes away a competent man.",
            "mild_success": "He gets the gist, apart from the water.",
            "mild_failure": "He wants three copies of the instructions.",
            "failure": "He puts the kettle on the cooker. It was electric.",
            "critical_failure": "He floods the kitchen and files a report blaming your tap.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
