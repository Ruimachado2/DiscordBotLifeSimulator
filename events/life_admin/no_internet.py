# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   life_offline_week [life_admin/offline_week.py]: any option (next day)
# --- End of story links ---

# Part one: the connection goes.

EVENT = {
    "id": "life_no_internet",
    "followup": {
        "event": "life_offline_week",
        "in_days": 1,
    },
    "weight": 0.8,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Little Light Is Red",
    "description": "The internet is gone. The box has one red light. You've turned it off and on until the switch came off.",
    "options": [
        {
            "label": "Phone the company",
            "description": "On what's left of your signal.",
            "critical_success": "Fixed, with a month free by way of apology.",
            "success": "Fixed from their end while you watch.",
            "mild_success": "An engineer comes, eventually.",
            "mild_failure": "An engineer is booked 'between Monday and summer'.",
            "failure": "You're told to turn it off and on. You weep.",
            "critical_failure": "They cancel your account by mistake and charge you for leaving.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Open the box up",
            "description": "How complicated can it be?",
            "critical_success": "It's now the fastest connection on the street.",
            "success": "A loose wire. Done.",
            "mild_success": "It works if the box is upside down.",
            "mild_failure": "The light turns orange. Is that better?",
            "failure": "Several wires, no clues.",
            "critical_failure": "A shower of sparks. It's now two boxes, and you pay for both.",
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Use the neighbour's",
            "description": "They won't mind.",
            "critical_success": "They share it and invite you to dinner.",
            "success": "They're happy to share, and you have a lovely chat.",
            "mild_success": "They share it, in return for feeding their cat.",
            "mild_failure": "It only reaches from the wheelie bins.",
            "failure": "The password isn't any of their pets.",
            "critical_failure": "The network is called 'WE CAN SEE YOU'. They can.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
                "success": {
                    "neighbours": "+1",
                },
            },
        },
    ],
}
