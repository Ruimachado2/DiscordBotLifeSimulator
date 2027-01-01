# The park roundabout, and a dare to spin it until someone gives up.

EVENT = {
    "id": "dare_roundabout_spin",
    "stages": ["teen", "young_adult"],
    "title": "The Roundabout Record",
    "description": (
        "The playground roundabout in the park has been oiled by someone with a grudge against "
        "gravity. Three people on the bench say they'll give you a fiver if you lie in the middle "
        "and last a full five minutes while they spin it.\n\n"
        "A toddler is waiting for a turn and looking at you with open disapproval."
    ),
    "options": [
        {
            "label": "Lie in the middle and take it",
            "description": "Look at the sky. Think of nothing.",
            "critical_success": "You survive eleven minutes and climb off perfectly steady. The bench people clap and the toddler asks for your autograph.",
            "success": "Five minutes, not a wobble. You stand up, walk in a straight line and collect your fiver.",
            "mild_success": "You last five minutes and then walk sideways into a bin. The fiver is still yours.",
            "mild_failure": "You give up at four minutes and lie on the grass, clutching it like a lifeboat.",
            "failure": "You are sick behind the swings and the toddler gets the next turn.",
            "critical_failure": "You are sick, then fall off, then the roundabout comes back round and bumps you. The toddler films it.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_revolving_door"}]},
                    "success": "After the bank's revolving door, five minutes on a roundabout is a lie-down. You collect your fiver.",
                    "failure": "It's the bank door all over again. You are sick behind the swings and the toddler gets the next turn.",
                },
            ],
            "critical_failure_effects": {"health": -25, "happiness": -20},
        },
        {
            "label": "Spin it yourself instead",
            "description": "Be the engine, not the passenger.",
            "critical_success": "You run so fast the roundabout hums. The whole bench joins in and you end up the park's unofficial starter.",
            "success": "A good, steady push. People cheer and the dog walkers admire your calves.",
            "mild_success": "You get it going nicely, then run out of puff. Still, it keeps turning without you.",
            "mild_failure": "You trip on the first lap and the roundabout carries on, mocking you.",
            "failure": "You let go at the wrong moment and it clips your shin on the way past.",
            "critical_failure": "The roundabout hits your knee, then your other knee, then the bench. A pensioner offers you a plaster.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Just have a go on the swings",
            "description": "A sensible option, sort of.",
            "critical_success": "You swing so high you get a view of the whole town, and spot your keys on a roof you had been missing for a week.",
            "success": "A lovely swing. The wind in your hair, the stress falling off you.",
            "mild_success": "It's peaceful until you realise the seat is a bit small. You carry on regardless.",
            "mild_failure": "The chain pinches your fingers. You sit there sulking at a swing.",
            "failure": "A child asks if you want to get off. You do not, but you do.",
            "critical_failure": "The swing makes a noise like a goose and every parent turns round. You leave quietly.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Take the toddler's side",
            "description": "Let the little one have the turn.",
            "critical_success": "The toddler's mum gives you a sticker, a slice of cake and the sort of look people save for heroes.",
            "success": "The toddler has a lovely time. Everyone on the bench decides you're all right.",
            "mild_success": "The toddler enjoys it, but does not say thank you. You feel a bit used.",
            "mild_failure": "The toddler wants a second go, then a third. You are now the roundabout attendant.",
            "failure": "The toddler cries anyway because the roundabout is going too slowly.",
            "critical_failure": "The toddler cries, the bench people laugh at you and someone's dog bites your sandwich.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "critical_failure_effects": {"social": -20},
        },
    ],
}
