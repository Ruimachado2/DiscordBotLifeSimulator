# The mentor hears the character has gone mad after a strange mood.

EVENT = {
    "id": "reaction_mentor_madness_intervention",
    "reaction": "gone_mad",
    "followup_only": True,
    "conditions": {"cast": {"mentor": "met"}},
    "title": "{mentor} Comes to Visit",
    "description": (
        "{mentor} arrives unannounced, takes one look at you talking to the toaster, "
        "and sits down very slowly.\n\n"
        "'I've seen this before,' they say. 'A great work that went wrong. "
        "It eats people up. Let me help.'"
    ),
    "options": [
        {
            "label": "Let {mentor} talk you down",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "cast_mentor_reading_list", "outcome": "win"}]
                    },
                    "success": "{mentor} reads you a page from the reading list, partly in runes, until the world makes sense again. The toaster is just a toaster.",
                    "failure": "You correct {mentor}'s runes, and the two of you agree the toaster has a point.",
                }
            ],
            "description": "Breathe. Listen. Stop arguing with the toaster.",
            "critical_success": "{mentor} talks with you all night about failure, art and toasters. By dawn the madness has drained away like bathwater. You feel like yourself again, and wiser.",
            "success": "{mentor} is patient and kind, and slowly the world makes sense again. The toaster is just a toaster.",
            "mild_success": "Things are a bit clearer. You still nod at the toaster, but only out of politeness.",
            "mild_failure": "{mentor} tries, but the voices are louder than they are. They promise to come back.",
            "failure": "You end up explaining your madness to {mentor} so well that they start to see the toaster's point.",
            "critical_failure": "{mentor} leaves shaken, muttering about the toaster. You may have passed it on.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-gone_mad"], "cast": {"mentor": "+1"}},
        },
        {
            "label": "Show {mentor} your plans for the next masterpiece",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "cast_mentor_training", "option": "juggle_on_the_unicycle"}
                        ]
                    },
                    "success": "'On the allotment I taught you balance,' says {mentor}, and finds the one wobbly part of the plan. Being taken seriously calms you down.",
                    "failure": "The plans involve eggs and a cabbage. {mentor} recognises their own lesson, badly learnt, and takes your pencils.",
                }
            ],
            "description": "It's going to be made of teeth this time.",
            "critical_success": "{mentor} studies the plans and finds a real idea hidden in the madness. 'Make THIS,' they say, circling one small corner. You feel inspired, and only a little mad.",
            "success": "{mentor} is impressed despite themselves. Being taken seriously calms you down a lot.",
            "mild_success": "{mentor} says 'interesting' a lot. You choose to hear it as praise.",
            "mild_failure": "{mentor} goes pale at page six. The plans have a lot of teeth in them.",
            "failure": "{mentor} quietly takes your pencils away for your own good.",
            "critical_failure": "The plans make {mentor} cry. They leave, and you hear them on the phone saying 'it's worse than we thought'.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"mentor": "-1"}},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Hide in the cupboard until they leave",
            "description": "The cupboard understands you.",
            "critical_success": "{mentor} sits outside the cupboard and reads you a book through the door. It's oddly soothing. You come out at chapter six.",
            "success": "{mentor} leaves a note under the door: 'Whenever you're ready.' It's nice to know.",
            "mild_success": "{mentor} goes, eventually. The cupboard was quite comfortable.",
            "mild_failure": "{mentor} waits. And waits. You fall asleep against the hoover.",
            "failure": "{mentor} tells everyone you live in a cupboard now. It's not entirely untrue.",
            "critical_failure": "The cupboard door jams. {mentor} has gone. You're in there until morning, with the hoover, which has opinions.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
