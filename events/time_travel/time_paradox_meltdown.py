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
        'gets a "strongly worded letter".'
    ),
    "options": [
        {
            "label": "Microwave it back to normal",
            "description": "One last spin, on full power.",
            "critical_success": "Ding! Everything snaps back into place, your nan returns to normal with a bag of sweets for you, and the microwave plays a little victory tune.",
            "success": "You put the whole timeline on full power for two minutes. Ding! The knight, the dinosaur and your young nan all pop back to where they belong. The microwave gives a satisfied sigh and goes back to doing soup, for now.",
            "mild_success": "The timeline is mostly fixed. The dinosaur and the knight are gone, but your nan stays aged nine until the weekend.",
            "mild_failure": "Nearly fixed. Everything goes back except the knight, who now lives in your shed and calls you 'my liege'.",
            "failure": "Full power was too much. Everything is fixed, except your house is now located in the year 3000 and the neighbours are polite robots who keep trying to recycle you.",
            "critical_failure": "Everything is fixed, except your house has been sent to 1066. You now appear in the Bayeux Tapestry, holding a microwave.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+M", "health": "+S"},
        },
        {
            "label": "Charm the Temporal official",
            "description": "Offer biscuits and a sob story.",
            "critical_success": "The official loves your custard creams so much she makes you an Honorary Temporal Tidiness Inspector, with a badge and a biscuit allowance.",
            "success": 'The official is moved by your story and your custard creams. She signs a form declaring the paradox "basically fine" and leaves you a free annual time-travel pass.',
            "mild_success": "The official signs off the paradox, but takes the whole packet of custard creams as 'evidence'.",
            "mild_failure": "The official accepts the biscuits but not the sob story. The paradox stays 'under review'. Your nan is still nine.",
            "failure": "The official doesn't eat biscuits. Biscuits haven't been invented in her time zone yet. She fines you for introducing illegal snacks to the timeline and confiscates your kettle.",
            "critical_failure": "The official arrests you for smuggling biscuits across time zones. You spend the night in time jail with the knight, who snores in Latin.",
            "checks": {"social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "stress": "-M"},
        },
        {
            "label": "Embrace the chaos",
            "description": "Open a dinosaur-and-knight theme park.",
            "critical_success": "Paradox Park is a global sensation. The dinosaur gets a TV show, the knight is knighted again, and you're richer than anyone in history.",
            "success": '"Paradox Park" is an instant hit. Kids ride the dinosaur, the knight gives jousting lessons, and young nan runs the sweet stall. You become extremely rich and only slightly worried.',
            "mild_success": "Paradox Park turns a profit, but most of it goes on dinosaur food and the knight's demands for payment in gold.",
            "mild_failure": "The dinosaur steps on your foot at the grand opening. The park closes for repairs, to the park and to you.",
            "failure": "The dinosaur eats the ticket booth on the first day, the knight challenges a bus to a duel, and young nan sells all the sweets to herself. The park closes after one hour.",
            "critical_failure": "The dinosaur sits on you and the knight jousts you off a roof. You wake up in hospital wearing a sash that says 'Paradox Survivor'.",
            "checks": {"social": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "happiness": "+M", "stress": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Erased from the timeline. Nobody remembers them, which is sad, but also how it works",
        },
        {
            "label": "Hide under the duvet",
            "description": "Maybe it will sort itself out.",
            "critical_success": "You wake refreshed, everything is back to normal, and there's a thank-you note from the universe on your pillow.",
            "success": "You stay in bed for three days. When you get up, everything is back to normal. The universe was apparently just going through a phase.",
            "mild_success": "Everything goes back to normal after a week, except the dinosaur, which has stayed on at the corner shop and now works there.",
            "mild_failure": "You come out to find the knight has moved into your spare room and polishes armour on your sofa every evening.",
            "failure": "You come out from under the duvet to find that you are now the dinosaur. Nobody seems to have noticed. Your nan still wants sweets.",
            "critical_failure": "You come out from the duvet to find you are now the knight, and the dinosaur wants a joust. Your nan is selling tickets.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": "-L", "health": "+S"},
        },
        {
            "label": "Ask Sir Reginald to take charge",
            "description": "Your old lodger knows a thing or two about being in the wrong century.",
            "conditions": {
                "happened": [
                    {
                        "event": "time_victorian_lodger",
                        "option": "rent_him_the_spare_room",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Sir Reginald lectures the knight, the dinosaur and young nan on manners until all three go home out of sheer embarrassment. The official gives him a job.",
            "success": "He fills in the forms in beautiful old handwriting. The Department of Temporal Tidiness is so impressed it closes the case.",
            "mild_success": "He sorts out the knight and then stops for kippers.",
            "mild_failure": "He challenges the official to a duel. She has a time gun.",
            "failure": "He declares that the dinosaur is now part of the Empire.",
            "critical_failure": "He makes it much worse, very politely. There are now three of him.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+L"},
        },
    ],
}
