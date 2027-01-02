# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_garage_door_descent [freak_accidents/after_freak_garage_door_descent.py]: shout_at_it on a win (in 2 to 8 days)
#   after_freak_garage_door_descent_badly [freak_accidents/after_freak_garage_door_descent_badly.py]: shout_at_it on a loss (in 2 to 8 days)
# --- End of story links ---

# An electric garage door with a mind of its own.

EVENT = {
    "id": "freak_garage_door_descent",
    "title": "The Garage Door Is Closing",
    "description": (
        "{name} is halfway under the electric garage door, carrying a box of old paint tins, when "
        "it starts to come down. Slowly. Humming to itself. The remote is on a shelf, the shelf is "
        "inside, and the door has just remembered it's Thursday and it does not like Thursdays.\n\n"
        "The gap is getting smaller."
    ),
    "options": [
        {
            "label": "Roll under it",
            "description": "Quick, curled up small, and no going back.",
            "critical_success": "You roll under with only a little space to spare, jump up and bow to nobody. It is the coolest thing you've ever done in your slippers.",
            "success": "A neat roll and you're out, dusty but still looking good.",
            "mild_success": "You make it, but the door brushes your back and a tin of paint follows you out.",
            "mild_failure": "You make it out and the paint tin doesn't, so the garage is now yellow.",
            "failure": "The door catches your jumper, and you get out of the jumper but not the garage.",
            "critical_failure": "You misjudge the roll. The door doesn't misjudge anything. It comes down with every paint tin you own behind it.",
            "deadly": "Rolled under a falling garage door a moment too late",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S", "health": "-S"},
        },
        {
            "label": "Hold it up with a broom",
            "description": "A brave use of cleaning equipment.",
            "critical_success": "The broom holds, the door pauses, and a quick reach for the remote saves the day and the broom.",
            "success": "The broom holds long enough for you to step out. You never liked that broom anyway.",
            "mild_success": "The broom snaps but buys you the time you need.",
            "mild_failure": "The broom bends and so does your back, but you're out.",
            "failure": "The broom pops out and the door settles with a bang. You're out. The broom is in two pieces.",
            "critical_failure": "The broom goes through the door and the door goes through the broom. The garage is now open to the street, permanently.",
            "money_lost": {"critical_failure": -160},
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Shout at it",
            "description": "It's a machine. Machines respond to authority.",
            "critical_success": "The door goes quiet, rises two feet and stays there. You nod to say thank you.",
            "success": "The door stops for a moment, makes a noise and rises. A small win for being the boss.",
            "mild_success": "It stops. It doesn't rise, but it stops.",
            "mild_failure": "The door ignores you. A neighbour's dog barks back, though.",
            "failure": "It speeds up. You shout louder and it speeds up more.",
            "critical_failure": "It shuts completely, locking you in with your own voice and a smell of paint.",
            "text_variants": [
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "success": "The door hesitates, then rises. It has heard the toaster's side of things and wants yours.",
                    "failure": "The toaster has already talked to it. The door speeds up, humming something that sounds like crumbs.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Find the emergency release cord",
            "description": "It's the red one, apparently.",
            "critical_success": "You pull the cord and the door releases at once and lifts easily. You also find a missing screwdriver.",
            "success": "You find the red cord, pull it and push the door up. It pays to read the manual.",
            "mild_success": "You find a cord. It's the wrong cord but it works by accident.",
            "mild_failure": "You find the cord, and a spider, and run in circles for a bit.",
            "failure": "The cord comes off in your hand. You hold it up and sigh.",
            "critical_failure": "You pull the wrong cord and the garage light, the radio and the door all stop at once.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
