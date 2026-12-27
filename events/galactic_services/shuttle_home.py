# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   services_postcard_from_pump_pump [galactic_services/shuttle_driver_calls.py]: any option on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# The way out of Galactic Services for anyone who can't fly a saucer (other
# cards here have a fly-home option for those who can). It doesn't run until the character
# has been there a few days (days_away), then turns up often. Getting home
# sets escaped_galactic_services (the Last Exit achievement).

EVENT = {
    "id": "services_shuttle_home",
    "title": "The Shuttle to Everywhere (Near You)",
    "place": "galactic_services",
    "weight": 6,
    "conditions": {"days_away": {"min": 3}},
    "description": (
        "A small shuttle bus has pulled up at Level 3 with its lights on. The sign above "
        "the driver says 'EARTH (VIA EVERYWHERE ELSE)'. A queue has formed. It's "
        "polite, and strictly in single file, and nobody is looking at their watch.\n\n"
        "The driver is leaning on the door with a flask, whistling the jingle. 'Last "
        "one till Thursday,' he says. 'Don't all rush.'"
    ),
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "services_loyalty_desk",
                                "option": "chat_to_the_man_with_the_trolley",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You queue and board. The man with the tiny trolley waves you off with his long beard. He isn't ready yet. A few hours later, you're home.",
                    "failure": "You queue for hours, and the driver closes the door. The man with the trolley pats your arm. 'First time I tried, too,' he says.",
                },
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You queue like someone who has seen a lot of borders, and are dropped, very gently, at home.",
                    "failure": "In all your travels you never met a queue like it. The driver closes the door. He's sorry.",
                },
            ],
            "label": "Join the queue and board politely",
            "description": "It's the right thing to do. It's also the only thing.",
            "critical_success": "The driver recognises a fellow queuer, and gives you the front seat. You see every star on the way, and the shuttle sets you down in your own street. It's morning, and nothing has changed.",
            "success": "You queue, you board and you sit by a window. A few hours later, you're dropped, very gently, at home.",
            "mild_success": "You queue, you board and you sit by a very large, quiet passenger. You're home, and a bit squashed.",
            "mild_failure": "The queue is longer than it looked. The shuttle is full by the time you reach the door.",
            "failure": "You queue for hours, and the driver closes the door in your face. He's sorry. It's Thursday.",
            "critical_failure": "You queue so politely that somebody lets you go first, then somebody else, until you're at the very back. The shuttle leaves.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
        },
        {
            "label": "Hand in your abduction loyalty card",
            "description": "It's valid, in theory, for a free journey home.",
            "conditions": {"flags": ["item_alien_loyalty_card"]},
            "difficulty": "easy",
            "critical_success": "The driver salutes, scans the card and says it's 'the tenth, and it's free'. The whole queue cheers. You're upgraded to the Platinum Lounge, and home before the kettle boils.",
            "success": "The driver scans your card and nods. 'Free ride home,' he says. You've never felt so appreciated.",
            "mild_success": "The driver scans your card and frowns, then shrugs. 'It's a weekday. Get on.'",
            "mild_failure": "The card is declined. Only the first nine are free, apparently.",
            "failure": "The card is stuck in the machine, and the driver has to call a manager.",
            "critical_failure": "The card is flagged as 'frequent', and you're asked to attend a short interview about your habits.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
        },
        {
            "label": "Sneak on at the back",
            "description": "Nobody's checking tickets. Probably.",
            "difficulty": "hard",
            "critical_success": "You slip on, sit by a window and wave at the driver. He waves back, and has no idea. You're home in time for tea.",
            "success": "You sneak past the driver and sit in a corner. The shuttle takes off, and no one is any the wiser.",
            "mild_success": "You sneak on, and the driver says, loudly, 'Don't mind me!' You do, and sit very quietly.",
            "mild_failure": "You trip over a suitcase, and the whole queue turns to look. The driver sighs.",
            "failure": "The driver has eyes in the back of his head, and so does the shuttle. You're sent back, politely.",
            "critical_failure": "You hide in the luggage hold, and are loaded on the wrong shuttle. It's heading for a different galaxy, and you only just get off.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
        },
        {
            "label": "Wait for the next one",
            "description": "It's a long queue. There's always another bus.",
            "critical_success": "You wait, and wait, and meet a very nice couple who show you pictures of their grandchildren. The next shuttle takes you all, and you sit together, home safe.",
            "success": "You wait, and the next shuttle is quieter. You get a seat, and a very good view.",
            "mild_success": "You wait, and it's a very long wait. The next shuttle takes you home eventually.",
            "mild_failure": "You wait, and wait. The next shuttle is cancelled, due to a 'moon'.",
            "failure": "You wait, and miss it too, because you're asleep. You wake up to an empty stop and a tiny note.",
            "critical_failure": "You wait so long that you are given a name badge and asked to help a new customer find the shuttle.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["escaped_galactic_services"]},
            "failure_sets": {},
        },
    ],
}
