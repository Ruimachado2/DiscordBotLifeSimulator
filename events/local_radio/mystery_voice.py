# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_radio_mystery_voice [local_radio/after_radio_mystery_voice.py]: study_the_recording on a loss (in 2 to 8 days)
#   after_radio_mystery_voice_well [local_radio/after_radio_mystery_voice_well.py]: study_the_recording on a win (in 2 to 8 days)
# --- End of story links ---

# The Mystery Voice

EVENT = {
    "id": "radio_mystery_voice",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Mystery Voice",
    "description": "Every hour the station plays two seconds of somebody saying 'biscuit'. Guess who, and you win the big prize, which has been growing for weeks.",
    "options": [
        {
            "label": "Study the recording",
            "description": "Play it backwards, slowly.",
            "critical_success": "It's the lollipop lady. You're right, you win everything and the town throws you a small parade.",
            "success": "Correct. The jackpot and a moment of pure glory.",
            "mild_success": "You're close: it's her twin. They give you a small voucher to cheer you up.",
            "mild_failure": "You guess a man. It's plainly not a man.",
            "failure": "You guess yourself and have to explain why.",
            "critical_failure": "You name someone who has been missing from bingo, and start a dreadful rumour.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "money": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": -15,
            },
            "money_gained": {
                "mild_success": "+XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_dead_air",
                                "option": "talk_until_he_s_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having filled Puddle FM's silence yourself, you know every voice in the building. Correct. The jackpot and a moment of pure glory.",
                    "failure": "'You've been on this station,' says the host, as you guess yourself. 'You of all people.'",
                },
            ],
        },
        {
            "label": "Ring twenty times with guesses",
            "description": "Ring as many times as you can.",
            "critical_success": "Your nineteenth guess is right. The host is exhausted and pays up with a bow.",
            "success": "You hit it on the twelfth try.",
            "mild_success": "You don't win, but you now know the person who answers the phone very well.",
            "mild_failure": "The calls show up on your phone statement.",
            "failure": "You're blocked by the station.",
            "critical_failure": "You've been ringing a chip shop in the next county all afternoon.",
            "effects": {
                "money": "-XS",
                "social": "+S",
            },
            "sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
            },
        },
        {
            "label": "Say biscuit along with it",
            "description": "Just for yourself.",
            "critical_success": "You do it so perfectly that the station hires your voice for next week's round, for a fee.",
            "success": "An excellent impression. You're pleased all day.",
            "mild_success": "Passable. Someone asks you to stop.",
            "mild_failure": "You can't stop saying it.",
            "failure": "You say it in your sleep and frighten yourself.",
            "critical_failure": "You lose the word entirely and now call them crunch discs.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
