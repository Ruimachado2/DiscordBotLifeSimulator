# The Yoga Instructor Is a Goat

EVENT = {
    "id": "fitness_goat_yoga",
    "title": "The Yoga Instructor Is a Goat",
    "description": (
        "You've signed up for a yoga class at the community hall. The "
        "instructor is a goat called Sandra. She stands on a mat at the front "
        "and stares at everyone in silence until they get the pose right.\n\n"
        "Nobody knows who hired Sandra. The hall committee are too frightened to ask."
    ),
    "options": [
        {
            "label": "Follow Sandra's lead",
            "description": "Copy the goat. Become the goat.",
            "critical_success": "You hold a perfect pose. Sandra climbs onto your back and stands there, proud. The class bursts into applause. You've never felt so bendy.",
            "success": "You stretch, you breathe, Sandra nods once. That's enough. You feel wonderful.",
            "mild_success": "A good session, though Sandra ate the end of your mat.",
            "mild_failure": "You try Sandra's pose. It's designed for four legs. You fall over sideways.",
            "failure": "Sandra headbutts you in the bottom for poor form. The class pretends not to see.",
            "critical_failure": "You do a backbend and get stuck. Sandra eats your shoelaces while you wait for help.",
            "critical_failure_effects": {"health": -20},
            "checks": {"fitness": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"fitness": "+S", "stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "celeb_island_of_mild_peril",
                                "option": "form_an_alliance_with_the_goat",
                            }
                        ]
                    },
                    "success": "Sandra sniffs you, detects that you've shared a sandbank with a goat, and nods once. You feel wonderful.",
                    "failure": "Sandra smells another goat on you and headbutts you in the bottom. The class pretends not to see.",
                },
            ],
        },
        {
            "label": "Challenge Sandra to a balance-off",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_laid_off",
                                "option": "prove_you_re_better_than_the_goat",
                            }
                        ]
                    },
                    "success": "You've competed against a goat before, for your job. This time it's only pride. You win by three seconds.",
                    "mild_success": "Old goat rivalry carries you through. Sandra respects the grudge.",
                    "failure": "Sandra seems to have heard about Bartleby. She knocks you over on his behalf.",
                }
            ],
            "description": "One leg each. Winner runs the class.",
            "critical_success": "You out-balance a goat. Sandra bows. The committee makes you co-instructor and Sandra your assistant. She's thrilled.",
            "success": "You win by three seconds. Sandra respects you now. You can feel it.",
            "mild_success": "A draw. Sandra glares but lets you off. You share her hay at the break.",
            "mild_failure": "Sandra balances on one hoof on a chair. You can't compete with that.",
            "failure": "Sandra knocks you over just as you're winning. The judges (the committee) say it's fair.",
            "critical_failure": "You lose, wobble and go backwards off the stage, through the curtain and into the orchestra pit. Sandra peers over the edge, still on one hoof.",
            "deadly": "Lost a balance-off with a goat at a great height",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Bring Sandra a treat",
            "description": "A carrot opens many doors.",
            "critical_success": "Sandra adores the carrot. She gives you private lessons for free and you leave as bendy as a garden hose.",
            "success": "The carrot buys you Sandra's favour. She corrects your posture gently with her nose.",
            "mild_success": "Sandra takes the carrot and ignores you. Still, nobody headbutts you.",
            "mild_failure": "Sandra eats the carrot, the bag and your house keys.",
            "failure": "The other goats you didn't know about appear. They want carrots too. You don't have enough.",
            "critical_failure": "Sandra declares you her nemesis for the poor-quality carrot. She follows you home.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+M", "stress": "-S"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Do yoga at home with a video",
            "description": "No goats. Hopefully.",
            "critical_success": "A peaceful hour. You find muscles you didn't know about and they all relax at once.",
            "success": "A nice calm session on the living room floor.",
            "mild_success": "Good enough, though a passing cat lies on your mat the entire time.",
            "mild_failure": "The video buffers mid-pose and you hold the Warrior for eight minutes.",
            "failure": "You knock over a lamp doing the Tree. It's always the Tree.",
            "critical_failure": "You fall asleep in the corpse pose and wake up with a crick in your neck and a goat outside the window.",
            "effects": {"stress": "-M", "fitness": "+XS"},
        },
    ],
}
