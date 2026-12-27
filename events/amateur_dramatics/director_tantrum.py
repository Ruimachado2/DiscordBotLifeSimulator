# The Director Has Resigned

EVENT = {
    "id": "play_director_tantrum",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Director Has Resigned",
    "description": "Three days before opening, the director has resigned from inside the stationery cupboard. She says nobody understands her vision.",
    "options": [
        {
            "label": "Coax her out",
            "description": "Speak softly through the door.",
            "critical_success": "She emerges transformed, hugs everyone and dedicates the production to you.",
            "success": "She comes out for a custard cream and takes back the reins.",
            "mild_success": "She comes out, but only as far as the doorway, and directs from there.",
            "mild_failure": "She passes notes under the door, all about your acting.",
            "failure": "You get shut in with her for the whole evening.",
            "critical_failure": "She comes out, announces that you were the problem and goes back in.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "+S",
            },
        },
        {
            "label": "Seize the director's chair",
            "description": "Your vision now.",
            "critical_success": "Your production is a triumph and the old director asks to audition for you.",
            "success": "You keep it together. The cast calls you 'boss' half seriously.",
            "mild_success": "It runs, raggedly.",
            "mild_failure": "Nobody listens. Gerry does his own thing with a parrot.",
            "failure": "Your vision involves fog. The hut's alarms disagree.",
            "critical_failure": "The cast mutinies and locks you in the cupboard she's just vacated.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Go for chips",
            "description": "It'll sort itself out.",
            "critical_success": "You return with chips and the smell lures her out. You've saved the show by accident.",
            "success": "Lovely chips. By the time you're back it's all settled.",
            "mild_success": "Settled, but they've given your part some of your lines away.",
            "mild_failure": "You return to find you're the director now, unasked.",
            "failure": "A gull has the chips and the cast has no director.",
            "critical_failure": "The cast assume you've resigned too and recast you.",
            "effects": {
                "money": "-XS",
                "happiness": "+S",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Just keep rehearsing",
            "description": "Who needs a director?",
            "critical_success": "Without anyone shouting, it's suddenly very good.",
            "success": "You muddle through with dignity.",
            "mild_success": "You get to the interval.",
            "mild_failure": "Three people enter at once from the same door.",
            "failure": "The play now lasts five hours.",
            "critical_failure": "The plot is lost altogether and so are two cast members, somewhere backstage.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "intelligence": "+S",
            },
        },
    ],
}
