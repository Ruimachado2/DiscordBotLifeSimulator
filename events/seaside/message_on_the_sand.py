# The Bottle

EVENT = {
    "id": "sea_bottle_message",
    "title": "The Bottle",
    "description": "A green bottle has washed up with a note inside. It reads: 'Whoever finds this, I'm owed a reply.' The return address is a rock just offshore.",
    "options": [
        {
            "label": "Write back at length",
            "description": "Tell them everything.",
            "critical_success": "A reply arrives within the week, wrapped round a pearl.",
            "success": "You start swapping splendid letters with a lighthouse cook.",
            "mild_success": "You get a postcard that says 'noted'.",
            "mild_failure": "Your bottle comes back unopened.",
            "failure": "Your bottle comes back with a bill for the postage.",
            "critical_failure": "Someone replies with your own letter, corrected in red.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-XS",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Row out to the rock",
            "description": "Deliver it in person.",
            "critical_success": "There's an old woman on the rock with tea, cake and a tin of gold coins for anyone who bothered.",
            "success": "You make it there and back, and she's delighted to see you.",
            "mild_success": "You shout your reply from halfway.",
            "mild_failure": "You row in a circle for an hour.",
            "failure": "You lose an oar and have to be towed.",
            "critical_failure": "The boat sinks and you swim home wearing seaweed.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -20,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Sell the bottle",
            "description": "Keep the mystery.",
            "critical_success": "A collector says it's very rare and pays you a surprisingly large sum.",
            "success": "It fetches a nice price at the junk stall.",
            "mild_success": "You get the price of a cornet.",
            "mild_failure": "Nobody wants a wet bottle.",
            "failure": "It breaks in your bag.",
            "critical_failure": "It breaks in your bag and the note tuts.",
            "critical_success_effects": {"money": 250},
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Throw it back",
            "description": "Not your problem.",
            "critical_success": "The sea throws back a much better bottle, full of coins.",
            "success": "It bobs away and your conscience is clear.",
            "mild_success": "It comes back once before going.",
            "mild_failure": "It comes back three times.",
            "failure": "It hits a paddleboarder.",
            "critical_failure": "From now on every wave brings it to your feet.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
