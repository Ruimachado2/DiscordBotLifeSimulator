# A parcel meant for another planet turns up

EVENT = {
    "id": "alien_wrong_planet_parcel",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Not Your Planet",
    "description": (
        "A courier has left a parcel on your doorstep. It hums gently. The label is "
        "addressed to 'The Occupant, Number 7, Zorbulon Prime' and someone has "
        "added 'try Earth?' in felt tip.\n\n"
        "A card says: 'Sorry we missed you. Attempt 4,012.'"
    ),
    "options": [
        {
            "label": "Open it",
            "description": "It's on your doorstep. Basically yours.",
            "critical_success": "Inside is a small glowing gadget that makes every cup of tea the exact perfect temperature, for ever. You will never drink a lukewarm brew again.",
            "success": "It's a box of space biscuits. They taste like jam biscuits that have seen the universe. You feel wonderfully cheerful.",
            "mild_success": "It's a pair of slippers with seven toes each. They fit weirdly well and are very warm.",
            "mild_failure": "It's a tin of something that screams when opened. It stops after an hour. Your ears do not.",
            "failure": "It's a sticky pouch of space goo that gets on the carpet, the ceiling and one eyebrow. The eyebrow doesn't come back.",
            "critical_failure": "It's a complaint form, and it has already filled itself in with your name. You spend the evening apologising to a very polite bluish light.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Redirect it to next door",
            "description": "Someone out there is clearly expecting it.",
            "critical_success": "Next door opens it, bursts into tears and says it's the first parcel in years that wasn't a bill. You are treated to a lovely roast on Sunday.",
            "success": "Your neighbour accepts it with great gratitude and gives you a bottle of wine for being so thoughtful.",
            "mild_success": "Your neighbour takes the parcel and mumbles thanks. It hums at you over the fence for the rest of the week.",
            "mild_failure": "Next door isn't in. You hold it for them, and it hums all night through the wall.",
            "failure": "Your neighbour says it isn't theirs and gives you a look. You are now the person with the humming parcel.",
            "critical_failure": "Your neighbour says that's a rude thing to post through someone's door and tells the whole street about it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "standing": {
                "critical_failure": {"neighbours": "-2"},
                "failure": {"neighbours": "-1"},
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+1"},
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_complaint",
                                "option": "knock_and_ask_politely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your neighbour passes it to the saucer on the empty land, where it belonged all along. A bottle of something fizzy turns up for your trouble.",
                    "failure": "Your neighbour says it's obviously yours: you're the one who was out there chatting to the humming saucer. You are now the person with the alien post.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_noise_complaint",
                                "option": "hum_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your neighbour passes it to the saucer on the empty land, where it belonged all along. A bottle of something fizzy turns up for your trouble.",
                    "failure": "Your neighbour says it's obviously yours: you're the one who was out there chatting to the humming saucer. You are now the person with the alien post.",
                },
            ],
        },
        {
            "label": "Write 'not known at this address'",
            "description": "Do the proper thing. Post it back.",
            "critical_success": "The parcel vanishes with a polite chime. The next day a note arrives thanking you for 'excellent customer service'. It is slightly warm. You feel brilliant.",
            "success": "The parcel flickers away in the night. A tiny envelope on your mat says 'Thank you for your patience.'",
            "mild_success": "It's gone by morning, though there's a faint scorch mark where it sat. Nobody mentions the scorch mark.",
            "mild_failure": "The parcel comes back the next day with 'not known' crossed out and 'definitely you' written beside it.",
            "failure": "The parcel is returned three times. By the third, it has your name on it and a sticker saying 'Final Notice'.",
            "critical_failure": "The parcel returns with a bill for sending it back across space. You spend the evening waiting on the phone to a planet that plays the same eleven seconds of music.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": -140},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Sell it on the internet",
            "description": "'Mystery box. No returns. Hums.'",
            "critical_success": "A collector from very far away pays much more than it's worth, and then asks if you've got any more. You haven't, but you could look.",
            "success": "It sells quickly. The buyer says only 'ah, I've been waiting for this one' in a very flat voice.",
            "mild_success": "It goes for a modest sum, mostly because the listing photo is blurry and the box is humming in it.",
            "mild_failure": "Nobody bids. Someone does ask whether it's 'the humming one' and then stops replying.",
            "failure": "A buyer gives you a one-star review before it even arrives. It says 'Wrong planet.'",
            "critical_failure": "Your advert gets reported and removed. It comes back as 'Item not as described: contains Earth'. You are no longer allowed to sell anything.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
    ],
}
