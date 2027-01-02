# The Karaoke Gladiator

EVENT = {
    "id": "date_karaoke_rival",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Karaoke Gladiator",
    "description": (
        "Your date suggested karaoke. Fun! Then they put on a sweatband, warmed up their voice for fifteen minutes and handed you a form to sign, saying it's not their fault if you get hurt.\n\nThey have entered you both in the regional final. Nobody told you there was a regional final."
    ),
    "options": [
        {
            "label": "Sing a duet with them",
            "description": "Harmony. Teamwork. Hope.",
            "critical_success": "Your duet makes the whole pub stand up and cheer. You win the regional final, a trophy shaped like a microphone and a second date. You start dating.",
            "success": "Your voices blend beautifully, mostly by accident. Your date looks at you differently. You start dating.",
            "mild_success": "You come third out of four. Your date says you 'have potential' and books you both in for lessons. It's a date, technically.",
            "mild_failure": "You forget the words in the second verse and hum for four minutes. Your date sings louder to cover for you, and never calls again.",
            "failure": "You sing the wrong song. Different song, same time, very loud. The judges are crying, and not in a good way.",
            "critical_failure": "You hit a note so high that every glass in the pub shatters. The bill is in your name. The date is over.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_karaoke_slot",
                                "option": "give_it_everything",
                                "outcome": "win",
                            }
                        ]
                    },
                    "critical_success": "Your date saw the clip of you and the power ballad. 'That was YOU?' Together you win the regional final and they ask you out on the winners' podium. You start dating.",
                    "success": "You've survived a key change before, in front of your friends and a phone camera. Your voices blend beautifully. You start dating.",
                    "mild_failure": "You try the big note that went so well last time. This time you miss it.",
                    "failure": "Somebody shows the judges the clip of your power ballad. Expectations are high. You sing the wrong song.",
                }
            ],
            "checks": {"happiness": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Crush them in a solo",
            "conduct": "selfish",
            "description": "They want competition? Give them competition.",
            "critical_success": "Your power ballad is so good your date drops to their knees in respect. They ask to be your manager, and also your partner. You start dating.",
            "success": "You win. Your date is furious for about a minute, then deeply impressed. You start dating, and you are very, very pleased with yourself.",
            "mild_success": "You narrowly beat your date. They demand a rematch next Friday, which is basically a second date.",
            "mild_failure": "You lose by half a point. Your date walks round the pub celebrating and forgets you're there.",
            "failure": "Your date wins and makes you hold their trophy while they do an encore. And another.",
            "critical_failure": "You lose so badly that the pub puts your photo behind the bar with the words 'Never Again'.",
            "checks": {"happiness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "sets": {"partner": "dating", "flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Become their helper",
            "key": "become_their_roadie",
            "description": "Hold the mic stand. Fetch water. Be supportive.",
            "critical_success": "You're the best helper the pub has ever seen. Your date dedicates the winning song to you, with your name in the lyrics.",
            "success": "Your date wins and thanks you in their speech. The whole pub cheers for you, and you didn't even sing.",
            "mild_success": "Your date wins, though you trip over the mic cable at the worst moment. They forgive you, eventually.",
            "mild_failure": "You bring them the wrong water. Sparkling. They hiccup through the final and blame you.",
            "failure": "You unplug the wrong cable during their big note. The whole pub goes dark. Your date has never forgiven anyone for less.",
            "critical_failure": "You knock over the speaker stack. It lands on the judges. The regional final is cancelled for the first time since 1987.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Fake a sore throat",
            "conduct": "shifty",
            "description": "Cough cough. Oh no. What a shame.",
            "critical_success": "Your cough is so convincing that the pub sends you home with honey, lemon and a free taxi. Your date sends get-well flowers.",
            "success": "Everyone believes you. You watch from the bar with a hot drink. It's actually a lovely evening.",
            "mild_success": "Your date believes you, but makes you mime along at the back. Nobody notices. Lovely.",
            "mild_failure": "You forget and laugh loudly at a joke. Your date looks at you very slowly.",
            "failure": "Your date's mum is a nurse and is in the audience. She examines your throat on stage. It's fine. Everyone knows.",
            "critical_failure": "You fake a cough so hard you actually lose your voice for a week. The rest of the pub thinks it's karma.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
