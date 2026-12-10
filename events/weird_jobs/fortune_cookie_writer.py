# Your Future Is Now (Your Job)

EVENT = {
    "id": "job_fortune_cookie_writer",
    "min_age": 16,
    "max_age": 100,
    "title": "Your Future Is Now (Your Job)",
    "description": (
        "You've been hired by Lucky Crunch Cookie Co. to write fortune "
        "cookie messages. The quota is 500 fortunes by Friday, and you've "
        "written three.\n\n"
        "One of them is just 'Hello'. Your boss says the cookies ship to "
        "every restaurant in the country on Monday."
    ),
    "options": [
        {
            "label": "Write genuinely wise fortunes",
            "description": "Pour your soul into tiny paper strips.",
            "success": (
                "Your fortunes are so profound that people start framing "
                "them. A philosophy professor cites 'You will find what you "
                "seek, probably under the sofa' in a lecture."
            ),
            "failure": (
                "You overthink it and write 500 fortunes that all say "
                "'Is anything truly real?' Diners nationwide have an "
                "existential crisis over their spring rolls."
            ),
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 7, "happiness": 6, "money": 4}
        },
        {
            "label": "Make the fortunes oddly specific",
            "description": "'Avoid the blue van on Tuesday.'",
            "success": (
                "Against all odds, your fortunes start coming true. A man "
                "really does find a sandwich in his left shoe. You are hailed "
                "as a prophet and get a pay rise."
            ),
            "failure": (
                "People take them seriously. Every blue van in the country "
                "is avoided on Tuesday. Traffic grinds to a halt. A van "
                "drivers' association sends you a strongly worded letter."
            ),
            "checks": {"happiness": 1},
            "effects": {"happiness": 10, "money": 6, "social": 4}
        },
        {
            "label": "Copy-paste 'Help, I'm trapped'",
            "description": "Classic. Gets the job done.",
            "success": (
                "Customers find it hilarious and Lucky Crunch goes viral. "
                "Sales triple. Your boss calls you a marketing genius and "
                "you take the rest of the week off."
            ),
            "failure": (
                "A concerned diner calls the police. Officers raid the "
                "factory to rescue you. You are found eating cookies in a "
                "beanbag. It's very awkward for everyone."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": -8, "money": 5}
        },
        {
            "label": "Hide a treasure map in them",
            "description": "One cookie. One map. One legend.",
            "success": (
                "The nation goes treasure-hunting mad. The treasure is a "
                "biscuit tin full of your own fortunes. Everyone agrees it "
                "was worth it. You're on the evening news."
            ),
            "failure": (
                "You accidentally draw the map to your own house. Hundreds "
                "of people dig up your garden. One of them finds your "
                "neighbour's lost tortoise, so at least that's good."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": 10, "happiness": 8}
        }
    ]
}
