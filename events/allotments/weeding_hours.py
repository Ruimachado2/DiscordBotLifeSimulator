# Weeding for the Over-Sixties

EVENT = {
    "id": "allot_weeding_hours",
    "stages": ["teen"],
    "title": "Volunteer Weeding Morning",
    "description": (
        "You have been volunteered to weed an elderly gentleman's allotment. "
        "He will supervise from a chair. Nobody has said which things are the weeds."
    ),
    "options": [
        {
            "label": "Pull up anything leafy",
            "description": "Speed over accuracy.",
            "critical_success": "By pure luck you remove every weed and nothing else. He says you have a special talent.",
            "success": "The bed looks tidy and only one radish was harmed.",
            "mild_success": "Mostly weeds, some carrots. He eats the carrots and says nothing.",
            "mild_failure": "You pull up half the onions and pop them back upside down.",
            "failure": "That was the asparagus. It took him three years.",
            "critical_failure": "You uproot the lot. He just stares, and keeps staring.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
        {
            "label": "Ask about every plant",
            "description": "Every single one.",
            "critical_success": "He has waited years to be asked. You leave knowing everything and holding a bag of seed potatoes.",
            "success": "You learn a lot and he enjoys himself enormously.",
            "mild_success": "You learn about six plants before he nods off.",
            "mild_failure": "Each answer is a long story, and then there is another one.",
            "failure": "He thinks you are making fun of him and goes quiet.",
            "critical_failure": "He gives you homework about cabbages and means to check it.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
        },
        {
            "label": "Negotiate a tip first",
            "description": "Weeding is skilled work.",
            "critical_success": "He admires your nerve and tips you handsomely before you touch a leaf.",
            "success": "You agree terms, do the job and pocket the tip.",
            "mild_success": "He tips you in coins and boiled sweets.",
            "mild_failure": "He offers a marrow instead. You carry it home in shame.",
            "failure": "He says in his day you weeded for the love of it. You now do.",
            "critical_failure": "You end up buying him a flask lid you broke while haggling.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
