# Starts the bailiffs' hunt (data/wanted.py): art the council didn't ask for.

EVENT = {
    "id": "wanted_rude_mural",
    "faction": "council",
    "title": "A Blank Council Wall",
    "description": (
        "The council has just painted the side of the town hall a fresh, bright grey. "
        "It is enormous. It is perfect. You happen to have six tins of paint in the shed "
        "from a project you never finished.\n\n"
        "The council has been quite rude to you lately."
    ),
    "options": [
        {
            "label": "Paint a rude mural of the mayor",
            "description": "Art is protest. Protest is art. Mayor {mayor} has a big nose.",
            "critical_success": "Your mural is a masterpiece. The whole town loves it and everyone shares it online. The bailiffs are now looking for you with a warrant, and they're secretly impressed.",
            "success": "By dawn Mayor {mayor} is three storeys tall with a nose like a parsnip. The town laughs for a week. The bailiffs are looking for you.",
            "mild_success": "It's rough, but everyone can tell it's Mayor {mayor}. The council sends the bailiffs to find the artist.",
            "mild_failure": "You run out of paint halfway. It looks like a sad potato. A night watchman takes your name and you pay a fine.",
            "failure": "A council van pulls up while you're on the ladder. You pay a big fine and have to scrub it off yourself.",
            "critical_failure": "You fall off the ladder, head first into an enormous tin of council-grey paint, and stick there. The mayor has you left up as a warning.",
            "checks": {"happiness": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"money": "-M", "health": -15},
            "sets": {"flags": ["wanted_bailiffs"], "rep": {"council": "-2"}},
            "deadly": "Fell head first into a tin of council grey",
        },
        {
            "label": "Paint something lovely",
            "description": "Flowers. A sunset. A nice dog.",
            "critical_success": "Your mural of a giant golden retriever wins a town prize. The council pretends it was their idea.",
            "success": "The nice dog mural makes people smile on their way to work. Nobody complains.",
            "mild_success": "It's a bit wonky, but people like it anyway.",
            "mild_failure": "The dog looks more like a sofa. People are confused, not angry.",
            "failure": "The council paints over it by lunchtime and sends you a polite letter.",
            "critical_failure": "The council fines you for 'being cheerful without permission'. The letter is very long.",
            "checks": {"intelligence": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Write a stern letter instead",
            "description": "In capital letters. With a ruler.",
            "critical_success": "Your letter is read out at the council meeting. Two councillors resign. You are a local hero.",
            "success": "The council writes back and actually agrees with you about the bins. Victory.",
            "mild_success": "You get an automatic reply. It's something.",
            "mild_failure": "No reply. You check the post every morning for a month.",
            "failure": "Your letter is returned, marked 'TOO ANGRY'.",
            "critical_failure": "The council puts you on a list. You're not sure which list. You think about it all the time.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Go home",
            "description": "The wall can stay grey. Like your life.",
            "critical_success": "On the way home you suddenly feel calm. The wall never really mattered.",
            "success": "You have a quiet evening and forget all about it.",
            "mild_success": "You go home, a little disappointed in yourself, but rested.",
            "mild_failure": "You lie awake thinking about the wall.",
            "failure": "Someone else paints a rude mural that night, and it's worse than yours would have been.",
            "critical_failure": "Someone else paints a rude mural of YOU that night. Everyone loves it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
