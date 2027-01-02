# The Bench by the Allotments

EVENT = {
    "id": "twilight_allotment_bench",
    "stages": [
        "senior",
    ],
    "title": "The Bench by the Allotments",
    "description": "The bench by the allotments has been 'your bench' for some years, unofficially. This morning a man with a sandwich is sitting on it, in the exact middle.",
    "options": [
        {
            "label": "Sit down next to him",
            "description": "Very close.",
            "critical_success": "He shares the sandwich, which is excellent, and you gain a bench friend for life.",
            "success": "He shuffles up and you pass a happy hour disagreeing about runner beans.",
            "mild_success": "He shuffles up, a bit, and you get half your bottom on the bench.",
            "mild_failure": "He sighs so loudly that you both leave.",
            "failure": "He stays put and tells you about his knees until dusk.",
            "critical_failure": "You sit on the sandwich. There is egg everywhere and no forgiveness.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Stand nearby and cough",
            "description": "A classic.",
            "critical_success": "He leaps up, apologises and offers to varnish the bench for you.",
            "success": "He takes the hint and moves along, sandwich and all.",
            "mild_success": "He moves to one end. It's a truce.",
            "mild_failure": "He offers you a throat sweet and stays where he is.",
            "failure": "You cough for so long that you start coughing for real.",
            "critical_failure": "You cough until a passer-by calls for help and you have to explain everything.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Produce a small brass plaque",
            "description": "You've had it ready.",
            "critical_success": "The council admires it so much that they screw it on properly and thank you for your service to sitting.",
            "success": "He reads it, salutes and gives up the bench with honour.",
            "mild_success": "He reads it and agrees you may have Tuesdays and Fridays.",
            "mild_failure": "He points out that you've spelt 'reserved' wrongly.",
            "failure": "A council warden takes the plaque away and fines you for putting up brass without permission.",
            "critical_failure": "The plaque turns out to be for somebody's actual memorial. You pay to have it put back, and the whole street hears about it.",
            "effects": {
                "money": "-S",
                "happiness": "+L",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": -130,
            },
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
                "failure": {
                    "council": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "critical_failure_effects": {"social": -20},
        },
        {
            "label": "Find another bench",
            "description": "There are others.",
            "critical_success": "The new bench has a view of the sea and nobody has ever claimed it.",
            "success": "It's a perfectly nice bench and your back approves.",
            "mild_success": "It'll do, though it wobbles.",
            "mild_failure": "The new bench has wet paint.",
            "failure": "The only free bench is next to the bins.",
            "critical_failure": "You give up and sit on an old upturned bucket. It is the wasps' town hall. They take it extremely personally, all nine thousand of them.",
            "effects": {
                "stress": "-S",
                "fitness": "+XS",
            },
            "difficulty": "easy",
            "deadly": "Sat on a wasps' nest looking for a bench",
        },
    ],
}
