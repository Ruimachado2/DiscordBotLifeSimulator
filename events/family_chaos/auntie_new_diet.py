# Auntie's New Diet

EVENT = {
    "id": "family_auntie_new_diet",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Auntie's New Diet",
    "description": (
        "Auntie Brenda has joined a diet that allows only foods that are "
        "'white or beige, but not both on the same day'. It is Tuesday.\n\n"
        "She has come to dinner and brought her own plate, her own scales "
        "and a small notebook. She is looking at your plate with a "
        "narrowed eye."
    ),
    "options": [
        {
            "label": "Support Auntie wholeheartedly",
            "description": "Eat only beige alongside her.",
            "critical_success": "Brenda is so moved by your support that she tells the whole family you are the sensible one. She brings you a jar of homemade beige chutney.",
            "success": "You nibble toast and rice with Brenda. She feels understood and you only feel slightly peckish.",
            "mild_success": "Brenda is touched by the gesture, but you are starving by nine.",
            "mild_failure": "You mix up the colours and eat a cream cracker with a yellow cheese. Brenda gasps.",
            "failure": "You faint mildly at the table and have to be fanned with a beige napkin.",
            "critical_failure": "You eat so much beige that you get a stomach ache and can't leave the toilet for an hour. Brenda writes it up in her notebook.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Cook her a diet-friendly feast",
            "description": "Weaponised creativity.",
            "critical_success": "Your beige banquet of potato, parsnip and cream sauce wins Brenda's heart. She asks for the recipes and puts them in her notebook with stars.",
            "success": "The feast is surprisingly good, and Brenda eats the lot. Her diet allows it, just.",
            "mild_success": "The food is edible and beige. Brenda says it is not bad, which is high praise.",
            "mild_failure": "There is a stray pea in the mash. Brenda finds it and holds it up in silence.",
            "failure": "You accidentally use yellow butter and Brenda lectures you about the spectrum for an hour.",
            "critical_failure": "Brenda declares the food 'too exciting' and leaves, taking the notebook. Your gravy is left to cool.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Hide the cake",
            "description": "It is for your own safety, and hers.",
            "critical_success": "You hide the cake so well that even you cannot find it. You discover it again at midnight and have a happy, private slice.",
            "success": "Brenda never finds the cake and you enjoy it after she leaves. A small and quiet victory.",
            "mild_success": "The cake is hidden but Brenda sniffs it out. She gives a small, sad look and moves on.",
            "mild_failure": "You hide the cake in the oven and nearly bake it. It's slightly warm but edible.",
            "failure": "Brenda finds the cake in the bread bin and says nothing, with a face like a closed door.",
            "critical_failure": "Brenda opens the cupboard, finds the cake and falls off her diet in one big, dramatic mouthful. She blames you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Take her for a walk instead",
            "description": "Nothing in a walk is beige.",
            "critical_success": "Brenda finds the walk so pleasant that she forgets all about food and tells you stories about her youth. You are both glowing by the end.",
            "success": "A good stomp round the park clears her head. She goes home with a spring in her step and a bag of conkers.",
            "mild_success": "The walk is fine, though Brenda spends it describing every sandwich she misses.",
            "mild_failure": "It starts to rain and Brenda has no coat. The walk ends at a cafe with beige cakes.",
            "failure": "Brenda tires after five minutes and you push her home in a shopping trolley.",
            "critical_failure": "Brenda smells a bakery and runs straight in. She buys everything that is not beige.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
    ],
}
