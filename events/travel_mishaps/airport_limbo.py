# Airport Limbo

EVENT = {
    "id": "travel_airport_limbo",
    "title": "Trapped in Terminal Six",
    "description": (
        "Your flight has been delayed. Then delayed again. It's now day "
        "four. You've made friends with the cleaner, a pilot nobody seems "
        "to employ and a man who claims to have been here since 2008.\n\n"
        "The departures board has started showing flights to places that "
        "don't exist."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Board the flight to nowhere",
            "description": "Gate 99. It's never been used before.",
            "critical_success": "The flight lands in the most beautiful place you've ever seen. You stay a week, come home glowing and can never find it again.",
            "success": "A strange flight to a lovely little island. You come back rested and slightly confused.",
            "mild_success": "The flight goes in a big circle and lands back at the same airport, but the snacks were great.",
            "mild_failure": "The flight lands somewhere very cold and very foggy. You get the next flight back. It takes two days.",
            "failure": "The plane turns out to be the airport's training simulator. You spend six hours in a hangar.",
            "critical_failure": "The flight to nowhere goes exactly there. Nobody ever sees the plane again.",
            "checks": {"happiness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Boarded the flight to nowhere from Gate 99",
        },
        {
            "label": "Build a life in the terminal",
            "description": "There's a chemist, a pub and free Wi-Fi. What else do you need?",
            "critical_success": "You become the Mayor of Terminal Six. The airport gives you a small office and a parking space. Life is oddly good.",
            "success": "You make a cosy corner by the window, read three books and make real friends.",
            "mild_success": "It's not bad. You learn the cleaner's whole family history.",
            "mild_failure": "The airport chairs ruin your back. Every one of them has an armrest in the wrong place.",
            "failure": "Security move you on every two hours. You haven't slept since Tuesday.",
            "critical_failure": "The man who has been here since 2008 claims your corner is his. It turns into a feud.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've slept on floors on four continents. You make a cosy corner by the window, and the man who's been here since 2008 asks you for tips.",
                    "failure": "All that travelling and you've never met security like this. They move you on every two hours.",
                }
            ],
        },
        {
            "label": "Demand compensation",
            "description": "Four days. That must be worth something.",
            "critical_success": "The airline gives you a massive cheque, a lifetime of free flights and a small bronze statue of you in the terminal.",
            "success": "After a lot of paperwork, you get a decent cheque and a voucher for a sandwich.",
            "mild_success": "You get some money back. And a mug.",
            "mild_failure": "The airline sends you a form. It's the size of a phone book and has no pen.",
            "failure": "The airline argues the delay was 'an act of goose'. You get nothing.",
            "critical_failure": "The airline countersues you for 'loitering for four days'. You lose.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-S"},
        },
        {
            "label": "Go home and take the train",
            "description": "Give up. Get the train.",
            "critical_success": "A wonderful train journey through the mountains. You meet fascinating people and arrive before the plane would have.",
            "success": "The train takes longer, but it's comfortable and you arrive in one piece.",
            "mild_success": "The train gets you there, though you're stuck in the seat next to the toilet.",
            "mild_failure": "The train is cancelled. A rail replacement service is waiting outside.",
            "failure": "You get on the wrong train and end up somewhere even further away.",
            "critical_failure": "The train breaks down outside the airport. You can see your gate from the window.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "-S"},
        },
        {
            "label": "Fetch your saucer",
            "description": "You have a licence. Why are you queuing?",
            "critical_failure": "It's clamped in the long stay car park.",
            "failure": "You land in the wrong country, then the wrong one again.",
            "mild_failure": "You get there, a week late, from above.",
            "mild_success": "A quick hop. No queues.",
            "success": "You're on the beach before the board updates.",
            "critical_success": "You give half the terminal a lift. They never stop thanking you.",
            "conditions": {
                "experiences": ["saucer_pilot"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+M",
                "money": "-S",
            },
        },
    ],
}
