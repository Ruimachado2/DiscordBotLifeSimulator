# The Bees Have Chosen

EVENT = {
    "id": "pet_bee_swarm",
    "title": "The Bees Have Chosen",
    "description": "A big group of bees has settled on the porch, hanging together like a humming beard. They seem to be waiting for somebody to decide something.",
    "options": [
        {
            "label": "Ring a beekeeper",
            "description": "There's a card in the shop window.",
            "critical_success": "She's thrilled, pays you for the swarm and leaves a jar of honey too.",
            "success": "She scoops them up and gives you honey for your trouble.",
            "mild_success": "She takes most of them.",
            "mild_failure": "She can't come until Friday.",
            "failure": "The number is for a man who only keeps one bee.",
            "critical_failure": "You ring the wrong card and are billed by a chimney sweep.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Coax them into a box",
            "description": "Gently, wearing a colander on your head.",
            "critical_success": "They march in one behind another and you become a keeper of bees, and the whole lane is jealous.",
            "success": "In they go, without a single sting.",
            "mild_success": "You get the box mostly full and only two stings.",
            "mild_failure": "They like your sleeve better than the box.",
            "failure": "You're stung in several memorable places.",
            "critical_failure_effects": {"health": -18},
            "critical_failure": "They chase you the length of the high street and into the baker's.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "difficulty": "hard",
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Talk to them about a deal",
            "key": "negotiate",
            "description": "Speak slowly.",
            "critical_success": "The bees agree to guard the porch against salesmen and leave a dollop of honey weekly.",
            "success": "They consider your points and move to the park.",
            "mild_success": "They move to the other side of the porch.",
            "mild_failure": "They hum louder.",
            "failure": "They move indoors.",
            "critical_failure": "You say something very rude in bee and they remember it.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
                "health": -15,
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Use the back door",
            "description": "For as long as it takes.",
            "critical_success": "By teatime they've gone, leaving a perfect comb of honey behind.",
            "success": "They leave on their own the next morning.",
            "mild_success": "They leave after three days.",
            "mild_failure": "The back door sticks.",
            "failure": "You climb out of a window and tear something.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "They find the back door too.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
                "health": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
