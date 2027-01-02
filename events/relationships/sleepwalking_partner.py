# The Night Shift

EVENT = {
    "id": "rel_sleepwalking_partner",
    "conditions": {"partner": ["dating", "married"], "living": ["shared", "own_place"]},
    "title": "The Night Shift",
    "description": (
        "{partner} has started sleepwalking. Last night they sleep-baked a "
        "lemon drizzle cake. The night before, they sleep-tiled the "
        "bathroom, quite well.\n\n"
        "Tonight they're on the landing in a hard hat, carrying a ladder "
        "and muttering about 'the extension'."
    ),
    "options": [
        {
            "label": "Gently guide them back to bed",
            "description": "Never wake a sleepwalker. Apparently.",
            "critical_success": "You steer {partner} back to bed so gently that they wake up refreshed and in love. They also finished the extension. It's lovely.",
            "success": "{partner} goes back to bed without a fuss. In the morning there's a cake on the table and a kiss on your cheek.",
            "mild_success": "{partner} goes back to bed, but brings the ladder. It sleeps between you. Nobody mentions it.",
            "mild_failure": "{partner} sleep-argues with you about where the ladder goes and wins. You sleep on the sofa.",
            "failure": "{partner} sleep-wallpapers you to the landing. You're found in the morning, beautifully papered.",
            "critical_failure": "{partner} sleep-sells the house to a man at the door at 3 a.m. The paperwork is surprisingly solid, and buying it back by breakfast is not cheap.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-XL"},
        },
        {
            "label": "Follow them onto the roof",
            "description": "They're up the ladder. Someone has to go.",
            "critical_success": "You catch {partner} on the chimney, lead them down, and see the most beautiful sunrise of your life together.",
            "success": "You coax {partner} down safely. They wake up in your arms on the patio, confused and very grateful.",
            "mild_success": "You both get down, slowly. {partner} has fixed three slates in their sleep. You've scraped both knees.",
            "mild_failure": "You get stuck by the chimney until the milkman helps you down. {partner} is back in bed, snoring.",
            "failure": "You slide down the roof and into the rain barrel. {partner} rescues you in their sleep, then tells you off in their sleep.",
            "critical_failure": "You follow your sleepwalking partner onto the roof and wake up somewhere much higher.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Followed a sleepwalking partner onto the roof",
        },
        {
            "label": "Put them to work",
            "description": "If they're going to sleep-build, build something useful.",
            "critical_success": "You leave a list by the bed. By the end of the week {partner} has sleep-built a conservatory. The house is worth twice as much.",
            "success": "You leave a few jobs by the bed. The shelves go up, the gutters get cleared, and {partner} has no idea.",
            "mild_success": "{partner} does the jobs, though the shelves are on the ceiling. They're very level.",
            "mild_failure": "{partner} reads the list in their sleep and refuses on principle. They sleep-make a counter-list for you.",
            "failure": "{partner} finds out about the list and is horrified. You're sleeping in the shed now.",
            "critical_failure": "{partner} sleep-knocks down a wall to 'open the space'. It was a supporting wall. The house leans now.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Take them to a sleep clinic",
            "description": "Wires, monitors, a man with a clipboard.",
            "critical_success": "The clinic cures it in one night and gives you both a free mattress. You sleep very deeply for the first time in months.",
            "success": "The clinic helps. {partner} sleeps through the night. You both feel human again.",
            "mild_success": "Better, mostly. {partner} still gets up, but only to make tea, which is honestly fine.",
            "mild_failure": "{partner} sleepwalks out of the clinic, still wired up, and is found in the car park conducting traffic.",
            "failure": "{partner} sleep-renovates the clinic. The doctors love it. They don't cure anything.",
            "critical_failure": "The doctor sleepwalks too. The two of them build a gazebo in the hospital grounds. You pay the bill.",
            "checks": {"stress": -1},
            "effects": {"money": "-S", "stress": "-M", "health": "+S"},
        },
    ],
}
