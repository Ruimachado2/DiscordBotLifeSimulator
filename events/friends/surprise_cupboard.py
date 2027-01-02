# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_goats_owner [friends/goats_owner.py]: negotiate_with_the_goat on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# The Surprise Party Cupboard

EVENT = {
    "id": "friend_surprise_cupboard",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Surprise Party Cupboard",
    "description": (
        "You're hiding in a cupboard for a mate's surprise party. So is a "
        "goat. Nobody knows who brought the goat, and the goat isn't "
        "saying.\n\n"
        "Footsteps in the hall. The lights are off. The goat has started "
        "eating your sleeve."
    ),
    "options": [
        {
            "label": "Jump out and shout SURPRISE",
            "description": "Timing is everything.",
            "critical_success": "Perfect timing. Your mate screams, laughs, cries and hugs the goat. The goat is now the guest of honour.",
            "success": "You burst out at exactly the right moment. The party roars into life and the goat does a little dance.",
            "mild_success": "You jump out a touch early and shout 'SURPRI-' at the postman. He's delighted. Your mate arrives two minutes later.",
            "mild_failure": "You jump out at the cat. The cat leaves home. The real surprise is ruined by the yowling.",
            "failure": "It's your mate's nan. She drops her trifle on the goat, and the goat takes it personally.",
            "critical_failure": "It's a burglar. He's so frightened he gives everything back, plus his own telly, and you have to explain it all to the police.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Negotiate with the goat",
            "description": "It's eating your clothes. Something must be done.",
            "critical_success": "The goat agrees to eat only the wrapping paper. It's a great help with the presents and leaves with its own party bag, and then with you.",
            "success": "You offer the goat a party hat. It accepts, stops eating you and follows you home afterwards. Being nice works.",
            "mild_success": "The goat stops eating your sleeve and starts on your other sleeve, and then moves in. It's a kind of progress.",
            "mild_failure": "The goat headbutts the cupboard door open and blows the surprise. Everyone looks at you.",
            "failure": "The goat eats your phone, your keys and one shoe. You walk home with a limp and a grudge.",
            "critical_failure": "The goat eats the birthday card with the cash in it. Your mate assumes you took it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Fall asleep in the cupboard",
            "description": "It's warm. The goat is soft.",
            "critical_success": "You wake up after the party with the goat curled round you and a slice of cake left on your chest. Pure bliss.",
            "success": "A lovely nap. You come out halfway through and claim you were 'guarding the coats'.",
            "mild_success": "You sleep through the surprise but wake up in time for cake. Everyone thinks it's very you.",
            "mild_failure": "You snore during the big moment. Your mate hears it and thinks the house is haunted.",
            "failure": "You wake up at 4am, locked in the cupboard. The goat has gone. So has everyone else.",
            "critical_failure": "You sleepwalk into the party in your socks, mumbling about goats, and fall into the buffet.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
        {
            "label": "Ride the goat into the party",
            "description": "Make an entrance nobody will forget.",
            "critical_success": "You charge in on the goat like a tiny knight. The crowd goes wild and your mate calls it the best birthday of their life.",
            "success": "The goat carries you in triumphantly and only bucks once. Everyone films it and you're a legend.",
            "mild_success": "The goat walks you in very slowly, which is still quite dramatic. A few people clap.",
            "mild_failure": "The goat takes you round the garden instead and drops you in the pond.",
            "failure": "The goat goes through the patio doors. You go through the patio doors. The doors are glass.",
            "critical_failure": "The goat bolts into the road with you on its back, straight into the path of the ice-cream van.",
            "checks": {"fitness": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -25},
            "deadly": "Rode a party goat into the path of an ice-cream van",
        },
    ],
}
