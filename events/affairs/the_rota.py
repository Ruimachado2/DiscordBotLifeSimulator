# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   affair_rota_anniversary [affairs/rota_anniversary.py]: make_a_colour_coded_calendar on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Rota: two or more lovers start comparing notes

EVENT = {
    "id": "affair_the_rota",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"lovers": {"min": 2}},
    "title": "The Rota",
    "description": (
        "Your lovers have found out about each other. They're not angry, "
        "exactly. They've just made a group chat, and the group chat has "
        "questions.\n\n"
        "Mainly: why does {lover} always get Saturdays?"
    ),
    "options": [
        {
            "label": "Make a colour-coded calendar",
            "description": "Shared, fair, laminated.",
            "critical_success": "The calendar is a masterpiece. Everyone gets a colour, a fair share and a birthday reminder. The group chat sends you a trophy emoji.",
            "success": "The calendar works. Everyone grumbles, then admits it's fair.",
            "mild_success": "The calendar mostly works, apart from a fight over who gets the colour purple.",
            "mild_failure": "The calendar crashes and double-books everyone. {lover} leaves the group chat, and your life.",
            "failure": "Nobody likes their colour. {lover} decides it isn't worth it and ends things.",
            "critical_failure": "You share the wrong calendar: your work one. Everyone sees 'dentist' written seven times. {lover} leaves in disgust. You are mortified.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You share the wrong calendar: your private one. Everyone sees 'dentist' written seven times. {lover} leaves in disgust. You are mortified.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-M"},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "A grand gesture for everyone",
            "description": "Flowers for all. Expensive flowers.",
            "critical_success": "You hire a string quartet and turn up at each of their doors in one magical evening. The group chat is now just heart emojis.",
            "success": "Flowers and handwritten notes for everyone. The group chat calms right down.",
            "mild_success": "The flowers land well, apart from one bunch that went to the wrong address. Mostly calm.",
            "mild_failure": "You mix up the notes. {lover} reads a poem meant for someone else and leaves.",
            "failure": "The flowers are all the same. Everyone notices. {lover} leaves, saying they feel like just one of many.",
            "critical_failure": "The florist sends all the bouquets to one address with all the cards. {lover} leaves and the group chat is renamed 'never again'. You are mortified.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "affair_harem_holiday",
                                "option": "one_big_villa_for_everyone",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Flowers, handwritten notes and a framed photo each from the holiday. The group chat calms right down.",
                    "mild_success": "The notes help, though somebody brings up the sun loungers.",
                    "failure": "The flowers are all the same, and after that holiday everyone's counting. {lover} leaves, saying they feel like just one of many.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "-M"},
            "failure_effects": {"happiness": -20},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Invite one more",
            "description": "If it's chaos already, why not more chaos?",
            "critical_success": "Your new lover turns out to be brilliant at scheduling. They join, take over the rota and everyone is happier than ever.",
            "success": "Against all odds, the group chat welcomes a new member. Your diary weeps.",
            "mild_success": "A new lover joins, on probation, and is given Mondays, which nobody wanted.",
            "mild_failure": "The group chat votes no. {lover} is so annoyed you asked that they leave.",
            "failure": "The newcomer reads the group chat and runs. {lover} leaves too, in protest.",
            "critical_failure": "The newcomer turns out to be {lover}'s ex. A terrible evening follows, and {lover} leaves.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M", "stress": 15},
            "sets": {"lovers": "+1"},
            "failure_sets": {"lovers": "-1"},
        },
        {
            "label": "Let one of them go",
            "description": "Fewer people to keep happy.",
            "critical_success": "You and {lover} part as friends, and they even get on with the others. Things are calmer already.",
            "success": "You let {lover} go, kindly. Everyone else gets an extra evening.",
            "mild_success": "You let {lover} go. It stings, but the rota is simpler.",
            "mild_failure": "{lover} goes, but not quietly. The group chat takes sides.",
            "failure": "{lover} goes, after telling the group chat everything you've ever said about them.",
            "critical_failure": "{lover} goes, and takes your bike, your telly and your pride.",
            "difficulty": "easy",
            "money_lost": {"critical_failure": -200},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "sets": {"lovers": "-1"},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_effects": {"happiness": -25},
        },
    ],
}
