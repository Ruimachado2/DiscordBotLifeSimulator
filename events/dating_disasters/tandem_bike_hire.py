# The Tandem

EVENT = {
    "id": "date_tandem_bike_hire",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Tandem",
    "description": (
        "Your date has hired a tandem bicycle for the afternoon, which is "
        "romantic, in theory. In practice you are sat at the back, where you "
        "cannot see, cannot steer and cannot brake.\n\n"
        "Your date is pedalling with great confidence and no warning at all. "
        "A hill is coming."
    ),
    "options": [
        {
            "label": "Pedal in perfect time",
            "description": "Become one with the bicycle. Become one with them.",
            "critical_success": "You find a rhythm so smooth that strangers cheer as you sail past. Your date says it felt like flying, then asks if you'd like to do it again tomorrow.",
            "success": "You synchronise beautifully and take the hill like a pair of Olympic professionals. Your date is delighted and a bit out of breath.",
            "mild_success": "You wobble up the hill with only some shouting. Your date calls it 'teamwork' and buys you a lemonade.",
            "mild_failure": "You pedal out of time and the chain makes a noise like a sad goat. Your date says nothing, loudly.",
            "failure": "You pedal when they stop and stop when they pedal, and the bike takes you both into a hedge. Your date is very polite about the leaves.",
            "critical_failure": "The bike folds you gently into a duck pond. Your date stands in the water with a lily pad on their head and asks if this is how you usually date.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Take the lead and shout directions",
            "description": "Someone has to be in charge back here.",
            "critical_success": "Your directions are so calm and clear that your date steers like a dream. By the café you are finishing each other's sentences, and neither of you has crashed.",
            "success": "Your shouted instructions mostly work. Your date finds your bossiness oddly charming, and you roll into the park in one piece.",
            "mild_success": "Half your directions are useful and the other half are 'left, no, your other left'. You make it to the bench and share a flapjack.",
            "mild_failure": "Your date takes 'stop' to mean 'go faster'. You see most of the county before they stop.",
            "failure": "You shout 'left' and they hear 'lift' and the front wheel goes up. You both end up looking at the sky.",
            "critical_failure": "You shout so much that a passing cyclist reports you to the hire shop. The shop rings your date to say you are banned from tandems.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You call the turns like a proper driver, with good notice and no panic. Your date finds it oddly charming.",
                    "mild_success": "You keep saying 'mirror, signal' on a bicycle with neither. It mostly works.",
                    "failure": "You shout 'indicate' and your date takes both hands off to do it.",
                }
            ],
        },
        {
            "label": "Stop pedalling and enjoy the view",
            "description": "Let them do the work. Admire the countryside.",
            "critical_success": "Your date, pedalling alone, assumes you have a bad knee and is so touched by your 'bravery' that they carry your bag for the rest of the day.",
            "success": "You coast through the scenery while they power along. They don't notice until the café, and then they laugh so hard they have to sit down.",
            "mild_success": "You get a lovely view for ten minutes before your date shouts 'ARE YOU PEDALLING?' You say yes. You lie.",
            "mild_failure": "Your date notices after a mile and gives you the silent treatment, which on a tandem is uncomfortably close.",
            "failure": "Your date is so tired and cross that they take the bike back early. You walk home, a few paces behind.",
            "critical_failure": "You stop pedalling at the top of the hill. It turns out you were holding up the whole bike. You both roll backwards to the hire shop, and the owner applauds.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Suggest you swap seats",
            "description": "Fairness. Visibility. Dignity.",
            "critical_success": "The swap goes without a hitch and your date admits the back seat was lonely. You spend the rest of the afternoon taking turns, and holding hands at the lights.",
            "success": "You swap at a layby with only one dropped bottle. Your date is impressed at how fair you are.",
            "mild_success": "The swap takes twenty minutes and a passer-by. You both end up in the right seats and a little embarrassed.",
            "mild_failure": "Mid-swap the bike falls over, slowly, with you both holding it. Your date asks if you can just carry on as you were.",
            "failure": "You swap and then discover your date is worse at the back than you were. The bike drifts towards a cow.",
            "critical_failure": "The swap sends the bike down the hill without either of you on it. It is found, upright, at the bottom, outside a pub.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
