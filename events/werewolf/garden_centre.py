# Moonrise at the Garden Centre

EVENT = {
    "id": "wolf_garden_centre",
    "forms": ["werewolf"],
    "no_vote": True,
    "weight": 2,
    "title": "Moonrise at the Garden Centre",
    "description": (
        "You lost track of the date. It's a full moon, and you are in a "
        "garden centre, between the gnomes and the water features, "
        "already very hairy.\n\n"
        "A pensioner with a trolley of begonias is staring at you. Nobody "
        "gets a vote. The wolf decides."
    ),
    "options": [
        {
            "label": "Pretend to be a garden statue",
            "description": "Very, very still.",
            "critical_success": "A stately home buys you for £200 and installs you by the fountain. You escape at dawn with the money and a lovely new bow tie.",
            "success": "A customer buys you for the price of a large ornamental wolf. You escape from their patio at dawn with £90 in your fur.",
            "mild_success": "Someone buys you, but at a heavy discount for 'a slight smell'. You escape from their patio with £20 and a bruised ego.",
            "mild_failure": "A member of staff sticks a 'REDUCED' label on you. You hold still until closing time, then slink out deeply insulted.",
            "failure": "A child tries to climb you. You sneeze. The garden centre is evacuated.",
            "critical_failure": "A child climbs you, a dog barks and you leap onto the café roof. The police arrive. The news describes you as 'a large and hairy gnome'.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wolf_dog_show"}]},
                    "success": "You hold a flawless show stance. A customer who saw you at the county show buys you on the spot, and you slip off their patio at dawn with £90 in your fur.",
                    "failure": "A child recognises you from the county dog show and tries to give you a rosette. You sneeze. Evacuation.",
                }
            ],
            "checks": {"stress": -1, "health": 1},
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Dig up the display beds",
            "description": "The soil smells amazing.",
            "critical_success": "You dig up a chest of Roman coins. The garden centre gives you a reward, an annual pass and a trowel with your name on it.",
            "success": "You dig up a buried time capsule from 1974. The local news is thrilled. Nobody notices you're a wolf.",
            "mild_success": "You dig up a time capsule, but it's from last year and contains only a disappointing biscuit.",
            "mild_failure": "You dig up three rose bushes and replant them upside down. The bill is small, but it's addressed to 'the hairy one'.",
            "failure": "You dig up every tulip bulb in the place. The bill arrives the next day, addressed to 'the dog'.",
            "deadly": "Dug through the garden centre's main cable while standing in the koi pond",
            "critical_failure": "You dig straight through the water main, then the power cable underneath, while standing in the koi pond. There's a big flash. The koi are unharmed and unmoved.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Help the pensioner with her begonias",
            "conduct": "kind",
            "description": "A good wolf is a helpful wolf.",
            "critical_success": "The pensioner is so delighted you're invited to Sunday lunch, the bridge club and the reading of the will. You're mentioned twice.",
            "success": "She is delighted. She gives you a scratch behind the ears and invites you to her bridge club.",
            "mild_success": "You carry the begonias to the car, but eat one on the way. The pensioner pats your head and gives you a very firm look.",
            "mild_failure": "You try to help but knock the trolley over. The pensioner tuts, picks up the pots and calls you 'a very clumsy doggy'.",
            "failure": "She hits you with a begonia and calls you 'a very naughty doggy'. She's not wrong.",
            "critical_failure": "The pensioner mistakes your help for an attack and sprays you with the plant mister, then with a fire extinguisher. You flee into the gnomes.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Howl at the water feature",
            "description": "Your reflection is challenging you.",
            "critical_success": "You stare down your reflection so hard it blinks first. The koi applaud. You leave feeling like the ruler of the garden centre.",
            "success": "You win the staring contest with your reflection. You feel magnificent.",
            "mild_success": "You win the staring contest, but the water feature switches on mid-stare and you get a fountain in the face.",
            "mild_failure": "You blink first. Your reflection looks smug. You slink off past the gnomes, damp and humbled.",
            "failure": "You fall into the koi pond. The koi are not impressed. Neither are the staff.",
            "critical_failure": "You challenge the reflection, then attack it, then fall into the pond, then the fountain, then the aquarium section. The staff use a fishing net.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -20, "happiness": "-S"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
    ],
}
