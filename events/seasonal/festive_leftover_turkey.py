# The Fourth Day of Turkey

EVENT = {
    "id": "season_festive_leftover_turkey",
    "season": "festive",
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Fourth Day of Turkey",
    "description": (
        "The shop only had the big one left. The fridge contains a turkey the size of a toddler, and this is the fourth day you have been eating it.\n\n"
        "It has been a sandwich, a curry, a pie and a soup. It looked at you this morning with something close to pity."
    ),
    "options": [
        {
            "label": "Invent a new turkey dish",
            "description": "Yet another one.",
            "critical_success": "You make turkey-and-cranberry dumplings. They are so good you write the recipe on the fridge and it is quoted for years.",
            "success": "Turkey tacos with sprout salsa. It sounds terrible and tastes marvellous.",
            "mild_success": "The new dish is perfectly all right. The turkey looks slightly smaller.",
            "mild_failure": "A turkey trifle. You had a vision. The vision was wrong.",
            "failure": "You fry the turkey in the wrong oil. The kitchen smells like a Christmas dinner that has given up.",
            "critical_failure": "The turkey pizza sets off your smoke alarm, and then the neighbours' alarm joins in. Everyone is at the door.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "health": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Give it away",
            "description": "Someone out there is hungry.",
            "critical_success": "Half the street turns up with tubs. You are a hero, and four people bring you cake as thanks.",
            "success": "A friend takes a lot of turkey and gives you a very decent chutney. A fair deal.",
            "mild_success": "A neighbour takes some of it and looks grateful in a worried way.",
            "mild_failure": "The first person you ask also has a turkey. You swap leftovers. Nobody wins.",
            "failure": "Everyone you offer it to has a turkey of their own. It is the national problem.",
            "critical_failure": "You leave a parcel on a stranger's step with a note. The stranger is a vegetarian and writes back, at length.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "standing": {"mild_success": {"neighbours": "+1"}},
        },
        {
            "label": "Face it down with a salad",
            "description": "Health from here on.",
            "critical_success": "The salad is a triumph. You feel lighter, brighter and entirely unlike a person who ate four days of turkey.",
            "success": "A decent bowl of greens. You feel a bit smug and a lot less full.",
            "mild_success": "Salad is eaten. You still check the fridge twice for a stray piece of stuffing.",
            "mild_failure": "The salad is a lettuce leaf and a tomato. You are hungry in an hour.",
            "failure": "You eat the salad, then the turkey, then what is left of the stuffing. It was a solid plan until it was not.",
            "critical_failure": "The salad had been in the fridge since before the turkey. It has gone strange. You regret everything.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "happiness": "-S"},
        },
        {
            "label": "Bin it and order a takeaway",
            "description": "Enough is enough.",
            "critical_success": "The takeaway arrives piping hot, early, and with free naan. It is the best meal you have had all week.",
            "success": "Curry and a film. The turkey is gone and you do not feel guilty. Much.",
            "mild_success": "The takeaway is fine. The bin looks at you as if you have let it down.",
            "mild_failure": "The takeaway is cold by the time it arrives and the turkey would have been better.",
            "failure": "You pay far too much for a very small curry, plus an extra 'Christmas charge'. The turkey seems to laugh from the bin.",
            "critical_failure": "The bin lid will not close on the turkey and the fox is already outside, waiting. You pay for the takeaway and the fox pays for nothing.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M"},
        },
        {
            "label": "Shrink the turkey",
            "description": "It worked on the bills.",
            "critical_success": "One zap and it's a tiny party snack, perfectly cooked. You eat it, and December is saved. You've never felt so free.",
            "success": "The turkey is now one modest dinner. You eat it and it's over.",
            "mild_success": "It shrinks to chicken size. Progress.",
            "mild_failure": "You miss and shrink the cranberry sauce.",
            "failure": "It grows.",
            "critical_failure": "It grows, and takes the fridge with it.",
            "conditions": {
                "happened": [
                    {"event": "invent_shrink_ray", "option": "shrink_your_bills", "outcome": "win"}
                ]
            },
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20},
        },
    ],
}
