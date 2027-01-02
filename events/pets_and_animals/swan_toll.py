# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_swan_bridge [pets_and_animals/swan_bridge.py]: report_it_to_the_council on high failure (in 5 to 12 days)
# --- End of story links ---

# The Swan Toll Bridge

EVENT = {
    "id": "pet_swan_toll",
    "title": "The Swan Toll",
    "description": (
        "A swan is standing in the middle of the footbridge you cross every day. It has a small wooden booth, a striped barrier and a sign that says 'TOLL: ONE CRUST'. A toll is money you pay to cross.\n\nYou don't have a crust. The swan does not accept cards."
    ),
    "stages": ["teen", "young_adult", "adult"],
    # No toll once the booth has gone or the character has a free pass.
    "conditions": {
        "not_happened": [
            {
                "event": "pet_swan_toll",
                "option": "go_back_and_get_a_crust",
                "outcome": "critical_success",
            },
            {
                "event": "pet_swan_toll",
                "option": "report_it_to_the_council",
                "outcome": "big_win",
            },
            {
                "event": "pet_swan_toll",
                "option": "blow_the_duck_pond_whistle",
                "outcome": "critical_success",
            },
            {
                "event": "pet_swan_bridge",
                "option": "pay_the_buttered_crust",
                "outcome": "critical_success",
            },
        ]
    },
    "options": [
        {
            "label": "Go back and get a crust",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_goose_vendetta",
                                "option": "offer_a_peace_loaf",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "The swan has heard about your peace loaf. It takes the crust, raises the barrier and bows. Word gets round on the water.",
                    "critical_success": "The swan has heard about your peace loaf and waves you through free, for life.",
                    "failure": "You bring an ordinary crust. 'The goose got a whole loaf,' says the swan's face.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_swan_bridge",
                                "option": "pay_the_buttered_crust",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You have given this swan butter before. It knows you, so a plain crust is fine.",
                    "failure": "The swan remembers you as a butter customer and rejects the dry crust with contempt.",
                },
            ],
            "description": "It's a fair price for a quicker way.",
            "critical_success": "The swan accepts your crust and gives you a lifetime pass, a tiny receipt and a respectful bow.",
            "success": "You pay the crust. The barrier lifts. The swan nods you through. Civilised.",
            "mild_success": "You pay, but the swan says it's gone up to two crusts. You owe it one.",
            "mild_failure": "By the time you get back, there's a queue of ducks. You're very late.",
            "failure": "The crust is the wrong kind of bread. The swan rejects it with contempt.",
            "critical_failure": "The swan takes the crust, then puts the price up to 'everything you own' and blocks the bridge until dark.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Jump the barrier",
            "description": "It's a swan. How bad can it be?",
            "critical_success": "You vault the barrier like an action hero. The swan is so impressed it gives you a slow clap with its wings.",
            "success": "You hop over and run for it. The swan hisses but lets you go. You feel like a rebel.",
            "mild_success": "You make it over but lose a shoe to the swan, who wears it as a hat.",
            "mild_failure": "The swan catches your coat and holds on. You have to leave it behind.",
            "failure": "The swan breaks your arm. Swans really can do that, it turns out.",
            "critical_failure": "The swan grabs your ankle mid-jump and drags you off the bridge into the river.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Jumped a swan's toll barrier without paying",
            "money_lost": {"mild_failure": "-S", "mild_success": "-XS"},
        },
        {
            "label": "Take the long way round",
            "description": "Twenty minutes, but no swan.",
            "critical_success": "The long way round leads past a bakery giving out free samples. You have a lovely walk and a lot of croissants.",
            "success": "A nice walk. You arrive a bit late but feeling refreshed.",
            "mild_success": "You're late, but you see a rainbow, so that's something.",
            "mild_failure": "It starts raining halfway round. You arrive soaked.",
            "failure": "You get lost and end up back at the bridge. The swan waves.",
            "critical_failure": "The long way round has its own swan. It charges double.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "fitness": "+S"},
        },
        {
            "label": "Report it to the council",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_goose_vendetta",
                                "option": "hire_a_goose_lawyer",
                            }
                        ],
                    },
                    "success": "The swan sees the council letter, then your name, and goes pale, which for a swan is something. Reginald the lawyer is the swan's cousin. The booth is taken away.",
                    "failure": "The swan is a cousin of Reginald, your old lawyer. The family gets the booth protected by law.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_boating_lake_swan",
                                "option": "negotiate",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The council sends for the boating lake swan to have a word. The booth comes down.",
                },
            ],
            "description": "This can't be legal.",
            "critical_success": "The council investigate and find the swan has a valid licence. But they give you a free bridge pass for reporting it. Everybody wins.",
            "success": "The council remove the booth. The swan sulks but moves to the pond.",
            "mild_success": "The council agree to 'look into it'. The toll is halved in the meantime.",
            "mild_failure": "The council say swans belong to the King and they can't touch it.",
            "failure": "The council give the swan a grant to build a bigger booth.",
            "critical_failure": "The council fine YOU for 'disrespecting a toll official'. The swan testifies.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Blow the duck pond whistle",
            "description": "You're sort of a duck yourself now.",
            "critical_success": "Ducks arrive in neat rows. The swan folds up its booth and gives you the money it has collected.",
            "success": "Forty ducks turn up. The swan lifts the barrier in silence.",
            "mild_success": "Two ducks come. It's enough to get you through sideways.",
            "mild_failure": "The ducks come and pay the toll.",
            "failure": "The ducks side with the swan.",
            "critical_failure": "The whistle summons the park keeper, who wants it back and fines you for blowing it.",
            "standing": {"critical_failure": {"council": "-1"}},
            "conditions": {
                "happened": [
                    {
                        "event": "park_duck_rota",
                        "option": "bring_proper_duck_food",
                        "outcome": "critical_success",
                    }
                ]
            },
            "effects": {"happiness": "+M", "social": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Show your gift shop badge",
            "description": "Staff go free. Surely.",
            "critical_success": "The swan salutes the badge, lifts the barrier and hands you a share of the morning's takings.",
            "success": "Staff go free. The barrier lifts without a word.",
            "mild_success": "You're let through on condition you cover Saturday.",
            "mild_failure": "It's last season's badge.",
            "failure": "Staff, it turns out, pay double.",
            "critical_failure": "The swan takes the badge, and then the lanyard, with you still in it.",
            "conditions": {
                "happened": [
                    {
                        "event": "pet_swan_bridge",
                        "option": "get_a_job_in_the_gift_shop",
                        "outcome": "win",
                    },
                ],
                "not_happened": [
                    {
                        "event": "pet_swan_stocktake",
                        "option": "hand_in_your_notice",
                        "outcome": "win",
                    },
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
