# The Tangled Fairy Lights

EVENT = {
    "id": "season_festive_tangled_lights",
    "season": "festive",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Tangled Fairy Lights",
    "description": (
        "Last January you put the fairy lights away neatly. You are quite sure of it. "
        "The box now contains one single knot the size of a football, which is faintly warm.\n\n"
        "The tree is up. The tree is naked. The tree is judging you."
    ),
    "options": [
        {
            "label": "Untangle it patiently",
            "description": "One strand at a time. A podcast helps.",
            "critical_success": "Three hours in, the knot simply falls open like a flower, every bulb lights first time and you feel like a wizard.",
            "success": "After a long, calm evening the lights are free and glowing. The tree looks magnificent and you feel oddly proud.",
            "mild_success": "Most of it comes loose. Two bulbs are dead, so the tree has a small, dignified dark patch.",
            "mild_failure": "You free the lights but they only work in the shape of a lopsided triangle. You hang them as a deliberate feature.",
            "failure": "The knot gets tighter the longer you look at it. You give up at midnight, with a sore neck and a tiny, tight ball.",
            "critical_failure": "You untangle everything, plug in, and the whole lot blows a fuse. The house goes dark and you sit in it, holding a very clean string of useless lights.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Buy a new set",
            "description": "Money solves knots.",
            "critical_success": "The new lights have forty settings, including 'gentle snowfall'. The tree has never looked better and a neighbour asks where you got them.",
            "success": "A nice new set goes up in ten minutes flat. The old knot is placed in a drawer, to be dealt with by future you.",
            "mild_success": "The new lights are lovely, though the shop's 'warm white' turns out to be as bright as a hospital.",
            "mild_failure": "The new lights are lovely, but you've bought them with the wrong plug. You spend an evening hunting for an adaptor.",
            "failure": "The new set is a flashing disco version. You can't find the off switch and the tree flashes until Boxing Day.",
            "critical_failure": "The new lights arrive already tangled, and so does the spare set. You now own two footballs of knots.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Wrap the whole knot round the tree",
            "description": "Call it modern art.",
            "critical_success": "The glowing knot sits in the branches like a captured star. Visitors call it 'bold' and 'genuinely beautiful' and ask for your designer's name.",
            "success": "The knot looks brilliant, in a messy, deliberate way. Guests take photos and say it's very you.",
            "mild_success": "The tree looks bright on one side and like a plug socket on the other. People are kind about it.",
            "mild_failure": "Half the lights flicker and click. The tree sounds like an anxious cricket.",
            "failure": "The weight of the knot pulls the whole tree sideways. It leans on the sofa for a week like a tired friend.",
            "money_lost": {"critical_failure": -80},
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "The knot gets hot, the tree gets warm and a smoke alarm gets very, very involved. You decorate with a wet blanket, and replace the carpet.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave the tree naked",
            "description": "Simple and festive.",
            "critical_success": "A friend sees the plain tree and calls it 'Scandinavian'. Suddenly it is very fashionable and you feel calm and smug.",
            "success": "The bare tree looks peaceful. You hang three baubles and call it done. Nobody complains and your evening is free.",
            "mild_success": "The tree looks a bit sad, but you spend the saved evening on the sofa with a mince pie, which is fair.",
            "mild_failure": "A relative asks if the tree has 'finished' yet. You say yes, and they take it very badly.",
            "failure": "The bare tree makes the room feel like a waiting room. You buy tinsel in a panic and it doesn't help.",
            "critical_failure": "A neighbour's cat gets in and takes the naked tree as a personal invitation. It reaches the top, the tree goes over and the mince pies are lost.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Leave the knot out with a thank-you note",
            "description": "You know a tidy sort.",
            "critical_success": "By morning the lights are on the tree, sorted by colour, and every spare bulb has been mended. A note says 'My pleasure'.",
            "success": "Morning: one perfectly coiled string and a small note, 'No bother'.",
            "mild_success": "It's sorted the knot into two smaller knots. Kind.",
            "mild_failure": "It only does socks, says the note.",
            "failure": "It's paired the bulbs and put them in your drawer.",
            "critical_failure": "It thinks the whole tree is a mistake and has tidied it away.",
            "conditions": {
                "happened": [
                    {
                        "event": "super_sock_thief",
                        "option": "leave_a_thank_you_note",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
