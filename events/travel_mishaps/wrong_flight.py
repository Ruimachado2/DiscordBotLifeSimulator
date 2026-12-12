# The Wrong Flight

EVENT = {
    "id": "travel_wrong_flight",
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
            "critical_success": "You order 'the usual' and receive a crown, a castle and a pet heron. You are now the Marquess of Cabbages. The locals adore you.",
            "success": "You confidently order 'the usual' at a café and receive a crown. Apparently that's the usual. You are now Minor Duke of a cabbage field.",
            "mild_success": "You order 'the usual' and receive a turnip. You are now a minor turnip official, which is less than you hoped but more than you had.",
            "mild_failure": "You order 'the usual' and receive a bowl of hot water. You drink it with confidence. Nobody is fooled, but nobody says anything.",
            "failure": "You confidently order 'the usual' and receive a goat. The goat follows you home. Customs charges you for the goat. Twice.",
            "critical_failure": "You order 'the usual' and are arrested. The usual, it turns out, is treason. You're released after singing the one-word national anthem.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+L", "happiness": "+M"},
        },
        {
            "label": "Learn Flumpanian on the spot",
            "description": "How hard can a language of 3 words be?",
            "critical_success": "You learn all three words and invent a fourth. The Grand Duke makes it official. Schools teach your word now. It means 'pudding'.",
            "success": "You master all three words. Each one means 'soup' depending on your eyebrows. You give a moving speech and are given free soup for life.",
            "mild_success": "You learn two of the three words. You can ask for soup, but not stop it coming. You leave very full.",
            "mild_failure": "Your accent is so bad the waiter thinks you're being rude. You get soup, but it's cold, and served with a glare.",
            "failure": "You raise the wrong eyebrow and accidentally declare war on the neighbouring village. They accept. The war is fought entirely with soup.",
            "critical_failure": "You say the third word wrong and accidentally abolish soup. Riots break out, and you're chased to the border by a mob with empty bowls.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "social": "+S"},
        },
        {
            "label": "Demand a flight home",
            "description": "March to the airline desk and be firm.",
            "critical_success": "The clerk upgrades you to first class, the pilot lets you steer for a bit, and you land home with a turnip-shaped medal.",
            "success": "The desk clerk is very apologetic and puts you on the next flight home with a complimentary turnip.",
            "mild_success": "You get a flight home, but it stops in nine other countries on the way. You collect nine more turnip stamps.",
            "mild_failure": "The next flight home is in three days. You spend them in the airport hotel, which only serves soup.",
            "failure": "The next flight home leaves in 2031. Until then you are given a job at the airport, folding paper planes for the departures board.",
            "critical_failure": "You are so firm with the clerk that you're deported, but to a different made-up country. It has two words and no airport.",
            "checks": {"stress": -1, "money": 1},
            "effects": {"stress": "-L", "happiness": "+XS", "money": "-L"},
        },
        {
            "label": "Run for Grand Duke",
            "description": "The election is tomorrow. Nobody else entered.",
            "critical_success": "You win 5 votes to 0. Even the swan votes for you. You're Grand Duke, the swan is your adviser, and the turnip goes on the flag.",
            "success": "You win by a landslide of 4 votes to 1. The 1 was the current Grand Duke, who is a swan. He takes it graciously.",
            "mild_success": "You win, but only after a recount. The swan becomes your deputy and hisses at you through every meeting.",
            "mild_failure": "You lose to the swan by a single vote. It graciously makes you Minister for Spoons, a purely ceremonial job.",
            "failure": "You lose to the swan. The swan's first act is to deport you by being extremely aggressive at the airport.",
            "critical_failure": "You lose to the swan, who chases you across the airport, onto the runway and into the cargo hold of a plane to Belgium.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS", "stress": "+S"},
        },
    ],
}
