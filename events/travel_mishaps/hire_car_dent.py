# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_hire_car_dent [travel_mishaps/after_travel_hire_car_dent.py]: walk_away_briskly on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Hire Car Dent

EVENT = {
    "id": "travel_hire_car_dent",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"experiences": ["driving"]},
    "title": "A Dent You Didn't Make",
    "description": (
        "You are returning the hire car. The man with the tablet walks around it slowly, like a vet. He stops by the back left wheel and makes a small sound.\n\nThere is a dent there. You are fairly sure there was a dent there before. Fairly."
    ),
    "options": [
        {
            "label": "Say it was already there",
            "description": "Look him in the eye.",
            "critical_success": "You produce a blurry photo from the day you collected the car, with the dent clearly visible. The man salutes you.",
            "success": "He checks the paperwork and finds the dent on the original form. He waves you away, a little disappointed.",
            "mild_success": "He half believes you and knocks the fee down to a modest amount.",
            "mild_failure": "He says the form is 'unclear' and charges you for half a dent.",
            "failure": "He shows you the form, which says 'no damage'. It is in your handwriting.",
            "critical_failure": "He finds a second dent that you really did make, and a third you didn't know about. Your credit card is out before you can speak.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Offer to fix it yourself",
            "description": "With a bit of hard work.",
            "critical_success": "You push the dent out with a firm thump and a rubber glove. The man is so impressed he hires you a better car next time.",
            "success": "A little poking and a good deal of confidence and the dent is almost gone. He lets it pass.",
            "mild_success": "You make the dent a bit smaller and a bit wonkier. He calls it 'artistic'.",
            "mild_failure": "The dent is now two dents, which he marks down with a sigh.",
            "failure": "You pop the bumper clean off. It lies on the tarmac like a small defeated animal.",
            "critical_failure": "You push so hard that the car's alarm goes off, and it will not stop for forty minutes.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "failure_effects": {"money": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_satnav_romance"}]},
                    "success": "After what that sat-nav put you through, one small dent holds no fear. A little poking and he lets it pass.",
                    "failure": "You pop the bumper clean off. Somewhere, a sat-nav you used to know says 'recalculating'.",
                }
            ],
        },
        {
            "label": "Pay the fee and be done",
            "key": "pay_the_fee_and_have_done_with_it",
            "description": "Some mornings you just pay.",
            "critical_success": "You hand over the card, and he finds that a tiny rule means you don't have to pay. You have never felt so lucky.",
            "success": "You pay a small sum, he gives you a lollipop and everyone is happy.",
            "mild_success": "You pay, he gives you a receipt, and you leave a bit lighter in the pocket.",
            "mild_failure": "The fee is a bit more than you expected. You smile bravely.",
            "failure": "There is an 'admin charge' on top of the fee. And a 'goodbye charge'.",
            "critical_failure": "The man charges you for the dent, the paperwork and the pen. The pen was a good one.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "money": "-S"},
        },
        {
            "label": "Walk away briskly",
            "description": "Keys on the desk, and out.",
            "critical_success": "Nobody stops you. You catch your bus with a minute to spare, feeling wonderful.",
            "success": "You leave the keys at the desk and slip out the door. Nobody calls after you, which is a bit worrying.",
            "mild_success": "You are not chased, but you get a rude message on your phone two days later.",
            "mild_failure": "You walk away, remember your suitcase, and have to walk back past the man.",
            "failure": "The man follows you to the bus stop with the tablet. He is not angry, just very thorough.",
            "critical_failure": "You get on the bus. The man gets on the bus. He sits across from you the whole way, with the tablet on his lap.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
