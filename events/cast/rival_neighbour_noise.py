# Living next door to the rival: the noise.

EVENT = {
    "id": "cast_rival_neighbour_noise",
    "faction": "neighbours",
    "title": "Through the Wall",
    "description": (
        "It's one in the morning and {rival}, your next-door neighbour, has taken up the "
        "tuba. They are practising against the wall your pillow is on.\n\n"
        "They're already annoyingly good at it."
    ),
    "conditions": {"cast": {"rival": "met"}, "flags": ["rival_neighbour"]},
    "weight": 6,
    "options": [
        {
            "label": "Bang on the wall",
            "description": "The traditional method.",
            "critical_success": "You bang out such a perfect rhythm that {rival} stops, listens and goes to bed feeling beaten.",
            "success": "Three good thumps and the tuba goes quiet. Sleep at last.",
            "mild_success": "{rival} stops after twenty minutes of you banging. Call it a win.",
            "mild_failure": "{rival} treats your banging as a drum part and plays along until three.",
            "failure": "Your picture frames fall off the wall. The tuba carries on.",
            "critical_failure": "Your fist goes through the wall. {rival} looks through the hole and keeps playing, directly at you. The plasterer's bill is yours.",
            "checks": {"health": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": -15},
            "sets": {"cast": {"rival": "-1"}},
            "money_lost": {"critical_failure": -120, "failure": "-XS"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Learn a louder instrument",
            "description": "Bagpipes. Obviously.",
            "critical_success": "Your bagpipes are so dreadful and so loud that {rival} posts the tuba through your door as a surrender. The nights are yours again.",
            "success": "One blast of the pipes and {rival} agrees that nobody plays after ten. That includes you.",
            "mild_success": "You play louder than them for an hour. Nobody sleeps, but you feel you won.",
            "mild_failure": "{rival} is delighted and suggests a duet.",
            "failure": "You can't get a sound out of the pipes. {rival} leans round the door to show you how.",
            "critical_failure": "The whole street wakes up and agrees that the problem is you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"cast": {"rival": "-1"}},
            "critical_success_sets": {"flags": ["-rival_neighbour"]},
        },
        {
            "label": "Ask them nicely to stop",
            "description": "In your dressing gown, with dignity.",
            "critical_success": "{rival} admits they can't sleep either. You share cocoa, and they swap the tuba for knitting. Living next door is suddenly fine.",
            "success": "{rival} mutters an apology and puts the tuba away. A small miracle.",
            "mild_success": "{rival} agrees to play more quietly. A quiet tuba is still a tuba.",
            "mild_failure": "{rival} says practice makes perfect, and you wouldn't understand.",
            "failure": "{rival} closes the door on you and plays a loud victory tune.",
            "critical_failure": "You lock yourself out in your dressing gown. {rival} won't open up until the piece is finished. It's long.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "sets": {"cast": {"rival": "+2"}},
            "critical_success_sets": {"flags": ["-rival_neighbour"]},
        },
    ],
}
