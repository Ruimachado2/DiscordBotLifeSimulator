# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_lighthouse_cat [fitness/lighthouse_cat.py]: sprint_up_for_the_record on a big win (in 2 to 10 days)
# --- End of story links ---

# The Lighthouse Stair Challenge

EVENT = {
    "id": "fitness_lighthouse_stairs",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Lighthouse Stair Challenge",
    "description": (
        "The old lighthouse on the headland is holding a charity stair "
        "climb: 412 spiral steps to the lamp room, timed. The one to beat "
        "has always been the lighthouse keeper's cat, who was being chased at the time.\n\n"
        "At the top there's a balcony with a very low railing and a very long way down."
    ),
    "options": [
        {
            "label": "Sprint up for the record",
            "description": "Two steps at a time. Lungs optional.",
            "critical_success": "You beat the cat's record by a second. The cat looks at you with grudging respect. Your photo goes up in the gift shop.",
            "success": "You reach the top in a blistering time, wheezing like a set of bagpipes. Second place behind the cat.",
            "mild_success": "A decent time, though you had to stop on step 300 to have a little sit-down and a think.",
            "mild_failure": "You go too fast, get dizzy on the spiral and arrive at the top facing the wrong way.",
            "failure": "You lose count, lose your footing and slide down sixty steps on your back like a pinball.",
            "critical_failure": "You burst onto the balcony at full speed and keep going over the railing. A seagull's nest breaks your fall halfway down. The seagulls are furious.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Ran up the lighthouse and came down a lot faster",
        },
        {
            "label": "Walk up at your own pace",
            "description": "It's not a race. Well, it is, but not for you.",
            "critical_success": "You take your time, reach the top at sunset and see dolphins in the bay. The finest view of your life.",
            "success": "A steady climb, a sweaty top and a brilliant view. Medal for finishing.",
            "mild_success": "You make it, slowly, and have to be overtaken by a toddler on the way.",
            "mild_failure": "You run out of puff on step 280 and sit there until the cleaners come.",
            "failure": "Your legs give up halfway and you have to come down backwards, one step at a time, holding the rail.",
            "critical_failure": "You get stuck in a queue behind a man carrying a tuba. Four hours. Nobody explains the tuba.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hand out water on step 200",
            "description": "Halfway hero. Cups and encouragement.",
            "critical_success": "A climber says your cheering got them to the top. They donate double to the charity in your name.",
            "success": "You hand out a hundred cups of water and a lot of high fives. Everyone loves you.",
            "mild_success": "Fine, though several people take water and then spill it on you as they wheeze past.",
            "mild_failure": "The spiral makes you dizzy just standing there. You hand water to the wall several times.",
            "failure": "Your table blocks the stairs and causes a traffic jam of sweating climbers.",
            "critical_failure": "The cat comes down at full speed and knocks your entire table down the stairs.",
            "critical_failure_effects": {"social": -20},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Take a picnic on the headland",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "fitness_lighthouse_cat"}]},
                    "success": "The cat joins you on the blanket. Neither of you mentions stairs.",
                    "failure": "The cat watches the wind take your umbrella, your hat and your sandwich, and looks pointedly at the lighthouse.",
                },
            ],
            "description": "Watch the lighthouse from a nice, flat field.",
            "critical_success": "A lovely picnic, a perfect sunset and the cat wanders over to share your sausage roll. Bliss.",
            "success": "Sandwiches, sea air and the pleasure of watching other people suffer on stairs.",
            "mild_success": "Nice, a bit windy. Your crisps blow into the sea one by one.",
            "mild_failure": "A cow eats your picnic blanket.",
            "failure": "The wind takes your umbrella, your hat and your sandwich, in that order.",
            "critical_failure": "The lighthouse's foghorn goes off right next to you. You drop everything and hear a whistling for a week.",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Go up the outside wall",
            "description": "Nobody said it had to be the stairs.",
            "conditions": {"flags": ["spider_powers"]},
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20},
            "critical_failure": "You stick so firmly at the halfway mark that the lighthouse keeper has to unpick you with a fish slice.",
            "failure": "A gull objects to you halfway up and you slide most of the way back down.",
            "mild_failure": "Your hands unstick at the wrong moment and you drop onto the gift shop awning.",
            "mild_success": "You reach the balcony, slowly, and startle a man with a sandwich.",
            "success": "Straight up the stonework and over the railing. The cat, whose record was on the stairs, is disgusted.",
            "critical_success": "You're on the balcony in under a minute, waving. They have to start a whole new category for you.",
        },
    ],
}
