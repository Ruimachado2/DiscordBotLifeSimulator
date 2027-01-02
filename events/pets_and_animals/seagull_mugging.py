# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_gulls_on_guard [pets_and_animals/gulls_on_guard.py]: hire_the_gulls on a big win (in 5 to 14 days)
# --- End of story links ---

# The Seaside Seagull

EVENT = {
    "id": "pet_seagull_mugging",
    "title": "The Seagull Wants Your Chips",
    "description": (
        "A day at the seaside. You've just bought the biggest portion of "
        "chips in the shop. A seagull the size of a small dog lands on the "
        "railing next to you. It has a scar over one eye and it is not "
        "here to make friends.\n\n"
        "Behind it, forty more seagulls land in silence."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Share your chips",
            "conduct": "kind",
            "description": "One chip each. Fair's fair.",
            "critical_success": "The seagulls accept your gift and name you Friend of the Gulls. They walk along the pier with you as if you were a king.",
            "success": "You share out the chips. The gulls nod, eat and leave you in peace. You still have a few left.",
            "mild_success": "The gulls take most of the chips, but leave you the little crunchy bits.",
            "mild_failure": "The gulls take every chip and the little wooden fork too.",
            "failure": "The gulls take the chips, the bag and your hat. One of them steals your phone.",
            "critical_failure": "Sharing was taken as weakness. The gulls follow you home and live on your roof for a month.",
            "checks": {"social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Stand your ground",
            "description": "These are YOUR chips.",
            "critical_success": "You stare at the scarred gull until it blinks first. The flock leaves. Strangers are so impressed that they buy you more chips.",
            "success": "You hold the line and flap your arms like a maniac. The gulls give up and look for an easier target.",
            "mild_success": "You keep the chips, though you get pecked on the ear.",
            "mild_failure": "The gulls dive-bomb you until you drop the chips in the sea.",
            "failure": "The gulls lift you a few inches off the ground before dropping you on the beach.",
            "critical_failure": "Forty gulls attack at once and carry you clean off the end of the pier.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Carried off the end of the pier by forty seagulls over a portion of chips",
        },
        {
            "label": "Throw the chips and run",
            "description": "Distraction. Then sprint.",
            "critical_success": "Your throw starts a big gull fight. You escape, buy another portion and eat it peacefully in a bus shelter.",
            "success": "The gulls dive for the chips and you get away clean. Hungry, but alive.",
            "mild_success": "You escape, but the scarred gull follows you for two streets.",
            "mild_failure": "You throw the chips straight into the wind. They come back. So do the gulls.",
            "failure": "You trip over a deckchair while running. The gulls stand on you and finish the chips.",
            "critical_failure": "You run straight into the sea. The gulls float next to you, eating chips, laughing.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Hire the gulls",
            "description": "Muscle like that could be useful.",
            "critical_success": "The gulls become your personal guards. Nobody has stolen anything from you since. Not even the taxman.",
            "success": "For a portion of chips a day, the gulls agree to guard your house. Burglaries in your street drop to zero.",
            "mild_success": "They agree to work for you, but only at the weekend and only near the sea.",
            "mild_failure": "They take the chips as a deposit and never turn up for work.",
            "failure": "The gulls form a union and send you a bill for the chips you didn't give them.",
            "critical_failure_effects": {"happiness": -20},
            "critical_failure": "The gulls take over your house as their headquarters. You have to knock to get in.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S", "money": "-S"},
        },
        {
            "label": "Mention you know a goose",
            "description": "You made peace. That has to count.",
            "critical_success": "One honk from behind the chip shop and forty gulls leave the county. Your goose nods once and goes.",
            "success": "The big gull has heard about the peace loaf. It tips its head and leads the others away.",
            "mild_success": "They back off, but keep one eye on the chips.",
            "mild_failure": "The gull asks which goose, and you can't describe it beyond 'a goose'.",
            "failure": "Gulls and geese are not speaking this year. Knowing a goose costs you some chips.",
            "critical_failure": "You've started a big row between two nations. Both sides want the chips.",
            "conditions": {
                "happened": [
                    {
                        "event": "pet_goose_vendetta",
                        "option": "offer_a_peace_loaf",
                        "outcome": "win",
                    }
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "standing": {"critical_success": {"geese": "+1"}},
        },
    ],
}
