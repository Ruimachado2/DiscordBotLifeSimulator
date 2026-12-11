# The Vet Bill

EVENT = {
    "id": "pet_vet_bill",
    "conditions": {"pets": {"min": 1}},
    "title": "The Vet Bill",
    "description": (
        "Your pet has eaten something it shouldn't have. Specifically, "
        "your car keys, a sock and what appears to be a small rubber duck.\n\n"
        "It seems perfectly happy about this. It is squeaking slightly "
        "when it walks."
    ),
    "options": [
        {
            "label": "Rush to the emergency vet",
            "description": "Whatever it costs.",
            "success": "The vet retrieves everything and hands you the duck in a little bag. Your pet is fine and completely unrepentant.",
            "failure": "The bill is enormous. The vet keeps the duck 'for the wall of fame'.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-M", "stress": "-M"}
        },
        {
            "label": "Wait and see",
            "description": "Nature will take its course.",
            "success": "Nature takes its course in the garden two days later. You get your keys back. You buy new keys.",
            "failure": "Your pet, offended by your lack of concern, moves in with the neighbours. It waves at you through their window.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-L", "stress": "+S"},
            "failure_sets": {"pets": "-1"}
        },
        {
            "label": "Pet insurance claim",
            "description": "Finally, the paperwork pays off.",
            "success": "The insurance pays out in full. You frame the letter.",
            "failure": "The policy excludes 'ducks, real or rubber'. You read the small print. It really does say that.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"money": "-M", "stress": "+S"}
        },
        {
            "label": "Make it famous",
            "description": "The squeaking pet. The internet will love it.",
            "success": "'Squeaky' gets a million views. A pet food brand pays for the vet bill and a lifetime supply of treats.",
            "failure": "The comments are full of people calling the vet for you. The vet arrives. The bill includes a call-out fee.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"money": "-M", "social": "-S"}
        }
    ]
}
