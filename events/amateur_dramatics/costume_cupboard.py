# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_hall_curtains [amateur_dramatics/hall_curtains.py]: sew_your_own on high failure (in 3 to 9 days)
# --- End of story links ---

# The Costume Cupboard

EVENT = {
    "id": "play_costume_cupboard",
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Costume Cupboard",
    "description": "You're sent to find a Victorian frock coat. The cupboard is much deeper than the building it's in.",
    "options": [
        {
            "label": "Go all the way in",
            "description": "Past the togas.",
            "critical_success": "At the very back hangs a coat that fits you perfectly, with money in the pocket and your initials in the lining.",
            "success": "You emerge with a magnificent coat and only a small amount of moth.",
            "mild_success": "You find a coat. It has one sleeve.",
            "mild_failure": "You come out three hours later with a bee costume.",
            "failure": "You're lost among the pirate trousers until someone calls your name.",
            "critical_failure": "You come out a week's rehearsals later, dressed as a lobster, and can't get it off for days.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_lost_property",
                                "option": "go_in_deep",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've been in a deeper cupboard than this. You emerge with a magnificent coat and no trouble from the socks.",
                    "failure": "You trusted your school lost property skills. You're lost among the pirate trousers.",
                }
            ],
        },
        {
            "label": "Take whatever's nearest",
            "description": "A coat is a coat.",
            "critical_success": "It's the coat of a great actor long gone, and you play far above yourself in it.",
            "success": "It'll do nicely.",
            "mild_success": "It's a dressing gown, worn with confidence.",
            "mild_failure": "It's itchy beyond reason.",
            "failure": "It's still got a wasp in.",
            "critical_failure": "It splits up the back in the middle of the proposal scene.",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "difficulty": "easy",
        },
        {
            "label": "Sew your own",
            "description": "Curtains have served before.",
            "critical_success": "A costume designer from a proper theatre asks for your number.",
            "success": "It looks a treat and only slightly like curtains.",
            "mild_success": "It looks like curtains, on purpose.",
            "mild_failure": "You sew the sleeve shut.",
            "failure": "They were the hall's only curtains, and they'd like new ones.",
            "critical_failure": "You sew the coat to your own jumper and the curtains to both.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
    ],
}
