# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_pantomime_dame_chemist [celebrity_encounters/pantomime_dame_chemist.py]: let_her_go_ahead_of_you on a win (in 2 to 8 days)
# May book:
#   then_celeb_pantomime_dame_chemist [celebrity_encounters/then_celeb_pantomime_dame_chemist.py]: be_the_back_of_the_cow on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_pantomime_dame_chemist, when "let_her_go_ahead_of_you" went well.

EVENT = {
    "id": "after_celeb_pantomime_dame_chemist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_pantomime_dame_chemist",
        "option": "let_her_go_ahead_of_you",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Dame Dolly Sends for You",
    "description": "Dame Dolly Bunting **thanked you for letting her go first** at the chemist, and she remembers your good manners. A note arrives: the person who plays the back half of her pantomime cow is ill. Can you come at once?",
    "options": [
        {
            "label": "Be the back of the cow",
            "description": "Be a star from behind",
            "critical_success": "The best back end of a cow ever seen. The whole theatre stands up, and Dolly kisses both your cheeks.",
            "success": "You moo with your hips and the crowd claps loudly.",
            "mild_success": "The legs mostly agree with each other.",
            "mild_failure": "You go left while the front goes right.",
            "failure": "The cow splits in two during the big number.",
            "critical_failure": "The cow falls into the orchestra and takes you with it.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Offer to sell programmes",
            "description": "Helpful, but visible",
            "critical_success": "You sell every last one and are given the tips in a top hat.",
            "success": "A cheery night's work with a little pay.",
            "mild_success": "A few sold, and a free choc ice.",
            "mild_failure": "You give the wrong change all evening.",
            "failure": "You trip in the dark and programmes take flight.",
            "critical_failure": "You sell last year's programmes and have to refund the whole stalls.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": -150},
        },
        {
            "label": "Send flowers instead",
            "description": "Say sorry, with tulips",
            "critical_success": "She is very touched and shouts from the stage that every show is for you.",
            "success": "A grand thank-you card arrives.",
            "mild_success": "A brief note, on the back of a script.",
            "mild_failure": "The flowers go to the pantomime horse.",
            "failure": "The flowers make her sneeze all through the last scene.",
            "critical_failure": "There's a wasp in the bouquet, and she tells every paper who sent it.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
