# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_radio_overnight_quiz [local_radio/after_radio_overnight_quiz.py]: keep_the_presenter_company on a win (in 2 to 8 days)
# --- End of story links ---

# The Midnight Quiz

EVENT = {
    "id": "radio_overnight_quiz",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Midnight Quiz",
    "description": "You can't sleep. On Puddle FM a tired voice is asking how many legs forty geese have, and no one at all has rung.",
    "options": [
        {
            "label": "Ring with the answer",
            "description": "Do the sum carefully.",
            "critical_success": "Right, and the only caller. You win the entire prize cupboard, which has a very proper sum of money in it.",
            "success": "Eighty. Correct. A tin of shortbread is yours.",
            "mild_success": "Right answer, but you've woken yourself up completely.",
            "mild_failure": "You say a hundred and sixty. There's a pause.",
            "failure": "You drop the phone on your face.",
            "critical_failure": "A goose rings to say one of them only has one, and you're a fool.",
            "checks": {
                "intelligence": 1,
            },
            "critical_success_effects": {"money": 350},
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_pub_quiz_final",
                                "option": "answer_with_confidence",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Is that the gravy boat champion?' says the tired voice. Eighty. Correct. A tin of shortbread is yours.",
                    "mild_failure": "'Aren't you the one who won the pub final?' You say a hundred and sixty. There's a longer pause than usual.",
                },
            ],
        },
        {
            "label": "Turn over and sleep",
            "description": "Let someone else do it.",
            "critical_success": "The best sleep of the year, with a lovely dream about shortbread.",
            "success": "Off you drop. Refreshed by morning.",
            "mild_success": "You doze, muttering 'eighty'.",
            "mild_failure": "The question goes round your head till dawn.",
            "failure": "You wake to hear that the prize rolled over to nobody.",
            "critical_failure": "You dream of legs.",
            "difficulty": "easy",
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Keep the presenter company",
            "description": "They sound low.",
            "critical_success": "You chat till sunrise. They say you saved the night, and they never forget it.",
            "success": "A kind, quiet chat that does you both good.",
            "mild_success": "Nice, though they cry about the jingle.",
            "mild_failure": "They tell you about their verruca.",
            "failure": "You're still on the line at breakfast and useless all day.",
            "critical_failure": "They ask to stay at yours.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
