# Laundry Day
# Your web turns out to be very handy around the house. Too handy.

EVENT = {
    "id": "spider_web_laundry",
    "conditions": {"flags": ["spider_powers"]},
    "title": "Laundry Day",
    "description": (
        "The washing line has snapped and it's about to rain. You glance "
        "at your wrists. You glance at the soggy pile of pants.\n\n"
        "Next door's net curtain twitches. They've been waiting for "
        "something like this for years."
    ),
    "options": [
        {
            "label": "Web up a new washing line",
            "description": "Strong, sticky, free.",
            "critical_success": "Your web line is so strong it holds the washing through a storm. The neighbours ask to borrow it. You start a small business.",
            "success": "The washing dries beautifully on your web. Everything smells faintly of silk.",
            "mild_success": "The washing dries, but it's all stuck to the line now. You wear your jumper with a bit of web on the sleeve all week.",
            "mild_failure": "A pigeon gets caught in the web and stays for lunch. It does not leave. It now lives with you.",
            "failure": "The washing sticks to the web so firmly you have to cut your shirts free. They look like lace now.",
            "critical_failure": "The web catches the wind and launches your entire wardrobe across the town. A scarecrow three fields away is wearing your best coat.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "money": "+S"},
            "failure_effects": {"money": "-S", "happiness": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Web the neighbour's curtain shut",
            "description": "Nosy people get what they deserve.",
            "critical_success": "The curtain stays shut for a month. Next door decides their house is haunted and moves to the coast. You get a much quieter street.",
            "success": "The curtain won't budge. You hang your washing in peace. Next door is not amused.",
            "mild_success": "The curtain stays shut, but next door just watches you through the letterbox instead.",
            "mild_failure": "You miss and web their cat to the windowsill. The cat is fine but furious, and so is the neighbour.",
            "failure": "The neighbour sees the whole thing and reports you to the residents' committee for 'sticky behaviour'.",
            "critical_failure": "You web their window, their door and somehow their car. The fire brigade gets them out. Everyone knows it was you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "standing": {"failure": {"neighbours": "-1"}, "mild_failure": {"neighbours": "-1"}},
            "sets": {"rep": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Take it all to the launderette",
            "description": "Like a normal person. With normal wrists.",
            "critical_success": "The launderette's tumble dryer gives you a free extra spin, and a stranger there turns out to be a lovely new friend.",
            "success": "Clean, dry washing and a nice sit down. Normal life has its charms.",
            "mild_success": "Your washing is dry, but someone's red sock got in. Everything is pink. It's quite a nice pink.",
            "mild_failure": "You fall asleep at the launderette and miss the bus. You walk home in the rain with a bag of very wet, very clean pants.",
            "failure": "The machine eats a whole load. All your socks are gone. The launderette denies all knowledge.",
            "critical_failure": "Your web wrists twitch nervously and you glue a stranger to the dryer door. You spend the afternoon apologising to their solicitor.",
            "checks": {"money": 1},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Do nothing, let it rain",
            "description": "Wet pants are tomorrow's problem.",
            "critical_success": "The rain stops just in time and a warm wind dries everything. The universe clearly approves of laziness.",
            "success": "You have a nap. The washing gets rained on, then dries in the sun. It all works out.",
            "mild_success": "The washing is a bit damp, but you got a lovely nap out of it.",
            "mild_failure": "The washing sits in the rain for three days and starts to smell like a pond.",
            "failure": "A fox makes a bed in your washing pile. Your clothes now belong to the fox.",
            "critical_failure": "The washing goes mouldy, the mould grows legs and the mould now pays no rent. You have a lodger.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
        },
    ],
}
