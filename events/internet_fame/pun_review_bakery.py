# The Bakery Review

EVENT = {
    "id": "net_pun_review_bakery",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Bakery Review",
    "description": (
        "You left a five-star review for the corner bakery. In it, you made a "
        "pun about their sourdough. It was a good pun, you think.\n\n"
        "Overnight, forty thousand people have liked it, and the baker has "
        "replied with a pun of his own. It's now a public pun duel."
    ),
    "options": [
        {
            "label": "Reply with a better pun",
            "description": "He started it. Sort of.",
            "critical_success": "Your reply is the pun of the decade. The bakery prints it on its bags, and the baker gives you a loaf a week 'for life'.",
            "success": "A superb pun in reply. The comments love it and the baker gives in with a heart emoji.",
            "mild_success": "A decent pun. The baker replies with a mild groan emoji, which is what you were aiming for.",
            "mild_failure": "Your pun is slightly too clever and everybody has to explain it to everybody else.",
            "failure": "Your pun is the same one as his, backwards. People notice.",
            "critical_failure": "You accidentally post a pun about a rival bakery. It becomes a minor local scandal about bread loyalty.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stop while you're winning",
            "key": "quit_while_ahead",
            "description": "Say 'thank you' and leave it there.",
            "critical_success": "Your quiet thank-you is called 'a masterclass in grace' by a man with a lot of followers.",
            "success": "You post a short, kind reply and leave. The internet moves on, and so do you.",
            "mild_success": "A bit of an anticlimax, but a calm one. A few people say 'boo' kindly.",
            "mild_failure": "You are told that you are 'no fun' by eleven strangers and a baker.",
            "failure": "Quitting looks like surrender to a man who bakes bread. You feel strangely guilty.",
            "critical_failure": "The baker takes the quiet exit as an insult and posts a very long pun thread about you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-XS"},
        },
        {
            "label": "Make money from merch",
            "key": "cash_in_with_a_merch_range",
            "description": "T-shirts. Mugs. Aprons.",
            "critical_success": "Your 'Good Sourdough, Bad Pun' mug sells out in an afternoon. The bakery wants a cut and, helpfully, a taste.",
            "success": "A tidy run of mugs and aprons. You make a decent bit of money and a friend of the baker.",
            "mild_success": "You sell about forty mugs, mostly to your family, but the profit is real.",
            "mild_failure": "You order a hundred aprons, which turns out to be a very large number of aprons.",
            "failure": "The pun on the mug has a typo. People buy it anyway, ironically, and ask for refunds, sincerely.",
            "critical_failure": "The bakery's lawyer, who is also the baker's cousin, sends a firm letter about aprons.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "mild_failure": "-S"},
        },
        {
            "label": "Buy a loaf and say sorry",
            "description": "Go in person and admit you were wrong.",
            "critical_success": "The baker hugs you across the counter and gives you a warm, round loaf. The queue in the bakery claps and a photographer cries.",
            "success": "A lovely chat and a very good loaf. You leave as a local hero and a regular.",
            "mild_success": "He lets you pick a loaf from the day-old basket. You feel you have earned it.",
            "mild_failure": "He's out. His apprentice sells you a roll and a long stare.",
            "failure": "He asks who you are and you have to explain that you are the review. It's awkward.",
            "critical_failure": "He's not a baker, it turns out, but the previous owner's brother. Everything you said is now very strange.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
