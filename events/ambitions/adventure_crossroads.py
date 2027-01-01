# Halfway to an adventure: how much are they ready to leave? Booked by engine/ambitions.py.

EVENT = {
    "id": "ambition_adventure_crossroads",
    "followup_only": True,
    "conditions": {"flags": ["ambition_adventure"]},
    "title": "The Boat With Room for One",
    "description": (
        "There's a boat at the bottom of the canal steps that wasn't there yesterday. The "
        "captain is eating a sandwich. She has one berth left, she sails on the tide, and she "
        "doesn't seem to mind that canals don't have one.\n\n"
        "She asks what sort of person you are. She sounds as if she'd really like to know. "
        "**Whatever you pick will stick, however the dice fall.**"
    ),
    "options": [
        {
            "label": "The sort who jumps",
            "description": "No bag, no plan. You'll have seen the world, one way or another.",
            "critical_success": "You jump, and she's already casting off. You see whales, a port with no name and a sunrise from the wrong side. You're back by the weekend, somehow, and braver for good.",
            "success": "You jump. There are nine days of weather and one of dolphins. You come home with a tan and a new way of standing.",
            "mild_success": "You jump, and are sick for a week. In between, you see a great deal of the world.",
            "mild_failure": "You jump, and spend the whole voyage peeling potatoes. You did see three countries through the porthole.",
            "failure": "You jump, and miss. She fishes you out with a hook, and takes you along anyway. You get to see most of the world in someone else's trousers.",
            "critical_failure": "You jump, and knock the captain in. You have to sail it yourself. You do see a lot of the world, much of it twice, and at some speed.",
            "critical_failure_effects": {"health": -20},
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"health": -15},
            "choice_sets": {"personality": {"daring": "+1"}, "experiences": ["travelled"]},
        },
        {
            "label": "The sort who packs first",
            "description": "Socks. Maps. A spare for the spare.",
            "critical_success": "You pack so well that she makes you quartermaster of the whole boat. You learn knots, tides and how to stay alive, and you're home for tea on Friday.",
            "success": "She waits while you pack, and by the second storm she's glad of every sock. You come back fitter and very organised.",
            "mild_success": "You pack too much, and leave half of it on the towpath. What's left is exactly right.",
            "mild_failure": "You're still packing when she sails. All that lifting was good for you, at least. You're a planner, and you always will be.",
            "failure": "The bag's too heavy for the steps. You and the bag part company. She salutes as she goes by.",
            "critical_failure": "You pack the boat so full that it sinks, gently, in three feet of water. The captain admires your thoroughness from the roof.",
            "checks": {"intelligence": 1},
            "effects": {"fitness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {"personality": {"daring": "-1"}},
        },
        {
            "label": "The sort who asks for a sandwich",
            "description": "Some adventures are just very good conversations.",
            "critical_success": "You talk until the lamps come on. She's been everywhere, and tells you which three places are worth it. The sandwich is magnificent.",
            "success": "She shares the sandwich and a story with no ending. She says to look out for the boat again.",
            "mild_success": "It's egg. It's a very good story, though.",
            "mild_failure": "It's the last of her egg sandwich, and she's quiet after that. You both watch the water.",
            "failure": "She says no. It's a small boat, and it's a small sandwich.",
            "critical_failure": "A duck gets the sandwich, and the captain blames you. She sails off standing up, so that you can see how disappointed she is.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
