# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_fringe_emergency [hairdressers/fringe_emergency.py]: cut_it_yourself (in 2 days)
# --- End of story links ---

# Hat Weather

EVENT = {
    "id": "hair_hat_weather",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "hair_fringe_emergency",
        "option": "cut_it_yourself",
        "outcome": "any",
        "in_days": 2,
    },
    "title": "Hat Weather",
    "description": "It has been a little while since The Fringe Incident, and the thing you cut yourself is growing back at several different speeds.",
    "options": [
        {
            "label": "Wear a hat",
            "description": "Indoors, outdoors, in the bath.",
            "critical_success": "The hat is magnificent. A passing photographer calls it the look of the season.",
            "success": "The hat does its job until your hair catches up.",
            "mild_success": "The hat helps, although a tuft escapes at the back like a flag.",
            "mild_failure": "You're asked to remove it in a place that's very firm about hats.",
            "failure": "The wind takes the hat and displays your work to a whole bus stop.",
            "critical_failure": "A goose takes the hat. It looks far better on the goose, and you both know it.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Show it off",
            "description": "Call it a style. Give it a name.",
            "critical_success": "You call it 'The Staircase'. Barbers across town are asked for it by name.",
            "success": "You say it's meant to look like that with such calm that people believe you.",
            "mild_success": "A few believe it. The rest are too polite to say.",
            "mild_failure": "Someone asks if you're all right at home.",
            "failure": "The name you gave it catches on, and so does the pointing.",
            "critical_failure": "The local paper prints a photo under the words 'Can You Help This Resident?'",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": -20},
            "difficulty": "hard",
        },
        {
            "label": "Get it rescued",
            "description": "Beg a barber for help.",
            "critical_success": "The barber weeps, rolls up their sleeves and creates a masterpiece from the wreckage.",
            "success": "They even it out, and only make annoyed noises eleven times.",
            "mild_success": "It's even now, mainly because there's very little left.",
            "mild_failure": "The barber asks who did this and makes you say it out loud.",
            "failure": "The barber calls colleagues over to look. They take turns.",
            "critical_failure": "The barber says there's nothing they can do, and offers a moment's silence.",
            "effects": {"money": "-XS", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_sign_writer",
                                "option": "ask_for_payment_in_haircuts",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The barber remembers your joke fondly. They even it out, and only make annoyed noises eleven times.",
                    "failure": "The barber says this goes well beyond anything a pun can cover, and calls colleagues over to look.",
                },
            ],
        },
    ],
}
