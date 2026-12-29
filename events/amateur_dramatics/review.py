# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_third_letter [amateur_dramatics/third_letter.py]: write_a_reply on high failure (in 4 to 10 days)
# --- End of story links ---

# The Review in the Gazette

EVENT = {
    "id": "play_review",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Review in the Gazette",
    "description": "The local paper's theatre critic, who also does pet obituaries and tyre adverts, had no plays to go to this week, so he has reviewed you. The headline is just your name and a question mark.",
    "options": [
        {
            "label": "Read it aloud",
            "description": "Face it with friends.",
            "critical_success": "It's a rave. The question mark was because he couldn't believe talent like this lived here.",
            "success": "Mostly kind. You're 'vigorous'.",
            "mild_success": "He liked your shoes very much.",
            "mild_failure": "He compares you to a damp sofa.",
            "failure": "He compares you unfavourably to the furniture, at length.",
            "critical_failure": "It's so savage that it goes round the whole town and people quote it at you in the chip shop.",
            "effects": {
                "happiness": "+M",
            },
            "difficulty": "hard",
            "failure_effects": {
                "happiness": "-M",
            },
            "critical_failure_sets": {
                "flags": [
                    "mood_heartbroken",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_third_letter",
                                "option": "invite_him_to_tea",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Mostly kind, since the scones. You're 'vigorous'.",
                    "failure": "Scones or no scones, he compares you unfavourably to the furniture, at length.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_opening_night",
                                "option": "play_it_as_rehearsed",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "Mostly kind. He mentions opening night twice and calls you 'vigorous'.",
                    "failure": "He says it's all been downhill since opening night, at length.",
                },
            ],
        },
        {
            "label": "Write a reply",
            "description": "Sharp, but dignified.",
            "critical_success": "Your reply is so witty the paper pays you to write his column for a week.",
            "success": "He prints an apology, small, beside a tyre advert.",
            "mild_success": "They print half of it.",
            "mild_failure": "They print it with all your spelling left in.",
            "failure": "He replies to your reply. This could go on for years.",
            "critical_failure": "You send it to the pet obituaries by mistake. A spaniel's family is very hurt.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Line the bin with it",
            "description": "Critics are for other people.",
            "critical_success": "You never read a word and are serenely happy while everyone else frets for you.",
            "success": "Out of sight, out of mind.",
            "mild_success": "You fish it out once, for a look.",
            "mild_failure": "Everyone assumes you've read it and keeps saying sorry.",
            "failure": "The neighbours have framed it.",
            "critical_failure": "The bin lorry spills and your review blows against every window on the street.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
