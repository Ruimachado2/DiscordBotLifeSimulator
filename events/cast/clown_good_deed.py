# The friendly clown wants to help out. Its foe side is clown_revenge.py.

EVENT = {
    "id": "cast_clown_good_deed",
    "title": "The Clown Wants to Help",
    "description": (
        "You come down for breakfast and find a note propped against the kettle, "
        "in very small, very neat handwriting:\n\n"
        "'You've been good to me. Let me be good to you. Love, {clown}.' "
        "{clown} is on the mantelpiece, wearing a little hard hat, ready for work."
    ),
    "conditions": {"cast": {"clown": {"min": 1}}},
    "weight": 3,
    "options": [
        {
            "label": "Take {clown} to work as a lucky charm",
            "conditions": {"flags": ["has_job"]},
            "description": "In your bag. Nobody needs to know.",
            "critical_success": "Your boss opens your bag by mistake, sees {clown} and says it reminds them of their nan. You get a pay rise and a hug. {clown} beams.",
            "success": "Everything goes your way all day. The printer works. The meeting is cancelled. You find £10 in the lift. {clown} winks at you on the bus home.",
            "mild_success": "A perfectly fine day. You're fairly sure {clown} sorted out the stapler, at least.",
            "mild_failure": "{clown} gets bored and rearranges your colleague's desk. Everyone blames the new intern, but {clown} looks a bit guilty.",
            "failure": "{clown} climbs out during a video call and waves at the whole company. The staff office wants a word about 'the doll'. {clown} is upset at being called a doll.",
            "critical_failure": "{clown} gets locked in the office overnight and sets off every alarm in the building. You have to collect it from security. It is not speaking to you.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S", "mild_failure": "-XS"},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"cast": {"clown": "+1"}},
            "critical_success_sets": {"income": "+1"},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Let it guard the house",
            "text_variants": [
                {
                    "conditions": {"cast": {"rival": "met"}},
                    "success": "You come home to a clean carpet and {rival} on the path, very pale, saying something small and made of china chased them off.",
                    "failure": "{clown} scares off the burglars, and {rival}, who has now told the whole street you keep a haunted doll.",
                }
            ],
            "description": "Nobody burgles a house with a clown in the window.",
            "critical_success": "Two burglars try your back door, see {clown} in the window and hand themselves in at the police station, sobbing. The street throws you a little party.",
            "success": "You come home to a very clean house and a vacuumed carpet. {clown} is back on the mantelpiece, pretending it didn't do anything.",
            "mild_success": "The house is fine. The postman now leaves parcels at the end of the drive and won't say why.",
            "mild_failure": "{clown} takes guarding too seriously and won't let you back in until you give the password. There is no password.",
            "failure": "{clown} scares off the burglars, and the window cleaner, and the gas man, and the lady from next door, who is very upset.",
            "critical_failure": "{clown} barricades the house so well that you have to call a locksmith to get into your own home. It says you should have phoned ahead.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"clown": "+1"}},
        },
        {
            "label": "Ask it for the lottery numbers",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_clown_birthday",
                                "option": "throw_it_a_proper_party",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'For the party,' says {clown}, and gives you three numbers. Three is enough for a small win.",
                    "failure": "{clown} gives you the age it turned, six times. It's still thinking about that party.",
                }
            ],
            "description": "It's cursed. It must know things.",
            "critical_success": "{clown} whispers six numbers. Four of them come up. You win a tidy sum, and {clown} gets a brand-new hat with the change.",
            "success": "{clown} gives you three numbers and a shrug. Three numbers is enough for a small win. You both celebrate with a cream tea.",
            "mild_success": "{clown} gives you its favourite numbers instead. You win a tenner. It's something.",
            "mild_failure": "{clown} gives you the numbers for the wrong week. They won last Tuesday. It's very sorry.",
            "failure": "{clown} gives you six numbers that turn out to be its shoe size, over and over. It thinks you're being greedy.",
            "critical_failure": "{clown} is hurt that you only value it for its powers. It spends the evening facing the wall, and every ticket you buy for a month loses.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"clown": "+1"}},
            "failure_sets": {"cast": {"clown": "-2"}},
        },
        {
            "label": "Say thanks, but you're fine",
            "description": "Kind, but you don't want to owe a cursed clown anything.",
            "critical_success": "{clown} understands completely. It knits you a scarf anyway. It's a very good scarf.",
            "success": "{clown} nods and goes back to its mantelpiece, quite content. You have a nice, normal day.",
            "mild_success": "{clown} looks a bit disappointed, but leaves you a biscuit, so you're still friends.",
            "mild_failure": "{clown} sulks. Your toast comes out burnt all week, and you don't think that's the toaster.",
            "failure": "{clown} thinks you don't want it. Your keys go missing, then your shoes, then one of each of your socks.",
            "critical_failure": "{clown} is deeply hurt. It turns its face to the wall and puts on a black hat, for mourning. The house feels colder.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
        {
            "label": "Teach it to juggle",
            "description": "You've got the skill. It's got the thumbs. Just.",
            "critical_success": "{clown} takes to it at once and juggles three sugar lumps on a cotton reel. It says nobody has taught it anything since 1840, and tidies the whole house out of gratitude.",
            "success": "{clown} masters two sugar lumps and is so pleased that it polishes all your shoes.",
            "mild_success": "{clown} can juggle one sugar lump, which is throwing. It's very proud.",
            "mild_failure": "A sugar lump lands in the kettle.",
            "failure": "{clown} chips a thumb and looks at you for a long time.",
            "critical_failure": "{clown} moves on to the knives without asking.",
            "conditions": {"experiences": ["juggling"]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"clown": "+2"}},
            "failure_sets": {"cast": {"clown": "-1"}},
        },
    ],
}
