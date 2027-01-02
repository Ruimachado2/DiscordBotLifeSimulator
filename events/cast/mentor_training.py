# The mentor's strange training.

EVENT = {
    "id": "cast_mentor_training",
    "title": "Training Day",
    "description": (
        "{mentor} has summoned you to the allotments at dawn. 'Today,' they announce, "
        "'you learn the most important skill of all.'\n\n"
        "They are holding a unicycle, three eggs and a cabbage."
    ),
    "conditions": {"cast": {"mentor": "met"}},
    "weight": 2,
    "options": [
        {
            "label": "Juggle on the unicycle",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["juggling"],
                        "cast": {
                            "mentor": "met",
                        },
                    },
                    "success": "You do it first go, eggs and all, while yawning. {mentor} looks briefly lost, then says there is nothing left to teach you before lunch.",
                    "failure": "Showing off, you add a second cabbage. {mentor} writes 'proud' in the little book.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_magician_grand_finale",
                                "outcome": "win",
                                "option": "be_his_assistant",
                            },
                        ],
                    },
                    "success": "Anyone who has survived a magician's finale can manage three eggs. You do it, sort of, and {mentor} nods.",
                    "failure": "You try to put on a stage act, can't, and crash into the compost heap. {mentor} writes 'not ready'.",
                },
            ],
            "description": "Eggs, cabbage, balance. Wisdom.",
            "critical_success": "You ride the unicycle in a perfect circle juggling eggs and a cabbage. {mentor} weeps with pride. 'There is nothing more I can teach you. Until Tuesday.' You can now juggle on a unicycle for life.",
            "success": "After an hour you can do it, sort of. {mentor} nods. 'Good. Now you understand everything.' You don't, but you feel great.",
            "mild_success": "You manage two eggs and a wobble. {mentor} says it's 'a start'. You have yolk in your hair.",
            "mild_failure": "You fall off the unicycle eleven times. The cabbage survives. The eggs do not.",
            "failure": "You crash into the compost heap. {mentor} sighs and writes 'not ready' in a little book.",
            "critical_failure": "You ride the unicycle straight into the allotment pond. {mentor} says this is 'also a lesson', but doesn't say what.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"cast": {"mentor": "+2"}},
            "failure_sets": {"cast": {"mentor": "-1"}},
            "critical_success_sets": {"experiences": ["juggling"]},
        },
        {
            "label": "Ask what the point is",
            "description": "Respectfully. Mostly.",
            "critical_success": "{mentor} smiles. 'The point is that you asked.' Then they explain the meaning of life in four sentences. You'll never forget them.",
            "success": "{mentor} explains: the eggs are your worries, the cabbage is your heart. It makes a weird amount of sense.",
            "mild_success": "{mentor} says 'you'll see' a lot. You don't see, but you nod.",
            "mild_failure": "{mentor} says the point is 'none of your business' and juggles the eggs themselves, beautifully.",
            "failure": "{mentor} sulks and makes you weed the allotment for 'lack of faith'.",
            "critical_failure": "{mentor} is so offended they throw the cabbage at you. They have excellent aim.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"mentor": "+1"}},
            "failure_sets": {"cast": {"mentor": "-2"}},
        },
        {
            "label": "Make an omelette instead",
            "description": "You have eggs. You have a cabbage.",
            "critical_success": "Your cabbage omelette is so good that {mentor} declares cooking the true path. You eat breakfast together on the allotment as the sun comes up.",
            "success": "{mentor} is annoyed, then hungry, then impressed. 'Perhaps you are wiser than I thought.'",
            "mild_success": "The omelette is fine. {mentor} eats it in silence, which you think is a compliment.",
            "mild_failure": "The omelette sticks to the camping stove. {mentor} calls it 'a metaphor', not kindly.",
            "failure": "You set fire to the allotment shed. Just a bit. {mentor} puts it out with the cabbage.",
            "critical_failure": "You set fire to the shed, which turns out to be where {mentor} keeps the fireworks for graduation. You graduate at some height.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"mentor": "-2"}},
            "deadly": "Blown up with the training shed",
        },
        {
            "label": "Stay in bed",
            "description": "It's dawn. Dawn.",
            "critical_success": "You sleep in, and {mentor} turns up at noon with the eggs. 'Rest is also training.' You decide you like this mentor.",
            "success": "A lovely lie-in. {mentor} leaves a disappointed note, but you feel very well rested.",
            "mild_success": "You sleep in, but {mentor} shouts wisdom through your letterbox at 6am.",
            "mild_failure": "{mentor} gets in somehow and juggles eggs at the foot of your bed until you get up.",
            "failure": "{mentor} leaves a cabbage on your doorstep every day for a week. It's a message. You don't know what it means.",
            "critical_failure": "{mentor} declares you 'not the Chosen One after all' in front of the whole bus stop.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+S"},
            "failure_sets": {"cast": {"mentor": "-1"}},
        },
    ],
}
