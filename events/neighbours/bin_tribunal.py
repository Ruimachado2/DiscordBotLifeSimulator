# The Bin Day Tribunal

EVENT = {
    "id": "neighbour_bin_tribunal",
    "stages": ["adult", "senior"],
    "title": "The Bin Day Tribunal",
    "description": (
        "You put your bins out on Tuesday. Bin day is Wednesday. The street has set up an emergency court at the end of the road, with folding chairs, a judge's hammer and Mr Pemberton in a judge's wig.\n\nThe charge: 'Putting Bins Out Too Early'. Lots of people have come to watch. Someone is selling flapjacks."
    ),
    "options": [
        {
            "label": "Plead not guilty",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "home_bin_day"}]},
                    "success": "You tell the court about all your past trouble with bin day. They decide nobody could be expected to get it right, and let you go.",
                    "failure": "The other side also talks about all your past trouble with bin day. Guilty, within seconds.",
                }
            ],
            "description": "The bins put themselves out. Probably foxes.",
            "critical_success": "Your defence is so brilliant that Mr Pemberton takes off his wig and weeps. The bins are cleared and given an apology.",
            "success": "You produce a calendar with a misprint. The tribunal finds you innocent and blames the printers.",
            "mild_success": "The tribunal can't decide. You're let off with a warning and a flapjack.",
            "mild_failure": "Guilty, but not completely your fault. You must hold the judge's hammer at the next trial.",
            "failure": "Guilty. Your bins are locked up on the village green for a week, to shame them.",
            "critical_failure": "Completely guilty. A sign goes up on your house: 'HERE LIVES AN EARLY BINNER'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Beg the court to be kind",
            "key": "throw_yourself_on_the_mercy_of_the_court",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_cat_translator",
                                "option": "switch_it_off_and_pretend_it_never_happened",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "mild_success": "The judge's own cat has told him what you said about his hedge. You cry about that too, and your punishment is to pick up leaves.",
                    "success": "Mr Pemberton has heard, via Lord Whiskerton, what you said about his hedge. You weep so sincerely about it that he lets you off with one cake.",
                    "mild_failure": "Mr Pemberton holds up a cat collar, significantly, and gives your crying a four.",
                    "failure": "You faint into the flapjacks. The judge, who knows exactly what you said about his hedge, fines you for every one.",
                }
            ],
            "description": "Cry. Really cry.",
            "critical_success": "Your tears move the whole street. They forgive you, and Mr Pemberton lets you wear the wig.",
            "success": "The tribunal shows mercy. You're sentenced to bake one cake for the residents. You're quite proud of it.",
            "mild_success": "Your sobbing earns you a lighter sentence: you have to pick up everyone's leaves for a weekend.",
            "mild_failure": "Your crying is judged 'unconvincing'. A neighbour gives you marks out of ten. You get a four.",
            "failure": "You overdo it and faint into the flapjacks. You're fined for the flapjacks.",
            "critical_failure": "You cry so loudly that the real council turns up and fines everyone, mostly you.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "effects": {"social": "+S", "stress": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Challenge the judge to a fight",
            "key": "challenge_the_judge_to_trial_by_combat",
            "description": "It's a very old right. Apparently.",
            "critical_success": "You and Mr Pemberton have a wheelie bin fight. You win, he shakes your hand, and the street calls you 'Bin Champion'.",
            "success": "You win a bin race down the hill and are cleared. It's the most fun the street has had in years.",
            "mild_success": "It's a draw. The bins collide at the bottom and everyone agrees to call it even.",
            "mild_failure": "Mr Pemberton is 79 and much faster than you. You lose on the second lap.",
            "failure": "You ride your bin down the hill. The bin stops at the wall. You don't.",
            "critical_failure": "Your wheelie bin picks up speed down the hill and carries you straight under the actual bin lorry.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Lost a court case run by wheelie bins to the real bin lorry",
        },
        {
            "label": "Move the bins back in",
            "description": "Quietly. Nobody saw a thing.",
            "critical_success": "You move them back so smoothly that everyone forgets why they came. The trial turns into a street party.",
            "success": "The bins go back in, the case collapses and you buy a flapjack. Lovely.",
            "mild_success": "The case is dropped, but the court will be watching your bins from now on.",
            "mild_failure": "One bin gets stuck at the gate. The tribunal watches you fight it for ten minutes.",
            "failure": "You move them back in and miss the real bin day. Your bins are full for two weeks.",
            "critical_failure": "You drop the bin and spill everything. Mr Pemberton reads your shop receipts aloud to everyone watching.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "money_lost": {"success": -1},
        },
    ],
}
