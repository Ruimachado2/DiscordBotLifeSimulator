# The All-Nighter

EVENT = {
    "id": "college_all_nighter",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The All-Nighter",
    "description": (
        "Your essay is due at nine in the morning. It is currently eleven at "
        "night. You have written your name, the title and, for some reason, "
        "the word 'badger'.\n\n"
        "On the desk: a lamp, a laptop and a crate of supermarket energy "
        "drinks called THUNDERSLURP. The can says 'not for humans'."
    ),
    "options": [
        {
            "label": "Drink the whole crate",
            "description": "Become the essay.",
            "critical_success": "You see through time. The essay writes itself in an hour. It's a masterpiece. You can taste colours now, which is a bonus.",
            "success": "Five thousand words by dawn. Some of them are excellent. You don't blink until Thursday.",
            "mild_success": "You finish, but every sentence ends with an exclamation mark!",
            "mild_failure": "You vibrate so fast you can't type. The essay is just 'badger' four hundred times.",
            "failure": "Your heart does a drum solo. You hand in the essay from a hospital bed.",
            "critical_failure": "On can eleven, you vibrate gently out of this dimension. Your essay is handed in for you, a week late, by a confused version of you from elsewhere.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "academics": "+M", "happiness": "+M", "stress": "+M"},
            "failure_effects": {"health": "-XL", "academics": "-S"},
            "deadly": "Drank eleven energy drinks and vibrated into another dimension",
        },
        {
            "label": "Write the essay steadily, with tea",
            "description": "One paragraph an hour. Biscuits as rewards.",
            "critical_success": "A calm, wonderful essay and twenty minutes to spare. You even have a nap.",
            "success": "Done by eight. It's good. You're tired, but proud.",
            "mild_success": "Done at 8:59. The conclusion is just 'and so on'. Good enough.",
            "mild_failure": "You run out of biscuits at 3 a.m. and the essay falls apart.",
            "failure": "You fall asleep at four and wake up at ten, face down in a custard cream.",
            "critical_failure": "You spill tea on the laptop at 8:58. The essay is now a mug-shaped puddle.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "academics": "+M", "stress": "+S"},
            "failure_effects": {"intelligence": "-S", "academics": "-S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Write about badgers",
            "description": "It's what the essay wants.",
            "critical_success": "Your essay on badgers is so passionate the lecturer changes the course to be about badgers.",
            "success": "The lecturer says it's 'off topic but compelling'. You pass.",
            "mild_success": "A pass, with the note 'Why badgers?' You don't know either.",
            "mild_failure": "The essay was meant to be about economics. You only mention money once, and it's a badger's.",
            "failure": "You fail and are referred to the badger support group, which is just one badger.",
            "critical_failure": "A badger reads your essay and moves into your room to complain in person.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S", "academics": "+XS"},
            "failure_effects": {"stress": "+M", "academics": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_badger_driving_examiner"}]},
                    "success": "You write from experience: three of them, one mac, your driving test. The lecturer calls it 'harrowing primary research'.",
                    "failure": "You describe the examiner in detail. The lecturer, who failed their own test that way, fails you out of spite.",
                    "mild_success": "The badger in the passenger seat gets you a bare pass.",
                },
            ],
        },
        {
            "label": "Email asking for an extension",
            "description": "Something about a family emergency involving a goose.",
            "critical_success": "Your lecturer gives you two weeks and sends a get-well card for the goose.",
            "success": "Three extra days. You sleep like a baby.",
            "mild_success": "One extra day. It's something.",
            "mild_failure": "The lecturer asks for a photo of the goose. You don't have a goose.",
            "failure": "The lecturer says no, and forwards your email to the whole department as an example.",
            "critical_failure": "The lecturer replies that he IS the goose. You don't know what that means, but you've failed.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
