# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_high_lightbulb [home_life/high_lightbulb.py]: borrow_a_ladder_from_a_neighbour on a loss (in 2 to 8 days)
# May book:
#   then_home_high_lightbulb [home_life/then_home_high_lightbulb.py]: lend_it_with_good_grace on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_high_lightbulb, when "borrow_a_ladder_from_a_neighbour" went badly.

EVENT = {
    "id": "after_home_high_lightbulb",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_high_lightbulb",
        "option": "borrow_a_ladder_from_a_neighbour",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Favour in Return",
    "description": "Trying to borrow a neighbour's ladder for your hall bulb was much harder than you expected. Now the same neighbour is at the door, **asking to borrow something from you**.",
    "options": [
        {
            "label": "Lend it with a smile",
            "key": "lend_it_with_good_grace",
            "description": "Be nicer than they were.",
            "critical_success": "They are so touched by your easy manner that they bring it back with a cake and never lecture you again.",
            "success": "A nice swap, and there are no more bad feelings.",
            "mild_success": "It comes back eventually, with a long account of how it went.",
            "mild_failure": "It comes back sticky.",
            "failure": "It comes back in two pieces, with advice on looking after it better.",
            "critical_failure": "They keep it, and later offer to lend it to you, with conditions.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "mild_success": {"neighbours": "+1"},
            },
        },
        {
            "label": "Set out conditions",
            "description": "And a short lecture of your own.",
            "critical_success": "They love your conditions, sign them happily and say you're just like them.",
            "success": "They agree, and there is a new respect between you.",
            "mild_success": "They agree to most of it.",
            "mild_failure": "Their lecture about your lecture is longer.",
            "failure": "They produce a clipboard of their own.",
            "critical_failure": "The whole street hears the row and takes their side.",
            "critical_failure_effects": {"social": -30},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Say it's already lent out",
            "description": "Sorry, all gone.",
            "critical_success": "They believe you completely and insist on dropping round a pie to cheer you up.",
            "success": "They accept it and wander off.",
            "mild_success": "They accept it, but peer past you.",
            "mild_failure": "The thing they want is clearly visible behind you.",
            "failure": "They ask who has it, and then go and ask that person.",
            "critical_failure": "Your lie goes all round the street and comes back to you even bigger.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}
