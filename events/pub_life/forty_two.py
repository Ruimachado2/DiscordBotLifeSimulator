# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_meat_mountain [pub_life/meat_mountain.py]: buy_a_long_strip on a big win (in 2 days)
# --- End of story links ---

# Ticket Forty-Two

EVENT = {
    "id": "pub_forty_two",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Ticket Forty-Two",
    "description": "Friday's meat raffle. The prize is a tray of chops so large it needs two people, and the drum is about to turn.",
    "options": [
        {
            "label": "Buy a long strip",
            "description": "Improve your odds.",
            "critical_success": "Forty-two! And forty-three, and the rollover. You go home under an avalanche of sausages.",
            "success": "Your number comes up. The tray is yours.",
            "mild_success": "You win second prize, which is still a lot of bacon.",
            "mild_failure": "You win a bottle of bubble bath with no label.",
            "failure": "You're one number out, all strip long.",
            "critical_failure": "You drop your winning ticket into the drum and it's drawn for someone else.",
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["mood_smug"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_meat_mountain",
                            },
                        ],
                    },
                    "success": "Your number comes up again. You've still not forgotten the last tray.",
                    "failure": "One number out, all strip long. After last time, your freezer is relieved.",
                },
            ],
        },
        {
            "label": "One lucky ticket",
            "description": "Kiss it first.",
            "critical_success": "One ticket, one miracle. The pub has never been so jealous.",
            "success": "It comes up. You wave it about far too much.",
            "mild_success": "You win the consolation black pudding.",
            "mild_failure": "The number drawn is yours upside down.",
            "failure": "Nothing. You watch a man win twice.",
            "critical_failure": "Your lips stick to the ticket, and it's the winning one, and it's void.",
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Volunteer to draw",
            "description": "A position of trust.",
            "critical_success": "Your drawing arm is so admired that the committee gives you a pack of chops for the service.",
            "success": "You draw with great ceremony and everyone approves.",
            "mild_success": "You draw a button by mistake, then carry on well.",
            "mild_failure": "You draw your own number and have to put it back.",
            "failure": "You're accused of fixing it.",
            "critical_failure": "You're accused of fixing it, by the whole pub, with a cushion.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "elected_councillor",
                        ],
                    },
                    "success": "A councillor doing the draw. Very proper, and everyone approves.",
                    "failure": "A councillor doing the draw. You're accused of fixing it before the drum stops.",
                },
            ],
        },
    ],
}
