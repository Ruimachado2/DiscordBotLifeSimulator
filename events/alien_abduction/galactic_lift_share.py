# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_alien_galactic_lift_share [alien_abduction/after_alien_galactic_lift_share.py]: offer_to_navigate on a loss (in 2 to 8 days)
#   after_alien_galactic_lift_share_well [alien_abduction/after_alien_galactic_lift_share_well.py]: offer_to_navigate on a win (in 2 to 8 days)
# --- End of story links ---

# A lift share that may end at Galactic Services

EVENT = {
    "id": "alien_galactic_lift_share",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 3,
    "title": "Need a Lift?",
    "description": "It's pouring, the bus hasn't come, and a small dark red saucer has pulled up beside the stop. The window winds down. 'Going anywhere near a comet?' asks the driver. 'We share the petrol money.'",
    "options": [
        {
            "label": "Hop in the back",
            "description": "Dry is dry.",
            "critical_success": "They drop you at your own front door with a bag of glowing mints.",
            "success": "A smooth ride and you're home before the kettle's cool.",
            "mild_success": "You get home, by way of two moons and a very long song.",
            "mild_failure": "They stop for fuel twice and you end up paying for both.",
            "failure": "You nod off and wake two towns over, with a stiff neck and a long walk home.",
            "critical_failure": "You argue about the music and they put you out at a service station the size of a moon, in your socks.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_sets": {"place": "galactic_services"},
        },
        {
            "label": "Offer to navigate",
            "description": "How hard can a star map be?",
            "critical_success": "Your shortcut is so good that the driver writes it down and gets you home early.",
            "success": "You read the map well enough to end up at your own gate.",
            "mild_success": "You get home the long way.",
            "mild_failure": "You hold the map sideways and arrive home by way of Saturn, very late.",
            "failure": "Your directions end at a service station the size of a moon, where the driver asks you to get out.",
            "critical_failure": "You steer them into the only shower of space rocks for a very long way, and are left behind at a service station the size of a moon.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "high_failure_sets": {"place": "galactic_services"},
            "critical_failure_sets": {"place": "galactic_services"},
        },
        {
            "label": "Wait for the bus",
            "description": "Better the drizzle you know.",
            "critical_success": "The bus arrives at once, warm and empty.",
            "success": "The bus turns up and you get home damp but safe.",
            "mild_success": "Two buses come, eventually, at once.",
            "mild_failure": "You wait an hour and get soaked.",
            "failure": "No bus. You walk home through the worst of it and catch a chill.",
            "critical_failure": "The bus drives through a puddle the size of a lake and straight past. You're ill for days.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-XS"},
            "failure_effects": {"health": -20, "stress": "+S"},
        },
        {
            "label": "Offer to drive",
            "description": "You've had lessons.",
            "critical_success": "You take the scenic route past a ringed planet and the driver pays you to do it again.",
            "success": "A tidy flight. The driver has a nap and you're home early.",
            "mild_success": "You get home, after a while going round the gasworks.",
            "mild_failure": "You can't find reverse and overshoot by a county.",
            "failure": "You scrape a church spire. The driver is very quiet.",
            "critical_failure": "You dent the saucer on the Moon and you have to pay for it.",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conditions": {"experiences": ["saucer_pilot"]},
        },
    ],
}
