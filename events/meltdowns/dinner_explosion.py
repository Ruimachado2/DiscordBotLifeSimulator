# A meltdown at a family dinner.

EVENT = {
    "id": "meltdown_dinner_explosion",
    "title": "The Gravy Incident",
    "description": (
        "MELTDOWN. It's a big family dinner. Somebody has asked, for the third time, "
        "when you're going to 'sort your life out'. Somebody else has taken the last "
        "roast potato, which you were clearly about to take.\n\n"
        "You are holding the gravy boat. Your knuckles are white."
    ),
    "meltdown": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Say everything you've been holding in",
            "description": "Years of it. All of it.",
            "critical_success": "You say it all, calmly and kindly, and to everyone's surprise they listen. There are tears, hugs and a second pudding. Things are better.",
            "success": "You say your piece. There's a long silence, then your aunt says 'well, fair enough'. You feel ten years younger.",
            "mild_success": "You get most of it out before your uncle starts talking about cars again. It still helps.",
            "mild_failure": "You start strong, then lose your thread and end up shouting about potatoes specifically.",
            "failure": "Everyone shouts at once. Three people leave the table. The dog eats the beef.",
            "critical_failure": "The family splits into two sides. They are still not speaking. The gravy is on the ceiling.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-XL", "social": "+S"},
            "failure_effects": {"social": "-L", "stress": "+M"},
        },
        {
            "label": "Pour the gravy over your own head",
            "description": "Nobody will expect it.",
            "critical_success": "You calmly pour the gravy over your head. The table goes silent, then explodes with laughter. Somehow it's the best family dinner in years.",
            "success": "Gravy on your head. Total silence. Then your gran starts laughing and can't stop. The tension is gone.",
            "mild_success": "It's a shock, but it works: nobody asks you about your life ever again. You smell of gravy for a day.",
            "mild_failure": "The gravy is hotter than you thought. You run to the sink, yelping. Dinner continues without you.",
            "failure": "Nobody laughs. Your mum quietly hands you a tea towel. It's the saddest thing that's ever happened.",
            "critical_failure": "The gravy is boiling. You spend the evening in A&E with a slight burn and a very bad smell.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"health": "-S", "social": "-M"},
        },
        {
            "label": "Leave and go for chips",
            "key": "leave_and_eat_chips_in_the_car",
            "description": "Your coat. Your chips. Your peace.",
            "critical_success": "You march to the best chip shop in the county and eat on a wall, watching the sunset. The family texts later to say sorry.",
            "success": "A quiet bag of chips on a bench does wonders. You go back for pudding much calmer.",
            "mild_success": "The chips are great, though the seagulls are watching you like a hawk. Several hawks.",
            "mild_failure": "The chip shop is shut. You sit on the kerb eating a pack of mints. It's not the same.",
            "failure": "A seagull swoops down and takes your chips. You sit there with nothing, crying a bit.",
            "critical_failure": "You drop your chips in a puddle and then it starts to pour. The family watches from the window.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "health": "-XS"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Challenge them to a board game",
            "description": "Settle this properly. With Monopoly.",
            "critical_success": "You destroy everyone at Monopoly, own every hotel and give a gracious winner's speech. The family has never respected you more.",
            "success": "You win the board game and all the anger goes into the dice. Everyone ends up laughing.",
            "mild_success": "You come second, but you bankrupted your uncle on the way, which is what really mattered.",
            "mild_failure": "The game goes on for five hours. Nobody wins. Everyone is more stressed than before.",
            "failure": "The board game turns into a bigger argument than the one about your life. The board gets flipped.",
            "critical_failure": "The board flips, the gravy spills and a hotel is never found again. Christmas is cancelled.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "social": "+M"},
            "failure_effects": {"stress": "+M", "social": "-M"},
        },
        {
            "label": "Ring {friend} from the loo",
            "description": "Whisper. They'll understand.",
            "critical_success": "{friend} turns up with pudding, pretends it's your birthday and the whole row is forgotten.",
            "success": "{friend} talks you down and you go back out calm enough to pass the gravy.",
            "mild_success": "{friend} says 'breathe' a lot. It helps, a bit.",
            "mild_failure": "{friend} is at work and whispers back that they can't talk.",
            "failure": "The whole table can hear you through the door.",
            "critical_failure": "You drop the phone in the loo. You've still got the gravy boat.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-L",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "best_friend",
                ],
            },
        },
    ],
}
