# The Life Model

EVENT = {
    "id": "twilight_life_drawing",
    "stages": [
        "senior",
    ],
    "title": "The Life Model",
    "description": "The art class at the community centre wants a model 'with an interesting old face'. It's fully clothed, it pays in cash, and you have been told you're perfect.",
    "options": [
        {
            "label": "Sit perfectly still",
            "description": "For two hours.",
            "critical_success": "The portraits are superb, the teacher cries and the tips pour in.",
            "success": "You sit like a statue and collect your fee.",
            "mild_success": "You fidget a bit and get paid some of it.",
            "mild_failure": "Your leg goes to sleep and you fall off the chair.",
            "failure": "You sneeze repeatedly and twelve drawings are ruined.",
            "critical_failure": "You nod off with your mouth open, and that's the one they exhibit.",
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Strike a heroic pose",
            "description": "Chin up, one foot on a box.",
            "critical_success": "The painting wins a county prize and hangs in the town hall as 'Valour'.",
            "success": "They say you look like a retired admiral, and you agree.",
            "mild_success": "You hold it for ten minutes before your back gives in and you droop.",
            "mild_failure": "They draw you as a man waiting for a bus.",
            "failure": "Your back locks in mid-salute.",
            "critical_failure": "The box breaks and the pose becomes something else entirely.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": -20,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Give the class some tips",
            "description": "You've seen a lot of art.",
            "critical_success": "Your advice is so good that they ask you to come back as a guest tutor, with a fee.",
            "success": "The students listen closely and the noses in their drawings get much better.",
            "mild_success": "One of them takes your advice about ears.",
            "mild_failure": "The teacher reminds you that the model doesn't speak.",
            "failure": "You're asked to leave before the second half.",
            "critical_failure": "Your remarks make the teacher cry, and not in a good way.",
            "effects": {
                "intelligence": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
        },
        {
            "label": "Join the class instead",
            "description": "Draw the fruit.",
            "critical_success": "Your pear is a masterpiece and somebody offers to buy it.",
            "success": "You discover you're really good at drawing bananas.",
            "mild_success": "It's recognisably fruit.",
            "mild_failure": "You draw a very long apple.",
            "failure": "The paint goes mostly up your sleeve.",
            "critical_failure": "You knock the fruit bowl over and the melon hits the teacher.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
                "money": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
