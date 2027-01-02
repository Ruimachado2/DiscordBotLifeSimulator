# The Smelly Roll

EVENT = {
    "id": "pet_smelly_roll",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Something Died Near the Park",
    "description": (
        "{pet} has found something in the park and rolled in it with the "
        "joy of a creature who has never known sorrow. You can smell them "
        "from the gate. A woman on a bench has moved to a different bench.\n\n"
        "{pet} bounds up and looks delighted. Hugs are being offered."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Bath time, right now",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "pet_bath_day"}]},
                    "success": "You've done bath day before. Sausage, towel, door shut. {pet} sulks in a towel but is clean.",
                    "failure": "{pet} has also done bath day before, and has a plan. You are now the wettest member of the household.",
                }
            ],
            "description": "In the garden, with a hose and courage.",
            "critical_success": "{pet} is bathed in record time, smells of lavender and sits in front of the mirror looking at themselves. The street applauds.",
            "success": "You scrub away the worst of it. {pet} sulks in a towel but is clean, and so are you, mostly.",
            "mild_success": "The smell fades from awful to merely noticeable. Everyone is willing to sit near you, at a distance.",
            "mild_failure": "{pet} escapes mid-rinse and shakes themselves dry over the washing line. Every sheet needs redoing.",
            "failure": "{pet} wins the water fight. You are now the wettest and smelliest member of the household.",
            "critical_failure": "{pet} escapes, bolts through the house, and rolls on the bed. The smell is now in every room.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"stress": "+XS", "fitness": "+XS", "happiness": "+S"},
        },
        {
            "label": "Take {pet} to the groomer",
            "description": "Professionals, at a price.",
            "critical_success": "The groomer does amazing work. {pet} comes back fluffy and with a little neck scarf. There is a stamp on your loyalty card.",
            "success": "{pet} returns shining and smelling of coconut. The groomer asks you never to bring them back, but kindly.",
            "mild_success": "The groomer does a good job, but charges extra for 'difficult cases'. It is written on the bill.",
            "mild_failure": "The groomer comes out of the back room looking pale. {pet} is clean, but the groomer needs a lie-down.",
            "failure": "The smell is too much for the groomer, who refuses the job and charges you for the attempt.",
            "critical_failure": "The groomer's shop has to close for the afternoon and you are asked to help pay for cleaning it.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Walk home on the far side of the road",
            "description": "Distance is a kind of cleaning.",
            "critical_success": "A passing dog show judge thinks the smell is a rare perfume from the countryside and gives you her card. Then the wind changes in your favour.",
            "success": "You make it home with surprisingly few comments. The windows stay open for the rest of the day.",
            "mild_success": "A few people hold their noses. One offers you a mint, as though it will help.",
            "mild_failure": "You pass the bakery and someone in a floury apron steps out to ask you to leave. You pass again later and they ask again.",
            "failure": "The bus driver refuses you both. You walk the long way, and {pet} makes six new friends on the way.",
            "critical_failure": "A local newsletter runs a story about 'the smell of Park Road'. It is, unfairly, linked to you.",
            "checks": {"social": 1},
            "effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Roll in it yourself",
            "description": "Unity in smell.",
            "critical_success": "You roll with such commitment that {pet} is moved. The two of you smell like old pals and, strangely, it feels brilliant.",
            "success": "You both smell dreadful and you are happier than you have been in weeks. {pet} has never been prouder.",
            "mild_success": "It's a bad idea, but you feel strangely light. {pet} gives you a nod of respect.",
            "mild_failure": "Your trousers will never be the same. {pet} seems both touched and confused.",
            "failure": "A neighbour sees you rolling in the grass, and nothing you say will make it look like anything else.",
            "critical_failure": "Somebody films it. By teatime the video has a thousand views. The comments are mostly about the smell.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "-S"},
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
