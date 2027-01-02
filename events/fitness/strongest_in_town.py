# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_strongest_in_town [fitness/after_fitness_strongest_in_town.py]: carry_the_grandmothers on a win (in 2 to 8 days)
# --- End of story links ---

# Strongest Person in Little Grumbling

EVENT = {
    "id": "fitness_strongest_in_town",
    "stages": ["young_adult", "adult"],
    "conditions": {"fitness": {"min": 40}},
    "title": "Strongest Person in Little Grumbling",
    "description": (
        "The town's Strongest Person contest is on the green. Events include pulling a milk float (a small electric milk van), carrying two grandmothers up a hill, and the grand finale: lifting a fridge over your head.\n\nThe fridge is still plugged in. Nobody will say why."
    ),
    "options": [
        {
            "label": "Go for the fridge lift",
            "description": "Big fridge. Big glory. Big risk.",
            "critical_success": "You lift the fridge over your head and the door swings open, showering the crowd with free yoghurts. You're crowned, given the champion's belt and carried off on a milk float.",
            "success": "You hoist the fridge high and hold it for ten seconds. The crowd roars. The fridge hums proudly.",
            "mild_success": "You lift it to chest height and it counts. You're also now wearing a carton of milk.",
            "mild_failure": "You lift it six inches, put it down, and pull something in your back that pings.",
            "failure": "The fridge tips back and pins you to the grass. The crowd eats the contents while you wait for help.",
            "critical_failure": "The fridge goes up, comes down and closes on you like a clam. You're found inside, cold, an hour later, holding a sausage.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "fitness": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Lifted a fridge for the crowd; the fridge won",
            "critical_success_sets": {"flags": ["item_fridge_lifters_belt"]},
        },
        {
            "label": "Do the milk float pull",
            "description": "A harness, a rope and some very patient cows on the side.",
            "critical_success": "You pull the float the length of the green in record time. The milkman weeps and gives you free milk for a year.",
            "success": "You pull, you sweat, you win the event. A rosette and a pint of milk.",
            "mild_success": "You get it moving, slowly. Third place and a stiff neck.",
            "mild_failure": "The float doesn't move. You pull until your face goes the colour of a plum.",
            "failure": "The harness snaps and you shoot forward into the face-painting tent.",
            "critical_failure": "The float rolls downhill with you tied to it. You win, technically, at the bottom of the duck pond.",
            "critical_failure_effects": {"health": -25},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Carry the grandmothers",
            "description": "They've volunteered. They're very excited.",
            "critical_success": "You carry both grandmothers up the hill while they sing. They adopt you as an honorary grandchild and knit you a jumper.",
            "success": "Up the hill you go with a grandmother on each arm. They tip you a pound each.",
            "mild_success": "You make it up, slowly. One grandmother falls asleep on the way.",
            "mild_failure": "You put them down halfway. They finish the hill by themselves, faster than you.",
            "failure": "One grandmother leaps off and runs off to the tombola. You're disqualified for losing one.",
            "critical_failure": "The grandmothers carry YOU up the hill. It's on the local news.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "money_gained": {"success": 2},
        },
        {
            "label": "Commentate on the loudspeaker",
            "key": "commentate_on_the_tannoy",
            "description": "You can use your voice, if not your arms.",
            "critical_success": "Your commentary is so thrilling regional radio asks for a copy. You're hired to commentate next year.",
            "success": "You bring drama to every lift. The crowd loves it. So do the fridges.",
            "mild_success": "Fine, though you called the winner by the wrong name for three hours.",
            "mild_failure": "The loudspeaker screeches every time you speak. Dogs leave the area.",
            "failure": "You accidentally broadcast your private opinion of the milkman.",
            "critical_failure": "You leave the microphone on during your lunch. Everyone hears you eat a pasty for twelve minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_dead_air",
                                "option": "talk_until_he_s_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You kept Puddle FM going for as long as a toilet emergency lasted, so a fridge lift is easy. You bring drama to every lift.",
                    "failure": "You forget the loudspeaker is on, which is odd for someone with radio experience, and share your private opinion of the milkman.",
                },
            ],
        },
        {
            "label": "Call on the chads",
            "description": "They said they'd spot you anywhere.",
            "critical_success": "Forty chads form a ring and chant your name. The fridge is so moved it practically lifts itself.",
            "success": "Winston talks you through it, softly. You lift more than you ever have, and they all cry.",
            "mild_success": "The chads cheer so hard that you only need to lift most of it.",
            "mild_failure": "Their encouragement is so tender you have to stop for a hug.",
            "failure": "All forty rush to spot you at once and knock over the tea tent.",
            "critical_failure": "Winston lifts you, holding the fridge, and is disqualified on your behalf.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S"},
            "conditions": {"flags": ["item_gym"], "rep": {"gym_chads": {"min": 2}}},
        },
    ],
}
