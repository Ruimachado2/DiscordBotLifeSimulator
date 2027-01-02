# The partner notices yesterday's new mutation.

EVENT = {
    "id": "reaction_partner_sees_mutation",
    "reaction": "mutation",
    "followup_only": True,
    "conditions": {"partner": ["dating", "married"]},
    "title": "{partner} Has Noticed",
    "description": (
        "{partner} comes into the kitchen, sees you, and drops a full mug of tea.\n\n"
        "'When,' they say, very slowly, 'did that happen?'\n\n"
        "You'd hoped to bring it up gently. Possibly never."
    ),
    "options": [
        {
            "label": "Show it off",
            "description": "It's not a fault, it's a special extra.",
            "critical_success": "{partner} is fascinated. By lunchtime they've named it, by teatime they're telling their friends, and by bedtime they say it's the most interesting thing about you. You decide to take that as a compliment.",
            "success": "{partner} stares, then laughs, then asks if they can touch it. They can. It's weird, but it's your weird now, together.",
            "mild_success": "{partner} is coming round to it. They still flinch a little when it twitches.",
            "mild_failure": "{partner} says 'that's lovely' in the voice people use for bad haircuts.",
            "failure": "{partner} goes very quiet and spends the evening on the phone to their mum, whispering.",
            "critical_failure": "{partner} screams, you panic, it does something on its own, and you both end up hiding behind the sofa from your own body.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "reaction_partner_sees_mutation", "within_days": 30}]
                    },
                    "success": "'Another one?' says {partner}, and puts the kettle on. It's weird, but by now it's your sort of weird.",
                    "failure": "'Another one,' says {partner} quietly, and spends the evening on the phone to their mum.",
                }
            ],
        },
        {
            "label": "Hide it under a big jumper",
            "description": "What mutation? This is just a very lumpy jumper.",
            "critical_success": "The jumper works perfectly. {partner} decides they must have imagined it, and buys you another jumper as a present.",
            "success": "{partner} squints at the jumper but lets it go. For now.",
            "mild_success": "The jumper hides it, mostly. You have to keep your back to the wall all evening.",
            "mild_failure": "The jumper moves on its own. {partner} pretends not to notice. You both know.",
            "failure": "It bursts out of the jumper at dinner. The jumper is ruined and so is the lasagne.",
            "critical_failure": "You overheat in the jumper and faint. {partner} undresses you to cool you down and finds out everything at once.",
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Book a couples' science appointment",
            "description": "Face it together. With a lab coat.",
            "critical_success": "The scientist says it's 'the healthiest mutation they've ever seen' and gives you a sticker each. {partner} holds your hand the whole way home.",
            "success": "The tests are boring and the results are fine. Doing it together brings you closer.",
            "mild_success": "The scientist doesn't know what it is either, but {partner} was there, and that helps.",
            "mild_failure": "The waiting room is full of other mutants. A man with gills flirts with {partner}.",
            "failure": "The scientist mostly wants to know if they can keep a sample. {partner} wants to know why you said yes.",
            "critical_failure": "The scientist takes one look and calls the newspapers. {partner} is in the photo, mid-sneeze.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+S", "money": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
