# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_false_teeth [charity_shop/false_teeth.py]: track_down_the_owners on a big win (in 3 to 9 days)
# May book:
#   thrift_bingo_regulars [charity_shop/bingo_regulars.py]: call_the_bingo on a win (in 3 to 9 days)
# --- End of story links ---

# Follows reuniting the donated teeth with their owners.

EVENT = {
    "id": "thrift_day_centre",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_false_teeth",
        "option": "track_down_the_owners",
        "outcome": ["success", "critical_success"],
        "in_days": [3, 9],
    },
    "once": True,
    "title": "The Day Centre Wants You Back",
    "description": "Since you got their teeth back to them, the people at the day centre have plans for you. They've sent a card. It has a drawing of a very big grin.",
    "options": [
        {
            "label": "Call the bingo",
            "description": "With all those teeth back, they can shout.",
            "critical_success": "A triumph. Every number gets a cheer and the winner splits her prize with you.",
            "success": "A lovely afternoon. Nobody has been so well heard in years.",
            "mild_success": "You call a few numbers twice. They let it go.",
            "mild_failure": "Two ladies shout 'house' (the word for winning) at once and look at you.",
            "failure": "You lose a ball down the radiator.",
            "critical_failure": "You call the wrong card all afternoon and there is a riot with cushions.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Bring toffee",
            "description": "They can chew it now.",
            "critical_success": "Not a tooth is lost. They vote you an honorary member for life.",
            "success": "Sticky, happy silence.",
            "mild_success": "Most of them cope. One set needs retrieving.",
            "mild_failure": "The toffee is too hard and you're given a look.",
            "failure": "Three sets come out at once and get muddled again.",
            "critical_failure": "You're back where you started, with a carrier bag of teeth.",
            "effects": {"happiness": "+M"},
            "checks": {"happiness": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Send a nice note",
            "description": "From a safe distance.",
            "critical_success": "They frame it and send back a fruit cake.",
            "success": "They read it out after lunch and are pleased.",
            "mild_success": "They reply asking when you're coming.",
            "mild_failure": "They reply in capitals.",
            "failure": "The minibus pulls up outside your house.",
            "critical_failure": "They all come round, and they've brought their own chairs.",
            "effects": {"stress": "-S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
