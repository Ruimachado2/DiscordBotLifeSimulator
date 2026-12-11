# Love in Aisle Five

EVENT = {
    "id": "rel_love_in_aisle_five",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "weight": 1.5,
    "title": "Love in Aisle Five",
    "description": (
        "There is one croissant left in the supermarket bakery. You and a "
        "stranger reach for it at exactly the same moment.\n\n"
        "Your hands touch. The tongs clatter to the floor. Somewhere, a "
        "violin starts playing. (It's the store's radio, but still.)"
    ),
    "options": [
        {
            "label": "Offer to share it",
            "description": "Half each. Very mature.",
            "success": "You split the croissant on a bench outside and talk for three hours. You have a date on Friday.",
            "failure": "You tear it unevenly. They get the big half and a small, permanent grudge forms. You never see them again.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Challenge them to a duel",
            "description": "Baguettes at dawn. Well, at 4pm.",
            "success": "The duel is so dramatic a crowd gathers. You lose, they insist on buying you dinner, and that's how it starts.",
            "failure": "Security escorts you both out. The croissant is confiscated. Nobody wins.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Write a poem on the receipt",
            "description": "Roses are red, croissants are flaky...",
            "success": "They read it, laugh, and write their number underneath. It rhymes.",
            "failure": "The receipt printer runs out of ink halfway through. They receive the words 'my heart is a' and a phone number for a carpet shop.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Let them have it",
            "description": "Walk away with your dignity and no croissant.",
            "success": "They call after you and give you half anyway. You don't swap numbers, but you think about it for weeks.",
            "failure": "They eat it while making eye contact. You buy a sad muffin instead.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"}
        }
    ]
}
