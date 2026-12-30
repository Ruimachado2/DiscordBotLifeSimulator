# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_food_switch [pets_and_animals/after_pet_food_switch.py]: cook_something_special on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Food Switch

EVENT = {
    "id": "pet_food_switch",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Food Switch",
    "description": (
        "The shop has stopped making {pet}'s usual food. You have bought a "
        "new brand, which is 'the same, but with more chicken'. {pet} "
        "sniffs the bowl, looks at you, and sits down in front of it to "
        "begin a quiet protest.\n\n"
        "It is a very polite protest. It is also very loud."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Mix it in slowly",
            "description": "A spoonful at a time. Tiny betrayals.",
            "critical_success": "{pet} gets used to it without noticing and starts to prefer it. They have never looked shinier.",
            "success": "The slow mix works. By the end of the week {pet} clears the bowl and asks for more.",
            "mild_success": "{pet} eats around the new bits, like a child picking out peas. Progress, of a sort.",
            "mild_failure": "{pet} notices every single new bit and lines them up neatly at the side of the bowl.",
            "failure": "{pet} refuses the whole bowl on principle and goes to look in the bin with sad eyes.",
            "critical_failure": "{pet} stages a hunger strike and then sulks in the airing cupboard. The vet is mentioned.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy the old brand online",
            "description": "From a seller with a lot of reviews.",
            "critical_success": "You find a huge bulk deal on the old food and it arrives within the day. {pet} purrs, or barks, or whatever it is they do.",
            "success": "The old food arrives. {pet} is thrilled and treats you like a hero for a full evening.",
            "mild_success": "You get the food, but it costs twice as much with delivery. {pet} doesn't care.",
            "mild_failure": "The parcel goes to a neighbour's house. {pet} watches the door in silence.",
            "failure": "The food is a copy that only looks the same. {pet} sniffs and refuses it with a look of utter disbelief.",
            "critical_failure": "The online seller vanishes with your money. {pet} eats toast and judges you.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+S"},
        },
        {
            "label": "Cook something special",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_kitchen"]},
                    "success": "Your fine kitchen produces a dinner {pet} will talk about for years. You feel like a proper parent.",
                    "failure": "In your fine kitchen you get ambitious, with something {pet} is not meant to have. You catch it just in time.",
                }
            ],
            "description": "Skip the tin. Be the chef.",
            "critical_success": "{pet} eats your chicken and rice like a king, then follows you around for the rest of the day. It's very touching.",
            "success": "The home-cooked dinner is a hit. {pet} is delighted, and you feel like a proper parent.",
            "mild_success": "{pet} likes the food, though they leave the carrots. You find them in a shoe later.",
            "mild_failure": "The kitchen is a mess and {pet} wants the tin anyway. You have both wasted an evening.",
            "failure": "You cook something with an ingredient {pet} is not meant to have. You catch it just in time.",
            "critical_failure": "You burn the chicken, set off the smoke alarm and {pet} hides under the bed for the evening.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
        },
        {
            "label": "Wait it out",
            "description": "They'll eat when they get hungry. Probably.",
            "critical_success": "{pet} holds out for a morning, then wolfs the lot and gives you a look that says 'This never happened.'",
            "success": "By dinner time, {pet} has given in. It's a victory of patience, and you feel stern but fair.",
            "mild_success": "{pet} eats half and leaves the rest as a point of principle. It's a tie.",
            "mild_failure": "{pet} waits you out with astonishing stamina. You give in with a treat on the side.",
            "failure": "{pet} sits and stares at you the whole evening. You cannot enjoy your tea.",
            "critical_failure": "{pet} cries at the bowl all night. Everyone in the house is awake, including the people next door.",
            "checks": {"stress": -1},
            "effects": {"stress": "+S", "happiness": "-XS"},
        },
    ],
}
