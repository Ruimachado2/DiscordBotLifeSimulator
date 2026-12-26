# Brains or Broccoli

EVENT = {
    "id": "zombie_brains",
    "forms": ["zombie"],
    "weight": 2,
    "title": "Brains or Broccoli",
    "description": (
        "Being a zombie is going surprisingly well. You don't get tired, "
        "you don't get stressed, and you've saved a fortune on heating.\n\n"
        "The trouble is the craving. You're at a dinner party and your "
        "neighbour is explaining cryptocurrency. You keep staring at his "
        "head."
    ),
    "options": [
        {
            "label": "Fill up on broccoli",
            "description": "It looks a bit like a brain. Close enough.",
            "critical_success": "You eat broccoli until the craving is gone for good. Your skin goes almost pink and the host asks for your diet plan.",
            "success": "Three heads of broccoli later, the craving passes. You feel healthier than you have since you died.",
            "mild_success": "The broccoli takes the edge off. You still lick your lips whenever the neighbour speaks, but nobody notices. Probably.",
            "mild_failure": "Broccoli isn't quite enough. You nibble the neighbour's napkin during a speech about blockchain. They notice, but are too polite to say.",
            "failure": "Broccoli is not brains. You eat the neighbour's toupee instead. He doesn't notice for an hour.",
            "critical_failure": "You eat the broccoli, the centrepiece and then attempt a gentle nibble on the neighbour's ear. You're asked to leave by the back door.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"health": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Order a brain-shaped jelly",
            "description": "Dessert can be raspberry.",
            "critical_success": "The jelly is so realistic and delicious that the host asks you to cater their wedding. The craving vanishes and your diary fills up.",
            "success": "The jelly is a triumph. Everyone wants the recipe. Your craving is gone and you're the hero of the party.",
            "mild_success": "The jelly cures the craving, but it never sets. You drink raspberry brain soup through a straw while everyone watches.",
            "mild_failure": "The jelly arrives, you eat it a little too enthusiastically, and the neighbour quietly moves to the far end of the table.",
            "failure": "The jelly wobbles in a way that reminds you of a real brain. You growl. Everyone leaves.",
            "critical_failure": "You eat the jelly with your bare hands, growling, and end up wearing the last of it as a hat. The party ends in screaming.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Explain that you're a zombie",
            "description": "Honesty is the best policy.",
            "critical_success": "Everyone is delighted. The host is a zombie, the neighbour is a zombie, even the cat. You've found your people.",
            "success": "It turns out half the party are zombies too. You swap tips on keeping your ears attached.",
            "mild_success": "People take it well, but they keep asking you to do 'the walk'. You do the walk. At every party, from now on.",
            "mild_failure": "There's an awkward silence, then someone throws a bread roll at you. You leave with a bruise and a takeaway box.",
            "failure": "Everyone screams. Someone hits you with a garlic baguette, which doesn't work on zombies but still hurts.",
            "critical_failure": "Everyone screams, flees and comes back with garlic, holy water and a cricket bat. Only the cricket bat works. It works a lot.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "zombie_horde_ramble",
                                "option": "join_the_ramble",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Half the party are from the Sunday ramble. Someone waves a clipboard at you fondly and you swap ear tips all night.",
                    "failure": "Everyone screams. The man from the Sunday ramble with the clipboard pretends he's never met you.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-M", "social": "-M"},
        },
        {
            "label": "Sew yourself back together first",
            "description": "Your arm's been loose all evening.",
            "critical_success": "Your stitches are so neat that a tailor at the party offers you an apprenticeship. You're tidier now than you were alive.",
            "success": "A few neat stitches and you're good as new. Well, good as dead, but tidier.",
            "mild_success": "Your arm is secure, but you've sewn it on slightly backwards. Waving goodbye is going to be confusing.",
            "mild_failure": "You get the arm back on, but with bright pink thread from the bathroom. It looks festive, at least.",
            "failure": "You sew your sleeve to your arm. And your arm to the tablecloth.",
            "critical_failure": "You sew your arm on, then your other hand to it, then your fringe to the needle. The host has to call a tailor to separate you.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"health": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
