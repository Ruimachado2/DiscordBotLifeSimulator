# The Inherited Parrot

EVENT = {
    "id": "pet_inherited_parrot",
    "title": "The Parrot Knows Everything",
    "description": (
        "An old friend has left you their parrot in their will. Captain "
        "Nibbles is eighty years old, has outlived four owners and "
        "remembers every secret ever said in front of him.\n\n"
        "At the family Sunday lunch he clears his throat and says, in "
        "your voice, 'Don't tell anyone, but...'"
    ),
    "stages": ["senior"],
    "once": True,
    "sets": {"pets": "+1"},
    "options": [
        {
            "label": "Cover the cage",
            "description": "Quick, a tea towel!",
            "critical_success": "Under the tea towel, Captain Nibbles falls asleep and sings a lovely old sea shanty instead. Everyone joins in. Lunch is a triumph.",
            "success": "Silence. The secret is safe. Captain Nibbles gives you a look but settles down.",
            "mild_success": "He goes quiet, but mutters the word 'casserole' darkly. The woman next to you glances over.",
            "mild_failure": "The tea towel muffles him, but everyone still hears 'the will' and 'the money'.",
            "failure": "He shouts the whole secret through the tea towel. In perfect detail. With your exact laugh.",
            "critical_failure_effects": {"social": -30},
            "critical_failure": "He shouts the secret, then four other people's secrets from the 1960s. The family haven't spoken since.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Let him talk",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["offered_a_pet"],
                    },
                    "failure": "Captain Nibbles announces, in your voice, exactly what you left on that altar. Lunch goes very quiet.",
                    "mild_failure": "He does a long impression of a delighted goddess. You have to explain.",
                },
            ],
            "description": "Honesty is the best policy. Probably.",
            "critical_success": "Captain Nibbles reveals that Grandad hid a fortune in the attic. You all find it together. Best Sunday ever.",
            "success": "The secrets come out, but they're mostly sweet. Everyone has a good laugh and a little cry.",
            "mild_success": "A few awkward secrets, but nothing too terrible. Mostly about biscuits.",
            "mild_failure": "Everyone finds out what you really think of their gravy. It's a quiet pudding.",
            "failure": "Captain Nibbles reveals who broke the good vase in 1974. It was you. Somebody still remembers.",
            "critical_failure": "Every secret comes out at once. Three people storm off. One of them takes the trifle.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Teach him new phrases",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["banished_pib"],
                    },
                    "failure": "He has learnt one phrase already, in a small red voice: 'Did you miss me?' You didn't teach him that.",
                    "success": "It takes weeks to stop him saying 'You're out of crisps' in Pib's voice, but he settles on 'good gravy'.",
                },
            ],
            "description": "Fill his head with compliments.",
            "critical_success": "Captain Nibbles learns to say lovely things about everyone. The family adores him. He becomes the family's favourite member.",
            "success": "After a few weeks he only says nice things. Mostly 'lovely hat' and 'good gravy'.",
            "mild_success": "He learns your compliments, but mixes them up with the secrets. 'Lovely hat, it was the money.'",
            "mild_failure": "He learns one phrase: your rude word from when you stubbed your toe.",
            "failure": "He learns to do your voice perfectly and orders things from the shopping channel.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "He learns to do your voice and calls your bank. You now own a timeshare in a bog.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "money_lost": {"critical_failure": -220, "failure": "-S"},
        },
        {
            "label": "Take him on a pub quiz tour",
            "description": "Eighty years of knowledge. Use it.",
            "critical_success": "Captain Nibbles knows every answer. You win every pub quiz in the county and he gets his own trophy cabinet.",
            "success": "You win the local quiz easily. Captain Nibbles gets free nuts for life.",
            "mild_success": "You come second. He knew the answers but kept shouting them at the other teams.",
            "mild_failure": "He only knows answers about 1950s naval history. There are no questions about that.",
            "failure": "He tells the quizmaster his secrets. You're banned from the pub.",
            "critical_failure": "He bites the quizmaster and shouts the answers to the next ten years of quizzes. The whole league is cancelled.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "money": "+S"},
        },
    ],
}
