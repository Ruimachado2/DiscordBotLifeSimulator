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
        "Behind you in the chemist's queue is Dame Dolly Bunting, the nation's favourite "
        "pantomime dame, in full costume, including a hat shaped like a trifle.\n\n"
        "She is trying to ask for a very private cream. She has booming theatrical "
        "projection and is pointing at you for help."
    ),
    "options": [
        {
            "label": "Act as her interpreter",
            "description": "Whisper the request to the pharmacist.",
            "critical_success": "You pass on her request so smoothly that she offers you tickets to the whole run, front row, plus the trifle hat.",
            "success": "You relay it in perfect hush-hush tones. She gives you a curtsey and a bag of toffees.",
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
            "success": "She throws back 'Oh yes it is!' and a lovely shouting match breaks out. Everyone leaves smiling.",
            "mild_success": "Three people join in and one of them is a pharmacist. It's a start.",
            "mild_failure": "You shout it at the wrong moment, and the pharmacist is not in on the joke.",
            "failure": "You shout 'Oh no it isn't' at someone buying plasters, and he takes it very personally.",
            "critical_failure": "A security guard hears the commotion and escorts you out, while Dolly shouts 'He's behind you!' at him.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let her go ahead of you",
            "description": "The calm and polite choice.",
            "critical_success": "Dolly is so touched by your manners that she writes you into the next panto as 'Polite Person'. You get a free ticket.",
            "success": "She thanks you grandly and gives you a bow. Your day feels slightly more glamorous.",
            "mild_success": "She goes first and mutters thanks in a normal voice, which is oddly the nicest bit.",
            "mild_failure": "She goes first and takes ages. Your own prescription ends up very late.",
            "failure": "Her trifle hat knocks over a display of corn plasters, and you are somehow made to help tidy.",
            "critical_failure": "She accidentally takes your prescription bag along with hers. You spend your evening chasing a panto bus.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Ask for a selfie",
            "description": "In the hat, if possible.",
            "critical_success": "She puts the hat on you and it's the best photo anyone has ever taken. Friends frame it.",
            "success": "She poses with a big theatrical wink. Everyone is jealous of the picture.",
            "mild_success": "The selfie is blurry, but you are definitely in a photo with a trifle hat.",
            "mild_failure": "The photo is just a thumb and an eyebrow. She signs it anyway.",
            "failure": "She says 'not in the chemist, darling' very loudly. People look at you like a pest.",
            "critical_failure": "She spots your phone and gives a full dramatic speech about privacy. You are the villain of the shop.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
