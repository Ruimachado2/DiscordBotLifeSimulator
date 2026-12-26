# A job in Flumpania: it pays while abroad and stays behind when they
# go home (job_abroad, engine/places.py).

EVENT = {
    "id": "flumpania_soup_kitchen",
    "title": "The Royal Soup Kitchen Is Hiring",
    "place": "flumpania",
    "conditions": {"flags": ["-job_abroad"]},
    "description": (
        "A sign in the market square reads 'HELP WANTED. MUST LOVE SOUP.' "
        "Behind it, an enormous cauldron bubbles, stirred by a woman with "
        "arms like hams and a ladle the size of an oar."
    ),
    "options": [
        {
            "label": "Apply for the job",
            "description": "Steady wages, all the soup you can carry.",
            "critical_success": "You stir so beautifully that she makes you Head Ladle on the spot. Good wages, a hat, and the respect of the entire market.",
            "success": "You're hired. The wages are small, the hours are soupy, but it's honest work and you're paid in coins shaped like turnips.",
            "mild_success": "You're hired as Junior Stirrer. The pay is modest and your arms ache, but it's a job.",
            "mild_failure": "You spill the national soup on the interview panel. They say they'll call you. They don't have phones.",
            "failure": "You admit you prefer bread. Silence falls. You're asked to leave the square and think about what you've done.",
            "critical_failure": "You fall into the cauldron during the interview. You're fished out with the ladle, scalded and very, very soupy.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": "-M"},
            "sets": {"income": 6, "flags": ["has_job", "job_abroad"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["speaks_flumpanian"]},
                    "success": "You answer the whole interview in fluent Flumpanian, which is to say 'soup', beautifully. You're hired, and paid in coins shaped like turnips.",
                    "failure": "Your eyebrow gives you away: you prefer bread. Silence falls.",
                }
            ],
        },
        {
            "label": "Busk in the square instead",
            "description": "Sing the one-word national anthem for coins.",
            "critical_success": "You sing the anthem with such feeling that the crowd weeps and showers you with turnip coins. The swan nods once.",
            "success": "You sing the one-word anthem forty times in a row. People pay you to stop. It counts.",
            "mild_success": "A few coins land in your hat, and one turnip. Not bad for a word.",
            "mild_failure": "You sing it with the wrong eyebrow. People stare. A child gives you a pitying button.",
            "failure": "A rival busker, also singing the anthem, challenges you to a sing-off. You lose. To a goat.",
            "critical_failure": "You get the word wrong and are fined for 'crimes against the anthem'. The fine is paid in soup, which you have to buy.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"money": "-S"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["flumpanian_citizen"]},
                    "success": "Citizens get the bowl with the handle. You sit on a sunny bench beside a goat and feel you belong.",
                    "failure": "You burn your tongue so badly you can only say two of the three words, which for a citizen is a serious matter.",
                }
            ],
            "label": "Just have a bowl of soup",
            "description": "You came for the soup. You'll leave with the soup.",
            "critical_success": "It's the best soup you've ever had. The cook tells you the secret ingredient. It's more soup. You feel deeply at peace.",
            "success": "A warm bowl, a sunny bench, a goat nearby. You feel calm for the first time in days.",
            "mild_success": "It's decent soup. You sip it and watch the square go by.",
            "mild_failure": "It's beetroot. You were expecting tomato. Your shirt agrees it was beetroot.",
            "failure": "You burn your tongue so badly you can only say two of the three Flumpanian words for a week.",
            "critical_failure": "The soup has a turnip in it the size of a fist. You choke a bit, cough it across the square and hit the swan.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
