# The Away Day Raft Race

EVENT = {
    "id": "work_team_building_raft",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Team Day Raft Race",
    "description": (
        "Management has booked a team-building day out at a muddy lake. The task: build a raft out of office chairs, a flip chart and a box of lanyards, then race it against Accounts.\n\nAccounts have brought a spirit level and a terrifying amount of confidence."
    ),
    "options": [
        {
            "label": "Design the perfect raft",
            "description": "Diagrams. Physics. A laminated plan.",
            "critical_success": "Your raft is so seaworthy that a passing coastguard asks to borrow the design. Accounts sink in shame and also in water.",
            "success": "Your raft glides across the lake like a swan made of swivel chairs. Your team, very wet, carries you on their shoulders.",
            "mild_success": "The raft floats, mostly upright, mostly in a straight line. You come second to a family of ducks, but beat Accounts.",
            "mild_failure": "The raft floats beautifully, backwards. You finish the race at the starting line, which the judges rule doesn't count.",
            "failure": "Your laminated plan is the only part that floats. You and the team stand in the shallows, holding it up like a flag.",
            "critical_failure": "The raft unfolds into a deckchair halfway across and slowly reclines you into the lake. Accounts take photos for the newsletter.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+M"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_bathtub_regatta",
                                "option": "paddle_for_glory",
                            },
                        ],
                    },
                    "success": "You learned all about floating from that pink bathtub with the duck on it. Your raft glides, and your team carries you about.",
                    "mild_success": "Veteran of the bathtub regatta, you keep it afloat nearly to the finish.",
                    "failure": "The bathtub regatta taught you nothing. Your laminated plan is the only thing that floats.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_bathtub_regatta",
                                "option": "dress_up_and_wave",
                            },
                        ],
                    },
                    "success": "You learned all about floating from that pink bathtub with the duck on it. Your raft glides, and your team carries you about.",
                    "mild_success": "Veteran of the bathtub regatta, you keep it afloat nearly to the finish.",
                    "failure": "The bathtub regatta taught you nothing. Your laminated plan is the only thing that floats.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_bathtub_regatta",
                                "option": "steer_it_like_you_passed_your_test",
                            },
                        ],
                    },
                    "success": "You learned all about floating from that pink bathtub with the duck on it. Your raft glides, and your team carries you about.",
                    "mild_success": "Veteran of the bathtub regatta, you keep it afloat nearly to the finish.",
                    "failure": "The bathtub regatta taught you nothing. Your laminated plan is the only thing that floats.",
                },
            ],
        },
        {
            "label": "Sabotage Accounts",
            "conduct": "shifty",
            "description": "A loosened screw here, a damp spreadsheet there.",
            "critical_success": "Accounts' raft falls apart at the starting whistle. Nobody suspects you. Their manager blames the spirit level.",
            "success": "Accounts' raft leans badly to the left and drifts into the reeds. You win by a length and a smug smile.",
            "mild_success": "Accounts slow down enough for you to win, but someone spotted you holding a screwdriver. Whispers follow you to the minibus.",
            "mild_failure": "You loosen the wrong screws. On your own raft. It's a gentle, dignified sink.",
            "failure": "You're caught red-handed under Accounts' raft with a spanner. You spend the rest of the day doing a trust exercise with them. They don't catch you.",
            "critical_failure": "Accounts check everything about you on the spot. They find the lot: the sabotage, the 2019 expenses and the biscuits you've been taking.",
            "checks": {"intelligence": 1, "social": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Hide in the minibus",
            "description": "Someone has to guard the sandwiches.",
            "critical_success": "You have the best day of your career: a nap, all the sandwiches and a quiet read. Nobody even notices you're gone.",
            "success": "You eat the good crisps and listen to the radio. When the team returns, damp and furious, you pretend you have been working hard.",
            "mild_success": "A peaceful afternoon, ruined only slightly by realising you've eaten the vegan sandwiches meant for Brenda.",
            "mild_failure": "The driver locks you in by accident. You spend four hours in the minibus with a single egg sandwich and your own thoughts.",
            "failure": "Your manager finds you asleep on the back seat with mayonnaise on your face. 'Team player' is crossed off your work review.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "The minibus handbrake slips. It rolls gently into the lake with you inside, winning the raft race by accident and being disqualified.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Steer over the waterfall",
            "key": "captain_the_raft_over_the_weir",
            "description": "There's a shortcut. It is a waterfall.",
            "critical_success": "You fly over the waterfall with a heroic yell and land perfectly, miles ahead. The CEO gives you a promotion from the riverbank.",
            "success": "You fly over the waterfall in a magnificent curve and win by the length of a car park. You get a raise and are now 'that one' in every company legend.",
            "mild_success": "You go over the waterfall and survive, though the raft doesn't. You swim the last bit, win because of a small rule and get a small raise for bravery.",
            "mild_failure": "You go over the waterfall sideways, lose a shoe and three colleagues. They're found later, sulking on a sandbank.",
            "failure": "The raft breaks up on the rocks. You're fished out by a man with a canoe and a lot to say about health and safety.",
            "critical_failure": "The waterfall is much taller than it looked. Your swivel chair spins all the way down. The ducks hold a small service.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "sets": {"income": "+3"},
            "deadly": "Went over a weir on a raft made of swivel chairs",
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
