# The Campsite Gale

EVENT = {
    "id": "travel_campsite_gale",
    "title": "The Tent Wants to Fly",
    "description": (
        "You're camping with friends. It's 2am and a gale has "
        "blown in off the hills. Your tent is straining at its pegs like "
        "a kite that wants to be free. Inside, you can hear it humming "
        "something triumphant.\n\n"
        "Your friends' tent has already gone. They're sitting in a puddle, "
        "waving."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Hold the tent down",
            "description": "Lie on it. Become the peg.",
            "critical_success": "You hold the tent through the night like a hero. Your friends crawl in with you and it's the best night of the trip.",
            "success": "You hold on until the storm passes. Soggy, but triumphant.",
            "mild_success": "You keep the tent, but lose your sleeping bag to the wind.",
            "mild_failure": "The tent drags you across the field before letting go.",
            "failure": "The tent takes off with you holding on and drops you in a cowpat field.",
            "critical_failure": "The tent flies up into the night sky with you hanging on to the ropes, last seen heading north.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-S", "mild_success": "-XS"},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Went kite-surfing on a two-man tent in a force nine gale",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_deckchair",
                                "option": "study_the_joints_first",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You learnt from the deckchair where to hold on. The tent stays down.",
                }
            ],
        },
        {
            "label": "Run to the car",
            "description": "It's borrowed from somebody's dad. Abandon the tent.",
            "critical_success": "You all pile into the car and have a brilliant night of snacks and stories. The tent is found the next morning, folded neatly.",
            "success": "A cramped, giggly night in the car. Not glamorous, but warm.",
            "mild_success": "You get to the car, but it's very cramped. Someone's foot is in your face all night.",
            "mild_failure": "The car won't start, and the heater doesn't work. It's freezing.",
            "failure": "You lock the keys in the car. You spend the night under it.",
            "critical_failure": "The tent blows into the car, smashes the windscreen and gets in with you.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"stress": "-M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You start the engine, run the heater and drive everyone somewhere with a chip shop. Hero of the trip.",
                    "failure": "You lock the keys in the car, and you're the one who can drive. You spend the night under it.",
                }
            ],
        },
        {
            "label": "Let it go",
            "description": "Some tents are meant to fly.",
            "critical_success": "The tent flies majestically into the sunrise. A week later, it's spotted in Norway, being used by a family of puffins. You feel proud.",
            "success": "You wave the tent goodbye. It's oddly beautiful. You sleep in the campsite's toilet block.",
            "mild_success": "The tent flies away. You and your friends sing it a farewell song. Then you get rained on.",
            "mild_failure": "The tent comes back an hour later and lands on you.",
            "failure": "Your stuff was still in the tent. Your phone, your wallet and your dignity have gone.",
            "critical_failure": "The tent lands in the campsite owner's garden. He sends you a bill for his greenhouse.",
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-M"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Seek shelter at the farmhouse",
            "description": "There's a light on. Knock.",
            "critical_success": "The farmer's family welcome you in, make you hot cocoa and invite you to stay all week. You leave with a lifelong friendship and a lamb.",
            "success": "The farmer lets you sleep in the barn. It's warm, dry and only smells slightly of sheep.",
            "mild_success": "You get shelter, but have to milk a cow at 5am to pay for it.",
            "mild_failure": "The farmer turns you away and his goose chases you back to the field.",
            "failure": "The farmer thinks you're burglars. You spend the night explaining to a sleepy policeman.",
            "critical_failure": "The farmer lets you in, then makes you help the sheep have their lambs all night. You see things you can't forget.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
    ],
}
