# The Beige Menace Returns
# Follow-up to spider_villain_pitch: he's back, and he's got the town clock.

EVENT = {
    "id": "spider_beige_rematch",
    "followup_only": True,
    "title": "The Beige Menace Returns",
    "description": (
        "At midnight the town clock strikes thirteen. Up on the clock "
        "face, a figure in a beige cape is painting over the numbers.\n\n"
        "'When it strikes fourteen,' he booms through a beige megaphone, "
        "'the whole town turns beige. Forever!' It's not clear how that "
        "works. Nobody wants to find out."
    ),
    "options": [
        {
            "label": "Swing up and stop the clock",
            "description": "Grab the minute hand. Hold on tight.",
            "critical_success": "You web the clock hands together, catch the Menace mid-air and hang him from the town sign. The mayor gives you the key to the town.",
            "success": "You stop the clock just in time. The Menace flees across the rooftops, cape flapping.",
            "mild_success": "You stop the clock, but it's now stuck at thirteen o'clock. The town gets used to it.",
            "mild_failure": "The minute hand sweeps you off the clock face into the bandstand. The Menace gets away.",
            "failure": "The clock strikes and the bell knocks you flat. The town hall is beige. You ache all over.",
            "critical_failure": "The minute hand catches your cape and spins you round until morning. The whole town watches over breakfast.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L", "health": "-S"},
            "failure_effects": {"health": "-XL", "happiness": "-S"},
            "deadly": "Struck by the town clock's minute hand at quarter past heroics",
        },
        {
            "label": "Cut the power to the clock",
            "description": "Find the fuse box. Be clever about it.",
            "critical_success": "You flip the switch and his megaphone dies mid-boast. He climbs down in a sulk and hands himself in.",
            "success": "The clock stops dead. The Menace stamps his foot and leaves.",
            "mild_success": "The clock stops, and so do all the streetlights. Everyone gets home in the dark, but not beige.",
            "mild_failure": "You flip the wrong switch and turn on the town's Christmas lights. In June.",
            "failure": "You get a nasty shock from the fuse box. Your hair stands up for a week.",
            "critical_failure": "You fuse the whole town's electricity. The Menace escapes and the council sends you the bill.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-M", "money": "-S"},
        },
        {
            "label": "Rally the town to paint it back",
            "description": "If he beiges it, you'll colour it in.",
            "critical_success": "The whole town turns out with brushes. By dawn everything is brighter than it ever was. The Menace retires in shame.",
            "success": "A night of community painting. The town ends up happier, and quite a lot more purple.",
            "mild_success": "People help, but it's a bit patchy. Half the high street is now orange.",
            "mild_failure": "Only your neighbour turns up, with one tin of magnolia. That's barely better.",
            "failure": "Nobody comes. You paint the town hall alone and fall asleep in a paint tray.",
            "critical_failure": "The Menace swaps your paint for beige. You spend all night making the town beiger.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Stay in bed",
            "description": "Someone else can save the town this time.",
            "critical_success": "The Menace slips on his own paint and sticks to the clock. The council find him in the morning. You slept brilliantly.",
            "success": "The clock strikes fourteen and nothing happens. It was all a bluff. You had a lovely sleep.",
            "mild_success": "You sleep through it. In the morning only the town hall is beige. It suits it.",
            "mild_failure": "You wake up and your house is beige. Only your house. It feels personal.",
            "failure": "The whole street is beige by morning. Everyone knows you were supposed to stop it.",
            "critical_failure": "You wake up beige. Your sheets are beige. Your houseplants are beige. The Menace has left a thank-you note.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
        },
    ],
}
