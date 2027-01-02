# The Bin Night Rota

EVENT = {
    "id": "rel_bin_night_rota",
    "conditions": {"partner": ["dating", "married"], "living": ["shared", "own_place"]},
    "title": "The Bin Night Rota",
    "description": (
        "It is Tuesday, and the bins have not gone out. According to the rota "
        "{partner} stuck on the fridge, it is your turn. According to you, "
        "it's the other way round, and you have a counter-rota to prove it.\n\n"
        "The lorry is coming. Both of you are standing in the hall, not "
        "moving, holding a bag each."
    ),
    "options": [
        {
            "label": "Take the bins out without a word",
            "description": "A silent act of grace.",
            "critical_success": "You haul out all four bins in the rain with a smile. {partner} watches from the window, and in the morning there is toast and a note that says 'thank you, hero'.",
            "success": "The bins go out and nobody argues. {partner} says it is the nicest thing you've done all week, and means it.",
            "mild_success": "You drag the bins out and spill a little. {partner} says nothing about the trail of rubbish, which is the kindest thing of all.",
            "mild_failure": "You take out the wrong bins and the recycling goes in with the rubbish. {partner} puts a hand over their eyes.",
            "failure": "You put the bins out on the wrong day, a week early, and a fox has a party. {partner} cleans up without a word, and makes sure you notice.",
            "critical_failure": "You take out the bins and lock yourself out. It's raining. {partner} watches you from the window for a full minute before opening it.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Race to the bins",
            "description": "First to the kerb wins. Loser makes tea.",
            "critical_success": "You and {partner} sprint down the path, laughing like children. You tie, shake hands and make tea together at midnight.",
            "success": "You only just win and {partner} makes a great show of being a bad loser. The tea is excellent.",
            "mild_success": "You only just lose. {partner} makes you tea in a proud, winning silence.",
            "mild_failure": "Someone trips on the doormat and the bin bag bursts. You both lose, and the tea goes cold.",
            "failure": "You collide on the path and the bags go everywhere. Your neighbour watches with a bowl of cereal.",
            "critical_failure": "You both slip on a banana skin from the burst bag and end up in a heap around the bin. The lorry drives past and the driver waves.",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "You only just win. {neighbour}, who has been timing these, announces a new street record.",
                    "mild_failure": "You collide on the path and {neighbour} awards the round to {partner}.",
                    "failure": "The bags go everywhere. {neighbour} identifies several items aloud.",
                }
            ],
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": "-XS", "social": "-S"},
        },
        {
            "label": "Present your counter-rota",
            "description": "You've been waiting for this moment.",
            "critical_success": "Your counter-rota is so well argued that {partner} concedes with respect and a laminated copy. You both agree to start again with a fair chart.",
            "success": "{partner} reads your chart and has to admit it is fair. You split the bins down the middle and swap stickers.",
            "mild_success": "{partner} admits it's a draw. You each take half the bins and no one mentions the rota again.",
            "mild_failure": "{partner} finds an error in your chart and holds it up like a verdict. The bins stay in the hall for another day.",
            "failure": "{partner} produces a third rota, signed and dated. Yours is invalid. You take the bins out as well.",
            "critical_failure": "{partner} laughs, reads the date on your chart and tells you it is from two years ago. The lorry is long gone.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Leave the bins for the foxes",
            "description": "Nature will take its course.",
            "critical_success": "The foxes tidy up so neatly that the street thinks you've had a clear-out. {partner} laughs, shrugs and orders a takeaway.",
            "success": "A fox takes one bag and leaves the rest. {partner} calls it 'an acceptable loss' and goes back to the telly.",
            "mild_success": "The bins stay in the hall and the lorry goes without them. You both have a smaller, quieter dispute about the smell.",
            "mild_failure": "The foxes scatter the rubbish across the lawn by dawn. {partner} stares at it and then at you.",
            "failure": "The foxes pull the bags apart and the neighbour leaves a pointed note. {partner} signs it with your name.",
            "critical_failure": "The foxes leave a trail of rubbish to your front door and a gull moves into the porch. The council writes to you both.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "standing": {"critical_failure": {"council": "-1"}, "failure": {"neighbours": "-1"}},
        },
    ],
}
