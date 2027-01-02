# The Last Duel
# Old age: the rival, also ancient now, wants one final contest.
# Winning ticks off a bucket-list dream.

EVENT = {
    "id": "twilight_rival_last_duel",
    "stages": ["senior"],
    "conditions": {"cast": {"rival": "met"}},
    "weight": 3,
    "once": True,
    "title": "One Last Contest with {rival}",
    "description": (
        "{rival} has aged about as well as you have. They hobble up to you "
        "at the bus stop, tap you on the chest with a walking stick and say: "
        '"One more. Winner takes all. Bowls green, Saturday."\n\n'
        "The whole town will be watching."
    ),
    "options": [
        {
            "label": "Play bowls for glory",
            "description": "A gentle game, played with total hatred.",
            "critical_success": "Your last ball stops right next to the little white one. The crowd goes wild. {rival} shakes your hand and, for the first time ever, means it.",
            "success": "You win by an inch. {rival} demands a measuring tape. You still win.",
            "mild_success": "You win, but only because {rival}'s glasses steam up. You'll take it.",
            "mild_failure": "You lose by an inch. You'll be measuring that inch in your sleep.",
            "failure": "{rival} beats you very badly. They do a little dance. It's horrible to watch.",
            "critical_failure": "You throw your back out on the first bowl and are carried off on a deckchair while {rival} waves.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "health": -15},
            "sets": {"cast": {"rival": "+2"}, "flags": ["bucket_last_duel"]},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Make it an arm wrestle",
            "description": "On the front of a mobility scooter.",
            "critical_success": "You slam {rival}'s arm down so hard the scooter horn goes off. Legend.",
            "success": "A long, trembling, eternal minute, and you win. Nobody's arms have ever hurt this much.",
            "mild_success": "You win, then both have to sit down for an hour.",
            "mild_failure": "Neither of you can move your arm. The referee calls it a draw out of pity.",
            "failure": "Something in your shoulder goes 'ping'. {rival} wins.",
            "critical_failure": "Something in your chest goes 'ping', which is much worse.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -25},
            "sets": {"cast": {"rival": "+1"}, "flags": ["bucket_last_duel"]},
            "failure_sets": {"cast": {"rival": "-1"}},
            "deadly": "Arm-wrestled their oldest rival one time too many",
        },
        {
            "label": "Offer a handshake instead",
            "description": "It's gone on long enough.",
            "critical_success": "{rival} stares at your hand, then pulls you into a hug. You go for a pint. You should have done this years ago.",
            "success": "{rival} shakes your hand. 'Fine,' they say. 'But I'd have won.'",
            "mild_success": "{rival} shakes your hand but won't let go first. It goes on for some time.",
            "mild_failure": "{rival} thinks it's a trick and refuses.",
            "failure": "{rival} tells the whole town you were too scared.",
            "critical_failure": "{rival} spits on your hand. Then apologises, because that's disgusting, but the damage is done.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_reunion"]},
                    "success": "'Making peace with everyone now, are we?' says {rival}, who has heard about the café. They shake your hand anyway.",
                    "critical_success": "{rival} takes your hand, then your arm, and you walk to the café together. 'If they can have a second go,' they say, meaning your ex.",
                    "failure": "{rival} says they're not one of your old flames and won't be made peace with. The whole town hears you were too scared.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "sets": {"cast": {"rival": "+3"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Don't turn up",
            "description": "Let them stand on the green alone.",
            "critical_success": "You stay home with a crossword. {rival} waits for three hours and catches a cold. You win, in a way.",
            "success": "You have a quiet Saturday. The town gossips, but you're too old to care.",
            "mild_success": "You hear {rival} declared themselves the winner. Fine.",
            "mild_failure": "The local paper runs the headline 'NO-SHOW'. With your photo.",
            "failure": "{rival} puts up posters calling you a coward. They're laminated.",
            "critical_failure": "{rival} has a statue of themselves winning put on the green. It's pointing at your house.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
    ],
}
