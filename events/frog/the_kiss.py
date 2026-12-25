# True Love's Kiss

EVENT = {
    "id": "frog_the_kiss",
    "forms": ["frog"],
    "weight": 2,
    "title": "True Love's Kiss",
    "description": (
        "Everyone knows the rules: a frog who gets kissed turns back into "
        "a person. The trouble is persuading someone to kiss a frog.\n\n"
        "You hop to the edge of the pond and practise your most kissable "
        "face. It looks exactly like your normal face. You are a frog."
    ),
    "options": [
        {
            "label": "Hop home to your partner",
            "description": "They love you. Warts and all.",
            "critical_success": "Your partner kisses you, the smoke clears and you're human again, with better skin than ever and a lovely singing voice you never had before.",
            "success": "Your partner doesn't hesitate. One kiss, a puff of green smoke, and you're you again. They say you taste of pond.",
            "mild_success": "Your partner kisses you and you turn back into a person. Mostly. You still catch the odd fly with your tongue, which is embarrassing at dinner.",
            "mild_failure": "Your partner gets as far as puckering up, then sees your tongue and loses their nerve. They promise to be braver tomorrow.",
            "failure": "Your partner kisses you but sneezes at the last second. You're still a frog. They promise to try again.",
            "critical_failure": "Your partner kisses you so hard that you both turn into frogs. It wears off them in an hour. It does not wear off you.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "conditions": {"partner": ["dating", "married"]},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"form": "human"},
            "critical_success_sets": {"flags": ["mood_in_love"]},
        },
        {
            "label": "Wait by the castle for royalty",
            "description": "It's how it works in the stories.",
            "critical_success": "A royal kisses you on the castle steps in front of the press. You turn back into a person and get invited in for tea and scones.",
            "success": "A visiting royal sees you, sighs 'oh, not again', and kisses you out of a sense of duty. You're human. They want a selfie.",
            "mild_success": "A royal butler kisses you on the royal's behalf. It counts. You're human again, but you have to sign a very long non-disclosure agreement.",
            "mild_failure": "A royal corgi licks you, then steps on you. Nothing else happens, and you limp back to the pond.",
            "failure": "The royal family is on holiday. A tourist bus parks on your foot.",
            "critical_failure": "The royal procession goes past. You're trodden on by a horse, a carriage and a souvenir seller, and wake up in a gift shop priced as a fridge magnet.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Advertise online",
            "description": "'Frog seeks kiss. GSOH. Own pond.'",
            "critical_success": "Your ad goes viral. A celebrity answers, kisses you live on breakfast TV, and you turn human to applause from the whole studio.",
            "success": "A biology student answers. It's the strangest date of their life, but it works. You're human, and you're both very embarrassed.",
            "mild_success": "A very nervous dentist answers and kisses you through a tissue. You're human again, but they leave at once and won't return your messages.",
            "mild_failure": "You get one reply. It's from a heron. You decide not to meet up.",
            "failure": "You get 4,000 replies, all from other frogs.",
            "critical_failure": "You post it on a frog dating site by mistake. You now have forty frog dates booked, and one of them has brought its mum.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Find the witch and say sorry",
            "description": "Maybe she'll reverse it.",
            "critical_success": "The witch is so touched that you're turned back on the spot, with a lifetime parking pass and a broomstick ride home.",
            "success": "She accepts the apology and turns you back, then reminds you about the parking. You'll never forget the parking.",
            "mild_success": "The witch accepts the apology and turns you back, but leaves one bit of frog. You'll croak every time you sneeze for the rest of your life.",
            "mild_failure": "The witch is in, but busy. You queue for six hours behind frogs, ducks and one very cross teapot, then the door shuts.",
            "failure": "She's out. You leave an apology note. Writing with your tongue is hard and the note is mostly slime.",
            "critical_failure": "The witch reads your slimy note as 'I hate you' and makes you an even smaller frog. You spend a week living in a jam jar.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "sets": {"form": "human"},
        },
    ],
}
