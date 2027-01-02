# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   family_rons_postcard [family_chaos/rons_postcard.py]: let_it_go on high failure (in 3 to 8 days)
# --- End of story links ---

# The Runaway Caravan

EVENT = {
    "id": "family_runaway_caravan",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Runaway Caravan",
    "description": (
        "The family caravan holiday was going well until the caravan came "
        "off the car on a steep hill. It is now rolling down towards the "
        "seaside, gathering speed. Uncle Ron is still inside, asleep.\n\n"
        "Your mum is screaming. Your dad is saying 'well, that's not "
        "ideal'. The caravan is doing about thirty."
    ),
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["item_uncle_rons_caravan"]},
                    "success": "It's your caravan now, and you know how it goes round corners. You catch it and steer it gently into a hedge. Everyone's safe.",
                    "failure": "That's your own caravan leaving without you. You trip on the hill and roll down it faster than the caravan.",
                }
            ],
            "label": "Chase it down the hill",
            "description": "Run. Faster than you've ever run.",
            "critical_success": "You catch it, leap on the tow bar and stop it with the handbrake inches from the pier. Uncle Ron wakes up, asks if we're there yet and signs the caravan over to you out of gratitude.",
            "success": "You catch it at the bottom and steer it gently into a hedge. Everyone's safe and you're a hero.",
            "mild_success": "You catch it just as it stops on its own in a field of cows. You still take the credit.",
            "mild_failure": "You run out of breath halfway. The caravan stops at the beach, where Ron has a lovely swim.",
            "failure": "You trip on the hill and roll down it faster than the caravan.",
            "critical_failure": "You catch the caravan. The caravan doesn't stop. You go into the sea together, and only Uncle Ron floats.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "fitness": "+M", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Chased a runaway caravan into the sea. Uncle Ron slept through it",
            "critical_success_sets": {"flags": ["item_uncle_rons_caravan"]},
        },
        {
            "label": "Phone Uncle Ron",
            "description": "Wake him up. He knows where the brake is.",
            "critical_success": "Ron answers, pulls the brake, parks perfectly and makes a cup of tea. He says it's 'not his first runaway'.",
            "success": "Ron wakes up, pulls the handbrake and the caravan stops by an ice-cream van. He buys everyone a cone.",
            "mild_success": "Ron answers, but only says 'five more minutes'. The caravan stops anyway, in a hedge.",
            "mild_failure": "Ron's ringtone is so loud the caravan's windows rattle. He sleeps through it.",
            "failure": "Ron answers and starts telling you about a dream he had. It's very long.",
            "critical_failure": "Ron wakes up, panics and opens the door. He spends the afternoon in a duck pond.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Let it go",
            "description": "It's insured. Probably. Ron will be fine. Probably.",
            "critical_success": "The caravan rolls on to the beach and parks itself in the best spot. Ron wakes up on the seafront and calls it the best holiday ever.",
            "success": "The caravan stops in a car park by the sea. It's actually a better spot than the campsite.",
            "mild_success": "It stops in a farmer's field. The farmer charges you rent, but it's very peaceful.",
            "mild_failure": "It rolls into a crazy-golf course and becomes the windmill. You have to pay for a round to get it back.",
            "failure": "The caravan ends up on the ferry to France. Ron sends a postcard.",
            "critical_failure": "The caravan rolls straight into the town's carnival and gets a prize for 'best float'. It costs a fortune to get back.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "money_lost": {"mild_success": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Chase it in the car",
            "description": "Dad drives. You hang out the window with a rope.",
            "critical_success": "You lasso the tow bar in one go like a cowboy. Dad pulls up and the caravan is back on in seconds. Mum faints with relief.",
            "success": "A tense chase down the hill ends with the caravan back on the hitch. Dad says 'told you it'd be fine'.",
            "mild_success": "You get the rope on, but the caravan now tows the car. You get to the seaside anyway.",
            "mild_failure": "The rope catches a lamppost. You now own a lamppost.",
            "failure": "You fall out of the car window into a pile of seaweed.",
            "critical_failure": "The car rolls down the hill too. Now there are two of them in the duck pond, your family is in neither, and the recovery bill is yours.",
            "money_lost": {"critical_failure": -240},
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -20},
        },
    ],
}
