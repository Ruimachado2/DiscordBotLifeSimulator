# The Antidote

EVENT = {
    "id": "zombie_antidote",
    "forms": ["zombie"],
    "weight": 2,
    "title": "The Antidote",
    "description": (
        "Your left ear fell off this morning. You're running out of "
        "plasters. It's time to find a cure before there's nothing left "
        "to cure.\n\n"
        "There are rumours of an antidote: in a laboratory, in a "
        "grandmother's recipe book, and at the bottom of a pub quiz prize."
    ),
    "options": [
        {
            "label": "Break into the laboratory",
            "description": "Science got you into this.",
            "critical_success": "You drink the antidote and your heart starts beating, your cheeks go pink and your left ear grows back. You find the old one in the lab fridge.",
            "success": "You find a glowing green vial labelled 'ANTIDOTE (DO NOT DRINK)'. You drink it. Your heart starts beating again.",
            "mild_success": "The antidote works and you're alive again, but you glow faintly green in the dark. You're human, and a very good night light.",
            "mild_failure": "You grab the wrong vial and splash yourself with something fizzy. You escape still dead, slightly dissolved, with alarms ringing behind you.",
            "failure": "You set off every alarm and leave behind a finger. They'll be able to identify you.",
            "critical_failure": "You trip the alarm, get locked in the cold store and are labelled as a science sample for two days. You escape short one toe and still very dead.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"health": "+L", "happiness": "+L"},
            "failure_effects": {"health": -20, "stress": 15},
            "sets": {"form": "human"},
            "critical_failure_effects": {"stress": 40},
        },
        {
            "label": "Try Grandma's soup",
            "description": "It cures everything else.",
            "critical_success": "One spoonful and you're alive again, ears and all. Grandma isn't even surprised and sends you home with three jars, just in case.",
            "success": "Grandma's soup brings you back to life. She is not surprised. 'Same thing happened to your grandfather,' she says.",
            "mild_success": "The soup brings you back to life, but it takes nine bowls and you smell of onions for a fortnight.",
            "mild_failure": "The soup warms you up but doesn't bring you back. Grandma sighs, sends you home with leftovers and tells you to wear a vest.",
            "failure": "The soup is delicious but you're still dead. Grandma gives you a second bowl anyway.",
            "critical_failure": "You eat too fast and your jaw falls into the bowl. Grandma fishes it out, glues it back on and tells you you're still dead.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "You bake the bread to go with Grandma's soup, and between you it works. 'Proper crust,' she says, as your heart restarts.",
                    "critical_success": "Your loaf and her soup are so good that your pulse returns while you're having second helpings. Grandma demands the recipe.",
                    "failure": "The soup is delicious but you're still dead. Grandma asks why you didn't bring one of your loaves.",
                },
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"health": "+M", "stress": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Win the pub quiz",
            "description": "First prize is an antidote. Obviously.",
            "critical_success": "You win by fifty points. The antidote works instantly and your ear grows back during the round of applause.",
            "success": "You answer the final question about 1980s snooker champions and win the antidote. Life returns with a sneeze.",
            "mild_success": "You win on a tiebreak and come back to life, but the pub makes you sing its victory song every Thursday for a year.",
            "mild_failure": "You come third and win a bag of crisps. Your brain is just slow enough these days to forget the name of the pub on the way home.",
            "failure": "You come second. The prize is a meat raffle. You're very tempted.",
            "critical_failure": "You answer every question with 'brains'. You're right twice, but you finish last and the quizmaster asks you to stop eating the pencils.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"intelligence": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Stay a zombie",
            "description": "No stress. No sleep. Who needs ears?",
            "critical_success": "Your zombie walking club becomes the most popular club in town. A lap of the park takes four hours and nobody has ever been happier.",
            "success": "You decide to enjoy your undeath. You start a zombie walking club. It's very, very slow.",
            "mild_success": "You enjoy being a zombie, mostly. Your walking club has one member, and the walks are very, very slow.",
            "mild_failure": "Your finger drops into your tea at the café. You fish it out, but the waiter gives you a look.",
            "failure": "Your nose falls off at the café. A waiter brings it back on a little plate.",
            "critical_failure": "Bits of you fall off all over town. The library starts a lost property shelf just for you. Your nose is on it, between two umbrellas.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15},
        },
    ],
}
