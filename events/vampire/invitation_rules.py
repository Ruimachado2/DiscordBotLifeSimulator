# Not Technically Invited
# A house party. Everyone's inside. You can't go in without an invitation.

EVENT = {
    "id": "vamp_invitation_rules",
    "forms": ["vampire"],
    "title": "Not Technically Invited",
    "description": (
        "There's a party next door. Music, laughter, a buffet you can "
        "smell from the pavement. The door is wide open. Everyone said "
        "'come along'.\n\n"
        "But nobody said 'come in'. You're stuck on the doormat, and "
        "vampire rules are vampire rules."
    ),
    "options": [
        {
            "label": "Hint loudly until someone invites you",
            "description": "'It's ever so cold out here on the doorstep...'",
            "critical_success": "The host bursts out laughing, invites you in, and you become the life of the party. Everyone wants to know your skincare routine.",
            "success": "Someone finally says 'come in, you weirdo'. You have a lovely evening.",
            "mild_success": "You get in after an hour, but the buffet's mostly gone. There's a lonely sausage roll with your name on it.",
            "mild_failure": "People think you're the taxi and keep handing you their coats.",
            "failure": "After three hours of hinting, the host closes the door. Gently. On your foot.",
            "critical_failure": "Someone invites you in, but they don't live there. You bounce off the doorway like a moth off a lamp.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "vamp_hunters_door",
                                "option": "invite_them_in_for_tea",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The clipboard man from the Hunters' Guild is at the party. 'You had me in for biscuits,' he says. 'Come in.'",
                    "failure": "The clipboard man from the Guild is at the party. He knows exactly what you're hinting at, and enjoys not saying it.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Have the party on the doorstep",
            "description": "If you can't go in, the party can come out.",
            "critical_success": "You start a doorstep disco. Soon the whole party is out on the street, dancing, and the house is empty.",
            "success": "A few people come out to keep you company. The best chats are always on the doorstep anyway.",
            "mild_success": "Two people come out. One of them is the host's very chatty uncle. He has opinions about roundabouts.",
            "mild_failure": "Nobody comes out. You eat a crisp someone dropped on the path.",
            "failure": "You fall asleep on the doorstep and the milkman steps over you at dawn.",
            "critical_failure": "You wake up on the doorstep just before sunrise and have to sprint home under a bin bag.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_pitch_nine_snorer",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "A few people come out to keep you company. You've had worse nights outside a stranger's flap.",
                },
            ],
        },
        {
            "label": "Try to force your way in",
            "description": "Rules are made to be broken. Probably.",
            "critical_success": "You hurl yourself at the doorway and somehow get through. You're the first vampire to break the rule in four hundred years.",
            "success": "You squeeze through sideways, in a very painful way. You're in. Worth it.",
            "mild_success": "You get your head and one arm in. You have a nice chat with the hallway.",
            "mild_failure": "The doorway throws you back onto the lawn like a bouncy castle.",
            "failure": "You're flung over the hedge and into the neighbour's greenhouse.",
            "critical_failure": "The doorway catapults you across the street, through a hedge and into a fishpond. Everyone saw.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "health": "-S"},
            "failure_effects": {"health": "-L", "social": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Go home and have a quiet one",
            "description": "There'll be other parties. You'll live forever.",
            "critical_success": "You have a long bath, read a book and phone an old friend from the 1700s. Best evening in decades.",
            "success": "A quiet, peaceful evening in. Your coffin has never felt cosier.",
            "mild_success": "It's nice, but you can hear the party all night through the wall.",
            "mild_failure": "The party gets louder and louder. You lie in your coffin, sulking.",
            "failure": "The host posts photos online. Everyone had the best time. You're in the background of one, on the doormat.",
            "critical_failure": "The party moves to your back garden. Someone sits on your coffin. You can't get out until Tuesday.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
