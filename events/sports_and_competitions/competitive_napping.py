# The County Napping Open

EVENT = {
    "id": "sport_competitive_napping",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The County Napping Open",
    "description": (
        "The County Napping Open has a cash prize this year. Competitors "
        "are given a camp bed in a sports hall and judged on how fast they "
        "drop off, how deeply they sleep and the artistic merit of their snoring.\n\n"
        "The reigning champion has brought her own pillow. It has its own pillow."
    ),
    "options": [
        {
            "label": "Go for the deep sleep title",
            "description": "Total unconsciousness, under pressure.",
            "critical_success": "You fall asleep before the starting whistle and don't wake for eleven hours. They have to give you the trophy while you're still snoring, and it stays on your shelf.",
            "success": "You drop off in seconds and sleep like a felled tree. Gold medal and a cheque you collect in your pyjamas.",
            "mild_success": "You nap respectably and take bronze, though you dribbled slightly, which costs points.",
            "mild_failure": "You can't sleep with judges watching you. You lie there for four hours pretending. They can tell.",
            "failure": "You sleepwalk off the camp bed, across the hall and into the trophy cabinet.",
            "critical_failure": "You're so nervous you stay awake for three days straight afterwards. You start to see the judges everywhere.",
            "checks": {"stress": -1},
            "effects": {"money": "+S", "happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "health": -15},
            "critical_success_sets": {"flags": ["item_napping_trophy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_freshers_fair",
                                "option": "join_the_competitive_napping_club",
                            }
                        ]
                    },
                    "success": "The Competitive Napping Club taught you well. You're gone before the camp bed stops creaking. Gold and a cheque.",
                    "mild_success": "Your old club form is still in there. Bronze, with some dribble.",
                    "failure": "The old club would be ashamed. You sleepwalk across the hall and into the trophy cabinet.",
                },
            ],
        },
        {
            "label": "Enter artistic snoring",
            "description": "A snore so beautiful it makes the judges weep.",
            "critical_success": "Your snore modulates through three octaves and a key change. A choir director in the crowd offers you a solo.",
            "success": "Your snoring has rhythm, drama and a powerful finish. First place in Artistic.",
            "mild_success": "A pleasant snore. Some judges call it 'whistly'. Silver.",
            "mild_failure": "You snore beautifully but with your mouth open, and a fly goes in. You wake up mid-routine, choking.",
            "failure": "You can't snore on demand. You fake it, badly. You're accused of lip-syncing.",
            "critical_failure": "Your snore is so loud it sets off the hall alarm. Six hundred people are evacuated. You stay asleep throughout.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Sabotage the champion's pillow",
            "conduct": "shifty",
            "description": "A pinch of itching powder. Nobody will know.",
            "critical_success": "The champion scratches all night and you win the title in a crushing upset. She shakes your hand. She knows. She'll be back.",
            "success": "The champion tosses and turns and you win. You'll feel guilty about it in about ten years.",
            "mild_success": "The champion is rattled and comes third. You come second. Morally, it was close.",
            "mild_failure": "You put the powder on the wrong pillow. Yours.",
            "failure": "You're caught red-handed by a judge in a dressing gown and disqualified. You're asked to hand back the blanket.",
            "critical_failure": "The champion's pillow's pillow wakes up. It was a cat. It was always a cat. You need a tetanus jab.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "sets": {"personality": {"daring": "+1"}},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Just have a nice nap in the crowd",
            "description": "No pressure. No judges. Just a nap.",
            "critical_success": "You have the best nap of your life in the spectators' seats and a scout signs you for next year anyway.",
            "success": "A lovely, quiet nap in a warm sports hall. Utterly refreshed.",
            "mild_success": "Good nap, slightly interrupted by a man shouting 'SNORE!' at a competitor.",
            "mild_failure": "You wake up with the pattern of a plastic chair on your face, which lasts all week.",
            "failure": "You're mistaken for a competitor, judged, and scored 2 out of 10.",
            "critical_failure": "You wake up after everyone's gone home. The hall is locked. You spend the night there with the pillow cat.",
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
