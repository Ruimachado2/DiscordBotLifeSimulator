# The Multi-Storey Challenge

EVENT = {
    "id": "rebel_car_park_skate",
    "stages": ["teen", "young_adult"],
    "title": "The Multi-Storey Challenge",
    "description": (
        "The local skaters have a legend: a kid called Spud once skated from "
        "the top floor of the multi-storey car park to the bottom without "
        "stopping. Nobody has seen Spud since. Some say he's still going.\n\n"
        "Tonight the car park is empty. The ramps are long. Your board is "
        "very slightly held together with tape."
    ),
    "options": [
        {
            "label": "Go from the very top",
            "description": "All seven floors. For Spud.",
            "critical_success": "You fly down all seven floors, through the barrier and into legend. Spud himself emerges from the shadows to shake your hand.",
            "success": "Seven floors without stopping. The skaters will be talking about you for years.",
            "mild_success": "You make it to floor two before bailing into a recycling bin. Still a record for a beginner.",
            "mild_failure": "You stop on floor five to pay for parking out of sheer habit.",
            "failure": "You hit the speed bump on floor four and go one way while your board goes another.",
            "critical_failure": "You miss the turn on the top floor completely. The view, briefly, is incredible.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"social": "+L", "happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Skateboarded off the top of the multi-storey",
        },
        {
            "label": "Do one floor, carefully",
            "description": "Floor one to the ground. Baby steps.",
            "critical_success": "Your one floor is so smooth and stylish that the older skaters ask you to teach them.",
            "success": "A neat little run. Nobody is amazed, but nobody laughs either.",
            "mild_success": "You wobble the whole way down, but you're still on the board at the end.",
            "mild_failure": "An old man with a walking frame overtakes you.",
            "failure": "You fall off at walking pace and scrape both knees in front of everyone.",
            "critical_failure": "You somehow go up a floor instead of down. Nobody can explain it, least of all you.",
            "checks": {"fitness": 1},
            "difficulty": "easy",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Film it instead",
            "description": "Someone else can be the legend. You'll be the director.",
            "critical_success": "Your footage of the others is gorgeous. It's shown at a film festival in a tent.",
            "success": "A cool video that gets plenty of views. The skaters call you 'the eye'.",
            "mild_success": "The video is decent, though you filmed the first half sideways.",
            "mild_failure": "You had the lens cap on. Three people risked their lives for nothing.",
            "failure": "The car park attendant confiscates your phone and makes you watch his own skate videos from 1989.",
            "critical_failure": "You step backwards for the perfect shot and into a lift, which takes you to the roof and locks for the night.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell them it's a terrible idea",
            "description": "Be the sensible one. Somebody has to.",
            "critical_success": "Everyone listens, you all go for chips instead, and it's the best night of the summer.",
            "success": "They grumble but agree. You go to the park and do kickflips on grass.",
            "mild_success": "Half of them listen. The other half do it anyway, slowly, and they're fine.",
            "mild_failure": "They call you 'Nan' for the rest of the night.",
            "failure": "They do it anyway and you have to explain to three sets of parents what happened.",
            "critical_failure": "You're so sensible that the skaters vote you out of the group and give your board to a pigeon.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
