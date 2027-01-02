# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   college_goose_graduate [college/goose_graduate.py]: let_the_goose_have_it (in 6 to 18 days)
# --- End of story links ---

# The Graduation Goose

EVENT = {
    "id": "college_graduation_goose",
    "faction": "geese",
    "stages": ["young_adult", "adult", "senior"],
    # Booked for every student (engine/university.py), never drawn.
    "followup_only": True,
    "conditions": {"flags": ["student"], "experiences": ["-degree"]},
    "sets": {"experiences": ["degree"], "flags": ["-student"]},
    "title": "The Graduation Goose",
    "description": (
        "It's graduation day. You're in a gown and a silly hat, your family "
        "are crying in the third row, and you've just been handed your "
        "degree.\n\n"
        "As you leave the stage, a large and very angry goose snatches the "
        "scroll from your hand and waddles off towards the lake. The whole "
        "hall is watching."
    ),
    "options": [
        {
            "label": "Chase the goose",
            "description": "That's your degree. You earned it.",
            "critical_success": "You catch the goose in a flying leap over the lake. The crowd roars. The goose, impressed, gives back the scroll and a feather.",
            "success": "After a long chase you get your degree back, a bit damp. Everyone cheers.",
            "mild_success": "You get half the scroll back. The goose keeps the other half as a souvenir.",
            "mild_failure": "The goose leads you into the lake. You get the degree back, completely soaked.",
            "failure": "The goose turns round and attacks. Geese always turn round in the end.",
            "critical_failure": "The goose calls for backup. Forty geese answer. Your family watch from the third row.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Lost a fight with a goose at their own graduation",
        },
        {
            "label": "Let the goose have it",
            "description": "It clearly wants it more.",
            "critical_success": "The university gives you a new scroll and the goose an honorary degree. You're both in the photo. It's lovely.",
            "success": "The university prints you a new one. The goose is seen reading yours by the lake.",
            "mild_success": "A replacement degree arrives by post in six weeks. It's spelt your name wrong.",
            "mild_failure": "Your mum is furious. She paid for those photos.",
            "failure": "The university says the goose now officially holds your scroll. You'll have to ask it for references.",
            "critical_failure": "The goose gets the job you were going to apply for. It's very good at it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Make a speech about it",
            "description": "Seize the microphone. This is a moment.",
            "critical_success": "Your speech about 'chasing your goals, and geese' is so moving that everyone online shares it and you're asked to give it at other universities.",
            "success": "The audience laughs and claps. The head of the university wipes away a tear.",
            "mild_success": "Some laughs. Some confused coughing. It's over quickly.",
            "mild_failure": "The microphone squeals so loudly the goose drops the scroll. Then so does everyone else.",
            "failure": "You're dragged off stage by the ushers mid-sentence.",
            "critical_failure": "You lose your nerve and just honk into the microphone. The goose honks back. It's a better speech.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_play",
                                "option": "audition_for_the_lead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your school play voice comes back. The audience laughs and claps, and the head of the university wipes away a tear.",
                    "mild_success": "You speak loudly to the back row, as you were taught. The goose listens and doesn't care.",
                    "failure": "You start saying your lines from the school play and are led off halfway through a long speech.",
                }
            ],
        },
        {
            "label": "Bribe the goose with bread",
            "description": "There's a sandwich in your gown pocket.",
            "critical_success": "The goose swaps the scroll for the sandwich and the two of you become lifelong friends. It visits on your birthday.",
            "success": "A fair trade: one cheese sandwich for one degree.",
            "mild_success": "The goose takes the bread, then thinks about it, then gives you back the scroll. Mostly.",
            "mild_failure": "The goose eats the bread and the scroll.",
            "failure": "Every duck on campus smells the bread at once.",
            "critical_failure": "It was a peanut butter sandwich. The goose is allergic. You're now wanted by the university for goose crimes.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_school_photo_day",
                                "option": "honk_at_the_photographer",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You honk first, as you did on photo day. Word has clearly got round the geese. You trade a sandwich for the degree, with great courtesy.",
                    "mild_success": "It takes the sandwich and poses with you before handing the scroll over.",
                    "failure": "You honk, your accent is rusty and every duck on campus comes to see what you meant.",
                }
            ],
        },
        {
            "label": "Send {friend} round the back",
            "description": "A two-person operation.",
            "critical_success": "{friend} takes the goose from the left while you take it from the right. Scroll recovered, unmarked, to a standing ovation.",
            "success": "{friend} distracts it with an interpretive dance and you get the scroll back.",
            "mild_success": "You get most of the scroll. {friend} gets most of the pecks.",
            "mild_failure": "{friend} hides behind the head of the university.",
            "failure": "The goose takes {friend}'s hat as well.",
            "critical_failure": "The goose chases you both into the lake, in your gowns, in front of your families.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "flags": [
                    "best_friend",
                ],
            },
        },
    ],
}
