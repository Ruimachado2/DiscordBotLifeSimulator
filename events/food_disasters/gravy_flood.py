# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_gravy_flood [food_disasters/after_food_gravy_flood.py]: serve_it_as_soup on a win (in 2 to 8 days)
#   after_food_gravy_flood_badly [food_disasters/after_food_gravy_flood_badly.py]: serve_it_as_soup on a loss (in 2 to 8 days)
# --- End of story links ---

# The Great Gravy Flood

EVENT = {
    "id": "food_gravy_flood",
    "title": "The Great Gravy Flood",
    "description": (
        "You tried to make gravy from scratch for Sunday dinner. Something "
        "went wrong with the granules. The jug is overflowing, the kitchen "
        "floor is a brown lake and the gravy is still coming, thick and "
        "steaming.\n\n"
        "A neighbour's dog has wandered in and is thrilled. Everyone else is standing on chairs."
    ),
    "options": [
        {
            "label": "Mop it up",
            "description": "Every tea towel in the house.",
            "critical_success": "You mop with such skill and rhythm that the family start clapping along. By pudding time the kitchen is spotless.",
            "success": "An hour of mopping and the kitchen's clean. Dinner is late but delicious.",
            "mild_success": "Mostly clean, but your socks will smell of gravy for a month.",
            "mild_failure": "Every tea towel is ruined and the gravy has reached the living room.",
            "failure": "The mop gets stuck in the gravy and you fall face-first into a brown swamp.",
            "critical_failure": "The gravy rises to your knees. The fire brigade have to pump it out. It makes the news.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Surf the gravy wave",
            "description": "It's flowing down the stairs. Use a tray.",
            "critical_success": "You ride the gravy wave all the way to the front door in perfect form. Your family cheer. The neighbours film it. You're a legend.",
            "success": "A thrilling ride down the hall on a baking tray. Messy, glorious and unforgettable.",
            "mild_success": "You make it halfway before wiping out softly into a pile of cushions.",
            "mild_failure": "You fall off the tray and slide head-first into the coat rack.",
            "failure": "You wipe out spectacularly and crash through the cat flap, which is not big enough.",
            "critical_failure": "The gravy wave carries you out of the door, down the drive and into the path of a bin lorry.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "deadly": "Surfed a wave of gravy out of the front door and into a bin lorry",
        },
        {
            "label": "Serve it as soup",
            "description": "Ladle it straight off the floor. Call it rustic.",
            "critical_success": "Your 'Floor Gravy' becomes a family tradition. Your oldest neighbour says it's the best she's had in fifty years.",
            "success": "Everyone has a bowl. It's surprisingly good. Nobody asks where it came from.",
            "mild_success": "The family eat it bravely, though your uncle finds a dog hair and leaves early.",
            "mild_failure": "Nobody touches it. The dog, however, has the best day of its life.",
            "failure": "Your fussiest guest takes one spoonful and has to go home.",
            "critical_failure": "Everybody gets food poisoning. The family WhatsApp group has never been so active.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "food_endless_soup",
                                "option": "feed_the_whole_street",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The street has eaten your bottomless soup and will eat anything. They bring their own bowls.",
                    "failure": "Someone asks if this one stops. You hesitate. Everyone goes home.",
                },
            ],
        },
        {
            "label": "Call a gravy specialist",
            "description": "There must be one. There's one for everything.",
            "critical_success": "A man in a brown boiler suit arrives, says 'seen worse', and fixes it in a minute. He also leaves you a better gravy recipe.",
            "success": "The specialist arrives with a pump and a grim face. Within an hour your house is gravy-free.",
            "mild_success": "He sorts most of it, though he says the carpet is 'gone'.",
            "mild_failure": "He arrives, looks at the kitchen, says 'oh no', and leaves.",
            "failure": "The specialist charges you a fortune, then slips in the gravy and sues you.",
            "critical_failure": "The specialist adds the wrong granules. The gravy doubles. You now have a gravy basement.",
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-M"},
        },
    ],
}
