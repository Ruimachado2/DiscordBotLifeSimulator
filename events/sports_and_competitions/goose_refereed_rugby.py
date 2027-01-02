# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sport_goose_refereed_rugby [sports_and_competitions/after_sport_goose_refereed_rugby.py]: play_on_the_wing_and_stay_out_of_it on a loss (in 2 to 8 days)
#   after_sport_goose_refereed_rugby_well [sports_and_competitions/after_sport_goose_refereed_rugby_well.py]: play_on_the_wing_and_stay_out_of_it on a win (in 2 to 8 days)
# --- End of story links ---

# The Goose Is the Referee

EVENT = {
    "id": "sport_goose_refereed_rugby",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Goose Is the Referee",
    "description": (
        "The local rugby club is one player short and you're the closest person they can find. Their usual referee is off sick, so the match is being refereed by a goose.\n\nHe has a tin whistle on a bootlace. He does not understand the rules. He is not interested in learning them."
    ),
    "options": [
        {
            "label": "Charge into the scrum",
            "description": "Heads down, push, hope.",
            "critical_success": "You drive the scrum fifty metres and score under the posts. The referee honks approval and awards you a breadcrumb. You're a club legend.",
            "success": "You hold the scrum, steal the ball and score the winning try. The referee, for once, allows it.",
            "mild_success": "You survive the scrum and the team wins, although the referee penalises you three times for 'looking at him'.",
            "mild_failure": "The scrum collapses on you. You emerge with a black eye and somebody else's gum shield.",
            "failure": "Eight enormous men fold you like a deckchair. The referee stands on your chest and blows the whistle in your face.",
            "critical_failure": "The scrum collapses, the referee joins in on top, and you are carried off on a stretcher while the goose pecks the stretcher-bearers.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "fitness": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Trampled in a scrum, refereed by a goose",
        },
        {
            "label": "Play on the wing and stay out of it",
            "description": "Run fast if the ball comes. It won't.",
            "critical_success": "The ball bounces off the referee into your arms and you sprint the length of the pitch. The crowd chants your name. The referee chants 'honk'.",
            "success": "You get the ball once, run very fast in roughly the right direction and score. Not bad for a stand-in.",
            "mild_success": "You touch the ball twice and don't drop it either time. The team calls this 'solid'.",
            "mild_failure": "You spend eighty minutes freezing on the wing and get sent off by the referee for no reason.",
            "failure": "The one time the ball comes to you, you drop it, slip and get flattened by the entire opposition.",
            "critical_failure": "The referee takes a dislike to you and chases you off the pitch, across the car park and halfway home.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Argue with the goose",
            "description": "Somebody has to challenge these decisions.",
            "critical_success": "You argue so persuasively that the referee resigns and hands you the job. You rule fairly and are carried off as a hero.",
            "success": "You win the argument. The referee changes three decisions and waddles off in a bad mood. The team buys you a hot chocolate.",
            "mild_success": "The referee hears you out, then gives you a yellow card. It's a leaf. You keep it.",
            "mild_failure": "You lose the argument to a goose in front of a crowd of two hundred. It's in the club newsletter.",
            "failure": "The referee bites you on the bottom and sends you off. The crowd agrees with the referee.",
            "critical_failure": "The referee calls the rest of the geese from the duck pond. You're chased into the clubhouse and block yourself in the kitchen. The geese will remember this.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Run the tea urn",
            "description": "Cutting the half-time oranges is a very important job.",
            "critical_success": "Your half-time oranges are so well cut that the team storms back to win. The referee accepts a slice. You've made a friend for life.",
            "success": "Tea, oranges, biscuits. Everyone loves you, including the referee, briefly.",
            "mild_success": "Good tea, slightly cold. Nobody minds, they're covered in mud.",
            "mild_failure": "You run out of milk by half-time and the forwards look at you in a way you won't forget.",
            "failure": "The referee gets into the kitchen and eats every biscuit. You are blamed.",
            "critical_failure": "The urn boils dry and fills the clubhouse with steam. The match is abandoned 'due to fog'.",
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Honk politely at the referee",
            "key": "honk_at_malcolm_politely",
            "description": "You've had your picture taken by one.",
            "critical_success": "The referee knows that honk. He awards you the match before it starts and lets you hold the whistle.",
            "success": "The referee honks back warmly. Every decision goes your way all afternoon.",
            "mild_success": "He accepts the greeting and lets you get away with one mistake.",
            "mild_failure": "Your accent has slipped since photo day. He writes your name down to punish you.",
            "failure": "He thinks you're being sarcastic and sends you off before kick-off.",
            "critical_failure": "It's a different, older insult than you meant. The match becomes a goose matter.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conditions": {
                "happened": [
                    {
                        "event": "rebel_school_photo_day",
                        "option": "honk_at_the_photographer",
                        "outcome": "win",
                    }
                ]
            },
        },
    ],
}
