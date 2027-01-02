# Casual Friday Goes Too Far

EVENT = {
    "id": "work_casual_friday",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "Casual Friday Goes Too Far",
    "description": (
        "The company has introduced Casual Friday. Last week, Derek came in a dressing "
        "gown. Brenda brought her horse. The rules now say only 'be yourself, but more'.\n\n"
        "It's Friday. You stand in front of your wardrobe and feel the pressure."
    ),
    "options": [
        {
            "label": "Jeans and a nice top",
            "description": "Casual, but sensible.",
            "critical_success": "Everyone else looks mad, so your sensible outfit makes you look like the only adult in the building. You're asked to lead the next project.",
            "success": "You look smart and relaxed. Everyone compliments you, mainly because you're the only one not wearing a costume.",
            "mild_success": "You look fine. A bit plain. Someone asks if you're 'from the bank'.",
            "mild_failure": "Your jeans split on the stairs. Brenda's horse sees everything.",
            "failure": "You're the least casual person there. Your manager suggests you 'loosen up' and hands you a sombrero.",
            "critical_failure": "You're mistaken for a new hire and given the induction tour. Twice. By Derek, in his dressing gown.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "social": "+S"},
            "money_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "work_mandatory_fun_hat"}]},
                    "success": "You've been through Hat Day. A nice top is easy. Everyone wishes they had dressed as simply as you.",
                    "mild_success": "Someone asks if you've brought a hat. You have not. You will not.",
                    "failure": "HR, scoring sheet still in hand from Hat Day, gives your outfit a two.",
                }
            ],
        },
        {
            "label": "Come in pyjamas",
            "description": "Maximum casual. Slippers included.",
            "critical_success": "You're so comfy you have the most productive day of your career. Pyjama Friday becomes official company policy.",
            "success": "You're comfy, relaxed and nobody minds. You nap at lunch in the meeting room. Bliss.",
            "mild_success": "Comfy, yes, but a client meeting is booked at the last minute. You do it under the table.",
            "mild_failure": "Your slippers slide on the polished floor. You arrive at the meeting by sliding into it.",
            "failure": "The CEO visits your floor. You meet them in pyjamas covered in cartoon ducks. They look at you for a long time.",
            "critical_failure": "You're photographed for the company website in your pyjamas. The photo is used for six years.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "work_reply_all"}],
                        "not_happened": [
                            {"event": "work_reply_all", "option": "double_down", "outcome": "loss"}
                        ],
                    },
                    "success": "After the tangerine email, pyjamas are nothing. Somebody calls you fearless and means it.",
                    "mild_success": "The CEO passes, sees your pyjamas and your name, and keeps walking. Probably fine.",
                    "failure": "The CEO visits your floor. They remember the email. Now they have the ducks as well.",
                }
            ],
        },
        {
            "label": "Full medieval armour",
            "description": "Be yourself, but more.",
            "critical_success": "You clank in to a standing ovation. The CEO knights you on the spot. Your business cards now say 'Sir' or 'Dame'.",
            "success": "You easily win Casual Friday. Brenda's horse bows to you.",
            "mild_success": "Everyone loves it, but you can't sit down, use a keyboard or go to the loo. A long day.",
            "mild_failure": "You can't fit in the lift. You climb twelve floors in armour and arrive at lunchtime.",
            "failure": "Your visor jams shut. You spend the day walking into walls while colleagues guide you by shouting.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You fall over in the car park and can't get up. A man with a crowbar charges you to help.",
            "checks": {"health": 1, "fitness": 1},
            "money_lost": {"critical_failure": -60},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Commute by homemade jetpack",
            "description": "Not technically clothing, but very casual.",
            "critical_success": "You land in the car park to gasps and applause. Engineering want to buy the design. You're the coolest person in the building.",
            "success": "You fly in over the traffic and land on the roof. You're early for the first time ever.",
            "mild_success": "You arrive with singed eyebrows and a seagull stuck to your leg, but you arrive.",
            "mild_failure": "The jetpack splutters and drops you in the canal. You go to work damp and smelling of ducks.",
            "failure": "The jetpack takes you on a tour of the town, three roofs and a church spire before crash-landing in a hedge.",
            "critical_failure": "The jetpack takes off without stopping. You were last seen heading for the coast at quite a speed.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Flew to work on a home-made jetpack on casual clothes day",
        },
    ],
}
