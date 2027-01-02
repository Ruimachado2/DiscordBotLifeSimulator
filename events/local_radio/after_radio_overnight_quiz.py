# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_overnight_quiz [local_radio/overnight_quiz.py]: keep_the_presenter_company on a win (in 2 to 8 days)
# --- End of story links ---

# Follows radio_overnight_quiz, when "keep_the_presenter_company" went well.

EVENT = {
    "id": "after_radio_overnight_quiz",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "radio_overnight_quiz",
        "option": "keep_the_presenter_company",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Guest Presenter",
    "description": "Your middle-of-the-night chat with the Puddle FM presenter wasn't forgotten. They've rung to ask if you'd **co-host the Midnight Quiz**, just this once.",
    "options": [
        {
            "label": "Host with great energy",
            "key": "host_with_gusto",
            "description": "Good evening, night owls",
            "critical_success": "Eleven people ring in, a station record. The carpet shop downstairs pays to sponsor you.",
            "success": "A warm, funny show. You love every minute.",
            "mild_success": "It goes well, apart from reading the same question twice.",
            "mild_failure": "You say 'um' for most of the first hour.",
            "failure": "You give the answer before the question.",
            "critical_failure": "You lean on a button and play the jingle until dawn.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write very hard questions",
            "key": "write_fiendish_questions",
            "description": "Stay off the microphone",
            "critical_success": "Your question about spoons has the whole town awake. It's the talk of the launderette.",
            "success": "Good questions, plenty of calls.",
            "mild_success": "One question has two answers. Callers find both.",
            "mild_failure": "Nobody can answer any of them. It's a very quiet night.",
            "failure": "You get an answer wrong and a lady rings to say so, at length.",
            "critical_failure": "Your goose question starts a phone-in that only geese phone.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Say you need your sleep",
            "description": "Some nights are for beds",
            "critical_success": "They completely understand, play you a lullaby on air, and you sleep very deeply.",
            "success": "A kind no, a good night.",
            "mild_success": "You say no, then listen until three to see how they cope.",
            "mild_failure": "They ring back twice to check.",
            "failure": "They announce your refusal on air.",
            "critical_failure": "They cry, on air, and the whole town knows it was you.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
