# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_do_not_touch [museum/do_not_touch.py]: press_it on a big win (in 4 to 12 days)
# --- End of story links ---

# The Second Button

EVENT = {
    "id": "mus_second_button",
    "title": "The Second Button",
    "description": "The museum manager has not stopped talking about your button. Now she has found a second one, behind a wall panel. It is blue. The card under it says DEFINITELY NOT THIS ONE, and she is looking at you.",
    "after": {
        "event": "mus_do_not_touch",
        "option": "press_it",
        "outcome": "big_win",
        "in_days": [4, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Press it too",
            "description": "You have a gift.",
            "critical_success": "The whole industry room starts up at once, sweetly. They name the room after you, in small letters.",
            "success": "A little toy railway sets off round the ceiling. Bliss.",
            "mild_success": "One wheel turns. The curator claps anyway.",
            "mild_failure": "A bell rings somewhere and won't stop.",
            "failure": "Every drawer in the museum shoots open.",
            "critical_failure": "It empties the water tank over the both of you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "difficulty": "hard",
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Look behind the panel first",
            "description": "Learn from the professionals.",
            "critical_success": "The wiring diagram is a work of art, signed, and a university pays to copy it.",
            "success": "You work out what it does and can explain it, which is more than anyone since 1961.",
            "mild_success": "You work out roughly half of it.",
            "mild_failure": "You get oil on everything.",
            "failure": "You drop the panel on your foot.",
            "critical_failure": "You pull the wrong wire and the first button stops working for good.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hand her a cloth and leave",
            "description": "Quit while you're ahead.",
            "critical_success": "She polishes it, thinks, and thanks you for saving her from herself. There's cake.",
            "success": "You leave the button unpressed and your record unspoilt.",
            "mild_success": "You leave, wondering.",
            "mild_failure": "She presses it as you go and shouts your name.",
            "failure": "She presses it and tells the newsletter you dared her.",
            "critical_failure": "You're halfway home when you hear it, and so does everyone else.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
