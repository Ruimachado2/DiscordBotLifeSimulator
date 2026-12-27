# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wed_honeymoon_postcard [weddings/honeymoon_postcard.py]: any option except organise_a_human_tunnel on a win (in 5 to 10 days)
# --- End of story links ---

# No Getaway Car

EVENT = {
    "id": "wed_getaway",
    "stages": ["young_adult", "adult", "senior"],
    "title": "No Getaway Car",
    "description": "The couple are waving goodbye from the steps with nothing to leave in. The hired carriage has not turned up, and everyone is looking round for a volunteer.",
    "options": [
        {
            "label": "Drive them yourself",
            "description": "Tin cans and all.",
            "critical_success": "You sweep them away in style, horn playing. They press a fat envelope on you.",
            "success": "A smooth, stately exit with cans clattering behind.",
            "mild_success": "You stall twice, but they get there.",
            "mild_failure": "You take them to the wrong hotel first.",
            "failure": "A tin can gets caught in the wheel and you all walk the rest.",
            "critical_failure": "You reverse into the chocolate fountain, and your bumper is the least of it.",
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "checks": {"intelligence": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_honeymoon_postcard",
                                "option": "meet_them_in_style",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You're known for a good welcome, so they expect a good send-off. A smooth, "
                    "stately exit with cans clattering behind.",
                }
            ],
        },
        {
            "label": "Push them in a wheelbarrow",
            "description": "Ribbons make it formal.",
            "critical_success": "They say it's the best part of the whole day. The town agrees.",
            "success": "A bumpy, giggling, perfect send-off.",
            "mild_success": "You make it to the end of the road before your arms give out.",
            "mild_failure": "The wheel squeaks so loudly nobody can say goodbye.",
            "failure": "You tip them into a hedge.",
            "critical_failure": "You lose control on the hill. They're found, eventually, in the duck pond.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_honeymoon_postcard",
                                "option": "meet_them_in_style",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've ribbons left over from that welcome at the station. A bumpy, "
                    "giggling, perfect send-off.",
                    "failure": "You've reused the ribbons from the station welcome. One winds round the "
                    "wheel and you tip them into a hedge.",
                }
            ],
        },
        {
            "label": "Organise a human tunnel",
            "description": "Make walking look deliberate.",
            "critical_success": "The tunnel stretches all the way to their door. People come out of houses to join it.",
            "success": "They run through it beaming. Problem solved.",
            "mild_success": "The tunnel is short, but heartfelt.",
            "mild_failure": "Half the guests have gone home already.",
            "failure": "The tunnel collapses on the bride.",
            "critical_failure": "The tunnel becomes a conga and takes the couple the wrong way for miles.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "neighbours": {
                                "min": 4,
                            },
                        },
                    },
                    "success": "Half the road turns out because it's you asking. The couple run through it beaming.",
                },
            ],
        },
    ],
}
