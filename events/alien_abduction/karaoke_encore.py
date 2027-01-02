# Your Karaoke Reached Space

EVENT = {
    "id": "alien_karaoke_encore",
    "stages": ["young_adult", "adult"],
    "weight": 0.4,
    "title": "Your Karaoke Reached Space",
    "description": "At the pub karaoke you sing a big love song so loudly that it bounces off a satellite and reaches some passing alien ships. They loved it.\n\nThe biggest alien ship is now floating over the pub. A message flashes on the karaoke screen: 'ONE MORE SONG. OR ELSE.'",
    "options": [
        {
            "label": "Sing one more song",
            "key": "sing_the_encore",
            "description": "Give the galaxy what it wants.",
            "critical_success": "Your second song is so good the aliens cry tears of light. They leave a golden microphone on the bar for you.",
            "success": "The aliens love it and flash their lights in applause. The pub gives you free drinks for a month.",
            "mild_success": "You crack on the high note. The aliens politely clap with some of their hands.",
            "mild_failure": "You forget the words. The aliens start booing in a frequency only dogs can hear.",
            "failure": "Your voice goes completely. The aliens send down a throat sweet the size of a melon.",
            "critical_failure": "You sing so badly the aliens invade to get back at you, but only the pub, and only for an evening.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "sing_a_power_ballad",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You did it on the night ferry in a gale, you can do it for a mothership. The aliens flash their lights and the pub gives you free drinks for a month.",
                    "failure": "Your voice goes completely, just when the crowd on the boat said it never would. The aliens send down a throat sweet the size of a melon.",
                },
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "The fleet already owns the single. They know every word, and the pub gives you free drinks for a month.",
                    "failure": "Your professional voice gives out. The record company would not be pleased. A giant throat sweet comes down.",
                },
            ],
        },
        {
            "label": "Make the whole pub sing",
            "description": "Safety in numbers.",
            "critical_success": "The whole pub sings in perfect harmony. The aliens sign you all to a record deal across seven galaxies.",
            "success": "It's a magnificent singalong. The fleet sways in time and flies off happy.",
            "mild_success": "It's a bit of a mess, but the aliens seem to like the enthusiasm.",
            "mild_failure": "Half the pub sings a different song. The aliens are confused and stay all night.",
            "failure": "The pub refuses and points at you. You sing alone.",
            "critical_failure": "The pub sings so badly that the aliens beam the karaoke machine up and leave you all in silence for ever.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "stress": "-S"},
        },
        {
            "label": "Unplug the karaoke machine",
            "description": "Pull the plug and run.",
            "critical_success": "The fleet sighs, understands, and leaves. The landlord says you're a hero.",
            "success": "The mothership hangs around for an hour, then gives up and leaves.",
            "mild_success": "The machine keeps playing even unplugged. It's choosing songs by itself now.",
            "mild_failure": "The aliens plug it back in from space.",
            "failure": "The aliens are furious and steal the pub sign. Now nobody can find the pub.",
            "critical_failure": "The aliens beam you up and make you sing on their ship, for three days, on a loop.",
            "critical_failure_effects": {"health": -25},
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Charge them for tickets",
            "conduct": "selfish",
            "description": "Talent should be paid.",
            "critical_success": "The aliens pay in gemstones. You're the richest karaoke singer in the solar system.",
            "success": "They pay in strange silver coins that a jeweller buys for a decent price.",
            "mild_success": "They pay in buttons. Alien buttons, but still buttons.",
            "mild_failure": "They pay with a note promising money later, which only works on Saturn.",
            "failure": "They decide the ticket price is an insult and fine you instead.",
            "critical_failure": "They agree, then bill you for the use of their ears. It costs more than you've ever had.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
