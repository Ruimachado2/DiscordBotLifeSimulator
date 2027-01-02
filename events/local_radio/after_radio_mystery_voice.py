# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_mystery_voice [local_radio/mystery_voice.py]: study_the_recording on a loss (in 2 to 8 days)
# May book:
#   then_radio_mystery_voice [local_radio/then_radio_mystery_voice.py]: guess_wildly_and_with_confidence on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows radio_mystery_voice, when "study_the_recording" went badly.

EVENT = {
    "id": "after_radio_mystery_voice",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "radio_mystery_voice",
        "option": "study_the_recording",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Biscuit Again",
    "description": "You studied the Mystery Voice recording, made your guess and got it **gloriously wrong**. Puddle FM has rung to offer you one more go, live on air.",
    "options": [
        {
            "label": "Do some real detective work",
            "description": "Notebook, headphones, the lot.",
            "critical_success": "You name the voice at once, and the station hands over a mug and a big cash prize that has been building up.",
            "success": "You get it right and hang up like a champion.",
            "mild_success": "You get the first name right. They give you the mug.",
            "mild_failure": "You present your evidence for so long that they play a song over you.",
            "failure": "You guess the presenter, who is hurt.",
            "critical_failure": "You accuse the voice of being a budgie, and it rings in to complain.",
            "critical_success_effects": {"money": 250},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Guess wildly and with confidence",
            "description": "Say a name. Any name. Loudly.",
            "critical_success": "It's right. Nobody is more astonished than you, and the jackpot is yours.",
            "success": "Wrong, but so charming that they send you a tea towel.",
            "mild_success": "Wrong, though you get a good laugh out of it.",
            "mild_failure": "Wrong, and you say goodbye three times.",
            "failure": "Wrong, and your laugh makes radios squeal all over the county.",
            "critical_failure": "You say a rude word by accident and the station goes to music for an hour.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Ring up and confess you've no idea",
            "description": "Honesty, live, on the radio.",
            "critical_success": "Listeners are so touched that they ring in with clues and a cake.",
            "success": "The presenter says it's lovely to meet someone so honest.",
            "mild_success": "You have a nice chat about actual biscuits.",
            "mild_failure": "There is a long silence, then the weather.",
            "failure": "They think you're a wrong number.",
            "critical_failure": "They replay your confession every hour for a week.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
    ],
}
