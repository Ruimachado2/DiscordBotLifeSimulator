# The Raccoon Returns
# Follow-up to The Lodger in the Back Seat.

EVENT = {
    "id": "pet_raccoon_returns",
    "min_age": 17,
    "max_age": 100,
    "requires": ["pet_raccoon_car"],
    "weight": 2,
    "once": True,
    "title": "The Raccoon Returns",
    "description": (
        "Remember the raccoon from your car? It's back. It has brought its "
        "entire extended family, a small marching band and a hand-painted "
        "banner that reads \"RACCOON RIGHTS NOW\".\n\n"
        "They are camped on your lawn and the leader is waving a list of "
        "demands written on a pizza box."
    ),
    "options": [
        {
            "label": "Negotiate",
            "description": "Read the pizza box. Seriously consider it.",
            "success": "You agree to one bin night a week of 'unrestricted access'. The raccoons sign the treaty with muddy paw prints. Peace in our time.",
            "failure": "You accidentally agree to clause 7, which hands over your kitchen on bank holidays. They have already started redecorating.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": -10, "social": 6}
        },
        {
            "label": "Join the protest",
            "description": "Honestly, they make some good points.",
            "success": "You grab a placard and march with them. The local paper runs a heart-warming photo. You are elected honorary raccoon.",
            "failure": "The police arrive and, after a quick look, decide you are the ringleader. The raccoons all deny knowing you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 10, "happiness": 8}
        },
        {
            "label": "Out-raccoon them",
            "description": "Climb into their bin. Assert yourself.",
            "success": "You eat a cold chip out of the bin while maintaining eye contact. The raccoons, horrified and impressed, leave at once.",
            "failure": "You get stuck in the bin. The raccoons put the lid on and roll you down the street to the sound of the marching band.",
            "checks": {"health": 1},
            "effects": {"happiness": 6, "health": 5, "stress": -6}
        },
        {
            "label": "Start a raccoon business",
            "description": "That marching band is very good.",
            "success": "You book the raccoon band for weddings and birthdays. They are a sensation. You take a modest 20 percent.",
            "failure": "The band goes on strike before their first gig, demanding better snacks. You end up paying for a buffet nobody else eats.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1, "social": 1},
            "effects": {"money": 14, "happiness": 5}
        }
    ]
}
