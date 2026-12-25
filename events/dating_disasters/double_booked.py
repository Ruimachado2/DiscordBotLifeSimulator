# Two Dates, One Restaurant

EVENT = {
    "id": "date_double_booked",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "Two Dates, One Restaurant",
    "description": (
        "You've double-booked. Two dates, same night, same restaurant, "
        "tables right next to each other.\n\n"
        "Both of them are already seated. Both are waving. The waiter has "
        "worked it out and is selling tickets to the kitchen staff."
    ),
    "options": [
        {
            "label": "Run between the tables",
            "description": "Toilet break. Toilet break. Toilet break.",
            "critical_success": "You pull it off perfectly. Then both dates meet in the queue for the loo, fall for each other, and thank you at their wedding.",
            "success": "You juggle both dates all evening without anyone noticing. One of them asks you out again. You start dating.",
            "mild_success": "You get away with it, though one date thinks you have a serious medical problem. They ask you out anyway, out of concern.",
            "mild_failure": "You put the wrong coat on. It's the other date's coat. With the other date's mum's phone number in the pocket.",
            "failure": "You sit down at the wrong table and propose a toast. Both dates leave together.",
            "critical_failure": "You run between the tables so fast you crash into the dessert trolley. Both dates pour a drink on you. In unison.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "social": "-M"},
            "sets": {"partner": "dating"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Push the tables together",
            "description": "It's a dinner party now.",
            "critical_success": "The three of you have the best night of your lives. You start dating one of them, and the other becomes your best wedding guest.",
            "success": "It's awkward for five minutes, then great fun. One of them asks to see you again. You start dating.",
            "mild_success": "It's a strange evening, but one of them laughs at all your jokes. A second date is agreed, just the two of you.",
            "mild_failure": "Your two dates get on so well that they forget you're there. You pay the bill alone.",
            "failure": "Your dates compare notes. They know everything. They make you pay for all three meals.",
            "critical_failure": "Your two dates discover they're siblings, call their mum on speaker and put her in charge of shouting at you.",
            "checks": {"social": 1},
            "money_lost": {"failure": "-S", "mild_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+L"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Confess everything",
            "description": "Honesty is the best policy. Supposedly.",
            "critical_success": "Your honesty is so refreshing that both dates applaud. One of them stays and buys you dinner. You start dating.",
            "success": "One date leaves, the other respects you for it. You start dating.",
            "mild_success": "Both are cross, but one agrees to try again next week, 'if you can manage one date at a time'.",
            "mild_failure": "Both dates leave. The waiter gives you a free pudding out of pity.",
            "failure": "Both dates leave and write reviews of you on the restaurant's website. You get one star.",
            "critical_failure": "Both dates leave, the restaurant claps, and the waiter tells the story on the local radio the next morning.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Fake your own disappearance",
            "description": "Out the kitchen door. Change your number.",
            "critical_success": "The chef helps you escape in a laundry basket and offers you a job. You're home in time for the telly.",
            "success": "You slip out through the kitchen unseen. Both dates assume the other one stood them up.",
            "mild_success": "You escape, but leave your scarf. One of the dates keeps it. Possibly as a trophy.",
            "mild_failure": "The kitchen door leads to a cold store. You're found at closing time, holding a frozen chicken.",
            "failure": "The chef stops you and makes you wash up for an hour. Both dates watch through the hatch.",
            "critical_failure": "You hide in the kitchen so long that you're given an apron, a hairnet and a shift. Both dates order from you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
