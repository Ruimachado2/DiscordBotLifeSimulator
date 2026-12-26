# The Sweets Run Out

EVENT = {
    "id": "season_spooky_sweets_run_out",
    "season": "spooky",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sweets Run Out",
    "description": (
        "It's trick-or-treat night and the big bowl is empty. There are four more "
        "tiny ghouls on the path, one of them a very serious traffic cone, and the doorbell "
        "is ringing again.\n\n"
        "You have a lemon, three tea bags and a jar of capers."
    ),
    "options": [
        {
            "label": "Hand out the capers",
            "description": "They're small. They're round. It's technically a treat.",
            "critical_success": "The children are puzzled, then delighted. 'Salty sweets' becomes the new craze and tomorrow every kid on the street wants capers.",
            "success": "The ghouls accept the capers with great seriousness. One says it's 'the best haunted thing' they've had all night.",
            "mild_success": "Most children take a caper out of politeness. The traffic cone takes two, grimly.",
            "mild_failure": "A tiny witch tastes one and screams, which is the correct Halloween response but upsets her dad.",
            "failure": "Capers are thrown. Your front door now has a green, salty rash, and the traffic cone tells everyone you're 'the caper house'.",
            "critical_failure": "The capers are reported to a parents' group chat. By morning you're a cautionary tale with a very specific hashtag.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Switch the lights off and hide",
            "description": "The house is empty. Nobody lives here.",
            "critical_success": "The darkness is so convincing a child whispers 'the house is haunted' and the whole street gives you a wide, respectful berth. You enjoy a perfect, silent evening.",
            "success": "The doorbell rings a few more times, then stops. You eat a crumpet in the dark and feel pleasantly sinister.",
            "mild_success": "It mostly works, apart from one child who shouts 'we can see your telly' through the letterbox.",
            "mild_failure": "Your phone lights up your face under the sofa. A small vampire looks right through the window and nods.",
            "failure": "Someone eggs the door for 'being boring'. You clean egg off the door by torchlight.",
            "critical_failure": "You hide so well you fall asleep behind the sofa. You wake up at 3 a.m. with a cramp, a cold crumpet and a cat sitting on your chest.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Run to the shop in a bedsheet",
            "description": "Quick. Be a ghost. Be fast.",
            "critical_success": "The shop is out of sweets, but the owner gives you a box of broken biscuits for 'best costume of the evening'. You return a hero.",
            "success": "You buy the last bag of fun-size bars and are back before the doorbell rings. The traffic cone pats you on the arm.",
            "mild_success": "You get a bag of sweets, but they're all the weird flavour nobody likes. The children take them anyway.",
            "mild_failure": "You trip on the sheet outside the shop and arrive in a heap. The shopkeeper quietly gives you a discount.",
            "failure": "The shop is shut, you're lost in your own street, and a child asks if you're 'a real ghost' and then asks for your autograph.",
            "critical_failure": "A passing neighbour sees a ghost sprinting down the road and calls the police. You explain at length, wearing the sheet, in front of everyone.",
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Do a spooky story instead",
            "description": "No sweets. Just dread.",
            "critical_success": "Your story is so well told that children sit on the path in a hushed ring, and their parents join in. You are asked back next year.",
            "success": "The ghouls listen, wide-eyed. One drops a satisfying, delighted gasp at the end and they all leave happy.",
            "mild_success": "The story is okay, but you lose the plot halfway and the ending is 'and then it was Tuesday'.",
            "mild_failure": "The youngest child cries, and the middle child corrects your facts. Nobody gets any treats.",
            "failure": "The story is too scary. Three children cry, and one parent politely asks if you're 'okay'.",
            "critical_failure": "A toddler repeats your story word for word at school on Monday. You get a very careful letter.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_vampire"], "form": ["human"]},
                    "success": "You tell them about your time as a vampire. One drops a satisfying, delighted gasp and they all leave happy.",
                    "critical_success": "You do the old cape swirl from your vampire days. The ghouls go silent with awe, then applaud.",
                    "failure": "You tell them what you actually did as a vampire. Three children cry about the council tax.",
                },
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
