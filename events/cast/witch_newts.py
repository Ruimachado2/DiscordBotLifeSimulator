# Being neighbourly with a witch.

EVENT = {
    "id": "cast_witch_newts",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human", "cast": {"witch": "met"}, "flags": ["-witch_powers"]},
    "title": "A Cup of Newts",
    "description": (
        "{witch} is on the doorstep holding an empty teacup. 'I've run out of "
        "newts,' she says, as if you'd keep some by the sugar.\n\n"
        "She is not going to leave until you do something about it."
    ),
    "options": [
        {
            "label": "Go and catch some",
            "description": "Wellies on.",
            "critical_success": "You come back with a cup of the finest newts in the county. She is so moved that she blesses your knees. They've never felt better.",
            "success": "A full cup. She nods, which from her is very high praise.",
            "mild_success": "Two newts and a very surprised snail. She takes all three.",
            "mild_failure": "You fall in the ditch and come back with a cup of ditch.",
            "failure": "The newts escape in your hallway. You'll be finding them for weeks.",
            "critical_failure": "You catch her own pet newt, Clive, and hand him over for the pot. There is a long silence.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"cast": {"witch": "-1"}},
        },
        {
            "label": "Offer a tea bag instead",
            "description": "It's nearly the same colour.",
            "critical_success": "She has never had tea from a bag. She is astonished, delighted and leaves you a charm against damp.",
            "success": "She accepts the tea bag with deep suspicion, then asks for biscuits.",
            "mild_success": "She takes it, but tells you clearly that it is not a newt.",
            "mild_failure": "She stares at the tea bag until it curls up in shame.",
            "failure": "Several old books say that offering a witch decaf is an insult. Your milk goes sour.",
            "critical_failure": "She dunks the tea bag, then you. When you surface, you're a frog.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"cast": {"witch": "+1"}},
            "failure_sets": {"cast": {"witch": "-1"}},
            "critical_failure_sets": {"form": "frog"},
        },
        {
            "label": "Pretend to be out",
            "conduct": "shifty",
            "description": "Lie flat behind the sofa.",
            "critical_success": "You lie so still that she gives up and tries next door. You find a coin and a lost sock while you're down there.",
            "success": "She leaves in the end. It only takes an hour.",
            "mild_success": "She posts the teacup through the letter box and goes.",
            "mild_failure": "She looks through the letter box and waves. You wave back.",
            "failure": "She knows you're in. She curses your kettle to boil lukewarm for a week.",
            "critical_failure": "She comes down the chimney and finds you behind the sofa. She is covered in soot and very unhappy.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"witch": "-1"}},
            "failure_sets": {"cast": {"witch": "-2"}},
        },
    ],
}
