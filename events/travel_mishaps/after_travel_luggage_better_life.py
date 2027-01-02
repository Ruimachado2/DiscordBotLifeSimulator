# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_luggage_better_life [travel_mishaps/luggage_better_life.py]: send_it_a_heartfelt_message on a win (in 2 to 8 days)
# May book:
#   then_travel_luggage_better_life [travel_mishaps/then_travel_luggage_better_life.py]: promise_it_more_holidays on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_luggage_better_life, when "send_it_a_heartfelt_message" went well.

EVENT = {
    "id": "after_travel_luggage_better_life",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_luggage_better_life",
        "option": "send_it_a_heartfelt_message",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Your Suitcase Wants to Talk",
    "description": "**Your heartfelt message got through to your runaway suitcase.** It's full of feelings, and this evening it has sent a long voice note about what it needs from the two of you.",
    "options": [
        {
            "label": "Promise it more holidays",
            "description": "Meet it halfway.",
            "critical_success": "You plan a trip together, and just planning it is the happiest evening you've had in ages.",
            "success": "It's delighted, and you start a little travel jar.",
            "mild_success": "It agrees, provided it goes first class.",
            "mild_failure": "It wants dates, and you have none.",
            "failure": "It shows you the yacht again, for comparison.",
            "critical_failure": "It books a fortnight for two, on your money, and takes the handbag.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Be honest about the jumper",
            "description": "You've had a hard time too.",
            "critical_success": "It weeps through both zips and vows never to leave you short of socks again.",
            "success": "It hadn't realised. It's properly sorry.",
            "mild_success": "It's sorry, and also it thinks the jumper suits you.",
            "mild_failure": "It says you could have packed more than one.",
            "failure": "It ends the voice note with a very long silence.",
            "critical_failure": "It posts your confession to its followers, with a picture of the jumper.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Help it with its photos",
            "description": "If you can't beat them.",
            "critical_success": "You become its photographer, and a luggage firm pays handsomely for the pictures.",
            "success": "Lovely pictures, and you get out of the house.",
            "mild_success": "It likes one of them.",
            "mild_failure": "Your thumb is in every shot.",
            "failure": "It says you've shown its bad side. It says every side is its bad side.",
            "critical_failure": "You're tagged as 'the help', and it sticks.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
