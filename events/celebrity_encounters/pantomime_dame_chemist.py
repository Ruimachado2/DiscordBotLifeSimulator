# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_pantomime_dame_chemist [celebrity_encounters/after_celeb_pantomime_dame_chemist.py]: let_her_go_ahead_of_you on a win (in 2 to 8 days)
#   after_celeb_pantomime_dame_chemist_badly [celebrity_encounters/after_celeb_pantomime_dame_chemist_badly.py]: let_her_go_ahead_of_you on a loss (in 2 to 8 days)
# --- End of story links ---

# The Pantomime Dame at the Chemist

EVENT = {
    "id": "celeb_pantomime_dame_chemist",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pantomime Dame at the Chemist",
    "description": (
        "Behind you in the chemist's queue is Dame Dolly Bunting, the country's favourite pantomime dame (a man who plays a funny lady on stage), in full costume, including a hat shaped like a trifle.\n\nShe is trying to ask for a very private cream. She has a very loud stage voice and is pointing at you for help."
    ),
    "options": [
        {
            "label": "Speak for her",
            "key": "act_as_her_interpreter",
            "description": "Whisper the request to the pharmacist.",
            "critical_success": "You pass on her request so smoothly that she offers you front row tickets to every show, plus the trifle hat.",
            "success": "You pass it on in a perfect whisper. She gives you a curtsey and a bag of toffees.",
            "mild_success": "You get most of it across. The pharmacist hands over something close enough, and she calls you 'darling'.",
            "mild_failure": "You mime the cream badly. The pharmacist hands over a pot of foot powder. Dolly accepts it, graciously.",
            "failure": "You accidentally say it in her booming voice. The whole shop learns about it and applauds.",
            "critical_failure": "You somehow ask for the wrong cream, loudly, for yourself. The queue goes silent and the pharmacist offers sympathy.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "celeb_mime_chip_shop",
                                "option": "translate_for_him",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After getting a mime his sausage, this is easy. You read her eyebrows, whisper to the pharmacist and earn a bag of toffees.",
                    "mild_success": "You ask for something close, in the careful way you learned in the chip shop. She calls you 'darling'.",
                    "failure": "Your chip shop method takes over and you act the whole thing out. The queue applauds.",
                },
            ],
        },
        {
            "label": "Join in with 'Oh no it isn't!'",
            "description": "It is practically a rule.",
            "critical_success": "The whole chemist joins in. Dolly conducts the queue, and the pharmacist lets you all have free lozenges.",
            "success": "She shouts back 'Oh yes it is!' and a happy shouting game starts. Everyone leaves smiling.",
            "mild_success": "Three people join in and one of them is a pharmacist. It's a start.",
            "mild_failure": "You shout it at the wrong moment, and the pharmacist is not in on the joke.",
            "failure": "You shout 'Oh no it isn't' at someone buying plasters, and he takes it very personally.",
            "critical_failure": "A security guard hears the noise and takes you outside, while Dolly shouts 'He's behind you!' at him.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let her go ahead of you",
            "description": "The calm and polite choice.",
            "critical_success": "Dolly is so touched by your manners that she puts you in the next pantomime as 'Polite Person'. You get a free ticket.",
            "success": "She thanks you grandly and gives you a bow. Your day feels slightly more glamorous.",
            "mild_success": "She goes first and mutters thanks in a normal voice, which is oddly the nicest bit.",
            "mild_failure": "She goes first and takes ages. Your own medicine is ready very late.",
            "failure": "Her trifle hat knocks over a display of corn plasters, and you are somehow made to help tidy.",
            "critical_failure": "She takes your medicine bag by mistake along with hers. You spend your evening chasing the pantomime bus.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Ask for a selfie",
            "description": "In the hat, if possible.",
            "critical_success": "She puts the hat on you and it's the best photo anyone has ever taken. Friends frame it.",
            "success": "She poses with a big stage wink. Everyone is jealous of the picture.",
            "mild_success": "The selfie is blurry, but you are definitely in a photo with a trifle hat.",
            "mild_failure": "The photo is just a thumb and an eyebrow. She signs it anyway.",
            "failure": "She says 'not in the chemist, darling' very loudly. People look at you like a pest.",
            "critical_failure": "She spots your phone and gives a long dramatic speech about privacy. Everyone in the shop thinks you're the bad one.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
