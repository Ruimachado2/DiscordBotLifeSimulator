# The Spoiled Episode

EVENT = {
    "id": "rel_spoiled_episode",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Last Episode, Spoiled",
    "description": (
        "You and {partner} have a rule: one episode a night of your show, "
        "together, no exceptions.\n\n"
        "Tonight you discover that {partner} has watched the finale. Alone. "
        "On the bus. They are trying to look innocent, and they are "
        "humming the theme tune in a very guilty key."
    ),
    "options": [
        {
            "label": "Demand a full confession",
            "description": "Every scene. In order.",
            "critical_success": "{partner} confesses everything and cries about the ending. You cry too. It's the best episode of the show you've ever had, and you didn't even watch it.",
            "success": "{partner} admits it all, with sound effects. You forgive them, and the finale somehow sounds better live.",
            "mild_success": "They confess most of it. You decide to still watch the actual one, to see how bad they were at telling it.",
            "mild_failure": "{partner} only confesses the boring bits. You are still furious about the other bits.",
            "failure": "{partner} accidentally says out loud who did it. You are now a person who knows who did it.",
            "critical_failure": "{partner} spoils the ending, the next series and, somehow, the plot of a show you've not started. You sit in silence for an evening.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Watch it yourself, tonight",
            "description": "Two can play at that game.",
            "critical_success": "You watch the whole finale, with snacks, in a blanket fort. {partner} cannot believe your cool. It's honestly a lovely evening and you both laugh.",
            "success": "You watch it alone, and it's brilliant. {partner} is jealous, and you gloat quietly.",
            "mild_success": "You watch it. It's fine. You wish you'd had someone to gasp at it with.",
            "mild_failure": "You fall asleep in the middle of the big twist and have to rewatch the next day.",
            "failure": "You watch the finale and it's rubbish. You feel cheated, and {partner} gloats from behind a cushion.",
            "critical_failure": "The finale is the worst episode ever made, and you now both have to live with it separately.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_remote_hoarder",
                                "option": "search_the_cardigan",
                                "outcome": "win",
                                "within_days": 30,
                            }
                        ]
                    },
                    "success": "The remote is exactly where it was last time: the cardigan. You watch the finale alone, in the cardigan. Victory is complete.",
                    "failure": "{partner} has moved the remote out of the cardigan to somewhere new. You watch the finale at midnight on your phone, and it's rubbish.",
                }
            ],
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Declare a revenge series",
            "description": "You'll start a new show without them.",
            "critical_success": "The new show is wonderful and you're a day ahead. {partner} begs to join, and you grant it after a long dramatic pause.",
            "success": "You start a very good new show and refuse to say anything about it. {partner} spends the week sulking in a lovely way.",
            "mild_success": "You start a new show. It's okay. You sort of miss the old routine.",
            "mild_failure": "The new show turns out to be about a sad lighthouse, and you cry in front of {partner}, who comforts you.",
            "failure": "{partner} starts the new show first, and now you're both behind on two series.",
            "critical_failure": "You both start new shows separately and discover on the same night that you've watched the same one, alone, on two phones, at the same time.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let it go",
            "description": "It's just a show. Probably.",
            "critical_success": "You let it go so gracefully that {partner} is moved. They make you tea and promise never to watch ahead, ever. It lasts nearly a month.",
            "success": "You take a deep breath and move on. {partner} makes you dinner to say sorry.",
            "mild_success": "You say 'it's fine', in a voice that is not fine, and the evening carries on.",
            "mild_failure": "You say it's fine. You say it three more times, over several days.",
            "failure": "You say it's fine, then silently remove their name from the show's watchlist.",
            "critical_failure": "You say it's fine. At 3am you are found in the kitchen, whispering the theme tune to the fridge.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
