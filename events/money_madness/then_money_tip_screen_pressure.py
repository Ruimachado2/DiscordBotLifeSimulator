# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_tip_screen_pressure [money_madness/after_money_tip_screen_pressure.py]: make_up_with_the_barista on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_tip_screen_pressure, when "make_up_with_the_barista" went well.

EVENT = {
    "id": "then_money_tip_screen_pressure",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_tip_screen_pressure",
        "option": "make_up_with_the_barista",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Barista's Favour",
    "description": "You and the worker at the coffee shop made peace. Now they lean over the counter and ask if you would **help them write a speech of their own**, to the boss, about pay.",
    "options": [
        {
            "label": "Write it together",
            "description": "Every word counts",
            "critical_success": "The speech is a great success, they get a pay rise and you get coffee and a share of the money.",
            "success": "A good speech. It goes down well.",
            "mild_success": "The boss agrees to think about it.",
            "mild_failure": "It comes out a bit long.",
            "failure": "You accidentally bring up tipping.",
            "critical_failure": "The boss hears you wrote it and bars you both from the good chairs.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Start a tip jar",
            "description": "Practical help",
            "critical_success": "The jar overflows by Friday, and they insist you take free cake for life.",
            "success": "A nice jar with a nice sign. It works.",
            "mild_success": "A few coins and one button.",
            "mild_failure": "You're the only one who puts anything in.",
            "failure": "Somebody borrows the jar for bus fare.",
            "critical_failure": "You knock it into the milk and pay for both.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Stay out of it",
            "description": "Just the coffee, thanks",
            "critical_success": "They say you have taught them to speak up on their own, and they do it very well. Your next cup is free.",
            "success": "They manage fine without you.",
            "mild_success": "A slightly cool flat white.",
            "mild_failure": "They practise it on you anyway.",
            "failure": "They spell your name 'Coward' on the cup.",
            "critical_failure": "From now on, your coffee is always very carefully made to be only a bit warm.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
