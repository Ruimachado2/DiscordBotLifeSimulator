# The Glasses on Your Head

EVENT = {
    "id": "twilight_glasses_on_head",
    "stages": ["senior"],
    "title": "The Glasses on Your Head",
    "description": (
        "You have turned the house upside down looking for your reading glasses. You have checked the sofa, the kitchen, the shed and the freezer.\n\n"
        "You cannot read the note you left to remind yourself where they are."
    ),
    "options": [
        {
            "label": "Retrace your steps",
            "description": "Methodical. Calm. Slow.",
            "critical_success": "You find the glasses on the first step, and a lost ten-pound note beside them. A good day.",
            "success": "You find them in the bathroom, next to the toothpaste. The search ends happily.",
            "mild_success": "You find an old pair in a drawer. They are not quite right, but they work.",
            "mild_failure": "You retrace so many steps that you forget what you were looking for.",
            "failure": "You find your keys, your purse and a sandwich, but not the glasses.",
            "critical_failure": "You retrace your steps all the way to the shops, where nobody has seen them.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": 10},
        },
        {
            "label": "Ask a neighbour to look",
            "description": "A fresh pair of eyes.",
            "critical_success": "The neighbour spots them at once, and stays for a cup of tea and a long chat about the good old days.",
            "success": "They are on your head, of course. You both laugh.",
            "mild_success": "The neighbour finds them under a cushion. They stay for a biscuit.",
            "mild_failure": "The neighbour cannot find them either, and borrows your last biscuit.",
            "failure": "The neighbour finds them, but wants to tell everyone on the street.",
            "critical_failure": "The neighbour finds them, tells the street and the story is in the parish newsletter.",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "{neighbour} doesn't even come in. They ring to say the glasses are on your head. They've been watching all morning.",
                    "failure": "{neighbour} finds them, and puts 'PENSIONER LOSES OWN HEAD' on the front of the newsletter.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "standing": {
                "mild_success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+1"},
            },
        },
        {
            "label": "Give up and go without",
            "description": "Read nothing. Think more.",
            "critical_success": "Without the glasses you spend the day in the garden, and it is the best day of the month.",
            "success": "A peaceful, unread day. The birds are loud and lovely.",
            "mild_success": "A quiet day, though you cannot do the crossword.",
            "mild_failure": "You mistake the salt for the sugar. Tea is a surprise.",
            "failure": "You post your gas bill to the wrong address and your Christmas card to the gas board.",
            "critical_failure": "You use a toothpaste tube as a hand cream. Your teeth are fine, your hands are minty.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Buy a new pair",
            "description": "Another pair, for the collection.",
            "critical_success": "The optician has a sale and you leave with three pairs and a free case. You never lose one again.",
            "success": "A fine new pair, and a neat lanyard to keep them safe.",
            "mild_success": "A nice new pair, though a bit pricey.",
            "mild_failure": "The new glasses are slightly wrong for your eyes. Everything looks a little tilted.",
            "failure": "You buy the new pair, go home, and find the old pair on your head.",
            "critical_failure": "You buy the new pair and lose them on the walk home.",
            "checks": {"money": 1},
            "effects": {"happiness": "+S", "money": "-S"},
        },
        {
            "label": "Send {pet} to fetch them",
            "description": "It might work.",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "{pet} returns with your glasses, your spare glasses and a ten-pound note from under the sofa.",
            "success": "{pet} leads you to the mirror and looks at your head, then at you.",
            "mild_success": "{pet} brings you a slipper, then, after a think, the glasses.",
            "mild_failure": "{pet} brings you every left shoe in the house.",
            "failure": "{pet} finds them and will not give them back.",
            "critical_failure": "{pet} buries them in the garden, with the note.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": 10},
        },
    ],
}
