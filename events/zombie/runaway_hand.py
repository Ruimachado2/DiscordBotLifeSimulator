# The Runaway Hand
# Your hand has fallen off. It seems to have plans of its own.

EVENT = {
    "id": "zombie_runaway_hand",
    "forms": ["zombie"],
    "title": "The Runaway Hand",
    "description": (
        "You wake up to find your right hand has come off in the night. "
        "That's fine. It happens.\n\n"
        "What's less fine is that it's scuttling across the kitchen on "
        "its fingers, with your bus pass, towards the cat flap."
    ),
    "options": [
        {
            "label": "Chase it down the road",
            "description": "It's got your bus pass. This is war.",
            "critical_success": "You catch the hand at the bus stop, give it a firm talking-to and sew it back on. It's never been better behaved.",
            "success": "You catch it by the postbox and take it home in your pocket.",
            "mild_success": "You catch it, but it's already spent your bus pass on a trip to the seaside and back.",
            "mild_failure": "It gets on a bus. You chase the bus. You lose. The hand waves out of the window.",
            "failure": "You trip over the kerb chasing it and lose a foot too. Now they're both off together.",
            "critical_failure": "You chase it across the dual carriageway. It makes it. Most of you doesn't.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "health": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Chased their own runaway hand across the dual carriageway. The hand made it",
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Lure it back with a biscuit",
            "description": "Everyone loves a custard cream.",
            "critical_success": "The hand comes straight back, climbs onto your wrist and clicks into place. You share the biscuit.",
            "success": "It comes back for the biscuit. You grab it. It sulks for an hour.",
            "mild_success": "It takes the biscuit and comes back, but crumbs everywhere.",
            "mild_failure": "It takes the biscuit and runs off with it. Clever hand.",
            "failure": "It takes the whole packet and disappears under the floorboards.",
            "critical_failure": "It steals the biscuits, your keys and your phone, and texts your ex at 3am.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Let it go and live its life",
            "description": "If you love something, set it free.",
            "critical_success": "Weeks later, a postcard arrives from the hand. It's become a famous hand model abroad and sends you money.",
            "success": "You learn to do everything left-handed. It's quite freeing.",
            "mild_success": "You manage, but buttering toast is now a two-hour job.",
            "mild_failure": "You keep seeing the hand around town, waving at you from bins. It's unsettling.",
            "failure": "The hand joins a gang of other runaway hands. They graffiti your front door.",
            "critical_failure": "The hand comes back at night and keeps flicking your ear while you sleep. For weeks.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "+S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
        {
            "label": "Put up 'missing hand' posters",
            "description": "With a photo. Reward offered.",
            "critical_success": "The whole town joins the search. A little girl finds it in the park and it's returned with a bow on.",
            "success": "A neighbour finds your hand in the garden centre. It was looking at roses.",
            "mild_success": "It's found, but you pay the reward to a man who says he 'spotted it'. He didn't.",
            "mild_failure": "Six people bring you six hands. None of them are yours. Where are these coming from?",
            "failure": "The police want to know why you're missing a hand. And why you aren't bleeding.",
            "critical_failure": "The posters bring a zombie hunter to your door, holding your hand. And a cricket bat.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "health": "+M"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
    ],
}
