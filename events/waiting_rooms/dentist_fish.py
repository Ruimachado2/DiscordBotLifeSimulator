# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_fish_remembers [waiting_rooms/fish_remembers.py]: confess_to_it on a win (in 6 to 16 days)
# --- End of story links ---

# The Fish in the Tank

EVENT = {
    "id": "wait_dentist_fish",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Fish in the Tank",
    "description": "The dentist's waiting room has a large fish tank and one large fish. It's been looking at you since you sat down and it knows about the biscuits.",
    "options": [
        {
            "label": "Stare it out",
            "description": "You will not be judged by a fish.",
            "critical_success": "The fish looks away first. The receptionist says it's the first time in nine years. You feel unstoppable.",
            "success": "A long, tense draw, and you're called before you blink.",
            "mild_success": "You blink, but only just.",
            "mild_failure": "The fish wins. You feel like it's been judging your teeth.",
            "failure": "You press your face to the glass as the dentist comes out.",
            "critical_failure": "You tap the tank. It tips, and you meet the fish properly.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "critical_failure_sets": {"flags": ["mood_smells_of_fish"]},
            "money_lost": {"critical_failure": -160},
            "text_variants": [
                {
                    "conditions": {"flags": ["mood_smells_of_fish"]},
                    "success": "It catches your smell, mistakes you for family and looks away first.",
                    "failure": "It can smell that you've been among fish, and it does not approve.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_fish_remembers",
                                "option": "slip_it_a_crumb",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It remembers the crumb and looks away first, as a private favour.",
                    "failure": "One crumb, it turns out, buys nothing. You press your face to the glass as the dentist comes out.",
                },
            ],
            "critical_failure_effects": {"stress": 20},
        },
        {
            "label": "Confess to it",
            "description": "It already knows.",
            "critical_success": "You feel so light that your teeth actually improve. The dentist is baffled.",
            "success": "The fish blows a forgiving bubble.",
            "mild_success": "It accepts the custard creams but not the toffee.",
            "mild_failure": "The whole waiting room heard about the toffee.",
            "failure": "The fish turns its back on you.",
            "critical_failure": "The fish spits a single bit of gravel at the glass, and the dentist takes it as a warning.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Brush in the toilets",
            "description": "Quick, before they call you.",
            "critical_success": "Your teeth gleam so hard that the dentist gives you a sticker and a little bow.",
            "success": "Fresh, clean and ready. You pass inspection.",
            "mild_success": "Clean on one side, which isn't the side they look at first.",
            "mild_failure": "You're called while your mouth is full of toothpaste, and have to answer like that.",
            "failure": "You've used someone else's tube. It was hand cream.",
            "critical_failure": "The tap explodes, and you go in looking as though you've swum.",
            "checks": {"fitness": 1},
            "effects": {"health": "+S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Greet it like an old friend",
            "description": "It knows all your secrets anyway.",
            "critical_success": "It does a full lap of joy. The dentist says you must be a very kind person and is extra gentle.",
            "success": "It wiggles up to the glass. The wait flies by.",
            "mild_success": "It's pleased, though it still checks your pockets.",
            "mild_failure": "You've interrupted its nap.",
            "failure": "You tap the glass and are told off in front of everyone.",
            "critical_failure": "It has a new favourite now, and makes sure you see.",
            "conditions": {
                "happened": [
                    {"event": "wait_dentist_fish", "option": "confess_to_it", "outcome": "win"}
                ]
            },
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
