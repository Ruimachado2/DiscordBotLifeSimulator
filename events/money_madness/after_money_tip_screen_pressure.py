# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_tip_screen_pressure [money_madness/tip_screen_pressure.py]: make_the_barista_a_speech_about_service on a loss (in 2 to 8 days)
# May book:
#   then_money_tip_screen_pressure [money_madness/then_money_tip_screen_pressure.py]: make_up_with_the_barista on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_tip_screen_pressure, when "make_the_barista_a_speech_about_service" went badly.

EVENT = {
    "id": "after_money_tip_screen_pressure",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_tip_screen_pressure",
        "option": "make_the_barista_a_speech_about_service",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Speech Has Consequences",
    "description": "Your big speech about tipping **went down very badly**. Now a leaflet through the door invites you to a public debate about tipping, and you are the villain.",
    "options": [
        {
            "label": "Attend and argue properly",
            "description": "With notes. With charts.",
            "critical_success": "You are so fair and funny that the barista shakes your hand and the room buys you coffee for winning.",
            "success": "You make your case well and leave with your name cleared.",
            "mild_success": "You make half a point, and it's a good half.",
            "mild_failure": "Your chart is upside down.",
            "failure": "A pensioner demolishes you in one sentence.",
            "critical_failure": "You argue yourself round to thirty-five per cent and have to pay it on the spot.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make up with the barista",
            "description": "Go early, with a humble face.",
            "critical_success": "It turns out you agree on everything, and your next ten coffees are on the house.",
            "success": "A handshake across the counter. Done.",
            "mild_success": "They forgive you, but stay a little cool.",
            "mild_failure": "They ask you not to make another speech.",
            "failure": "You start explaining yourself, and it's the speech again.",
            "critical_failure": "They have learned your speech by heart and perform it back to you.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Make coffee at home",
            "description": "Give up on cafes and use your kettle.",
            "critical_success": "You discover you are very good at it, and your kitchen smells wonderful. No screens ask you anything.",
            "success": "A decent cup and no queue.",
            "mild_success": "It's mostly grounds, but it's peaceful.",
            "mild_failure": "You miss the biscotti.",
            "failure": "You scald your thumb and your pride.",
            "critical_failure": "The pot erupts over the ceiling and your best shirt.",
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
