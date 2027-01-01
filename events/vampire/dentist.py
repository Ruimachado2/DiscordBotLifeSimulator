# The Dentist
# Fangs need check-ups too. The dentist has never seen anything like it.

EVENT = {
    "id": "vamp_dentist",
    "forms": ["vampire"],
    "title": "The Dentist",
    "description": (
        "One of your fangs has gone wobbly. You can't bite anything "
        "without it clicking, which really spoils the drama.\n\n"
        "The only dentist open after dark is Mr Pellow, who works from a "
        "converted ice-cream van and has a sign saying 'NO QUESTIONS "
        "ASKED (SOME QUESTIONS ASKED)'."
    ),
    "options": [
        {
            "label": "Let Mr Pellow have a look",
            "description": "Open wide. Try not to bite.",
            "critical_success": "Mr Pellow fixes the fang, polishes the other one and fits a tiny gold star. You've never looked more fabulous.",
            "success": "The fang is fixed. Mr Pellow says your teeth are 'very pointy but very clean'.",
            "mild_success": "The fang is fixed, but your gums are numb and you dribble in a very undignified way all evening.",
            "mild_failure": "Mr Pellow faints at the sight of your fangs. You have to finish the job yourself with his mirror. You don't have a reflection.",
            "failure": "He pulls the wrong fang. Now you have one. You look like a very sad walrus.",
            "critical_failure": "He fills the fang with garlic paste 'for strength'. You run out of the ice-cream van screaming into the night.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_werewolf"]},
                    "success": "Mr Pellow says he's seen these teeth before, last time at full moon. The fang is fixed.",
                    "mild_failure": "He finds an old bit of sausage from your wolf days. The click remains.",
                    "failure": "He pulls the wrong fang, saying it was easier when you had forty. Now you have one.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_night_dentist",
                                "option": "have_the_full_check_up",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Mournington's work,' says Mr Pellow, tapping a tooth, and tuts. He fixes the fang properly.",
                    "failure": "'Mournington's work,' says Mr Pellow, and pulls the wrong one to make a point. Now you have one fang.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -20, "happiness": "-M"},
        },
        {
            "label": "Pull it out yourself",
            "description": "A bit of string and a door. Classic.",
            "critical_success": "The fang pops out and a perfect new one grows back by midnight, sharper than ever. Vampires are brilliant.",
            "success": "Out it comes. A new one grows in by the end of the week.",
            "mild_success": "It comes out, eventually, along with the door handle.",
            "mild_failure": "The string snaps and you headbutt the door. The fang stays. Your forehead doesn't.",
            "failure": "You slam the door on your own face. The fang is still wobbly. Your nose is now wobbly too.",
            "critical_failure": "The door comes off its hinges and lands on you. The fang finally drops out when the neighbours lift it off.",
            "critical_failure_effects": {"health": -25},
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Learn to live with the click",
            "description": "It's quite a nice click, really.",
            "critical_success": "You turn the click into a rhythm and start a one-vampire percussion act. It's a hit at goth nights.",
            "success": "You get used to it. You even start to like it.",
            "mild_success": "It's fine, mostly. You just avoid toffee.",
            "mild_failure": "The man at the bus stop asks why your mouth is ticking. You have no good answer.",
            "failure": "The fang falls out into someone's drink at a party. They drink it. Nobody notices but you.",
            "critical_failure": "The fang falls out during a dramatic hiss at a hunter. He laughs so hard he forgets to stake you.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "vamp_morwenna_calls",
                                "option": "cook_her_dinner_at_yours",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Morwenna says she likes the click. It's how she knows where you are. You choose to hear that as affection.",
                    "failure": "The fang falls out into Morwenna's soup. She keeps it, labelled, with the Guild's other exhibits.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Get a full set of gold fangs",
            "description": "If you're going to do it, do it in style.",
            "critical_success": "Your new gold fangs dazzle the whole town. Vampires across Europe ask who your dentist is.",
            "success": "Gleaming gold fangs. Every smile is an event.",
            "mild_success": "They look great, but they're heavy. Your head tilts forward slightly.",
            "mild_failure": "The gold fangs set off every metal detector in town. You can't go anywhere.",
            "failure": "A magpie steals one of your gold fangs while you're asleep. It's in a tree now.",
            "critical_failure": "The fangs are fake gold. They go green in a week and so does your tongue.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
