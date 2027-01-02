# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_encore_scare [funfair/encore_scare.py]: jump_out_back on a win (in 2 days)
# --- End of story links ---

# Cobwebs and a Man Called Ray

EVENT = {
    "id": "fair_ghost_train",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Cobwebs and a Man Called Ray",
    "description": (
        "The ghost train has broken down halfway round. Ray, who runs it, says the skeleton "
        "has gone home with a headache and asks if anyone fancies helping out."
    ),
    "options": [
        {
            "key": "jump_out_back",
            "label": "Jump out in the dark",
            "description": "Stand in for the skeleton.",
            "critical_success": "You are terrifying. A rugby team comes out holding hands, and Ray says he has never seen anyone so naturally scary.",
            "success": "You get three good screams and one angry 'oh, you absolute pig'. Ray is delighted.",
            "mild_success": "You get one decent scream and a lot of polite waves. Ray says there's promise there.",
            "mild_failure": "You jump out at an empty car, repeatedly, with great commitment.",
            "failure": "A pensioner hits you with her handbag, then asks for Ray to complain about the quality of the skeleton.",
            "critical_failure": "You leap out shouting 'Boo!' onto the track. The next car is not the least bit frightened, and doesn't stop. You join the ride's cast permanently.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+M", "money": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_stage_ghost",
                                "option": "give_it_your_best_side",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your time with the stage ghost's light shows. Three good screams, and Ray asks where you trained.",
                    "failure": "You wait for a spotlight that isn't coming, step out late and get a handbag for it.",
                },
            ],
            "deadly": "Run over by the ghost train",
        },
        {
            "label": "Fix the train",
            "description": "How hard can one fuse be?",
            "critical_success": "You fix the train and improve the skeleton while you're at it. It now waves. Ray gives you a wad of notes and a rubber bat.",
            "success": "The train lurches back to life. Ray slips you a few coins for your trouble.",
            "mild_success": "The train goes again, backwards. Ray says people will take it as a feature.",
            "mild_failure": "Only the smoke machine comes back on. It doesn't go off again.",
            "failure": "The wrong wire. Your hair stands up for the rest of the day.",
            "critical_failure": "Every light on the fairground goes out. Ray points at you in the dark and somehow everyone sees.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_sets": {"flags": ["mood_electrified"]},
            "critical_failure_effects": {"stress": 30, "social": -20},
        },
        {
            "label": "Stay in your car",
            "description": "You bought a ride, not a shift.",
            "critical_success": "You sit in the dark and have the best nap of your year. Ray gives you your money back out of respect.",
            "success": "A peaceful wait among the plastic spiders. You feel strangely refreshed.",
            "mild_success": "It's restful, apart from the one spider that keeps tapping your ear.",
            "mild_failure": "Nobody comes for an hour. You know the skeleton's chair very well now.",
            "failure": "Something taps your shoulder. Ray says there's nobody else in there. You leave quickly.",
            "critical_failure": "Ray locks up for lunch with you still inside, and it is a long lunch.",
            "difficulty": "easy",
            "money_gained": {"critical_success": "+XS"},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["haunted"]},
                    "success": "A peaceful wait, apart from your ghost, who is appalled by the standard of the haunting round here.",
                    "failure": "Something taps your shoulder. It's your own ghost, who says this isn't its patch and can you both go.",
                },
            ],
        },
        {
            "label": "Send your ghost round",
            "description": "It's been looking for something to do.",
            "critical_success": "Your ghost gives such a performance that grown men weep. Ray pays it, through you, very handsomely.",
            "success": "Screams all round. Ray counts out your agent's fee.",
            "mild_success": "One good wail, and then it criticises the lighting.",
            "mild_failure": "It refuses to work with plastic spiders.",
            "failure": "It decides this is its patch now and won't let Ray back in his own ride.",
            "critical_failure": "It takes against Ray's skeleton and throws it through the booth, and you're paying.",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["haunted"]},
        },
    ],
}
