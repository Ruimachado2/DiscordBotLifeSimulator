# The Volcano Wing Challenge

EVENT = {
    "id": "food_chilli_contest",
    "title": "The Volcano Wing Challenge",
    "description": (
        "The local diner is holding its annual Volcano Wing Challenge. The "
        "sauce is so hot it is kept in a lead box and handled with tongs. "
        "Last year's champion can now see through time.\n\n"
        "Your friends have already put your name on the board."
    ),
    "options": [
        {
            "label": "Eat all twelve wings",
            "sets": {"flags": ["mood_smug"]},
            "description": "Glory or the hospital. No in-between.",
            "critical_success": "You eat all twelve, then drink the sauce bowl. The chef bows. The diner renames the challenge after you, and your sweat briefly tastes of victory.",
            "success": "You finish all twelve without blinking. The diner falls silent. Your photo goes on the wall next to a fire extinguisher. Legend.",
            "mild_success": "You finish all twelve, but your face goes the colour of a postbox and stays that way for three days. Your photo still goes on the wall, in red.",
            "mild_failure": "You make it to wing seven before your ears start steaming. You spend the rest of the night lying on the diner floor with an ice pack on your soul.",
            "failure": "After wing three you briefly leave your body and meet a talking chilli pepper who calls you weak. You wake up in the car park wrapped in a tablecloth.",
            "critical_failure": "One bite and you see the talking chilli, your ancestors and a short documentary about your mistakes. You wake up in A&E clutching a pint of milk.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_ghost_pepper_challenge",
                                "option": "eat_it_in_one_go",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the pepper under the glass dome, these are crisps. You finish all twelve and your photo goes up by the fire extinguisher.",
                    "critical_success": "The last champion sees through time and sees you eating that market pepper. She bows and hands over the belt.",
                    "failure": "You thought the market pepper had trained you. After wing three you meet it again, as a talking chilli.",
                },
            ],
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L", "health": "-S"},
            "failure_effects": {"health": -30, "social": "-S"},
            "deadly": "Ate the hottest chilli wing in the world. The chilli won",
        },
        {
            "label": "Smuggle in a pint of milk",
            "description": "Hidden in your sleeve. Totally legal.",
            "critical_success": "The milk trick works so well that you win outright. Nobody spots the carton, and you accept the champion's apron while discreetly wiping your top lip.",
            "success": "You sip discreetly between wings and finish a respectable second place. Nobody suspects a thing.",
            "mild_success": "The milk works, but you finish a distant fifth with a faint white moustache. Several people ask if you're all right.",
            "mild_failure": "You run out of milk on wing four and the heat catches up with you. You retire early, sweating, with the empty carton still up your sleeve.",
            "failure": "The milk carton bursts mid-challenge, live on the diner's video stream. You are disqualified and now known locally as 'the Milk Bandit'.",
            "critical_failure": "The milk is off. You realise this on wing two, in front of everyone, and spend twenty minutes making noises the diner's video stream will never forget.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
        {
            "label": "Bribe the chef",
            "description": "A few notes for some mild wings.",
            "critical_success": "The chef swaps your wings for jam doughnuts dyed red. You win, set a new diner record and get your photo on the wall for eating pudding.",
            "success": "The chef swaps your wings for barbecue ones. You win easily and feel only slightly guilty.",
            "mild_success": "The chef gives you mild wings, but only six of them. You win on a technicality, and the board has an asterisk next to your name.",
            "mild_failure": "The chef takes your money and gives you medium wings, which are still hotter than the sun. You come a sweaty, teary fourth.",
            "failure": "The chef pockets your money and gives you a double dose. You set off the smoke alarm just by breathing out.",
            "critical_failure": "The chef takes the bribe, then announces it over the speakers. You are disqualified and made to eat a ghost pepper as 'community service'.",
            "conditions": {"money": {"min": 25}},
            "checks": {"money": 1, "social": 1},
            "effects": {"social": "+M", "stress": "-M", "money": "-S"},
        },
        {
            "label": "Become the commentator",
            "description": "Grab the mic. Narrate the suffering.",
            "critical_success": "Your commentary is so gripping that local radio picks it up live. The diner gives you a lifetime pass and a microphone with your name on it.",
            "success": "Your dramatic commentary is the highlight of the night. The diner hires you for next year.",
            "mild_success": "Your commentary goes down well, though you call the winner by the wrong name all night. They're too busy crying to correct you.",
            "mild_failure": "You get carried away and start commentating the queue for the toilets. The owner gently takes the mic and gives you a packet of crisps to hold.",
            "failure": "You get so excited you lick your fingers after touching the sauce bowl. You commentate the rest of the night in a high-pitched whisper.",
            "critical_failure": "You rub your eye after touching the sauce bowl. You commentate the final half-blind, screaming 'IT BURNS', and everyone assumes you're just very passionate.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_lifter_melon_show",
                                "option": "do_the_commentary",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You once kept a whole hall listening about one melon. Twelve chicken wings are easy. By wing nine grown adults are in tears, and the diner books you for next year.",
                    "failure": "You commentate it like the melon, very slowly. The champion has finished before you've described the first wing.",
                }
            ],
        },
    ],
}
