# Meet the Parents

EVENT = {
    "id": "rel_meet_the_parents",
    "conditions": {"partner": "dating"},
    "once": True,
    "weight": 2,
    "title": "Meet the Parents",
    "description": (
        "It's time to meet your partner's parents. On the drive over, "
        "your partner mentions that their parents are 'quite into' "
        "competitive ballroom dancing.\n\n"
        "When you arrive, there is a dance floor where the living room "
        "should be. Both parents are in sequins. They are already "
        "warming up."
    ),
    "options": [
        {
            "label": "Join the dance-off",
            "description": "How hard can a foxtrot be?",
            "success": "You are a natural. Their mum weeps. Their dad gives you his lucky cummerbund. You are family now.",
            "failure": "You foxtrot directly into the trophy cabinet. Forty years of glitter-covered memories are on the floor.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+M"}
        },
        {
            "label": "Bring an impressive gift",
            "description": "A crystal vase. Expensive. Tasteful.",
            "success": "They love it. It goes straight on the mantelpiece, next to a photo of you they've already framed.",
            "failure": "They're allergic to crystal. You didn't know that was possible. Neither did the doctor.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-S", "social": "+M", "stress": "-S"}
        },
        {
            "label": "Talk about anything but dancing",
            "description": "Surely they have other interests.",
            "success": "Turns out their dad also loves model trains. You spend the whole evening in the loft. Your partner is thrilled.",
            "failure": "Every topic leads back to dancing. Weather? Dancing. Politics? Dancing. You leave knowing the history of the cha-cha.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"}
        },
        {
            "label": "Fake a sprained ankle",
            "description": "Can't dance if you're injured.",
            "success": "They fuss over you all evening with ice packs and cake. Honestly, it's lovely.",
            "failure": "Their mum is a physiotherapist. She knows. She tells your partner. The drive home is very quiet.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
            "failure_sets": {"partner": "single"}
        }
    ]
}
