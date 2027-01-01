# Halfway to a family: what sort of person sits at that table? Booked by engine/ambitions.py.

EVENT = {
    "id": "ambition_family_crossroads",
    "followup_only": True,
    "conditions": {"flags": ["ambition_family"]},
    "title": "The Big Table",
    "description": (
        "There's a table in the window of the charity shop. It's solid oak, it seats twelve and "
        "it has somebody else's initials carved underneath. You've been back to look at it four "
        "times.\n\n"
        "You can see the whole life around it. You can also see that you'll have to become the "
        "sort of person who has one. **Whatever you pick will stick, however the dice fall.**"
    ),
    "options": [
        {
            "label": "Buy it and invite everybody",
            "description": "An open house, for good. You'll never have a quiet Sunday again.",
            "conditions": {"money": {"min": 40}},
            "critical_success": "Fourteen people come and it seats every one of them, somehow. From now on there's always someone at your door, and you always know what to say to them.",
            "success": "The table fills up. So does the week. You find you're somebody who likes a full house.",
            "mild_success": "Nine people come and eight of them are talking. You're getting used to the noise.",
            "mild_failure": "It won't go through the door. You hold the dinner on the pavement, and people keep joining in. You're that house now.",
            "failure": "You burn the lot and order chips for twelve. They all say they'll come again, and they do, whether you like it or not.",
            "critical_failure": "The table goes through the floor during pudding, and you're paying for the floor. Everyone's fine. They're also all still coming next week.",
            "money_lost": {"critical_failure": -100},
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"personality": {"outgoing": "+1"}},
        },
        {
            "label": "Buy it for the few who matter",
            "description": "Four chairs, and the phone off the hook.",
            "conditions": {"money": {"min": 40}},
            "critical_success": "Four chairs, one candle and nobody in a hurry. You sleep better than you have in years, and you've stopped apologising for staying in.",
            "success": "It's a big table for so few people. You fill the rest of it with a jigsaw. It's perfect.",
            "mild_success": "It's quiet. It's a bit too quiet, then somebody passes the peas, and it isn't.",
            "mild_failure": "The invitations you didn't send cause some comment. You find you mind less than you used to.",
            "failure": "You end up eating at one end by yourself, twice. You decide that you don't hate it.",
            "critical_failure": "One of the few who matter brings a ukulele. You learn how firmly you can say goodnight.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "stress": "-L"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {"personality": {"outgoing": "-1"}},
        },
        {
            "label": "Leave it in the window",
            "description": "It'll be there when you're ready.",
            "critical_success": "You walk away, and feel light. The money stays in your pocket, and the shop puts a small card on the table with your name on it, just in case.",
            "success": "You leave it. There's no rush. You spend the afternoon doing exactly what you like.",
            "mild_success": "You leave it, and only walk past to check on it twice.",
            "mild_failure": "You leave it, and then dream about it. It was very reasonable about the whole thing.",
            "failure": "Somebody else buys it. You tell yourself you had nowhere to put it.",
            "critical_failure": "Somebody else buys it, and invites you to dinner. You have to sit at it and say it's lovely.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
        },
        {
            "label": "Build one yourself",
            "description": "Slower, and cheaper, and it'll have your own initials underneath.",
            "critical_success": "You build it in the yard, and people stop to watch, then to help, then to eat. It wobbles at one corner, and nobody will let you fix it.",
            "success": "It takes three weekends and it's not quite level. It's the best thing you've ever made.",
            "mild_success": "It's more of a bench. People do keep sitting on it, though.",
            "mild_failure": "You've made a very small table by sawing off one leg at a time to make them match.",
            "failure": "It falls down as soon as you let go. You now own a great deal of firewood, and one good drawer.",
            "critical_failure": "You glue yourself to it. It's a strong join. The man from next door says it's the best bit of the whole piece.",
            "checks": {"intelligence": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+S"},
            "choice_sets": {"personality": {"driven": "+1"}},
        },
    ],
}
