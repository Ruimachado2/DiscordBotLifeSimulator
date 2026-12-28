# The Pollen Count

EVENT = {
    "id": "season_spring_pollen_count",
    "season": "spring",
    "weight": 2,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pollen Count",
    "description": (
        "The weather forecast says the pollen count is 'extremely rude'. Your eyes are leaking, your nose is on strike and every tree in the street is showing off.\n\n"
        "Outside, a lilac bush is smiling at you. You can tell."
    ),
    "options": [
        {
            "label": "Stay in and shut every window",
            "description": "Fortress of tissues.",
            "critical_success": "You spend a whole day in a sealed room with soup and a box set. You emerge calm, clear-eyed and slightly smug.",
            "success": "You do nothing at all for a day, perfectly. The pollen throws itself at the glass in vain.",
            "mild_success": "A mostly quiet day, with some sneezes from the corner where the window does not quite close.",
            "mild_failure": "You discover the window you forgot. The pollen has been waiting for this moment.",
            "failure": "You shut the windows but a neighbour's cat gets in, covered in it. You sneeze at the cat. The cat is offended.",
            "critical_failure": "You seal the room and run out of tissues at the same time. You have to use a tea towel, then a different tea towel.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-M"},
        },
        {
            "label": "Take the tablets and go out anyway",
            "description": "You have a life to be doing.",
            "critical_success": "The tablets work perfectly and you spend a glorious afternoon among the blossom. You didn't sneeze once.",
            "success": "A good day out. You sneeze just twice, both at lovely moments.",
            "mild_success": "You get through the day with a sniffle and a hankie. Not glamorous, but you were there.",
            "mild_failure": "The tablets make you sleepy. You enjoy the park from a bench, at an angle, with your mouth open.",
            "failure": "Sneezes come in a train of fourteen. A pigeon relocates.",
            "critical_failure": "The tablets and the pollen cancel each other out and you spend two hours sleeping in a flowerbed.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+M", "health": "-S"},
        },
        {
            "label": "Take the fight to the lilac",
            "description": "A pair of shears and a grudge.",
            "critical_success": "You prune the lilac so neatly it looks like a magazine cover. The pollen count drops, and neighbours bring you biscuits.",
            "success": "You trim the worst of the bush and your nose calms down. The lilac looks smug but smaller.",
            "mild_success": "The lilac looks better, you sneeze less and it was not your lilac, which turns out to be fine.",
            "mild_failure": "The lilac loses a few branches. It holds a grudge, and so does your nose.",
            "failure": "Cutting it shakes out a cloud of pollen the size of a small weather system. You sneeze for the rest of the afternoon.",
            "critical_failure": "It was the neighbour's lilac. You are standing in their flowerbed, covered in yellow, holding shears.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"stress": "-S", "happiness": "+S", "health": "-S"},
            "standing": {
                "critical_failure": {"neighbours": "-2"},
                "critical_success": {"neighbours": "+1"},
            },
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "super_allotment_witch"}]},
                    "success": "You mention you know the witch on plot 14. The lilac shuts its own flowers at once.",
                    "failure": "The lilac also knows the witch on plot 14, and has been in touch.",
                }
            ],
        },
        {
            "label": "Make a game of the sneezing",
            "description": "Count them. Name them.",
            "critical_success": "Your friends join in a sneeze league with scoring, names and a trophy. You win with a thundering seventeen in a row.",
            "success": "You keep a tally. By teatime you are at forty-three and quite proud.",
            "mild_success": "It makes the sneezing a bit more bearable. You name the loud one Gordon.",
            "mild_failure": "Counting makes you notice every sneeze, and now you are annoyed in numbers.",
            "failure": "You lose count at nineteen and start again from zero. It is a long day.",
            "critical_failure": "A sneeze arrives while you are mid-sip. The tea goes up your nose. You are no longer playing a game.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
