# The Good Armchair

EVENT = {
    "id": "pet_armchair_claim",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Good Armchair",
    "description": (
        "{pet} has taken the good armchair. Not for a nap: for ever. There is a tiny name sign on the arm that reads 'RESERVED'. You didn't make it.\n\nEvery time you sit anywhere else, {pet} gives you a look that says you are in the wrong seat, and also the wrong life."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Take the chair back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_union_renewal",
                                "option": "hold_firm_this_time",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "{pet} remembers you don't give in easily. They give up the chair with a sigh and take your lap.",
                    "failure": "This is a pet protest. {pet} knocks every cushion on the floor, looking straight at you.",
                }
            ],
            "description": "It's your chair. You paid for it.",
            "critical_success": "You sit down with such calm confidence that {pet} bows and fetches your slippers. The armchair has never been so comfortable.",
            "success": "You lift {pet} out gently and sit down first. After a long stare, {pet} settles on your lap, which is maybe even better.",
            "mild_success": "You get the chair for ten minutes, until {pet} lies across the doorway and refuses to let you get up for the kettle.",
            "mild_failure": "You sit down, but {pet} sits on your head. Technically you have the chair.",
            "failure": "{pet} knocks every cushion on the floor, one at a time, while looking straight at you. You sit on the floor.",
            "critical_failure": "{pet} claws a small, neat 'NO' into the fabric. You lose the argument, and nobody would buy the chair now.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Buy a second armchair",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Crumbles decides who sits where. You take the good one, {pet} takes the new one, and Crumbles says it was all thanks to Crumbles.",
                    "failure": "Crumbles moves into the new chair on a long extension lead. You have paid for the privilege.",
                }
            ],
            "description": "Peace costs money. Not much, hopefully.",
            "critical_success": "You find a splendid second armchair outside a charity shop. {pet} inspects it, approves it and takes it over too.",
            "success": "The new chair is a hit. You take the good one and {pet} takes the new one. Everyone claims they won.",
            "mild_success": "The second chair is fine, but {pet} sits in the box it came in. You keep the chair. The box is the real winner.",
            "mild_failure": "The second chair is the wrong colour, judging by the look {pet} gives it. You use it to hang coats on.",
            "failure": "{pet} sits in both chairs at once, somehow, and you have paid for the privilege.",
            "critical_failure": "The delivery men take the old chair away by mistake. {pet} watches it go, then looks at you.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Learn to love the beanbag",
            "description": "Give in with dignity.",
            "critical_success": "The beanbag turns out to be wonderful for your back. {pet} comes over and tries to sit on you too, which feels like an honour.",
            "success": "You settle on the beanbag and find it surprisingly comfortable. {pet} lets you hold the remote, to be kind.",
            "mild_success": "The beanbag is lumpy but fine. {pet} lets you hold the remote as long as you don't change channel.",
            "mild_failure": "The beanbag eats you slowly. You need a hand to get out, and {pet} doesn't offer one.",
            "failure": "The beanbag bursts, covering the carpet in tiny white beads. {pet} rolls in them and looks delighted.",
            "critical_failure": "The little beads are everywhere, even in the kettle. {pet} sits on the good armchair looking very calm while you hoover for hours.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "fitness": "-XS"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Use lasagne to get it back",
            "key": "fight_for_it_with_a_lasagne",
            "description": "Bribes work on most things with whiskers.",
            "critical_success": "{pet} follows the lasagne to the kitchen, you sit in the armchair, and the lasagne is somehow still in the oven. A complete victory.",
            "success": "The lasagne draws {pet} out of the chair for a good half hour. You sit in it and feel like a king.",
            "mild_success": "{pet} takes the lasagne, then returns to the chair. At least it was a nice lasagne.",
            "mild_failure": "{pet} ignores the lasagne and sits in it instead, on the plate. The chair is now very warm.",
            "failure": "The lasagne ends up on the armchair. {pet} approves of the new flavour. You do not.",
            "critical_failure": "The armchair is now lasagne-scented for ever and {pet} sleeps on it more than ever. You smell it in your dreams.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
