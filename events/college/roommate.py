# The Roommate From Hell

EVENT = {
    "id": "roommate",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Roommate From Hell",
    "description": (
        "Your new roommate throws parties every night, eats your food "
        "and leaves dirty dishes in the sink for a week. Last night "
        "someone you've never met was asleep in your bed.\n\n"
        "This can't go on."
    ),
    "options": [
        {
            "label": "Talk it out",
            "description": "Sit down and set some ground rules.",
            "critical_success": "Your roommate apologises, cleans the whole flat and starts cooking dinner for you both. Best friends, instantly.",
            "success": "Your roommate apologises. You even become friends.",
            "mild_success": "Your roommate says sorry with a bag of chips and you end up friends, though they only follow one rule: no strangers in your bed. The dishes stay.",
            "mild_failure": "They agree, and the next party is 'only a small one'. There are forty people and a goat.",
            "failure": "They nod along and change absolutely nothing.",
            "critical_failure": "They hear 'ground rules' as a party theme and throw a Rules Party in your honour. It goes on until Tuesday.",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Your roommate apologises, cleans the whole flat and starts cooking dinner for you both. {friend} is invited round to see it, because nobody would believe it.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-M"},
            "sets": {"flags": ["best_friend"]},
        },
        {
            "label": "Complain to the housing office",
            "description": "Let the professionals deal with it.",
            "critical_success": "The housing office moves your roommate to another building within a day. You get the flat to yourself and a written apology.",
            "success": "The housing office gives your roommate a final warning. Peace at last.",
            "mild_success": "Your roommate gets a warning, and now leaves passive-aggressive notes instead of dirty dishes. It's an improvement.",
            "mild_failure": "The office loses your complaint form. You fill it in again. The parties carry on in the meantime.",
            "failure": "The paperwork takes months, and your roommate finds out you complained.",
            "critical_failure": "The housing office sends the final warning to you by mistake. Your roommate frames it and hangs it in the kitchen.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
        {
            "label": "Join the parties",
            "description": "If you can't beat them...",
            "critical_success": "You throw the best party the building has ever seen. Even the housing office staff turn up. You're a legend.",
            "success": "You become the most popular person in the building.",
            "mild_success": "You're popular now, but someone new sleeps in your bed every night and they all call you 'mate'.",
            "mild_failure": "You last until midnight, then spend the rest of the night trying to sleep in the bath.",
            "failure": "You fall behind on coursework, your report card suffers and you feel terrible every morning.",
            "critical_failure": "You wake up on the roof in someone else's shoes, ten minutes before a lecture, with no idea which building you're on.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"academics": "-S", "stress": "+S"},
            "failure_sets": {"flags": ["mood_hungover"]},
        },
        {
            "label": "Move out",
            "description": "Find a room somewhere else.",
            "critical_success": "Your new room is quiet and sunny, and the neighbour bakes. You sleep like a log and finally have a fridge shelf to yourself.",
            "success": "Your new room is small but quiet. You finally sleep.",
            "mild_success": "The new room is quiet, apart from a radiator that clanks at 4 a.m. like a ghost with a spanner. Still better.",
            "mild_failure": "You lose half the deposit, and the new room has a dripping tap that keeps you up at night.",
            "failure": "You lose your deposit and the new place has mould.",
            "critical_failure": "You lose your deposit, and your new neighbour turns out to be your old roommate's cousin. The parties have followed you.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "happiness": "+S", "money": "-S"},
        },
    ],
}
