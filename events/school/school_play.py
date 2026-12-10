# The School Play

EVENT = {
    "id": "school_play",
    "min_age": 16,
    "max_age": 18,
    "title": "The School Play",
    "description": (
        "The drama teacher pins a poster to the noticeboard: auditions "
        "for the spring play are on Friday. She catches your eye and "
        "says you'd be perfect for the lead.\n\n"
        "Half the school will be watching opening night."
    ),
    "options": [
        {
            "label": "Audition for the lead",
            "description": "Go big or go home.",
            "success": "You land the lead and get a standing ovation on opening night!",
            "failure": "You freeze in the audition and forget your lines in front of everyone.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 10, "happiness": 8, "stress": 6}
        },
        {
            "label": "Join the stage crew",
            "description": "All the fun, none of the spotlight.",
            "success": "You build an amazing set and become part of a tight-knit crew.",
            "failure": "A piece of scenery collapses mid-show. Everyone knows it was yours.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": 5, "happiness": 4, "intelligence": 2}
        },
        {
            "label": "Rewrite the script",
            "description": "The play is boring. You can fix it.",
            "success": "Your rewrite is hilarious. The audience laughs in all the right places.",
            "failure": "The teacher hates your changes and the cast has to relearn everything.",
            "conditions": {"intelligence": {"min": 60}},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "happiness": 6, "social": 3}
        },
        {
            "label": "Skip it",
            "description": "Theatre isn't your thing.",
            "success": "You use the free afternoons to get ahead on homework.",
            "failure": "Everyone talks about the play for weeks and you feel left out.",
            "checks": {"stress": -1},
            "effects": {"stress": -5, "intelligence": 2}
        }
    ]
}
