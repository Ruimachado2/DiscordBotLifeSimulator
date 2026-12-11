# The Stranger's Suitcase

EVENT = {
    "id": "travel_stranger_suitcase",
    "title": "The Stranger's Suitcase",
    "description": (
        "The airline has lost your luggage. To make up for it, they "
        "hand you someone else's: a purple suitcase covered in stickers "
        "that say 'DO NOT FEED'.\n\n"
        "Inside are 40 identical tweed waistcoats, a rubber chicken, a "
        "map labelled 'THE PLAN', and something that is gently purring."
    ),
    "options": [
        {
            "label": "Wear the waistcoats",
            "description": "All 40. At once. It's cold out.",
            "success": "You waddle through the city like a magnificent tweed onion. A fashion scout signs you on the spot. Tweed layering is now a trend.",
            "failure": "You cannot bend your arms or fit through doors. You spend the afternoon wedged in a revolving door while tourists take photos.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "+XS"}
        },
        {
            "label": "Follow 'THE PLAN'",
            "description": "Someone had a plan. Might as well finish it.",
            "success": "The plan leads to a bakery where you whisper 'the chicken flies at noon' and receive the world's finest croissant. Worth it.",
            "failure": "The plan was a scavenger hunt for a hen party. You are now a bridesmaid for a woman named Doreen. The dress is tweed.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+L"}
        },
        {
            "label": "Investigate the purring",
            "description": "Carefully. Very carefully.",
            "success": "It's a very small, very polite badger. It moves in with you, pays rent in acorns and keeps the flat spotless.",
            "failure": "It's a very small, very rude badger. It eats your passport, your boarding pass, and your faith in airlines.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"}
        },
        {
            "label": "Return it to lost property",
            "description": "Do the honest thing.",
            "success": "The suitcase's owner, a retired magician, rewards you with a cash prize and a single unsettling card trick.",
            "failure": "Lost property gives you a different suitcase. This one is full of sand and a single angry crab.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"}
        }
    ]
}
