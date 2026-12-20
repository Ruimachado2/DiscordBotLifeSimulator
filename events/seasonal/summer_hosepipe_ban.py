# The Hosepipe Ban

EVENT = {
    "id": "season_summer_hosepipe_ban",
    "season": "summer",
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Hosepipe Ban",
    "description": (
        "A hosepipe ban has begun. The lawn is brown, the tomatoes are sulking and everybody on the street is watching everybody else's taps.\n\n"
        "Your bucket has never felt so important. You can hear a sprinkler somewhere. It sounds smug."
    ),
    "options": [
        {
            "label": "Water by bucket at midnight",
            "description": "Stealth gardening.",
            "critical_success": "Under the moon your garden blooms. You are the only green lawn on the street and nobody can prove a thing.",
            "success": "The tomatoes perk up and the lawn stays alive. You feel like a gardening spy.",
            "mild_success": "You save half the plants, though your back is sore. It is a fair trade.",
            "mild_failure": "You water the wrong plants in the dark, including a gnome. It looks quite pleased.",
            "failure": "You trip over the bucket and wake the whole street. The lights come on one by one.",
            "critical_failure": "You are spotted by the Neighbourhood Watch, who log the whole thing on a clipboard with great ceremony.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "fitness": "+XS", "stress": "-S"},
        },
        {
            "label": "Report the sprinkler",
            "description": "The law is the law.",
            "critical_success": "The sprinkler is switched off by the water board, who send you a thank-you card. The street suspects you, and admires you.",
            "success": "A man in a fluorescent jacket confiscates the sprinkler. You feel justice has been done.",
            "mild_success": "The sprinkler is turned off, but the owner now knows it was you.",
            "mild_failure": "The water board says it is 'a rain simulator' and within the rules.",
            "failure": "The sprinkler was an art installation. You have called the police on a sculpture.",
            "critical_failure": "It is your own sprinkler. You report yourself, and the form is very long.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS", "happiness": "+S"},
        },
        {
            "label": "Let the lawn go brown",
            "description": "Embrace the savannah.",
            "critical_success": "Your lawn turns a very handsome gold, and a magazine asks to photograph it. You are named an eco hero.",
            "success": "The lawn is brown, crisp and surprisingly restful. You sit on it with a cold drink.",
            "mild_success": "The lawn is brown but the daisies cling on. You are proud of them.",
            "mild_failure": "The lawn is brown and so is the path. It all looks a bit like a desert.",
            "failure": "A passer-by asks if you have 'given up'. You say no. You have given up.",
            "critical_failure": "The lawn is so dry that a cigarette-end of a passer-by sets a corner smouldering. The fire brigade is gentle with you.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Sell water to the street",
            "description": "Supply and demand.",
            "critical_success": "You sell out of bottled water by noon, and a pensioner tips you a fiver. You are the street's water baron.",
            "success": "A tidy sum for a few jugs. Your neighbours call it 'cheeky' and buy another.",
            "mild_success": "You sell a few bottles. People pay mostly out of pity.",
            "mild_failure": "Everybody says they will pay later. Nobody does.",
            "failure": "A man from the water company asks to see your licence. You do not have one.",
            "critical_failure": "Your stall is mistaken for a protest and a local radio station interviews you. Your water is warm.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+XS", "happiness": "+S"},
        },
    ],
}
