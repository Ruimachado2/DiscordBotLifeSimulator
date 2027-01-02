# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_sofa_cushion_abyss [money_madness/after_money_sofa_cushion_abyss.py]: leave_it_a_peace_offering on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_sofa_cushion_abyss, when "leave_it_a_peace_offering" went badly.

EVENT = {
    "id": "then_money_sofa_cushion_abyss",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_sofa_cushion_abyss",
        "option": "leave_it_a_peace_offering",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "War with the Sofa",
    "description": "Your peace offering to the sofa went badly: it took what it was given and wanted more. Today **it is jingling louder than ever**.",
    "options": [
        {
            "label": "Hire a sofa repairer",
            "key": "hire_an_upholsterer",
            "description": "Professional help",
            "critical_success": "She unpicks one seam and out pours everything it ever took, and then some.",
            "success": "She stitches it shut with a firm hand. Silence.",
            "mild_success": "She finds your things and leaves the jingle.",
            "mild_failure": "She goes in up to her elbow and charges extra.",
            "failure": "The sofa takes her scissors.",
            "critical_failure": "The sofa takes her purse too, and you pay for both.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Sit on the floor",
            "description": "Wait until it gets hungry",
            "critical_success": "After a week it pushes all your coins out on to the rug as a surrender.",
            "success": "It gets bored and goes quiet.",
            "mild_success": "Your back aches, but your pockets are safe.",
            "mild_failure": "It edges closer while you aren't looking.",
            "failure": "It takes the rug.",
            "critical_failure": "You give in, sit down and lose your loose change, socks and dignity.",
            "effects": {"health": "+XS", "stress": "-S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sing it to sleep",
            "description": "Softly, softly",
            "critical_success": "It snores gently, a cushion flops open and there lies a heap of coins, yours for the taking.",
            "success": "It drops off, and you sit in peace.",
            "mild_success": "It half sleeps, with one eye on your pocket. It has no eyes.",
            "mild_failure": "It jingles along, off the beat.",
            "failure": "It wants another verse, every hour.",
            "critical_failure": "It wakes with a roar of springs and swallows your shoe.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
