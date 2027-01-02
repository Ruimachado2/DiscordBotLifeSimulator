# The Choir Solo

EVENT = {
    "id": "twilight_choir_solo",
    "stages": ["senior"],
    "title": "The Choir Solo",
    "description": (
        "The village choir's best tenor has lost his voice to a cold, and the conductor has turned slowly and looked at you. You did not put your hand up. You once sang a hymn very loudly at a funeral, and people remember.\n\n"
        "The concert is on Saturday. There will be sausage rolls."
    ),
    "options": [
        {
            "label": "Say yes and practise",
            "description": "Every evening, in the bath.",
            "critical_success": "Your solo is warm and true. There are tears in the third row, and the conductor stands for the last note.",
            "success": "The solo goes well and the audience claps for much longer than they need to be polite.",
            "mild_success": "You hit most of the notes, and the ones you miss are only a little flat.",
            "mild_failure": "Your voice cracks on the high bit and a small child laughs. It's a happy sort of laugh.",
            "failure": "You forget the words and sing 'la' for a full verse. The choir joins in out of kindness.",
            "critical_failure": "You open your mouth and a noise comes out like a kettle in distress. The sausage rolls are served early.",
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "critical_success": "You sing it like you did when you had a record deal. A woman at the back screams your old band's name and faints into the sausage rolls.",
                    "success": "The old stage voice is still in there. The audience claps for much longer than they need to be polite.",
                    "mild_success": "You manage most of it, with one unnecessary rock-star howl in the second verse.",
                    "failure": "You forget the words and hand the microphone to the audience, as you did on tour. They don't know the words either.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_microphone",
                                "option": "belt_out_a_power_ballad",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "All that karaoke at the Ferret was not wasted. The audience claps for much longer than they need to be polite.",
                },
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+S", "social": "+S"},
        },
        {
            "label": "Suggest a duet",
            "description": "Two are safer than one.",
            "critical_success": "The duet is a hit and your partner, a retired postman, becomes a firm friend. You are asked to perform at Christmas.",
            "success": "You sing a lovely duet and the audience asks for an encore.",
            "mild_success": "The duet is fine, although your partner sings faster than you do.",
            "mild_failure": "You and the postman end up in different keys. He finishes long after you do.",
            "failure": "The postman gets stage fright and leaves you with the whole thing anyway.",
            "critical_failure": "You and the postman argue about the harmony in front of the audience, which has to be calmed down by the vicar.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_voyage"]},
                    "success": "You teach the postman one of your sea shanties. The audience asks for an encore and stamps along.",
                    "critical_success": "Everyone loves your shanty. The vicar is so excited that he ties a knot in his own church scarf.",
                    "failure": "The postman gets stage fright and leaves you alone with a sea shanty that has nineteen verses.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Pretend to have lost your voice too",
            "conduct": "shifty",
            "description": "A whisper and a cough.",
            "critical_success": "You are so convincing that the conductor sends you home with honey and lemon and a tin of soup. It's the best sick day you've had.",
            "success": "The conductor believes you and finds someone else. You are free, with a clear conscience, nearly.",
            "mild_success": "You croak a little and everyone nods. You still have to turn the pages.",
            "mild_failure": "You cough once too often and the conductor calls the doctor.",
            "failure": "A choir member sees you singing in the garden that afternoon. Word gets round.",
            "critical_failure": "You are caught humming along to the radio. The conductor hands you a very large, very loud music book.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You are so convincing that the conductor sends you home with honey and lemon and a tin of soup. It's the best day in bed you've had.",
                }
            ],
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "social": "-XS"},
        },
        {
            "label": "Turn pages for the pianist",
            "description": "A smaller job, done well.",
            "critical_success": "You turn every page perfectly. The pianist says the concert was for you, and there is talk of a plaque.",
            "success": "You turn the pages with precision and a small proud smile.",
            "mild_success": "You turn one page too early, but the pianist forgives you.",
            "mild_failure": "You turn two pages at once and the pianist plays something very modern for a minute.",
            "failure": "A page flutters off the piano and you chase it under the vicar's chair.",
            "critical_failure": "You knock the music stand, which takes the candles, which takes the hymn books. The vicar puts it all out with a flask. You pay for the hymn books.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": -110},
            "critical_failure_effects": {"stress": 20},
        },
        {
            "label": "Howl the high notes",
            "description": "You had a wolf phase. Some of the range stayed.",
            "conditions": {"flags": ["was_werewolf"], "form": ["human"]},
            "critical_success": "A top note so pure that every dog in the village arrives to agree. So many people ask that the concert is moved outside.",
            "success": "The high notes come out as a clean, lovely howl. The audience thinks it is clever singing.",
            "mild_success": "Mostly singing, with a short dog howl at the end. People find it moving.",
            "mild_failure": "You howl a bar early. A spaniel in the third row answers.",
            "failure": "Once you start, you can't stop. The conductor throws a sausage roll to quiet you.",
            "critical_failure": "You howl, scratch your ear and circle twice before sitting down. There is no applause, only a biscuit.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
