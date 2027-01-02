# The Shared Streaming Password

EVENT = {
    "id": "friend_streaming_password",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Whose Profile Is That?",
    "description": "Six friends share one streaming account and you have just opened it. Your 'Continue Watching' row is now entirely baking shows, a documentary about canals and eleven episodes of something called Gary's Boat.\n\nSomeone has also made a profile called 'Admin (Real)'.",
    "options": [
        {
            "label": "Call a password meeting",
            "key": "call_a_password_summit",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} takes your side from the first minute. One profile each, and no deleting anyone's shows.",
                    "failure": "The meeting splits into sides. {friend} is on the other one, which hurts more than the canal thing.",
                }
            ],
            "description": "Rules will be written.",
            "critical_success": "The meeting produces a rota, a set of rules and a shared snack fund. It is the best-run thing any of you has ever done.",
            "success": "You agree one profile each and no deleting anyone's shows. Priya admits the boat was a lot.",
            "mild_success": "Most of the rules are accepted. Dev insists on keeping 'Admin (Real)' and nobody has the energy to fight him.",
            "mild_failure": "The meeting lasts two hours and ends with a vote on how to vote.",
            "failure": "The meeting splits into sides over who watched the canal documentary. Nobody will say.",
            "critical_failure": "Someone changes the password mid-meeting. You are all locked out and the meeting is over.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Quietly watch Gary's Boat",
            "description": "Find out what the fuss is about.",
            "critical_success": "Gary's Boat is a masterpiece. You tell everyone, and a boat-themed watch party breaks out.",
            "success": "It is very slow and strangely lovely. You finish episode eleven feeling calm.",
            "mild_success": "It is dull, but you like the boat. The boat has a nice face.",
            "mild_failure": "You fall asleep in episode three and wake up in episode nine.",
            "failure": "The episode ends on a scary moment about a rope. You are furious about the rope.",
            "critical_failure": "You watch all of it in one go and now cannot stop saying 'she'll hold, Gary' in public.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Make your own secret profile",
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Crumbles helps you set it up. The recommendations are suspiciously good and mostly about bread.",
                    "failure": "Crumbles logs in as you and rates a hundred baking shows 'love it' for the whole group.",
                }
            ],
            "description": "Call it 'Definitely Not You'.",
            "critical_success": "Nobody spots your profile for months and the app finally understands you. What it suggests is perfect.",
            "success": "Your profile is a peaceful place for watching. What it suggests is strangely good.",
            "mild_success": "Your profile survives a week before Priya adds a profile called 'Definitely You'.",
            "mild_failure": "The profile is found at once because you named it your own name.",
            "failure": "You pick the wrong profile by mistake and rate a hundred films as 'love it' for the whole group.",
            "critical_failure": "The account gets suspended for 'unusual activity'. The unusual activity is you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Pay for your own account",
            "description": "Peace, at a price.",
            "critical_success": "You get a good deal with a free trial of something else. You feel like a person who has their life in order.",
            "success": "A tidy little account of your own. Nobody can touch your shows.",
            "mild_success": "You pay a fair price and feel only slightly smug.",
            "mild_failure": "You forget to cancel the free trial and pay for two things you do not use.",
            "failure": "The price goes up the month after you sign. You pay anyway out of spite.",
            "critical_failure": "You sign up to the wrong service. It only has cooking shows from the nineties.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-M", "happiness": "+S"},
        },
    ],
}
