# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   swim_vending_machine [swimming_baths/vending_machine.py]: press_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows swim_vending_machine, when "press_it" went well.

EVENT = {
    "id": "after_swim_vending_machine_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "swim_vending_machine",
        "option": "press_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Soup Person",
    "description": "You pressed the SOUP button and soup came out, and the pool has not stopped talking about it. The manager has found **another unpressed button** on the hot drinks machine in reception.\n\nIt says OTHER. She'd like you to do the honours.",
    "options": [
        {
            "label": "Press OTHER",
            "description": "You have the finger for it.",
            "critical_success": "Out comes a perfect hot chocolate with everything on, and a shower of everyone's forgotten change.",
            "success": "A very nice cocoa. Your reputation is secure.",
            "mild_success": "A warm liquid of some description.",
            "mild_failure": "Out comes warm chlorine.",
            "failure": "It jams, and the whole queue blames your technique.",
            "critical_failure": "It sprays gravy across reception and doesn't stop until closing. There's a cleaning charge.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make an occasion of it",
            "description": "Ribbon, drum roll, small speech.",
            "critical_success": "The whole town turns out. The machine performs magnificently and you're carried round the shallow end.",
            "success": "A splendid little ceremony with something hot at the end.",
            "mild_success": "Some polite clapping and a lukewarm cup.",
            "mild_failure": "Your speech goes on so long that people go home.",
            "failure": "The drum roll ends in a click and nothing.",
            "critical_failure": "The ribbon catches in the machine, and it comes off the wall.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Retire undefeated",
            "description": "Never press your luck.",
            "critical_success": "Your refusal becomes a legend too. Someone buys you a soup out of pure respect.",
            "success": "You bow out with dignity and have a nice swim.",
            "mild_success": "You manage to walk past it, barely.",
            "mild_failure": "You lie awake wondering what OTHER is.",
            "failure": "A child presses it, gets a teddy bear and takes all your glory.",
            "critical_failure": "You creep back at night to press it and set off the alarm.",
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
