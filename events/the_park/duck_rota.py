# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_small_book_review [the_park/small_book_review.py]: smuggle_them_a_crust on a big loss (in 4 to 10 days)
# --- End of story links ---

# The Bread Ban

EVENT = {
    "id": "park_duck_rota",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Bread Ban",
    "description": "A new sign by the duck pond says NO BREAD. The ducks have read it, disagree, and have formed an orderly and furious queue in front of you.",
    "options": [
        {
            "label": "Bring proper duck food",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_small_book_review",
                                "option": "volunteer_to_patrol_the_pond",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Having been policed by you before, the ducks approve with hardly any discussion.",
                    "failure": "They remember you on patrol, and follow you home quacking about it.",
                },
            ],
            "description": "Oats and peas, like a responsible adult.",
            "critical_success": "The ducks are converted. The park keeper gives you an honorary whistle and the ducks give you a feather each.",
            "success": "The ducks approve, after some discussion.",
            "mild_success": "They eat the peas and leave the oats in a little pile to make a point.",
            "mild_failure": "They spit the peas back at you.",
            "failure": "They take this as an insult and follow you home quacking.",
            "critical_failure": "The entire queue charges. You're knocked in, peas and all.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Smuggle them a crust",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_goose_vendetta",
                                "option": "offer_a_peace_loaf",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_failure": "A goose remembers you from the peace loaf business and takes the crust as this month's payment.",
                },
            ],
            "description": "What the sign doesn't see.",
            "critical_success": "A flawless handover. The ducks will remember this, and so far they've repaid you with a gold ring from the bottom of the pond.",
            "success": "The crust vanishes without a trace. You walk off whistling.",
            "mild_success": "You get one crust through before the park keeper looks up.",
            "mild_failure": "A goose intercepts the crust and takes down your description.",
            "failure": "The park keeper catches you, crust in hand, and writes your name in a very small book.",
            "critical_failure": "You're banned from the pond for life, which the keeper says will be reviewed afterwards.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"mild_failure": {"geese": "-1"}},
            "sets": {"rep": {"frogs": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Point at the sign",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_duck_rota",
                                "option": "smuggle_them_a_crust",
                                "outcome": "failure",
                            }
                        ],
                        "not_happened": [{"event": "park_small_book_review", "outcome": "win"}],
                    },
                    "failure": "The ducks tear down the sign, and the keeper finds you already in his very small book.",
                },
            ],
            "description": "Rules are rules.",
            "critical_success": "The ducks study the sign, nod gravely and disperse. You have never been so respected by anything.",
            "success": "The ducks grumble and go.",
            "mild_success": "Half of them go. The rest sit down and refuse to move.",
            "mild_failure": "They point back, somehow, at your pocket.",
            "failure": "The ducks tear down the sign and look at you as if you did it.",
            "critical_failure": "The park keeper thinks you're the ringleader of the protest.",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Ask the ducks' old friend the keeper",
            "description": "He owes you a hat.",
            "critical_success": "He takes the sign down, puts up one saying BREAD BY ARRANGEMENT and puts you in charge of the arrangement.",
            "success": "The keeper produces a bag of official peas. The queue is served.",
            "mild_success": "He says he'll raise it with himself.",
            "mild_failure": "He arrives in the hat and the ducks mob him instead of you.",
            "failure": "He says one hat doesn't change a park rule.",
            "critical_failure": "The hat blows back into the pond. Both of you look at you.",
            "conditions": {
                "happened": [{"event": "park_keeper_hat", "option": "wade", "outcome": "win"}]
            },
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Broker a pond treaty",
            "key": "member_pond_treaty",
            "description": "You've solved harder arguments at bath time.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "Ducks and frogs sign with their feet. There's a park bench with your name on it by the weekend.",
            "success": "You get the ducks duck food twice a week and the frogs some peace. All sides croak or quack.",
            "mild_success": "A temporary arrangement, involving peas.",
            "mild_failure": "The ducks don't see what frogs have got to do with it.",
            "failure": "The talks fail because of a crust, and you're holding it.",
            "critical_failure": "Ducks and frogs unite for the first time in history, against you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
        },
    ],
}
