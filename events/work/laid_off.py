# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_bartleby_calls [work/bartleby_calls.py]: befriend_the_goat on a loss (in 5 to 15 days); take_the_redundancy_money (in 5 to 15 days)
# --- End of story links ---

# Replaced by a Goat

EVENT = {
    "id": "work_laid_off",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "weight": 0.4,
    "title": "Replaced by a Goat",
    "description": (
        'Management has announced "exciting changes". Your job will '
        "now be done by Bartleby, a goat in a tiny tie. Early reports "
        "say Bartleby is more productive than the entire department.\n\n"
        "You have until Friday."
    ),
    "options": [
        {
            "label": "Prove you're better than the goat",
            "description": "A head-to-head productivity contest.",
            "critical_success": "You beat the goat at everything. Bartleby is sent to a lovely farm and you're named Employee of the Year.",
            "success": "You narrowly beat the goat. Bartleby is reassigned to the canteen, where he thrives.",
            "mild_success": "You beat the goat by one spreadsheet. You keep your job, but Bartleby keeps your desk, and you work from a beanbag.",
            "mild_failure": "You lose, but only just: by one goat beard. The company lets you go with a handshake and a hoof-shake.",
            "failure": "The goat wins. It also eats your contract.",
            "critical_failure_effects": {"happiness": -30},
            "critical_failure": "The goat beats you, eats your laptop and is promoted to your manager's job. Bartleby personally escorts you out of the building.",
            "checks": {"intelligence": 1, "health": 1},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"happiness": "+M", "stress": "+M"},
            "failure_effects": {"happiness": "-M"},
            "failure_sets": {"income": 0},
        },
        {
            "label": "Take the money and leave",
            "key": "take_the_redundancy_money",
            "description": "Grab the cheque and run.",
            "critical_success": "The money is huge. You buy a hammock, a garden to hang it in and a small boat. You never think about Bartleby again.",
            "success": "The money you get for leaving is surprisingly good. You buy a hammock.",
            "mild_success": "The money is fine, but taxed in ways nobody can explain. You can afford half a hammock. It's a deckchair.",
            "mild_failure": "You get a cheque so small the bank charges more than it's worth to pay it in. You frame it instead.",
            "failure": "Your leaving money is a voucher for the canteen. Bartleby works there now.",
            "critical_failure": "Your leaving money is a bale of Bartleby's old hay and a gift card for the company shop, which closed yesterday.",
            "checks": {"social": 1},
            "effects": {"money": "+XL", "stress": "-S"},
            "sets": {"income": 0},
            "failure_sets": {"income": 0},
        },
        {
            "label": "Befriend the goat",
            "description": "If you can't beat him, manage him.",
            "critical_success": "You and Bartleby become inseparable. The goat insists on a big raise for you and a corner office with your own hay bale.",
            "success": "You become the goat's personal assistant. Bartleby insists you get a raise.",
            "mild_success": "Bartleby keeps you on as assistant with a small raise, but you have to brush the goat every morning, and it bites the brush.",
            "mild_failure": "Bartleby tolerates you for a day, then nudges you towards the door. You're out of a job, but it was a gentle nudge.",
            "failure": "The goat doesn't need friends. It headbutts you out of the building.",
            "critical_failure": "Bartleby headbutts you into the revolving door, which keeps revolving. You lose your job and go round about eleven times.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["has_job"], "income": "+2"},
            "failure_sets": {"income": 0},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "elected_councillor",
                        ],
                    },
                    "success": "It turns out Bartleby is a nephew of former Councillor Bramble, and he respects a clean campaign. You get a raise.",
                    "mild_success": "Bartleby knows you beat his uncle. He's polite, and lets you keep your desk.",
                    "failure": "Bartleby is Councillor Bramble's nephew. He has not forgotten the election. Out you go.",
                },
            ],
        },
        {
            "label": "Start a rival goat business",
            "description": "Goats as a service. You saw it first.",
            "critical_success": "Your goat agency takes over the city. Even Bartleby's company hires your goats. You're a rich goat boss with a goat on the board.",
            "success": "Your goat agency is a hit. Every company in town wants one. You're the boss now.",
            "mild_success": "The business works and pays well, but your goats eat the office furniture. A lot of your wages go on chairs.",
            "mild_failure": "Your goats get one booking, eat the client's hedge and the business folds. You lose money and gain a lot of goats.",
            "failure": "Your goats form a union on day one, demand better hay and the business closes.",
            "money_lost": {"critical_failure": -240},
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "Your goats escape on launch day and eat every contract in the business park. The business folds, and you're sued by three companies and one very small goat.",
            "checks": {"intelligence": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "stress": "+M"},
            "failure_effects": {"money": "-L"},
            "sets": {"flags": ["has_job"], "income": 15},
            "failure_sets": {"income": 0},
        },
    ],
}
