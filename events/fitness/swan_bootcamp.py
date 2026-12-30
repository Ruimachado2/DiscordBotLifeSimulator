# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_swan_bootcamp [fitness/after_fitness_swan_bootcamp.py]: bribe_it_with_bread on a loss (in 2 to 8 days)
#   after_fitness_swan_bootcamp_well [fitness/after_fitness_swan_bootcamp_well.py]: bribe_it_with_bread on a win (in 2 to 8 days)
# --- End of story links ---

# Bootcamp With Sergeant Swan

EVENT = {
    "id": "fitness_swan_bootcamp",
    "stages": ["young_adult", "adult"],
    "title": "Bootcamp With Sergeant Swan",
    "description": (
        "A flyer on a lamp post promises 'MILITARY FITNESS IN THE PARK, "
        "6AM, FIRST SESSION FREE'. You turn up. The drill instructor is a swan.\n\n"
        "It wears a tiny beret. It hisses in a rhythm that is clearly counting. Nobody else seems surprised."
    ),
    "options": [
        {
            "label": "Do every drill it barks",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "The laps are nothing after a 10K. The swan looks at you, then at its clipboard, and hisses a new, longer lap into existence.",
                    "mild_success": "You coast through the running and come unstuck at the press-ups. The swan notes it down.",
                    "failure": "You pace it like a 10K. The swan does not do pacing. It stands on your back and hisses the count over you.",
                }
            ],
            "description": "Press-ups, sprints, lake laps. Yes, Sergeant.",
            "critical_success": "You complete the session without a single hiss. The swan nods, removes its beret and places it on your head. You're promoted.",
            "success": "An hour of savage drills. You can't feel your arms. The swan seems quietly proud.",
            "mild_success": "You get through most of it, and only get hissed at for 'lazy knees' twice.",
            "mild_failure": "You stop for a breather and the swan stares at you until you start again, crying slightly.",
            "failure": "You collapse on the third lap. The swan stands on your back and hisses the count over you.",
            "critical_failure": "The swan decides you're a deserter and chases you round the park for an hour. Best cardio you've ever done. Worst morning of your life.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+L", "stress": "+XS"},
            "failure_effects": {"health": "-M"},
            "sets": {"personality": {"active": "+1"}},
        },
        {
            "label": "Do the beginners' group at the back",
            "description": "Gentle laps with the ducks.",
            "critical_success": "The ducks are surprisingly encouraging. You finish the session with a spring in your step and a duck friend.",
            "success": "A nice gentle workout, a few laps, and only one hiss from the front.",
            "mild_success": "You jog a bit, walk a bit, and get a quack of approval.",
            "mild_failure": "The ducks are faster than you. One of them laps you twice.",
            "failure": "A duck trips you on purpose. You land in a puddle. The swan pretends not to notice.",
            "critical_failure": "The ducks stage a mutiny and you're caught in the middle. Feathers everywhere.",
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
        {
            "label": "Bribe it with bread",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "job_goose_herder",
                                "option": "earn_margaret_s_respect",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You know waterfowl. You offer a lettuce, as a certain yellow-feathered goose taught you. The swan is moved and gives you the morning off.",
                    "mild_success": "The swan accepts the lettuce, though it has heard you're more of a goose person.",
                    "failure": "The swan can smell goose on you. It takes the bread and your arm with it.",
                }
            ],
            "description": "Everyone has a price. Swans' is bread.",
            "critical_success": "The swan accepts the bread and signs off your fitness certificate without a single press-up. You frame it.",
            "success": "The swan eats the bread and gives you an easy session. Corruption has never felt so good.",
            "mild_success": "It takes the bread and makes you do half the drills. Fair, really.",
            "mild_failure": "It eats the bread and makes you do double for trying. It's honest, at least.",
            "failure": "Bread is bad for swans, it reminds you, by biting you on the arm.",
            "critical_failure": "You're reported to the Park Authority for bribery and swan-feeding. Two fines.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Walk away slowly",
            "text_variants": [
                {
                    "conditions": {"flags": ["wanted_geese"]},
                    "success": "You get to the gate before the geese recognise you. Just.",
                    "mild_success": "The swan makes a note of your description. You know who it's for.",
                    "failure": "The swan doesn't even need to honk for backup. The geese were already looking for you.",
                }
            ],
            "description": "You don't take orders from birds.",
            "critical_success": "You stroll home past a bakery and have the nicest breakfast of the year. The swan never finds you.",
            "success": "You leave. The swan hisses once in disgust. A normal morning resumes.",
            "mild_success": "You leave, but the swan's eyes follow you all the way to the gate.",
            "mild_failure": "The swan follows you to the bus stop, silently, judging.",
            "failure": "The swan honks for backup and three geese escort you out of the park.",
            "critical_failure": "The swan turns up outside your window every morning at 6am for a week, hissing the count.",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Apologise to it, to be on the safe side",
            "description": "You can't be too careful with birds.",
            "conditions": {
                "happened": [
                    {
                        "event": "job_gwen_and_the_swan",
                        "option": "apologise_to_the_swan",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "It is the same swan. It had not, after all, finished.",
            "failure": "You apologise for the wrong thing. The swan makes you do laps until you work out the right one.",
            "mild_failure": "The swan says that's a different swan's apology and wants its own.",
            "mild_success": "It accepts, and only makes you do the warm-up.",
            "success": "The swan has heard you apologise to one of its relations. It gives you a deckchair and lets you watch.",
            "critical_success": "The swan bows, cancels the session and gives the whole group the morning off in your honour.",
        },
    ],
}
