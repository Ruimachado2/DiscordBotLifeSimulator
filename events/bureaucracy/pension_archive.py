# The Lost Pension

EVENT = {
    "id": "admin_pension_archive",
    "title": "The Lost Pension",
    "description": (
        "The Pension Office has written to say they've 'misplaced' you. "
        "Your file is somewhere in the archive in the basement, which goes "
        "down eleven floors and has never been fully mapped.\n\n"
        "The clerk hands you a torch, a ball of string and a sandwich. "
        "'People do come back,' she says, without much conviction."
    ),
    "stages": ["senior"],
    "options": [
        {
            "label": "Go down into the archive",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "Floor seven, cabinet M. Your file is stamped DECEASED, then crossed out, in your own handwriting. The clerk claps, and a small pension starts again.",
                    "mild_success": "You find your file in the 'Departed' drawer, where it's been since that unfortunate letter. It takes some arguing, but it counts.",
                    "failure": "You find your file under 'Departed'. The long-lost clerk assumes you're a ghost and wants to chat about it until teatime.",
                }
            ],
            "description": "Bring your own file back. Bring the sandwich.",
            "critical_success": "You find your file, plus a missing payment from 1974 with decades of interest. You come back up rich, with a great story and a pension that starts arriving the following week.",
            "success": "Floor seven, cabinet M. You find your file, dust it off and bring it back. The clerk claps, and a small pension starts arriving the following week.",
            "mild_success": "You find your file, but it's half eaten by an archive moth. Half a pension is better than none, and it starts arriving the following week.",
            "mild_failure": "The string runs out on floor four. You find your way back by following the smell of the canteen.",
            "failure": "You meet the archive's long-lost clerk, who's been down there since the 1970s. He won't let you leave without a chat.",
            "critical_failure": "You go down to floor eleven and are never seen again. Your file is found next week, filed under 'M' for 'Missing'.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "critical_success_effects": {"money": 900},
            "effects": {"money": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Lost in the pension archive, filed under 'M' for 'Missing'",
            "sets": {"income": "+2"},
        },
        {
            "label": "Write a very stern letter",
            "description": "Underlined. In green ink.",
            "critical_success": "Your letter is so stern that the Pension Office sends a manager round with flowers, an apology and all the money you missed.",
            "success": "They find your file within a week. The letter is pinned to the staff noticeboard as a warning.",
            "mild_success": "They write back to say your letter is 'being processed'. Your pension arrives, a bit late.",
            "mild_failure": "Your letter is also misplaced. In the archive. Floor nine.",
            "failure": "They reply to ask for proof that you're old enough for a pension. Your face, apparently, is not enough.",
            "critical_failure": "Your letter is so stern that a junior clerk faints. You're sent a bill for her day off.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Organise a protest of pensioners",
            "description": "Deckchairs, flasks and placards.",
            "critical_success": "Hundreds turn up. The office gives in by lunchtime and everyone's files are found. You're carried home in a deckchair.",
            "success": "Forty pensioners with flasks camp outside. Your file reappears like magic.",
            "mild_success": "Twelve people turn up, mostly for the biscuits. Your file is found eventually.",
            "mild_failure": "It rains. The protest moves to the café and forgets what it was protesting about.",
            "failure": "The protest gets out of hand when someone's bowls club joins. A very nervous policeman sends you all home.",
            "critical_failure": "You're arrested for 'aggressive knitting'. It's in the paper with a photo of you shaking a scarf.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M", "money": "+S"},
            "sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Live without it for a bit",
            "description": "You've got bread. And a neighbour who makes soup.",
            "critical_success": "The office finds your file on its own and pays you double by mistake. You decide not to mention it.",
            "success": "You get by just fine, and the file turns up a month later with a little apology note.",
            "mild_success": "You manage, though you have to have toast for tea quite a lot.",
            "mild_failure": "Money's tight and you have to sell your good china. You liked that china.",
            "failure": "You run short and end up borrowing from a neighbour. They charge interest.",
            "critical_failure": "The office closes your account for 'inactivity'. You have to prove you're alive. There's a form.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"mild_failure": "+S", "critical_success": "+M"},
        },
        {
            "label": "Take the staff stairs",
            "key": "member_take_the_staff_stairs",
            "description": "There's a short way. It's behind the mop.",
            "critical_success": "Your file's in the tea room, holding a window open, with a forgotten payment clipped to it.",
            "success": "Four steps behind the mop and there you are. The pension starts again.",
            "mild_success": "You find your file, slightly mopped. The pension starts again.",
            "mild_failure": "The staff stairs only go to the staff toilet.",
            "failure": "The door swings shut behind you. You're let out at home time.",
            "critical_failure": "You knock over the main list of all the files. Nobody will be found again this year, you included.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "income": "+2",
            },
        },
    ],
}
