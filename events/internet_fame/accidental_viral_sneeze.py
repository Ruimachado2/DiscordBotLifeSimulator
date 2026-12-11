# The Sneeze Heard Round the World

EVENT = {
    "id": "net_viral_sneeze",
    "title": "The Sneeze Heard Round the World",
    "description": (
        "You meant to post a calm photo of your breakfast on Snapgram. "
        "Instead you posted a four-second video of yourself sneezing so "
        "hard that your toast flies into the ceiling fan.\n\n"
        "It has 11 million views. People are remixing it with orchestras. "
        "A cereal company wants to talk."
    ),
    "options": [
        {
            "label": "Become the Sneeze Person",
            "description": "Lean in. Sneeze professionally.",
            "success": "You launch a range of 'Bless You' hoodies. They sell out. You sneeze on command at a sold-out arena and get a standing ovation.",
            "failure": "You try to sneeze on a live stream for 90 minutes and can't. The comments simply say 'fraud'. A rival sneezer takes your crown.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "social": "+L", "happiness": "+S"}
        },
        {
            "label": "Sign with the cereal company",
            "description": "Toast is out. Flakes are in.",
            "success": "You star in an advert for Crunch Comets, sneezing a perfect spoonful into a bowl. The cheque is enormous.",
            "failure": "The contract makes you eat only Crunch Comets for a year. You now dream in marshmallow shapes.",
            "conditions": {"social": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"}
        },
        {
            "label": "Delete everything and hide",
            "description": "Move to a cave. Grow a beard.",
            "success": "The internet forgets you in three days. You enjoy a peaceful life of anonymous toast.",
            "failure": "Deleting it makes it MORE viral. There is now a documentary called 'Where Is Sneeze Person?'",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Claim the fan did it",
            "description": "Blame the ceiling fan. It had it coming.",
            "success": "The fan gets its own account and 2 million followers. You are its beloved manager and take 15%.",
            "failure": "Nobody believes you. The fan, however, is now more famous than you, and it won't return your calls.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+M", "social": "+S"}
        }
    ]
}
