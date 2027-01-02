# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   small_whats_their_name [inconveniences/whats_their_name.py]: any option (in 10 to 30 days)
# --- End of story links ---

# What's-Their-Name comes back.

EVENT = {
    "id": "small_wrong_name_wedding",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "after": {
        "event": "small_whats_their_name",
        "in_days": [
            10,
            30,
        ],
    },
    "title": "You Again!",
    "description": "You're at a wedding reception. Guess who's in the next seat. They're thrilled. You have completely forgotten their name.",
    "options": [
        {
            "label": "Peek at the place card",
            "description": "Casually.",
            "critical_failure": "You lean so far you take the tablecloth, the cake and the bride's aunt.",
            "failure": "The card says 'PLUS ONE'.",
            "mild_failure": "The card is in curly writing. It might say Jam.",
            "mild_success": "You read it upside down. Close enough.",
            "success": "Got it. You use their name far too often all evening.",
            "critical_success": "Got it, and it turns out they owe you a favour. They pay up.",
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Confess you've forgotten",
            "description": "Honesty.",
            "critical_failure": "They stand on a chair and tell the whole reception.",
            "failure": "They're very hurt through all three courses.",
            "mild_failure": "They're cold to you at first. They're friendly again by pudding.",
            "mild_success": "They admit they'd forgotten yours too.",
            "success": "You both laugh until the speeches.",
            "critical_success": "A real friendship begins, with name badges.",
            "effects": {
                "stress": "-M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
            "conduct": "honest",
        },
        {
            "label": "Dance away from the problem",
            "description": "They can't ask on the floor.",
            "critical_failure": "You do the splits and need the person whose name you don't know to get you up.",
            "failure": "They follow you, doing the same moves.",
            "mild_failure": "You dance until your feet give out. They've saved your seat.",
            "mild_success": "You avoid them for most of the night.",
            "success": "You're the hit of the dance floor.",
            "critical_success": "A conga forms behind you and carries them away.",
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
