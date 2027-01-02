# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_soup_seconds [inventions/soup_seconds.py]: make_it_rain_soup_on_the_town on a win (in 4 to 12 days)
# --- End of story links ---

# The Weather Machine

EVENT = {
    "id": "invent_soup_weather_machine",
    "title": "The Weather Machine",
    "description": (
        "Your weather machine is ready: a dustbin full of wires with a "
        "dial labelled SUN, RAIN, SNOW and, for reasons you can't "
        "remember, SOUP.\n\n"
        "The dial is stuck halfway between RAIN and SOUP. A small cloud "
        "has appeared above your house. It smells faintly of leeks."
    ),
    "options": [
        {
            "label": "Make it rain soup on the town",
            "description": "Free lunch for everyone.",
            "critical_success": "It rains the finest leek and potato soup for an hour. The whole town comes out with bowls. You're given the town's highest honour.",
            "success": "A light soup drizzle falls. People are confused, then delighted. You get a lot of thank-you cards.",
            "mild_success": "It rains soup, but only lukewarm and only on your street. The neighbours are polite about it.",
            "mild_failure": "It rains cold soup. On washing day.",
            "failure": "It rains soup for a week. The drains block. The council finds the dustbin with your name on it.",
            "critical_failure": "It snows croutons. Hard ones. You step outside to take a bow and one the size of a paving slab arrives from a great height. There is a minute's silence, with soup.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"money": "-S", "stress": 15},
            "failure_sets": {"rep": {"council": "-1"}},
            "deadly": "Struck by a crouton from the heavens",
        },
        {
            "label": "Turn it to SUN",
            "description": "Everyone loves a sunny day.",
            "critical_success": "A perfect summer's day, just for your town. Everyone has a barbecue and invites you to all of them.",
            "success": "The sun comes out. You sit in the garden with a book and feel like a minor god.",
            "mild_success": "It's sunny, but only in your back garden. The rest of the street has drizzle and is cross about it.",
            "mild_failure": "It's sunny, but at 3am. Nobody sleeps.",
            "failure": "Too much sun. Your shed melts. Your gnomes have a bad time.",
            "critical_failure": "The machine overheats and you get the worst sunburn of your life, at night, through a duvet.",
            "checks": {"intelligence": 1, "happiness": 1},
            "money_lost": {"failure": "-M"},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -20},
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "The sun comes out. You and {pet} lie in the garden like two minor gods.",
                    "failure": "Too much sun. {pet} gets in the fridge and won't come out.",
                }
            ],
        },
        {
            "label": "Rent it out for weddings",
            "description": "Guaranteed sunshine. Small extra charge for snow.",
            "critical_success": "Every couple in the county books you. You make a fortune and the vicar sends you a cake.",
            "success": "You do three weddings. Perfect weather at each. The money's very good.",
            "mild_success": "One wedding, mostly sunny, apart from a brief soup shower during the vows.",
            "mild_failure": "The bride wanted a light breeze. She got a gale. The veil is still in a tree.",
            "failure": "The machine slips to SOUP during the photographs. You're sued by the bride's mother.",
            "critical_failure": "A blizzard buries the whole wedding party. They're dug out on day three. Nobody pays you, and you pay for the new dress and the cake.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L", "stress": "+S"},
            "failure_effects": {"money": "-M"},
            "text_variants": [
                {
                    "conditions": {"partner": ["married"]},
                    "success": "You remember your own day, and set it to perfect for every couple. {partner} carries the dustbin.",
                    "failure": "The bride's mother asks what the weather was at your wedding. {partner} says 'soup', and you're sued.",
                }
            ],
            "critical_failure_effects": {"social": -30},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Unplug it and leave the weather alone",
            "description": "The weather has enough problems.",
            "critical_success": "You unplug it and a double rainbow appears, which you choose to believe is the sky saying thank you.",
            "success": "The cloud drifts away. Normal weather returns. You have a nice bowl of soup to celebrate.",
            "mild_success": "The cloud leaves, though it smells of leeks for a few days.",
            "mild_failure": "The cloud stays. It follows you to work. It drizzles on you in meetings.",
            "failure": "The machine keeps going after you unplug it. It now runs on pure anger.",
            "critical_failure": "The cloud gets upset and moves in for good over your bed.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "The cloud stays. It follows you everywhere. It drizzles on you in the bath.",
                },
                {
                    "conditions": {"happened": [{"event": "super_wishing_well_returns"}]},
                    "success": "The cloud drifts off towards the village well. Not your problem. You have a nice bowl of soup.",
                    "failure": "The cloud hands in a form at the wishing well's returns desk, and is sent back to you.",
                },
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "critical_failure_effects": {"happiness": -25, "health": -15},
        },
    ],
}
