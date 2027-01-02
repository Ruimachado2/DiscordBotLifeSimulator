# The Opera Through the Wall

EVENT = {
    "id": "neighbour_opera_wall",
    "stages": ["young_adult", "adult"],
    "title": "The Opera Through the Wall",
    "description": (
        "Every night at 3am, the neighbour behind your bedroom wall sings "
        "opera. Loudly. Very well, actually. Tonight it's a tragic number "
        "about a sausage that lost its way.\n\n"
        "Your pictures are rattling. The pigeons outside are weeping."
    ),
    "options": [
        {
            "label": "Sing back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_karaoke_slot",
                                "option": "give_it_everything",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You give them the big high ending from karaoke night. The neighbour falls silent, then starts writing songs for you.",
                    "failure": "You give them your slow karaoke song. They sing it back, better.",
                }
            ],
            "description": "Sing together through the wall.",
            "critical_success": "Your voices blend perfectly. Someone records it through the window and you both end up on the radio.",
            "success": "You sing in tune together. The neighbour is thrilled and starts writing songs for you. Your nights are tuneful now.",
            "mild_success": "You sing back. It's not great, but the neighbour is happy to have an audience.",
            "mild_failure": "You hit a note so wrong that the opera stops. There's a long, hurt silence.",
            "failure": "You sing back and the neighbour starts singing about you. It's not flattering.",
            "critical_failure": "Your high note cracks a window across the street. The owner is a lawyer.",
            "checks": {"happiness": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Bang on the wall",
            "description": "Classic. Effective. Rude.",
            "critical_success": "One bang and the singing stops for good. A note under the door says 'Sorry! Free concert tickets inside.'",
            "success": "The singing gets quieter. Much quieter. It's now a soft, gentle lullaby, which helps you sleep.",
            "mild_success": "The neighbour takes your bangs as percussion. It's now a duet with drums.",
            "mild_failure": "The bang knocks your own shelf down. The opera carries on, sounding very pleased.",
            "failure": "You punch a hole in the wall. You can see the neighbour now. They wave and keep singing.",
            "critical_failure": "The wall comes down. You pay for a new one, and until then you share a room with an opera singer.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"money": "-S"},
            "critical_failure_effects": {"stress": 30},
            "money_lost": {"critical_failure": -250},
        },
        {
            "label": "Buy earplugs",
            "description": "The sensible option.",
            "critical_success": "The earplugs are so good you sleep very deeply. You also stop hearing your alarm, but that's tomorrow's problem.",
            "success": "Silence at last. Sweet, soft silence.",
            "mild_success": "The earplugs block most of it. You now dream about a sausage that lost its way.",
            "mild_failure": "The earplugs block everything except the opera. Somehow.",
            "failure": "The earplugs get stuck. A doctor removes them while humming the sausage song.",
            "critical_failure": "One earplug goes so far in that you hear the sea for a week.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "health": "+M", "stress": "-M"},
        },
        {
            "label": "Become their manager",
            "description": "That voice is wasted at 3am.",
            "critical_success": "You book them a show at the town hall. It sells out. You take ten per cent and a bow.",
            "success": "You get them a gig in a pub. It's a hit and they now sing at 9pm, not 3am. Everyone wins.",
            "mild_success": "You get them a gig at a garden centre. Small audience, but the plants seemed moved.",
            "mild_failure": "They agree to be managed, then ask you for money for 'costumes'. A lot of it.",
            "failure": "You book a gig and nobody comes. The singer blames you and practises louder.",
            "critical_failure": "They become famous and leave you out of the story. Your name is never mentioned in any interview.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+M"},
        },
    ],
}
