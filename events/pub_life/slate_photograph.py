# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_old_slate [pub_life/old_slate.py]: ask_who_you_were_with on a win (in 3 to 10 days)
# --- End of story links ---

# Behind the Frame

EVENT = {
    "id": "pub_slate_photograph",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Behind the Frame",
    "description": "The landlord has taken down an old photograph to dust it, and found a second one behind. It's the port and lemon night. There is somebody next to you with their face turned away.",
    "after": {
        "event": "pub_old_slate",
        "option": "ask_who_you_were_with",
        "outcome": "win",
        "in_days": [
            3,
            10,
        ],
    },
    "options": [
        {
            "label": "Study it closely",
            "description": "Look at the shoes.",
            "critical_success": "You never learn who it is, but you find a folded note tucked in the frame, and it's the folding kind.",
            "success": "You recognise the night, or think you do. It feels warm.",
            "mild_success": "You make out half an elbow.",
            "mild_failure": "The more you look the less you know.",
            "failure": "You're sure the figure has moved.",
            "critical_failure": "Your own face has turned away too.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Ask round the bar",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_county_darts",
                                "option": "play_your_own_game",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "Nobody refuses a county cup winner. A fine evening of theories, none of them dull.",
                    "failure": "Someone says they know, but only wants to talk about your winning dart, then leaves for Canada.",
                },
            ],
            "description": "Somebody must remember.",
            "critical_success": "Every regular has a different story and each one buys you a drink to tell it.",
            "success": "A fine evening of theories, none of them dull.",
            "mild_success": "Two stories, both unlikely.",
            "mild_failure": "They all suddenly need the toilet.",
            "failure": "Someone says they know, then leaves for Canada.",
            "critical_failure": "The pub decides it was them, all of them, and fall out about it.",
            "effects": {
                "social": "+L",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Put it back",
            "description": "Some things keep.",
            "critical_success": "As the frame clicks shut a port and lemon appears at your elbow, already paid for.",
            "success": "The landlord nods. Quite right.",
            "mild_success": "It goes back slightly crooked.",
            "mild_failure": "The glass cracks as you hang it.",
            "failure": "It falls off again every time you come in.",
            "critical_failure": "You put it back, go home, and find it on your mantelpiece.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
