# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_street_lamp [bureaucracy/council_street_lamp.py]: throw_a_disco_under_it on a loss (in 2 to 8 days)
# May book:
#   then_council_street_lamp [bureaucracy/then_council_street_lamp.py]: take_the_lamp_s_side on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_street_lamp, when "throw_a_disco_under_it" went badly.

EVENT = {
    "id": "after_council_street_lamp",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_street_lamp",
        "option": "throw_a_disco_under_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Difficult Second Disco",
    "description": "Your **disco under the blinking lamp post** did not go the way you imagined. The lamp is still blinking, as if hoping for another go.",
    "options": [
        {
            "label": "Try again, properly",
            "description": "Bunting, speakers, sausage rolls",
            "critical_success": "It's a legend by midnight. Mayor {mayor} does the splits and lives.",
            "success": "A proper turnout and happy feet.",
            "mild_success": "A modest shuffle, but everyone smiles.",
            "mild_failure": "The speaker plays only one song, about boats.",
            "failure": "A hailstorm arrives on the first beat.",
            "critical_failure": "The speaker blows, the sausage rolls burn and you're left with the bill for both.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Dance alone at midnight",
            "description": "For you and the lamp",
            "critical_success": "You've never danced so well. The lamp blinks in perfect time and then politely goes out so you can sleep.",
            "success": "A lovely little dance on your own.",
            "mild_success": "Good, until a neighbour peeks through the curtains.",
            "mild_failure": "You pull something.",
            "failure": "Someone films it from an upstairs window.",
            "critical_failure": "You spin off the kerb and land with a crunch.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Take the lamp's side",
            "description": "Sit with it quietly",
            "critical_success": "You sit beneath it with a flask and it settles to a warm, steady glow.",
            "success": "A calm evening, and the blinking slows.",
            "mild_success": "It's peaceful, if a bit flickery.",
            "mild_failure": "It blinks directly into your eye.",
            "failure": "You nod off on the pavement and wake frozen.",
            "critical_failure": "It blinks so fast that you feel very strange and have to lie down in the gutter.",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+M"},
        },
    ],
}
