# A Silver Lining

EVENT = {
    "id": "wolf_cure",
    "forms": ["werewolf"],
    "title": "A Silver Lining",
    "description": (
        "A leaflet comes through your door: 'LYCANTHROPY? Ask Madame "
        "Zelda about our 100% guaranteed* cure.'\n\n"
        "The asterisk leads to very small print that just says 'mostly'."
    ),
    "options": [
        {
            "label": "Book Madame Zelda's cure",
            "description": "Silver, sage and a dance at midnight.",
            "success": "Zelda waves some sage, sings something in Latin and charges you a fortune. You never sprout fur again.",
            "failure": "Zelda's cure gives you a lovely glossy coat. You are still a werewolf, but a very shiny one.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "sets": {"form": "human"}
        },
        {
            "label": "Find a scientific cure",
            "description": "Lab coats. Test tubes. Hope.",
            "success": "You develop a serum that cures you, and publish it. You win a minor science prize and lose a lot of hair.",
            "failure": "The serum turns you purple for a week. Still a werewolf. Now a purple one.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Embrace the wolf",
            "description": "Fur is warm. Teeth are useful.",
            "success": "You join an online community of werewolves. They meet monthly, obviously. You've never felt so accepted.",
            "failure": "You bin the leaflet. Then, at the next full moon, you eat the bin.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"}
        },
        {
            "label": "Ask your vet",
            "description": "They've seen worse.",
            "success": "The vet gives you a jab and a lollipop. The wolf never comes back. The bill is very reasonable.",
            "failure": "The vet microchips you and sends a reminder for your booster every year.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "sets": {"form": "human"}
        }
    ]
}
