# The Pet Birthday Party

EVENT = {
    "id": "pet_birthday_party",
    "conditions": {"pets": {"min": 1}},
    "title": "The Pet Birthday Party",
    "description": (
        "It is {pet}'s birthday, or near enough: you picked a date years ago and kept it. "
        "A friend has insisted you throw a proper party, with a cake, hats and other animals.\n\n"
        "{pet} has no idea what is going on, but is alert and suspicious."
    ),
    "options": [
        {
            "label": "Throw a full party",
            "description": "Balloons, hats, the lot.",
            "critical_success": "The party is a triumph. {pet} wears a tiny hat for a whole minute, and the photos go round the whole street.",
            "success": "Guests arrive with treats and toys. {pet} is the centre of attention, and loves it.",
            "mild_success": "The party is fine. The cake is eaten mostly by the guests, and {pet} gets the napkin.",
            "mild_failure": "A guest's dog eats the entire cake. {pet} looks on in silent horror.",
            "failure": "The hats go wrong and the balloons pop. {pet} spends the party under a bed.",
            "critical_failure": "The balloons pop all at once. {pet} flees into the garden and takes four hours to find.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+L", "money": "-M"},
        },
        {
            "label": "Quiet cuddle and a treat",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["offered_a_pet"],
                    },
                    "success": "A special treat and a very long cuddle. You hold on a bit tighter than usual, after the business at the altar.",
                    "mild_success": "A nice quiet cuddle, though {pet} keeps glancing at the woods.",
                    "failure": "{pet} eyes the treat, then you, as if word has got round about the altar.",
                },
            ],
            "description": "Keep it small.",
            "critical_success": "{pet} climbs into your lap and stays there all evening. It is the best birthday either of you can remember.",
            "success": "A special treat and a long cuddle. {pet} looks like it has understood everything.",
            "mild_success": "{pet} eats the treat and is mostly happy. You sing quietly.",
            "mild_failure": "{pet} wants to go out instead. The treat is saved for later.",
            "failure": "You forget the treat and have to improvise with a slice of ham. {pet} is quite fine.",
            "critical_failure": "You give {pet} the wrong treat and spend the evening on the phone to a helpline.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Bake a pet-safe cake",
            "description": "Ambitious baking.",
            "critical_success": "The cake is a wonder: it rises, holds its shape and {pet} eats the lot. You are inundated with requests for the recipe.",
            "success": "The cake works nicely. {pet} licks the plate and you eat a slice yourself, bravely.",
            "mild_success": "The cake is a little flat but {pet} is not a critic.",
            "mild_failure": "The cake sinks in the middle. {pet} eats it anyway.",
            "failure": "The cake is a brick. {pet} sniffs it and walks off.",
            "critical_failure": "The cake sets fire in the oven. The smoke alarm sings the whole of 'Happy Birthday' in its own way.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
        },
        {
            "label": "Pretend you forgot",
            "conduct": "shifty",
            "description": "Cheap, quick, cowardly.",
            "critical_success": "{pet} does not notice or care. You treat yourself to a nice evening in.",
            "success": "{pet} gets its usual dinner and is perfectly fine. Your friend never asks.",
            "mild_success": "{pet} gives you a slightly pointed look, but nothing more.",
            "mild_failure": "Your friend turns up with a cake anyway. You have to pretend it was a surprise.",
            "failure": "{pet} knocks a mug off the table at midnight. It could be a coincidence.",
            "critical_failure": "Your friend posts the real date online. The whole street knows you forgot.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "-S"},
        },
    ],
}
