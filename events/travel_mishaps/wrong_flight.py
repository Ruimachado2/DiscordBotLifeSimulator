# The Wrong Flight

EVENT = {
    "id": "travel_wrong_flight",
    "min_age": 16,
    "max_age": 100,
    "title": "The Wrong Flight",
    "description": (
        "You nod off at the gate and wake up on a plane landing in "
        "the Grand Duchy of Flumpania, a country you are fairly sure "
        "did not exist yesterday. The border guard is a man in a "
        "feathered helmet holding a ceremonial spoon.\n\n"
        "Your passport has already been stamped with a picture of a turnip."
    ),
    "options": [
        {
            "label": "Pretend you meant to come",
            "description": "Act like a seasoned Flumpanian tourist.",
            "success": "You confidently order 'the usual' at a café and receive a crown. Apparently that's the usual. You are now Minor Duke of a cabbage field.",
            "failure": "You confidently order 'the usual' and receive a goat. The goat follows you home. Customs charges you for the goat. Twice.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": 10, "happiness": 8}
        },
        {
            "label": "Learn Flumpanian on the spot",
            "description": "How hard can a language of 3 words be?",
            "success": "You master all three words. Each one means 'soup' depending on your eyebrows. You give a moving speech and are given free soup for life.",
            "failure": "You raise the wrong eyebrow and accidentally declare war on the neighbouring village. They accept. The war is fought entirely with soup.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 10, "social": 5}
        },
        {
            "label": "Demand a flight home",
            "description": "March to the airline desk and be firm.",
            "success": "The desk clerk is very apologetic and puts you on the next flight home with a complimentary turnip.",
            "failure": "The next flight home leaves in 2031. Until then you are given a job at the airport, folding paper planes for the departures board.",
            "checks": {"stress": -1, "money": 1},
            "effects": {"stress": -10, "happiness": 3, "money": -25}
        },
        {
            "label": "Run for Grand Duke",
            "description": "The election is tomorrow. Nobody else entered.",
            "success": "You win by a landslide of 4 votes to 1. The 1 was the current Grand Duke, who is a swan. He takes it graciously.",
            "failure": "You lose to the swan. The swan's first act is to deport you by being extremely aggressive at the airport.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": 12, "social": 8, "money": 6, "stress": 5}
        }
    ]
}
