# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_bellweather_machine [townsfolk/bellweather.py]: help_her_finish_it on a win (in 2 to 8 days)
# May book:
#   then_town_bellweather_machine [townsfolk/then_town_bellweather_machine.py]: build_phase_two on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows town_bellweather_machine, when "help_her_finish_it" went well.

EVENT = {
    "id": "after_town_bellweather_machine",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "town_bellweather_machine",
        "option": "help_her_finish_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Mrs Bellweather, Phase Two",
    "description": "**You helped Mrs Bellweather with her tower of prams, and it actually did something.** She has since found more prams. She's on your step with a spanner, calling you her chief engineer.",
    "options": [
        {
            "label": "Build phase two",
            "description": "Upwards.",
            "critical_success": "It does the whole street's washing and folds it. The neighbours raise a glass to you both.",
            "success": "It waters every window box at once. A triumph.",
            "mild_success": "It works on one side and refuses on the other.",
            "mild_failure": "You spend the afternoon hunting for a single wheel.",
            "failure": "It hoovers up Mr Pemberton's gravel and won't give it back.",
            "critical_failure": "It takes a little walk, through two fences.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Draw up proper plans",
            "description": "Plan it carefully first.",
            "critical_success": "Your plans are so good that the council prints them and pays you for them.",
            "success": "The plans make sense, which rather surprises her.",
            "mild_success": "She uses them as far as page one.",
            "mild_failure": "You can't work out what it's for, and nor can she.",
            "failure": "She builds it from the back of the drawing.",
            "critical_failure": "The plans are of your house, somehow, with arrows.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Resign as chief engineer",
            "description": "A dignified exit.",
            "critical_success": "She understands, and gives you a jar of her best jam as a leaving present.",
            "success": "She shakes your hand and takes the spanner.",
            "mild_success": "She accepts, but keeps your title open.",
            "mild_failure": "She looks so crushed that you carry one pram in.",
            "failure": "She builds it anyway, pointed at your kettle.",
            "critical_failure": "The machine accepts your resignation itself, with a loud bang.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
