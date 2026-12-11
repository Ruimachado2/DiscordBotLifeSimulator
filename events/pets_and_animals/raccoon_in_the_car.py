# The Lodger in the Back Seat
# Start of the raccoon story. Happens only once.

EVENT = {
    "id": "pet_raccoon_car",
    "followup": {"event": "pet_raccoon_returns", "in_days": 10},
    "weight": 0.5,
    "once": True,
    "title": "The Lodger in the Back Seat",
    "description": (
        "You open your car door and find a raccoon in the back seat. It has "
        "hung tiny curtains, arranged your old chip packets into a sofa and "
        "is watching cartoons on your phone, which it has apparently stolen.\n\n"
        "It looks up at you, annoyed, as if YOU are the one who has barged in."
    ),
    "options": [
        {
            "label": "Politely evict it",
            "description": "Knock first. Be respectful.",
            "success": "You hand over a formal eviction notice. The raccoon reads it, nods solemnly, packs a tiny suitcase and leaves. It takes the curtains.",
            "failure": "The raccoon calls in a solicitor. Not a real one, just a bigger raccoon in a waistcoat. You lose the car for three weeks pending appeal.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Charge it rent",
            "description": "That back seat is prime real estate.",
            "success": "The raccoon agrees to pay rent in shiny things. By the end of the month you own eleven bottle caps, a ring and somebody's medal.",
            "failure": "The raccoon pays rent with your own wallet, which it took from your coat. It also kept the change.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+M"}
        },
        {
            "label": "Drive off with it inside",
            "description": "It can just come along, really.",
            "success": "The raccoon turns out to be an excellent co-pilot. It reads the map, picks great music and hisses at tailgaters. Best road trip ever.",
            "failure": "The raccoon grabs the wheel at the roundabout. You go round it nineteen times. A crowd gathers. Someone starts selling ice creams.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S", "stress": "-S"}
        },
        {
            "label": "Sell the car, raccoon included",
            "description": "Fully furnished. Pet-friendly.",
            "success": "A buyer pays extra for the 'built-in security system'. You walk away richer and raccoon-free.",
            "failure": "Nobody wants it. The listing goes viral as 'cursed hatchback'. You are recognised in the supermarket.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "stress": "-S"}
        }
    ]
}
