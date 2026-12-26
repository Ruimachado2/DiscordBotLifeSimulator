# The Parking Fine Appeal

EVENT = {
    "id": "money_parking_fine_appeal",
    "stages": ["young_adult", "adult"],
    "title": "The Parking Fine Appeal",
    "description": "A parking fine for £60 has arrived. The photo shows your car, parked outside a house that is not yours, in a town you have never been to, at 3am.\n\nYour car is on the drive. You can see it from here.",
    "options": [
        {
            "label": "Appeal it in writing",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_caught"]},
                    "success": "The fine is cancelled with a very brief apology. Nobody has checked your name against the marrow business. You breathe out.",
                    "failure": "The appeals officer is on the village show committee. He remembers the marrow. The fine stays exactly where it is.",
                }
            ],
            "description": "Very polite. Quite long.",
            "critical_success": "The fine is cancelled and the council sends you a gift voucher, a mug and a letter that says 'sorry again'.",
            "success": "The fine is cancelled with a very brief apology.",
            "mild_success": "The fine drops to £30 on a technicality.",
            "mild_failure": "You are asked for more evidence. You send a photo of your car on the drive and a thumbs-up.",
            "failure": "Your appeal is lost, then found, then lost again. The fine is the same.",
            "critical_failure": "Your appeal is rejected and the fine doubles. It also includes a fine for 'tone'.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Go to the council in person",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_parking_ticket_incident"}]},
                    "success": "The clerk sees your name and goes pale. 'Not the Velmoravia one?' The fine is gone before you've sat down.",
                    "mild_success": "The clerk sees your name, remembers the international incident and offers half, just to have you out of the building.",
                    "failure": "The clerk sees your name, remembers Velmoravia and hides. You spend an hour on a very strange course on bin collection.",
                }
            ],
            "description": "Look them in the eye.",
            "critical_success": "The clerk is so charmed that the fine is cancelled and your next three are pre-forgiven.",
            "success": "The clerk looks at your car on the drive photo and laughs. The fine is gone.",
            "mild_success": "The clerk halves the fine and gives you a biscuit.",
            "mild_failure": "A kind clerk takes a look and says it is out of their hands.",
            "failure": "You are in the wrong building and have an hour of a very strange course on bin collection.",
            "critical_failure": "You wait four hours and the office closes. The clerk gives you a leaflet on 'queueing well'.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "stress": "+XS", "happiness": "+XS"},
        },
        {
            "label": "Just pay it",
            "description": "Life is short.",
            "critical_success": "You pay and the council sends back a surprise refund in a card shaped like a car.",
            "success": "You pay and it is over. You sleep very well.",
            "mild_success": "You pay and feel a bit better.",
            "mild_failure": "You pay and get a very long receipt.",
            "failure": "You pay online and it takes your money twice.",
            "critical_failure": "You pay the wrong fine. It is a £400 one. It is for a hot-air balloon.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"money": "-S", "stress": "-S"},
        },
        {
            "label": "Find the other car",
            "description": "Get to the bottom of this.",
            "critical_success": "You find the other car and its owner, who is delighted to meet you. You both agree to be pen pals, and they pay the fine.",
            "success": "You find the other car and its driver pays you back and buys you lunch.",
            "mild_success": "You find a car with a similar number plate and some very nice neighbours.",
            "mild_failure": "You find nobody but a very smug cat on the bonnet.",
            "failure": "You find a car that looks the same. It is an expensive afternoon of petrol.",
            "critical_failure": "The other car is your car, from the future. You will not get any more details. It is a very long afternoon.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+S", "stress": "+XS"},
        },
    ],
}
