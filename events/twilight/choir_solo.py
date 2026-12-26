# The Choir Solo

EVENT = {
    "id": "twilight_choir_solo",
    "stages": ["senior"],
    "title": "The Choir Solo",
    "description": (
        "The village choir's best tenor has lost his voice to a cold, and the conductor has turned slowly and looked at you. You have never sung a solo. You once sang a hymn very loudly at a funeral.\n\n"
        "The concert is on Saturday. There will be sausage rolls."
    ),
    "options": [
        {
            "label": "Say yes and practise",
            "description": "Every evening, in the bath.",
            "critical_success": "Your solo is warm and true. There are tears in the third row, and the conductor stands for the last note.",
            "success": "The solo goes well and the audience claps for rather longer than politeness requires.",
            "mild_success": "You hit most of the notes, and the ones you miss are only a little flat.",
            "mild_failure": "Your voice cracks on the high bit and a small child laughs. It's a happy sort of laugh.",
            "failure": "You forget the words and sing 'la' for a full verse. The choir joins in out of kindness.",
            "critical_failure": "You open your mouth and a noise comes out like a kettle in distress. The sausage rolls are served early.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "+S", "social": "+S"},
        },
        {
            "label": "Suggest a duet",
            "description": "Safety in numbers.",
            "critical_success": "The duet is a hit and your partner, a retired postman, becomes a firm friend. You are asked to perform at Christmas.",
            "success": "You sing a lovely duet and the audience asks for an encore.",
            "mild_success": "The duet is fine, although your partner sings faster than you do.",
            "mild_failure": "You and the postman end up in different keys. You finish a bar apart.",
            "failure": "The postman gets stage fright and leaves you with the whole thing anyway.",
            "critical_failure": "You and the postman argue about the harmony in front of the audience, which has to be calmed down by the vicar.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Pretend to have lost your voice too",
            "description": "A whisper and a cough.",
            "critical_success": "You are so convincing that the conductor sends you home with honey and lemon and a tin of soup. It's the best sick day you've had.",
            "success": "The conductor believes you and finds someone else. You are free, with a clear conscience, nearly.",
            "mild_success": "You croak a little and everyone nods. You still have to turn the pages.",
            "mild_failure": "You cough once too often and the conductor calls the doctor.",
            "failure": "A choir member sees you singing in the garden that afternoon. Word gets round.",
            "critical_failure": "You are caught humming along to the radio. The conductor hands you a very large, very loud score.",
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
            "critical_success": "You turn every page perfectly. The pianist dedicates the concert to you, and a plaque is considered.",
            "success": "You turn the pages with precision and a small proud smile.",
            "mild_success": "You turn one page too early, but the pianist forgives you.",
            "mild_failure": "You turn two pages at once and the pianist plays something very modern for a minute.",
            "failure": "A page flutters off the piano and you chase it under the vicar's chair.",
            "critical_failure": "You knock the music stand, which takes the candles, which takes the hymn books. The vicar puts it all out with a flask.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
