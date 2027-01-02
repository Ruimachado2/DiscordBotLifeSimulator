# Speed Dating With the Departed

EVENT = {
    "id": "date_speed_dating_ghosts",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "Speed Dating With the Departed",
    "description": (
        "The speed dating night above the pub seemed normal until the bell "
        "rang and your first date floated through the table.\n\n"
        "Everyone else here has been dead since at least 1740. They are "
        "very keen. One of them keeps asking if you own land."
    ),
    "options": [
        {
            "label": "Charm the Victorian widow",
            "description": "She has opinions about corsets and a wicked laugh.",
            "critical_success": "The widow is hilarious, and she introduces you to her living great-great-grandchild, who is single, gorgeous and also hilarious. You start dating.",
            "success": "You hit it off with the widow, who sets you up with a living descendant of hers. You start dating, with a chaperone who is see-through.",
            "mild_success": "The widow fixes you up with her great-great-grandchild. It's going well, though she haunts every date and comments on your posture.",
            "mild_failure": "You make the widow laugh so hard she drops her head. You spend the rest of the round finding it under the radiator.",
            "failure": "You ask how she died. That's the one thing you don't ask. She wails until the pub's lights explode.",
            "critical_failure": "You accidentally propose to the widow in the old way, as people did in the 1700s. She starts planning a wedding. You run. She floats after you.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_haunted_sleepover",
                                "option": "let_norman_talk",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The widow knows Norman, the accountant from your sleepover, and he's given you a glowing reference. She sets you up with a living descendant of hers. You start dating.",
                    "mild_failure": "The widow has heard about the séance from Norman. She has 'concerns about your candles'.",
                    "failure": "She asks after Norman. You can't remember a word he said. She wails until the pub's lights blow.",
                },
                {
                    "conditions": {"happened": [{"event": "friend_haunted_sleepover"}]},
                    "mild_failure": "The widow has heard about your séance. She has 'concerns about your candles'.",
                    "failure": "She asks what you did to poor Norman. You guess wrong. She wails until the pub's lights blow.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vampire_rematch",
                                "option": "let_him_win",
                                "outcome": "win",
                            }
                        ],
                        "cast": {"vampire": "met"},
                    },
                    "success": "{vampire} has given you plenty of practice with old-fashioned company. The widow is delighted and sets you up with a living descendant of hers. You start dating, with a see-through chaperone.",
                    "failure": "You try the little bow that goes down so well with {vampire}. She was once jilted by a man who bowed like that. She wails until the lights explode.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Follow the dreamy one into the light",
            "description": "They say it's just through here. It's very bright.",
            "critical_success": "The light turns out to be the pub's beer garden fairy lights. The ghost is great fun, and the living barman who rescues you asks for your number. You start dating.",
            "success": "You follow the ghost into the light, which is the fire exit. The barman who brings you back in is very handsome. You start dating.",
            "mild_success": "You only follow the ghost halfway in, and come back tingly and slightly see-through. The barman is impressed and asks you out anyway.",
            "mild_failure": "You trip over a mop bucket on the way into the light. The ghost floats on without you, and you go home cold all over.",
            "failure": "The light is very cold. You come back three hours later with white hair and a ghost's phone number.",
            "critical_failure": "You go into the light. It's lovely in there. You don't come back.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25, "stress": 20},
            "sets": {"partner": "dating"},
            "deadly": "Followed a very charming ghost into the light",
        },
        {
            "label": "Run the bell yourself",
            "description": "Take charge. Move the dead along.",
            "critical_success": "You run the night so well that every ghost finds a match. Three of them stop haunting the pub. The landlord gives you free drinks for life.",
            "success": "You keep everyone moving. Two ghosts fall in love and stop rattling chains. The landlord buys you a pint.",
            "mild_success": "You keep things moving, mostly. One ghost refuses to leave the table, but at least he stops moaning.",
            "mild_failure": "You ring the bell too hard and summon more ghosts. The room is now standing-room only, if ghosts stand.",
            "failure": "The ghosts form a union about the timing and go on strike. They strike by rattling everything you own.",
            "critical_failure": "You ring the bell thirteen times. Something ancient wakes up in the cellar and asks for a date. With you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pretend to be a ghost too",
            "conduct": "shifty",
            "description": "Bedsheet from the coat rack. Moan a bit.",
            "conditions": {"form": ["human", "werewolf", "vampire", "zombie", "robot"]},
            "critical_success": "You're so convincing that you're voted Best Single Ghost and given a lovely little trophy made of ghost slime.",
            "success": "Nobody suspects a thing. You have five pleasant chats and leave before anyone checks if you're solid.",
            "mild_success": "Your disguise mostly works, though a ghost notices you eating crisps and gets very suspicious.",
            "mild_failure": "Your bedsheet is a tablecloth. It still has a gravy stain. The ghosts are not fooled and are quite hurt.",
            "failure": "A ghost walks through you and hits your actual body. Everyone screams, including you.",
            "critical_failure": "The ghosts are delighted to meet a new one and try to take you back to the churchyard. It takes a vicar to sort it out.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "critical_success": "You show them the certificate saying you were officially dead. You're treated as one of them, voted chair of the night and bought a drink that goes straight through you.",
                    "success": "You talk about your time being legally dead. It all checks out. Five pleasant chats, and nobody thinks to poke you.",
                    "mild_success": "Your paperwork gets you in, though one ghost says that's 'not proper dead'.",
                    "failure": "A ghost asks to see your death certificate. It's been cancelled. A ghost walks through you to check, and everyone screams, including you.",
                }
            ],
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
