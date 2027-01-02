# The Kitchen Radio Disagrees

EVENT = {
    "id": "radio_radio_in_the_wall",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Kitchen Radio Disagrees",
    "description": "Your kitchen radio has started answering back to the presenter. Now it has moved on to your choice of breakfast.",
    "options": [
        {
            "label": "Debate it",
            "description": "It's wrong about marmalade.",
            "critical_success": "You win so easily that it admits it was wrong and plays your favourite songs from then on.",
            "success": "A lively, fair exchange. You part as friends.",
            "mild_success": "A draw. It gets the last word.",
            "mild_failure": "It has facts. You have toast.",
            "failure": "It quotes things you said in private.",
            "critical_failure": "It puts the whole argument out on air.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Let it have its say",
            "description": "It sounds lonely.",
            "critical_success": "It talks itself out and then, gratefully, reads you the winning numbers.",
            "success": "It calms down. You have a nice morning.",
            "mild_success": "It talks until lunch.",
            "mild_failure": "It tells you about every station it's ever been.",
            "failure": "It takes this as permission to wake you nightly.",
            "critical_failure": "It invites the toaster to join in.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Take out the batteries",
            "description": "That's enough.",
            "critical_success": "Silence. You find the batteries were worth keeping: a coin is taped inside.",
            "success": "Peace and quiet.",
            "mild_success": "It slows down and stops very slowly, complaining.",
            "mild_failure": "It carries on for an hour without them.",
            "failure": "It carries on, louder.",
            "critical_failure": "It has no batteries. It never had any.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
    ],
}
