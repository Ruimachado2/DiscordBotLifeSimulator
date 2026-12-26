# Shedding Season
# It's spring. There is fur on every surface, and the landlord is coming.

EVENT = {
    "id": "wolf_shedding_season",
    "forms": ["werewolf"],
    "stages": ["teen", "young_adult", "adult"],
    "title": "Shedding Season",
    "description": (
        "Your winter coat is coming out in clumps. There is fur in the "
        "butter, fur in the kettle and a small fur tumbleweed rolling "
        "across the kitchen.\n\n"
        "The landlord is coming round for an inspection in an hour. He "
        "has a severe allergy to dogs. You've told him you don't have one."
    ),
    "options": [
        {
            "label": "Hoover everything, fast",
            "description": "Including yourself.",
            "critical_success": "The flat is spotless and you look sleek and glossy. The landlord says it's the cleanest flat he owns and knocks money off the rent.",
            "success": "The flat is clean. The hoover has given its life, but the flat is clean.",
            "mild_success": "You get most of it. The landlord sneezes twice but doesn't say anything.",
            "mild_failure": "The hoover clogs and explodes into a cloud of fur just as the doorbell rings.",
            "failure": "You hoover too close and the hoover takes a chunk of your tail. Ouch.",
            "critical_failure": "The landlord arrives to find you hoovering your own back, naked and furious. He leaves quietly.",
            "checks": {"health": 1, "intelligence": 1},
            "money_lost": {"mild_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
        {
            "label": "Knit the fur into a jumper",
            "description": "Waste not, want not.",
            "critical_success": "The jumper is so soft that you sell the pattern. Your 'Wolf Wool' range becomes very popular with the posh shops.",
            "success": "You make a beautiful, warm jumper. And a scarf. And some mittens.",
            "mild_success": "The jumper is lovely, but it smells a bit like a wet dog when it rains.",
            "mild_failure": "You knit a lopsided thing that might be a hat. You wear it anyway.",
            "failure": "The jumper sheds. Fur, from a jumper made of fur. You're back where you started.",
            "critical_failure": "The landlord arrives to find you sitting in a mountain of your own fur, knitting. He gives notice on the spot.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_show_rosette"]},
                    "success": "You make a beautiful jumper in best-in-show fur and pin the rosette on it. The landlord sneezes, then asks where you got it.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
        },
        {
            "label": "Say it's from a 'very big cat'",
            "description": "He's allergic to dogs. Cats might be fine.",
            "critical_success": "He loves cats. He spends the inspection asking about your 'big cat' and leaves you a tin of tuna.",
            "success": "He believes you. He sneezes, signs the form and leaves.",
            "mild_success": "He believes you, but now wants to meet the cat next time.",
            "mild_failure": "He asks where the cat is. You meow from the wardrobe. It is not convincing.",
            "failure": "He's allergic to cats too. He swells up like a balloon and you have to call an ambulance.",
            "critical_failure": "He spots a wolf-shaped hair clump on the sofa. It has a face. Somehow it has a face.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Hide on the roof until he's gone",
            "description": "He can inspect the flat. You'll inspect the guttering.",
            "critical_success": "From the roof you watch the inspection go fine. You also find twenty quid in the gutter.",
            "success": "The inspection goes smoothly without you. You come down when the coast is clear.",
            "mild_success": "It goes fine, but he notes 'unusual noises from roof'.",
            "mild_failure": "A strong gust blows a big clump of your fur onto his car. He looks up. You duck.",
            "failure": "You slip off the roof into the wheelie bin. He finds you there.",
            "critical_failure": "You slip, slide down the roof and land on his car, shedding all over it. He's allergic. He sues.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Slipped off the roof hiding from a landlord inspection. Passed it, though",
        },
    ],
}
