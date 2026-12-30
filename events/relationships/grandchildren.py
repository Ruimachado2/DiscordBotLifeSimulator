# The Grandchildren Are Coming

EVENT = {
    "id": "rel_grandchildren",
    "stages": ["senior"],
    "conditions": {"children": {"min": 1}},
    "weight": 1.5,
    "title": "The Grandchildren Are Coming",
    "description": (
        "Your kids are dropping the grandchildren off for the whole "
        "weekend. 'They're no trouble,' your kids say, already reversing "
        "out of the drive.\n\n"
        "The grandchildren are standing on your doorstep. One is holding a "
        "drum kit. The other is holding a lizard."
    ),
    "options": [
        {
            "label": "Spoil them rotten",
            "description": "Ice cream for breakfast. Bedtime is a suggestion.",
            "critical_success": "Ice cream, rollercoasters and a sleepover in a blanket fort. The grandchildren tell everyone you're 'better than Christmas'. You have it in writing.",
            "success": "The best weekend of their lives. They hand back two sugar-crazed children and you've never felt more loved.",
            "mild_success": "A brilliant weekend, though you sit out the rollercoaster with the lizard and a very bad back.",
            "mild_failure": "They have a lovely time, then get the hiccups for six hours. The drum kit is somehow involved.",
            "failure": "They're sick on the rollercoaster. Both of them. On you. In matching patterns.",
            "critical_failure": "They're sick on the rollercoaster, then on the teacups, then on the lizard. The lizard has not forgiven anyone.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+L", "stress": "+S"},
            "sets": {"personality": {"spender": "+1"}},
        },
        {
            "label": "Teach them a skill",
            "description": "Fishing, knitting or card tricks.",
            "critical_success": "They learn three card tricks and how to knit a scarf, then perform both at once at Sunday lunch. You're booked for next weekend.",
            "success": "They master a card trick and perform it for everyone at Sunday lunch. You're credited as 'the magician's teacher'.",
            "mild_success": "They learn the card trick, but only the bit where the card disappears. It has not come back. Neither has the queen of hearts.",
            "mild_failure": "They master the trick and win your biscuit money at snap. You're quietly proud of how well they cheated.",
            "failure": "They master the card trick and use it to win your pension in a game of snap.",
            "critical_failure": "They take your pension at snap, then the lizard wins the rest. It has a very good poker face.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"money": "-S", "happiness": "+S"},
        },
        {
            "label": "Let the lizard run the household",
            "description": "It seems to have a plan.",
            "critical_success": "The lizard runs a tight ship. Bedtime at seven, teeth brushed, drum kit packed away. You put its picture on the fridge.",
            "success": "The lizard keeps everyone in line with one cold stare. A peaceful weekend. You consider getting your own lizard.",
            "mild_success": "The lizard keeps the children in line, but also you. You're not allowed in the good chair any more.",
            "mild_failure": "The lizard manages a short reign of terror, then falls asleep on the radiator. The children use the drum kit as a sledge.",
            "failure": "The lizard escapes into the walls. You hear it at night. It is still there.",
            "critical_failure": "The lizard takes over the airing cupboard and starts a following. The children bring it offerings of crisps. You are not invited.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Join their band",
            "description": "Every drum kit needs a tambourine.",
            "critical_success": "Old Timer and the Gremlins headline the street party and get a record deal from a man in a van. You sign autographs on tambourines.",
            "success": "Your band, Old Timer and the Gremlins, plays the street party. You get an encore. The neighbours ask for another.",
            "mild_success": "The gig goes down well, though you play the tambourine so hard your wrist needs a bag of frozen peas afterwards.",
            "mild_failure": "Half the street loves it. The other half sends a petition. The grandchildren frame the petition as your first review.",
            "failure": "The neighbours call the council about the noise. You receive a warning letter addressed to 'the gremlins'.",
            "critical_failure": "The neighbours call the council, the council sends a man, and the man joins the band. He is terrible. The police arrive next.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_extreme_grandparent"}]},
                    "success": "You tell them your own nan was a professional gamer at 82 and you have a reputation to keep. The band plays the street party and gets an encore. The neighbours ask for another.",
                    "mild_success": "You channel xX_DeathNana_Xx and play the tambourine with real menace.",
                    "failure": "You try to live up to your nan's legend with a drum solo. The neighbours call the council.",
                }
            ],
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "health": "-XS"},
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "critical_failure": {"neighbours": "-1", "council": "-1"},
                "failure": {"neighbours": "-1", "council": "-1"},
                "success": {"neighbours": "+1"},
            },
        },
    ],
}
