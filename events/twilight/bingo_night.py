# Bingo Night

EVENT = {
    "id": "twilight_bingo_night",
    "stages": ["senior"],
    "title": "Bingo Night at the Hall",
    "description": (
        "You have one number left. Everyone else in the village hall has one number left too, and the caller is a woman called Maureen who likes to make you wait.\n\nThe jackpot is a hamper, a meat raffle voucher and a tin of biscuits older than the hall."
    ),
    "options": [
        {
            "label": "Shout 'House!' early",
            "description": "Seize the moment.",
            "critical_success": "You shout just as Maureen reads out your number, and the hall goes wild. The hamper is yours, and the biscuits are surprisingly good.",
            "success": "Your timing is perfect and the prize is yours. Maureen checks your card twice, then smiles.",
            "mild_success": "You get a share of the prize with a woman called Jean, who then insists on sitting with you for ever.",
            "mild_failure": "You shout a number too soon and the hall shushes you in unison.",
            "failure": "Your card has the wrong number on it, and Maureen reads the number out for everyone to hear.",
            "critical_failure": "A false 'House!' is a crime. You are banned from the hall for a month, and the biscuits go to Jean.",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "Your timing is perfect and the prize is yours. Maureen checks your card twice, out of respect for the council, then smiles.",
                    "mild_failure": "You shout one number early. Jean mutters that this is exactly what you're like on the council.",
                    "failure": "Your card has the wrong number on it. 'And that,' says Maureen, 'is why some of us didn't vote for you.'",
                    "critical_success": "A perfect card. Maureen asks if you'd like to open the hall extension you still haven't quite got built. You wave like royalty with a tin of biscuits.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_forty_two",
                                "option": "buy_a_long_strip",
                                "outcome": "win",
                            },
                        ],
                    },
                    "critical_success": "Your luck with raffles is working. The hamper, the voucher and the tin are all yours.",
                },
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Play it cool",
            "description": "Wait for the number.",
            "critical_success": "The number comes up, you whisper 'house' like a gentleman and the hall falls silent. A round of applause follows, and a hamper.",
            "success": "You wait, you win, and you enjoy the quiet envy of the room.",
            "mild_success": "You win a smaller prize, a tin of peaches and a pair of socks.",
            "mild_failure": "Someone else shouts first, and she gives you a sympathetic wink.",
            "failure": "You wait too long. Jean wins with a roar and a dance.",
            "critical_failure": "You wait so long you fall asleep, and wake to find the hall locked up with you inside.",
            "text_variants": [
                {
                    "conditions": {"flags": ["will_written"]},
                    "success": "You wait, you win, and you add the tin of biscuits to your will on the back of the card. The room is quietly envious.",
                    "mild_success": "You win a line, not the house. You won't need to put the biscuits in your will.",
                    "failure": "You wait too long. Jean wins with a roar, and asks if the hamper she isn't getting is in your will.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"success": "+S"},
        },
        {
            "label": "Swap cards with your neighbour",
            "conduct": "selfish",
            "description": "She has a good-looking card.",
            "critical_success": "Her card wins at once. She is delighted to share the prize and you have a new friend for life.",
            "success": "You swap, and her card does brilliantly. You split the hamper.",
            "mild_success": "Her card is a bit better. You win the tin of peaches between you.",
            "mild_failure": "She says no and holds her card to her chest like a hymn book.",
            "failure": "You swap and her old card wins. She says very little and you feel it.",
            "critical_failure": "The swap is seen by Maureen, who reads out a short sermon on bingo ethics, with you in it.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "twilight_last_voyage",
                                "option": "climb_the_big_hill",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your neighbour swaps without a murmur. 'Anyone who got up that hill can have my card,' she says, and you split the hamper.",
                    "failure": "She swaps, you lose, and she says climbing that hill has made you big-headed.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_gained": {"success": "+S", "critical_success": "+S"},
        },
        {
            "label": "Go and get tea instead",
            "description": "The urn is hot.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "sport_archery_taster_session"}]},
                    "critical_success": "You come back with tea for six, and Maureen, who once taught you to say 'nock', slips you a free number. It wins.",
                    "success": "Maureen, who also teaches archery, waits for you to sit down and says 'nock' instead of 'knock' on the door number. Only you get it.",
                    "failure": "You spill the tea on a card which, Maureen announces in her archery voice, was the winner.",
                }
            ],
            "critical_success": "You come back with tea for six, a plate of custard creams and a free number from Maureen. It wins.",
            "success": "The tea is hot and the biscuits are fresh. You miss the number and don't mind.",
            "mild_success": "The tea is a bit stewed, but the company is good.",
            "mild_failure": "The urn is empty and you wait ten minutes for it to boil.",
            "failure": "You spill the tea on someone's card, which is, as it happens, the winner.",
            "critical_failure": "You knock over the urn and spend the rest of the evening with a mop and a stern look.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S", "money": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
