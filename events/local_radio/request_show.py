# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_radio_request_show [local_radio/after_radio_request_show.py]: dance_to_it_in_the_kitchen on a win (in 2 to 8 days)
# --- End of story links ---

# The Dedication

EVENT = {
    "id": "radio_request_show",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Dedication",
    "description": "Somebody has requested a song for you on the Sunday request show. 'They know what they did,' says the note.",
    "options": [
        {
            "label": "Ring in and ask who",
            "description": "You must know.",
            "critical_success": "It's an old lady you once helped with a gate. She's left you a little something at the station.",
            "success": "A secret admirer of your recycling. Charming.",
            "mild_success": "It was meant for somebody with a similar name, you think.",
            "mild_failure": "The host won't say and giggles.",
            "failure": "They read the rest of the note, which is long.",
            "critical_failure": "Every listener now rings with their theory of what you did.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
        {
            "label": "Request a song back",
            "description": "One with a message in it.",
            "critical_success": "Your reply is so clever that the whole town takes your side.",
            "success": "A perfect choice. Nothing more is heard.",
            "mild_success": "A decent reply, undermined by the host mispronouncing you.",
            "mild_failure": "They play the wrong version, which sounds like an apology.",
            "failure": "You've started a long argument with someone, using only sad love songs.",
            "critical_failure": "The host plays both songs at once, forever, every Sunday.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Dance to it in the kitchen",
            "description": "A good song is a good song.",
            "critical_success": "You dance so well that whatever you did is clearly forgiven, by you at least.",
            "success": "A lovely three minutes.",
            "mild_success": "You enjoy it, with a small nagging feeling.",
            "mild_failure": "You catch your hip on the drawer.",
            "failure": "You're seen through the window.",
            "critical_failure": "You kick the radio into the washing up.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "fitness": "+XS",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "partner": ["dating", "married"],
                        "happened": [
                            {
                                "event": "radio_song_for_partner",
                                "option": "switch_off_and_dance_instead",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "{partner} hears it from the hall and joins you. You've got good at this since you gave up on Lovers' Hour. A lovely three minutes.",
                    "mild_failure": "You try your Lovers' Hour turn on {partner} and catch your hip on the drawer.",
                },
            ],
        },
    ],
}
