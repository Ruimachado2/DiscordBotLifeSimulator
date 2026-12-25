# Everything, All at Once

EVENT = {
    "id": "crisis_everything_at_once",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.5,
    "title": "Everything, All at Once",
    "description": (
        "You check the calendar and go pale. Today, at the same time: a "
        "tax audit at 10 a.m., {friend}'s wedding at 10 a.m., and the "
        "removal van arriving at 10 a.m. to move your entire house.\n\n"
        "The auditor, the happy couple and the removal crew are all ringing your "
        "phone. Your phone is ringing your phone."
    ),
    "options": [
        {
            "label": "Do all three at once",
            "description": "Wedding outfit, tax folder, sofa on your back.",
            "critical_success": (
                "You file the audit from the back of the removal van while "
                "giving the wedding speech over speakerphone. The "
                "auditor cries at the speech. Every problem in your life "
                "is solved before lunch and a deep, total calm settles on you."
            ),
            "success": (
                "Somehow it works. The boxes arrive, the paperwork passes and "
                "you make it to the dance floor in time for the conga. "
                "Legendary."
            ),
            "mild_success": (
                "You survive the audit and the move, but arrive at the "
                "wedding during the cake. Half a triumph, half a sprint."
            ),
            "mild_failure": (
                "You bring the tax folder to the wedding and the wedding "
                "cake to the audit. Both go badly, but only a bit."
            ),
            "failure": (
                "The removal crew delivers your sofa to the church, the "
                "auditor finds a receipt for 40 kilos of glitter and "
                "{friend} isn't speaking to you."
            ),
            "critical_failure": (
                "The van drives off with the auditor inside, the wedding "
                "cake is filed as a business expense and you are declared "
                "the one getting married by mistake. Your stress meter "
                "explodes. Fully. To the very top."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
            "critical_success_effects": {"stress": "=0", "intelligence": 15},
            "critical_failure_effects": {"stress": "=100"},
        },
        {
            "label": "Skip the wedding",
            "description": "{friend} will understand. Eventually.",
            "critical_success": (
                "{friend} is so impressed you put the audit first that they "
                "film a wedding video message just for you. The move and "
                "the audit go smoothly. Everyone forgives everyone."
            ),
            "success": (
                "Without the wedding, the day is merely terrible instead of "
                "impossible. The audit passes and the boxes land in the "
                "right rooms."
            ),
            "mild_success": (
                "You get the audit and the move done, but the wedding photos "
                "online make you feel guilty. Half a relief."
            ),
            "mild_failure": (
                "{friend} sends you a single slice of cake with a note: "
                "'thinking of you'. It is clearly a threat."
            ),
            "failure": (
                "Skipping the wedding saves no time at all. The audit runs "
                "late, the van gets lost and {friend} changes the group "
                "chat name to 'People Who Showed Up'."
            ),
            "critical_failure": (
                "You're spotted on the wedding livestream, in the background, "
                "carrying a fridge past the church. {friend} pauses the vows "
                "to point at you. The whole town sees."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "critical_failure_effects": {"social": -25, "happiness": -15},
        },
        {
            "label": "Send a lookalike to the audit",
            "description": "Your cousin, in your coat, holding a briefcase.",
            "critical_success": (
                "Your cousin is so convincing the tax office decides they've "
                "been overcharging you for years. You get a refund cheque so "
                "big it has to be delivered by two people."
            ),
            "success": (
                "Your lookalike nods, says 'yes, quite' a lot and walks out "
                "with a small refund. You make the wedding and the move."
            ),
            "mild_success": (
                "The auditor seems suspicious but lets it go. A small refund, "
                "half the stress. Your cousin wants a cut."
            ),
            "mild_failure": (
                "The auditor asks your lookalike your date of birth. Your "
                "cousin guesses. Badly. You get a follow-up letter."
            ),
            "failure": (
                "Your cousin confesses everything in four seconds, including "
                "some things you didn't know about. More forms are coming."
            ),
            "critical_failure": (
                "The lookalike is so convincing the tax office takes your "
                "entire savings in your name. The cousin moves into your new "
                "house. You are now the lookalike, and you are broke and "
                "completely, totally stressed."
            ),
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-L"},
            "effects": {"money": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+L", "happiness": "-S"},
            "critical_success_effects": {"money": 500},
            "critical_failure_effects": {"money": "=0", "stress": "=100"},
        },
        {
            "label": "Hide in a removal box",
            "description": "Bubble wrap, darkness, peace.",
            "critical_success": (
                "The box is the quietest place you've ever been. You nap "
                "beautifully, wake up in your new home, and find the audit "
                "and the wedding sorted themselves out. Total zen."
            ),
            "success": (
                "You hide until the chaos passes. It somehow does. You "
                "emerge refreshed, wrapped in bubble wrap like a fancy pear."
            ),
            "mild_success": (
                "A pleasant hour in the box, until the crew stacks a lamp "
                "on you. Half a rest, half a lamp."
            ),
            "mild_failure": (
                "The box is labelled 'FRAGILE: KITCHEN'. You get packed with "
                "the spoons and unpacked into a drawer."
            ),
            "failure": (
                "The crew loads your box into the van. You spend the day in "
                "a motorway lay-by next to a wardrobe."
            ),
            "critical_failure": (
                "Your box is shipped to the wrong country. You are unpacked "
                "by a confused family who keep you as a lamp for a week."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "critical_success_effects": {"stress": "=0"},
            "critical_failure_effects": {"happiness": -20, "social": -10},
        },
    ],
}
