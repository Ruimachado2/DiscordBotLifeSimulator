# The partner meets the ghost, or the robot.

EVENT = {
    "id": "reaction_partner_shimmers_and_clanks",
    "title": "{partner} Has Noticed",
    "reaction": "form",
    "followup_only": True,
    "conditions": {"partner": ["dating", "married"], "form": ["ghost", "robot"]},
    "description": "{partner} has put down the shopping and looked you up and down. It took a while. They've walked round you once.\n\n'Right,' they say. 'Right. Is there a leaflet?'",
    "options": [
        {
            "label": "Explain it from the beginning",
            "description": "It's quite a story.",
            "critical_success": "{partner} laughs until they have to hold on to the table. 'Only you,' they say, very fondly.",
            "success": "{partner} listens to the whole thing and then says, 'Well, you're still doing the bins.'",
            "mild_success": "{partner} follows most of it and says they'll read up on it.",
            "mild_failure": "{partner} needs a lie-down, and takes the good pillow.",
            "failure": "You go on too long. {partner} says it's fine in the voice that means it isn't.",
            "critical_failure": "You leave out the important part. {partner} finds it out from the postman.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Show them the good side of it",
            "description": "There must be one.",
            "critical_success": "You have the best evening in ages. {partner} says they never could have married someone dull, and they didn't mean to say 'married', and there's a very nice silence.",
            "success": "{partner} makes you do it again, and then calls their mother.",
            "mild_success": "{partner} smiles in spite of themselves.",
            "mild_failure": "'Very clever,' says {partner}. It goes no further.",
            "failure": "{partner} isn't ready to find any of this funny.",
            "critical_failure": "You show off, and the light fitting comes down.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"partner": "married"},
                    "critical_success": "You have the best evening in ages. {partner} says they're glad they didn't marry someone dull.",
                }
            ],
        },
        {
            "label": "Just ask for a hug",
            "description": "It's been a long day.",
            "critical_success": "{partner} holds on, or tries to, and won't let go. Nothing else seems to matter much.",
            "success": "It isn't like it used to be. It's still the best part of the day.",
            "mild_success": "It takes some working out, but you get there.",
            "mild_failure": "It's more of a pat.",
            "failure": "There's a gap where the hug ought to be, and you both notice.",
            "critical_failure": "It goes badly wrong at the elbows.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
