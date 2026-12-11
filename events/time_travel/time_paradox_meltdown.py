# The Great Paradox Meltdown
# Final part of the time travel story. Follows There Are Two of You.

EVENT = {
    "id": "time_paradox_meltdown",
    "conditions": {"flags": ["paradox_twins"]},
    "weight": 2,
    "once": True,
    "title": "The Great Paradox Meltdown",
    "description": (
        "Your timeline has had enough. A knight in armour is queuing at your "
        "bus stop, a dinosaur is browsing in the corner shop, and your nan "
        "has turned up aged nine and is demanding sweets.\n\n"
        "An official from the Department of Temporal Tidiness arrives with a "
        "clipboard and says either you fix this by teatime or the universe "
        "gets a \"strongly worded letter\"."
    ),
    "options": [
        {
            "label": "Microwave it back to normal",
            "description": "One last spin, on full power.",
            "success": "You put the whole timeline on full power for two minutes. Ding! The knight, the dinosaur and your young nan all pop back to where they belong. The microwave gives a satisfied sigh and becomes an ordinary microwave forever.",
            "failure": "Full power was too much. Everything is fixed, except your house is now located in the year 3000 and the neighbours are polite robots who keep trying to recycle you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+M", "health": "+S"}
        },
        {
            "label": "Charm the Temporal official",
            "description": "Offer biscuits and a sob story.",
            "success": "The official is moved by your story and your custard creams. She signs a form declaring the paradox \"basically fine\" and leaves you a free annual time-travel pass.",
            "failure": "The official doesn't eat biscuits. Biscuits haven't been invented in her time zone yet. She fines you for introducing illegal snacks to the timeline and confiscates your kettle.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "stress": "-M"}
        },
        {
            "label": "Embrace the chaos",
            "description": "Open a dinosaur-and-knight theme park.",
            "success": "\"Paradox Park\" is an instant hit. Kids ride the dinosaur, the knight gives jousting lessons, and young nan runs the sweet stall. You become extremely rich and only slightly worried.",
            "failure": "The dinosaur eats the ticket booth on the first day, the knight challenges a bus to a duel, and young nan sells all the sweets to herself. The park closes after one hour.",
            "checks": {"social": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M", "stress": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Erased from the timeline. Nobody remembers them, which is sad, but also how it works"
        },
        {
            "label": "Hide under the duvet",
            "description": "Maybe it will sort itself out.",
            "success": "You stay in bed for three days. When you get up, everything is back to normal. The universe was apparently just going through a phase.",
            "failure": "You come out from under the duvet to find that you are now the dinosaur. Nobody seems to have noticed. Your nan still wants sweets.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": "-L", "health": "+S"}
        }
    ]
}
