# Crazy Golf at the Windmill

EVENT = {
    "id": "sport_crazy_golf_windmill",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Windmill on Hole Eighteen",
    "description": (
        "The seafront crazy golf is at the last hole. You are one stroke behind a ten-year-old who has been looking smug since hole four.\n\n"
        "The windmill on the eighteenth has been broken for years and goes round whenever it likes. A small crowd has gathered."
    ),
    "options": [
        {
            "label": "Time the windmill perfectly",
            "description": "Watch the sails. Wait. Strike.",
            "critical_success": "The ball slips between the sails, rolls through the windmill and drops into the cup. You win, and the ten-year-old shakes your hand.",
            "success": "A perfect shot. You draw level and then win in the play-off.",
            "mild_success": "The ball clips a sail but still gets there. A narrow win, or a respectable draw.",
            "mild_failure": "The sail hits the ball back to your feet. You try again, a bit shaken.",
            "failure": "The ball rolls through, comes out the other side and into the pond.",
            "critical_failure": "The sail launches the ball over the fence and into a passing ice-cream van. The driver lets you keep the ball but not the ice cream.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hit it as hard as you can",
            "description": "Windmills can be bullied.",
            "critical_success": "The ball goes through the windmill, hits the back and bounces in. You are the Crazy Golf King of the seafront.",
            "success": "A mighty shot that works against all the odds. The crowd cheers.",
            "mild_success": "It goes in off the wall, with a wobble. A lucky draw.",
            "mild_failure": "The ball hits the windmill and flies back at your knee.",
            "failure": "The ball bounces off the windmill, over the fence and into the beach hut owner's flowerbed.",
            "critical_failure": "The ball goes through the windmill's front, cracks the old paint and the whole sail falls off. You are asked to leave.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
        {
            "label": "Talk the child into a draw",
            "description": "Diplomacy. Possibly bribery.",
            "critical_success": "The child agrees to a draw and tells everyone you were the better sportsman. You share a lolly.",
            "success": "A draw is agreed. You both walk off feeling like champions.",
            "mild_success": "The child agrees if you buy a choc ice. Worth it.",
            "mild_failure": "The child asks for two choc ices. You pay up.",
            "failure": "The child laughs at you in front of the crowd. Their dad laughs too.",
            "critical_failure": "The child records you offering a bribe and shows their teacher. Somehow it gets back to you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S", "money": "-XS"},
        },
        {
            "label": "Concede gracefully",
            "description": "Some wins are not worth the effort.",
            "critical_success": "The crowd gives you a standing ovation. The child cries and gives you a sticker.",
            "success": "You shake hands. The sea air tastes lovely.",
            "mild_success": "You lose, but the chips afterwards are excellent.",
            "mild_failure": "You lose, and the child asks if you want to practise.",
            "failure": "You lose to a ten-year-old and the whole beach knows by teatime.",
            "critical_failure": "You lose and the child does a victory dance on the green. A seagull steals your chips.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
