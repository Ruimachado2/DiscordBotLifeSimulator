# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_roomy_shed [allotments/roomy_shed.py]: explore_the_corridor on a win (in 5 to 12 days)
# May book:
#   allot_marmalade [allotments/marmalade.py]: water_every_tree on a win (in 3 to 9 days)
# --- End of story links ---

# Water the Orangery

EVENT = {
    "id": "allot_shed_orangery",
    "title": "Would You Water the Orangery?",
    "after": {
        "event": "allot_roomy_shed",
        "option": "explore_the_corridor",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "description": "The plot holder with the roomy shed is going away. 'You've been down the corridor,' they say, handing you a very small watering can. 'The orange trees liked you.'",
    "options": [
        {
            "label": "Water every tree",
            "description": "Right to the far end.",
            "critical_success": "The trees burst into fruit all at once. You go home with an armful of the best oranges there have ever been.",
            "success": "A warm, quiet afternoon among the leaves. You come home smelling of blossom.",
            "mild_success": "You do the near trees and wave at the rest.",
            "mild_failure": "The can runs dry at the second tree.",
            "failure": "You lose your way and water the hat stand.",
            "critical_failure": "You come out on a different day of the week, very damp.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Water from the doorway",
            "description": "Aim high.",
            "critical_success": "A perfect throw of water. Somewhere far off a tree claps.",
            "success": "Good enough. A contented rustle comes back.",
            "mild_success": "You water the doormat thoroughly.",
            "mild_failure": "The draught blows it back over you.",
            "failure": "A voice far inside says 'tsk'.",
            "critical_failure": "The door slams and keeps the can.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
        },
        {
            "label": "Sell day tickets",
            "description": "Summer all year round, at a price.",
            "critical_success": "Queues to the gate. You split the takings and the owner calls you a marvel.",
            "success": "A few happy visitors and a tidy tin of coins.",
            "mild_success": "One visitor, who only wanted a sit down.",
            "mild_failure": "Nobody believes you and nobody pays.",
            "failure": "A visitor takes a wrong door and you spend the day fetching him.",
            "critical_failure": "The shed closes its door on your tin of takings and part of your own money.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
