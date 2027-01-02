# The partner meets the new (undead, hairy or rotting) you.

EVENT = {
    "id": "reaction_partner_new_form",
    "reaction": "form",
    "followup_only": True,
    "conditions": {"partner": ["dating", "married"], "form": ["werewolf", "vampire", "zombie"]},
    "title": "{partner} Meets the New You",
    "description": (
        "You've changed. Not 'started going to the gym' changed: properly changed.\n\n"
        "{partner} has made a list of questions. It's two pages long and the first "
        "one is underlined three times: 'IS IT CATCHING?'"
    ),
    "options": [
        {
            "label": "Answer every question honestly",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "reaction_partner_sees_mutation", "within_days": 30}]
                    },
                    "success": "'We did the mutation,' says {partner}. 'We can do this.' By midnight there's a new rota on the fridge.",
                    "failure": "'First the other thing and now this,' says {partner}, and moves the garlic.",
                }
            ],
            "description": "Even the one about the bite marks.",
            "critical_success": "You go through the whole list. By question forty {partner} is laughing, and by the end they say they'd love you if you were a teapot. You might remind them of that one day.",
            "success": "It's a long night, but {partner} gets it. They tape a new rota to the fridge with your new needs on it.",
            "mild_success": "{partner} accepts most of it. They're sleeping with the light on, but they're staying.",
            "mild_failure": "Question twelve goes badly. {partner} needs 'some space', which turns out to mean the spare room.",
            "failure": "Your honest answers are a bit too honest. {partner} moves the garlic, the silver and the shovel closer to the bed.",
            "critical_failure": "You demonstrate an answer. It does not go well. The neighbours call the police about the screaming.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20, "happiness": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Plan a romantic evening, monster-style",
            "text_variants": [
                {
                    "conditions": {"partner": "married"},
                    "success": "'For better or worse,' says {partner}, looking at your teeth. 'I didn't check the details.' It's a lovely evening.",
                    "failure": "{partner} says the vows covered sickness and health, not howling into the soup.",
                }
            ],
            "description": "Moonlight, a raw steak, candles you don't need.",
            "critical_success": "It's the most romantic night you've ever had. {partner} says being with a monster is 'surprisingly exciting'. You blush, if you still can.",
            "success": "The evening is odd but lovely. {partner} admits the new you has a certain something.",
            "mild_success": "Dinner is a bit raw for {partner}, but the moonlit walk makes up for it.",
            "mild_failure": "You get carried away with the monster theme. {partner} didn't want to eat in a graveyard.",
            "failure": "Your new body ruins it: you howl, or you hiss, or something drops off into the soup.",
            "critical_failure": "The candles set fire to your new fur, or cloak, or loose skin. The fire brigade are lovely about it.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+L", "money": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Give them time",
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "{pet} gets used to the new you first. {partner} watches the two of you on the sofa and comes round.",
                    "failure": "{pet} has moved in with {partner}'s side of the argument and growls when you pass.",
                }
            ],
            "description": "They'll come round. Or they won't.",
            "critical_success": "After a few quiet days, {partner} comes to you with a cup of tea (and something for you to drink too). 'I'm ready,' they say. They are.",
            "success": "You give them space and they come round, slowly, on their own terms.",
            "mild_success": "Things are calm but careful. You talk about the weather a lot.",
            "mild_failure": "The time apart makes it worse. You both lie awake wondering.",
            "failure": "{partner} spends the time reading forums about monster partners. Most of them say 'run'.",
            "critical_failure": "{partner} uses the time to book a priest, a vet and a man with a wooden stake, 'just to talk'.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15, "happiness": "-S"},
        },
    ],
}
