# Eviction Notice

EVENT = {
    "id": "eviction",
    "conditions": {"money": {"max": 10}, "living": ["shared", "own_place"]},
    "weight": 5,
    "title": "Eviction Notice",
    "description": (
        "A letter is taped to your door. You're months behind on "
        "rent and the landlord has had enough: you have two weeks "
        "to pay up or get out."
    ),
    "options": [
        {
            "label": "Ask family for help",
            "description": "Swallow your pride and call home.",
            "critical_success": "Your family covers this month's rent and next month's, and the budgeting talk is surprisingly short and kind.",
            "success": "Your family covers the rent, with a long talk about budgeting.",
            "mild_success": "Your family covers most of the rent, along with a spreadsheet, a lecture and a weekly phone call to check in.",
            "mild_failure": "Your family sends a little money and a lot of advice. It isn't quite enough, but nobody is shouting.",
            "failure": "They help a little, but it isn't enough and things get tense.",
            "critical_failure": "Your family sends a cheque, a lecture and a twelve-page budget plan. The cheque bounces. The lecture does not.",
            "conditions": {"social": {"min": 25}},
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "-XS", "stress": "-M"}
        },
        {
            "label": "Move in with a friend",
            "description": "A couch is better than the street.",
            "critical_success": "Your friend clears out the spare room, cuts you a key and says to stay as long as you like. Home, for now.",
            "success": "Your friend welcomes you in. It's cramped but you're safe.",
            "mild_success": "Your friend takes you in, though the sofa bed has a spring with a personal grudge against you.",
            "mild_failure": "You move in, but the flat is tiny and you keep arguing about the washing up.",
            "failure": "Living together strains the friendship.",
            "critical_failure": "You move in and flood the bathroom on the first night. You can stay, but now your friend only talks to you through notes on the fridge.",
            "conditions": {"social": {"min": 40}},
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S", "social": "+XS", "happiness": "-XS", "stress": "-S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"}
        },
        {
            "label": "Take any job you can find",
            "description": "Double shifts, whatever pays.",
            "critical_success": "You land steady work with extra shifts and a manager who pays early. You cover the rent with some to spare.",
            "success": "You land extra shifts and scrape together the rent just in time.",
            "mild_success": "You get the job and just make the rent, with enough left over for one celebratory biscuit.",
            "mild_failure": "You get the job, but your first payday is a week too late. You're short, and very tired.",
            "failure": "You work yourself to exhaustion and still come up short.",
            "critical_failure": "You get the job and take so many shifts you nap in the stockroom, and you still come up short. The landlord sends a card saying 'nearly'.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"money": "+M", "health": "-S", "stress": "+L"},
            "sets": {"income": 5},
            "failure_sets": {"income": 5}
        },
        {
            "label": "Sell your belongings",
            "description": "Console, bike, anything of value.",
            "critical_success": "Your old console turns out to be a rare collector's item. You pay the rent and have enough left for a treat.",
            "success": "You raise enough to stay. It hurts, but it's just stuff.",
            "mild_success": "You raise just enough to stay, but you had to sell your bed. You're sleeping on the floor for a while.",
            "mild_failure": "You sell a few things for a fraction of what they're worth and still need more. The bike went for a fiver.",
            "failure": "You get far less than you hoped and lose things you loved.",
            "critical_failure": "You accidentally sell the fridge that came with the flat. Now you owe the rent and a fridge.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "-M"},
            "sets": {"personality": {"spender": "-1"}}
        },
        {
            "label": "Ignore it and hope for the best",
            "description": "Maybe the landlord is bluffing.",
            "critical_success": "The landlord wins the lottery and moves abroad without a word. The new agent doesn't seem to know you exist.",
            "success": "The landlord, distracted by other problems, gives you more time.",
            "mild_success": "The landlord gives you another month, but now knocks every Monday to 'see how things are going'.",
            "mild_failure": "A sterner letter arrives, in red ink this time. You hide it under the first one.",
            "failure": "You come home to find the locks changed and your things on the street.",
            "critical_failure": "The landlord changes the locks while you're inside. You climb out of the window and ask a neighbour to pass you your shoes.",
            "checks": {"social": 1},
            "effects": {"money": "+XS", "stress": "-XS", "happiness": "+XS"}
        }
    ]
}
