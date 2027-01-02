# The Great Trolley Derby

EVENT = {
    "id": "rebel_trolley_derby",
    "stages": ["teen", "young_adult"],
    "title": "The Great Trolley Derby",
    "description": (
        "Once a year, the town's teenagers race supermarket trolleys down "
        "Gallows Hill at midnight. Nobody remembers who started it. The "
        "trophy is a traffic cone painted gold.\n\n"
        "Your trolley has one wobbly wheel and a strong will of its own. It "
        "seems to want to win."
    ),
    "options": [
        {
            "label": "Race it straight down the hill",
            "description": "No brakes. Trolleys don't have brakes.",
            "critical_success": "You win by a whole street and claim the golden cone. The trolley, happy at last, retires to a garden centre.",
            "success": "You cross the line first in a shower of sparks. The golden cone is yours.",
            "mild_success": "Third place and only mildly bruised. A bronze cone, made of cardboard.",
            "mild_failure": "The wobbly wheel takes over and drives you into a hedge. You win the 'Best Crash' award.",
            "failure": "You hit the kerb at the bottom and are launched into the duck pond, still holding the trolley.",
            "critical_failure": "The hill wins. It always wins in the end.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Lost a shopping trolley race to a hill",
        },
        {
            "label": "Be the pusher, not the rider",
            "description": "Your friend can sit inside. You'll run behind.",
            "critical_success": "You push so hard you take off together and land at the finish line. Shared victory. Shared cone.",
            "success": "You give a mighty push and your friend wins. They share the glory, mostly.",
            "mild_success": "Your friend comes fourth. You come fourth too, face first, but it's fine.",
            "mild_failure": "You let go too early. Your friend has a long talk with the trolley on the way down.",
            "failure": "You trip on the start line and the trolley goes without either of you.",
            "critical_failure": "You're dragged all the way down the hill holding on to the handle. You're now very fit and very sore.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Break the best racer's trolley",
            "key": "sabotage_the_favourite",
            "conduct": "shifty",
            "description": "Loosen a wheel on Big Daz's trolley.",
            "critical_success": "Big Daz's trolley falls apart gently and he lands on a pile of coats. He wins nothing, nobody's hurt, nobody knows. Perfect crime.",
            "success": "Big Daz wobbles out of the race. You come second and feel a bit guilty.",
            "mild_success": "It slows him down a bit, but he still beats you. Big Daz is just good.",
            "mild_failure": "You loosen the wrong trolley. It's yours.",
            "failure": "Big Daz sees you do it. Big Daz is not called 'Big' for nothing.",
            "critical_failure": "Big Daz's whole gang sees you. You spend the night in a trolley, being pushed home very slowly by all of them.",
            "checks": {"intelligence": 1, "social": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -20, "social": "-M"},
        },
        {
            "label": "Run the betting",
            "description": "Someone has to take the bets.",
            "critical_success": "You make a fortune on the betting, pay everyone out fairly and still go home with pockets stuffed full of notes. The derby asks you to run it every year.",
            "success": "You make a nice profit on the unlikely winners. Everyone's happy.",
            "mild_success": "You get back what you put in, plus a handful of crisps.",
            "mild_failure": "The favourite wins and you owe everyone money.",
            "failure": "Your notebook blows away down the hill. Nobody trusts your memory.",
            "critical_failure": "A policeman places a bet, then arrests you. He's very fair about it, but still.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "school_tuck_shop_bank"}],
                        "not_happened": [
                            {"event": "school_tuck_shop_bank", "option": "tell_a_teacher_about_it"},
                            {"event": "school_tuck_shop_bank", "option": "eat_the_evidence"},
                        ],
                    },
                    "success": "Your experience as the playground banker pays off. You make a nice profit on the unlikely winners.",
                    "mild_success": "You take bets in cash and, out of habit, a few sweets.",
                    "failure": "Your notebook blows down the hill, and someone mentions the day your sweet bank failed. Nobody trusts your memory.",
                }
            ],
        },
    ],
}
