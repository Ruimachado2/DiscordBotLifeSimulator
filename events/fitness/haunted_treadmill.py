# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_haunted_treadmill [fitness/after_fitness_haunted_treadmill.py]: hold_a_s_ance_on_it on a win (in 2 to 8 days)
#   after_fitness_haunted_treadmill_badly [fitness/after_fitness_haunted_treadmill_badly.py]: hold_a_s_ance_on_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The Treadmill That Won't Stop

EVENT = {
    "id": "fitness_haunted_treadmill",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Treadmill That Won't Stop",
    "description": (
        "The leisure centre has a new second-hand treadmill. It came from "
        "a house sale. The previous owner, the receptionist mentions, "
        "'ran on it until the very end'.\n\n"
        "You step on. The display reads: HELLO AGAIN. Then it speeds up on its own."
    ),
    "options": [
        {
            "label": "Keep running and see where it goes",
            "description": "It clearly wants something from you.",
            "critical_success": "You match its pace for an hour. The display reads THANK YOU, FINALLY and the treadmill goes peacefully still. You're the fittest you've ever been.",
            "success": "You run until the ghost seems satisfied. The display says GOOD PACE. You've been complimented by the dead.",
            "mild_success": "You keep up for a while, then it lets you off with a gentle slowdown and the message NOT BAD.",
            "mild_failure": "It speeds up faster than your legs. You fall off the back into a pile of yoga mats.",
            "failure": "The treadmill reaches 40 miles an hour and you're thrown into the water cooler. The display reads LOL.",
            "critical_failure": "The belt drags you round and round like a sock in a tumble dryer. Staff turn it off at the wall. It turns itself back on.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Out-jogged by a haunted treadmill",
        },
        {
            "label": "Jump off and unplug it",
            "description": "Ghost or not, it has a plug.",
            "critical_success": "You yank the plug and the treadmill sighs with relief. The ghost moves on. The leisure centre gives you a free session and a mug.",
            "success": "Unplugged. Silence. You take the stairs to the exit, just in case.",
            "mild_success": "It stops, but the display stays lit for an hour reading RUDE.",
            "mild_failure": "You trip leaping off and land on the rowing machine, which wasn't haunted until now.",
            "failure": "It isn't plugged in. It never was. You leave very fast.",
            "critical_failure": "The plug zaps you so hard your hair stands up for three days. The treadmill keeps going.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_electrified"]},
        },
        {
            "label": "Hold a séance on it",
            "description": "Ask the ghost what it wants. Politely.",
            "critical_success": "The ghost explains it just wants one more 5K. The whole gym runs it together. A tear rolls down the display.",
            "success": "The ghost spells out MORE STRETCHING on the display. Wise advice. You both feel better.",
            "mild_success": "The ghost answers, but only with step counts. You think it's happy. It's hard to say.",
            "mild_failure": "The gym manager walks in on you holding hands with a treadmill. It's not a good look.",
            "failure": "The ghost follows you home and starts doing star jumps on your ceiling at 3am.",
            "critical_failure": "You accidentally summon a second ghost who hates exercise. They argue all night inside your kettle.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["haunted"]},
                    "success": "Your own ghost from the Department of Records joins in as translator. The display spells MORE STRETCHING. Everyone feels better.",
                    "failure": "The treadmill ghost and your ghost get on far too well. Both of them follow you home to do star jumps.",
                },
            ],
        },
        {
            "label": "Use the exercise bike instead",
            "description": "Bikes are never haunted. Probably.",
            "critical_success": "A peaceful ride, a personal best and the treadmill sulks loudly in the corner. Excellent.",
            "success": "A decent workout and nothing supernatural at all. Lovely.",
            "mild_success": "Fine, though the treadmill's display reads COWARD the whole time.",
            "mild_failure": "The bike's seat is mysteriously warm. You don't stay long.",
            "failure": "The bike starts going uphill on its own. You've upset the whole gym.",
            "critical_failure": "The bike and the treadmill race each other with you on the bike. You lose, over the handlebars and through the vending machine.",
            "critical_failure_effects": {"health": -30},
            "effects": {"fitness": "+S", "stress": "-S"},
        },
    ],
}
