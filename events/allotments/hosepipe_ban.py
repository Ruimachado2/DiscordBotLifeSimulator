# The Hosepipe Ban

EVENT = {
    "id": "allot_hosepipe_ban",
    "faction": "council",
    "title": "The Great Hosepipe Ban",
    "description": (
        "You are minding someone's allotment tomatoes, they are wilting and there is a hosepipe ban. "
        "The neighbours are watching, and somewhere a man from the council is crouching in a hedge."
    ),
    "options": [
        {
            "label": "Carry water by hand",
            "description": "Two cans, forty trips.",
            "critical_success": "You save every plot on the row and are hailed as the Water Carrier of the North Path.",
            "success": "The tomatoes live and your arms are magnificent.",
            "mild_success": "You save the tomatoes. The lettuces are a memory.",
            "mild_failure": "Most of the water ends up in your shoes.",
            "failure": "The cans are heavy, the sun is hot and the tomatoes die anyway.",
            "critical_failure": "On trip thirty-nine you fall head first into the water barrel and get stuck there. The man from the council writes down that no hose was involved.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_summer_hosepipe_ban",
                                "option": "water_by_bucket_at_midnight",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "All that midnight bucket work at home pays off. The tomatoes live and your arms are magnificent.",
                }
            ],
            "deadly": "Fell head first into a rainwater barrel during a hosepipe ban",
        },
        {
            "label": "Sneak out the hose at midnight",
            "description": "What the hedge can't see.",
            "critical_success": "A perfect night-time job. Your tomatoes look suspiciously wonderful and no one can prove a thing.",
            "success": "A quick squirt, roll up the hose, and away without being caught.",
            "mild_success": "You water half before a light comes on and you flee.",
            "mild_failure": "The hose kinks, then unkinks into your face.",
            "failure": "The man in the hedge was real. He has a torch and a fine for you.",
            "critical_failure": "The hose gets loose and floods the council man, his hedge and his sandwiches. He sends you the bill.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_summer_hosepipe_ban",
                                "option": "report_the_sprinkler",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You know exactly how sprinklers get reported, so you leave no trace at all.",
                    "failure": "Somebody has reported you, just as you once reported a sprinkler. He has a torch and a fine for you.",
                }
            ],
        },
        {
            "label": "Do a rain dance",
            "description": "There's no rule against it.",
            "critical_success": "It pours for an hour, on the allotments only. You are invited to every plot in town.",
            "success": "A light drizzle arrives and you take all the credit.",
            "mild_success": "One cloud, one drop, on the right plant.",
            "mild_failure": "No rain, but a small crowd and some polite clapping.",
            "failure": "The sun comes out harder, as if to make a point.",
            "critical_failure": "Hail. Only on your plot, and only on the good bits.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
        },
        {
            "label": "Get water from the very big shed",
            "key": "draw_water_from_the_roomy_shed",
            "description": "There was a glass garden room in there.",
            "conditions": {
                "happened": [
                    {
                        "event": "allot_roomy_shed",
                        "option": "explore_the_corridor",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Deep in the shed you find a fountain that no ban has ever heard of. The whole row flourishes.",
            "success": "You carry out two cans from the room with the orange trees. The tomatoes adore it.",
            "mild_success": "The water tastes of oranges. The tomatoes are unsure.",
            "mild_failure": "You cannot find the right door.",
            "failure": "The shed will not let the water leave.",
            "critical_failure": "You come out hours later with empty cans and dead tomatoes.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask your cloud",
            "description": "It does pots.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_jealous_cloud",
                        "option": "give_it_a_job_instead",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Your cloud waters every plot on the row, gently. A ban on hosepipes says nothing about employees.",
            "success": "It drizzles along your tomatoes and nowhere else. The man in the hedge takes notes and finds no offence.",
            "mild_success": "It does the front row only, as is its habit.",
            "mild_failure": "It waters the man in the hedge. He is not sure who to write to.",
            "failure": "It says allotments were not in the job, and hangs there, dry.",
            "critical_failure": "It gets carried away and washes the tomatoes into the next plot.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
