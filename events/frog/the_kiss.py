# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   frog_old_habits [frog/frog_habits.py]: any option on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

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
            "text_variants": [
                {
                    "conditions": {
                        "lovers": {
                            "min": 1,
                        },
                        "partner": ["dating", "married"],
                    },
                    "failure": "{partner} is about to kiss you when a text from {lover} lights up beside your lily pad. You stay a frog.",
                    "critical_failure": "{partner} reads your phone instead of kissing you. You stay very much a frog, and in big trouble.",
                },
            ],
            "description": "They love you, spots, bumps and all.",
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
            "mild_success": "A royal servant kisses you for the royal. It counts. You're human again, but you have to sign a very long promise to keep it secret.",
            "mild_failure": "A royal corgi licks you, then steps on you. Nothing else happens, and you limp back to the pond.",
            "failure": "The royal family is on holiday. A tourist bus parks on your foot.",
            "critical_failure": "The royal procession goes past. You're trodden on by a horse, a carriage and a souvenir seller, and wake up in a gift shop priced as a fridge magnet.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -15},
            "sets": {"form": "human"},
        },
        {
            "label": "Advertise online",
            "description": "'Frog wants kiss. Good sense of humour. Own pond.'",
            "critical_success": "Your advert spreads all over the internet. A famous person answers, kisses you live on breakfast TV, and you turn human to cheers from the whole studio.",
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
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "frog_witch_parking",
                            }
                        ],
                    },
                    "success": "She accepts the apology and turns you back, then reminds you about the parking. You'll never forget the parking.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_allotment_witch",
                            }
                        ],
                    },
                    "success": "It's the witch from plot 14. She turns you back, then mentions the marrows, twice. You'll never forget the lecture.",
                    "failure": "Plot 14 is empty but for marrows. You leave an apology note under one. Writing with your tongue is hard.",
                },
            ],
            "description": "Maybe she'll reverse it.",
            "conditions": {"flags": ["-witch_powers"]},
            "critical_success": "The witch is so touched that you're turned back on the spot, with a lifetime parking pass and a broomstick ride home.",
            "success": "She accepts the apology and turns you back, then gives you the full lecture on manners. You'll never forget the lecture.",
            "mild_success": "The witch accepts the apology and turns you back, but leaves one bit of frog. You'll croak every time you sneeze for the rest of your life.",
            "mild_failure": "The witch is in, but busy. You queue for six hours behind frogs, ducks and one very cross teapot, then the door shuts.",
            "failure": "She's out. You leave an apology note. Writing with your tongue is hard and the note is mostly slime.",
            "critical_failure": "The witch reads your slimy note as 'I hate you' and makes you an even smaller frog. You spend a week living in a jam jar.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "sets": {"form": "human", "cast": {"witch": "+1"}},
            "failure_sets": {"cast": {"witch": "-1"}},
        },
        {
            "label": "Ask Maestro to call in a favour",
            "description": "He still talks about your solo.",
            "critical_success": "Maestro croaks once across three counties. A duchess arrives in wellies, kisses you and asks for your autograph.",
            "success": "The old bullfrog knows someone who knows someone who will kiss you. A puff of green smoke, and you're you.",
            "mild_success": "Someone to kiss you is found, but only for Thursday. It works in the end.",
            "mild_failure": "Maestro wants another solo first.",
            "failure": "The kisser hears you were in the choir and only wants to record you.",
            "critical_failure": "Maestro refuses to lose his best voice and hides you under a leaf.",
            "conditions": {
                "happened": [
                    {
                        "event": "frog_pond_choir",
                        "option": "sing_your_heart_out",
                        "outcome": "win",
                    }
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "sets": {
                "form": "human",
            },
        },
    ],
}
