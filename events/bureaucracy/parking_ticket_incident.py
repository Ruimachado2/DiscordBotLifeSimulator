# The Parking Ticket Incident

EVENT = {
    "id": "admin_parking_ticket_incident",
    "min_age": 17,
    "max_age": 100,
    "title": "The Parking Ticket Incident",
    "description": (
        "You got a parking ticket for leaving your car 30 seconds too long "
        "outside a bakery. You appealed. The appeal was rejected. You "
        "appealed the rejection.\n\n"
        "Three weeks later, the Embassy of the Grand Duchy of Velmoravia "
        "has issued a formal statement about your hatchback, and there is "
        "a news helicopter circling your house."
    ),
    "options": [
        {
            "label": "Pay the fine and apologise",
            "description": "It was only £30. Make it stop.",
            "success": (
                "You pay the fine. The Duchy accepts your apology and the "
                "crisis is averted. You receive a medal for 'services to "
                "international calm' and a free croissant."
            ),
            "failure": (
                "Your payment is processed in the wrong currency and "
                "accidentally collapses the Velmoravian economy. You now "
                "owe £30, plus one small country."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": -10, "happiness": 5, "money": -20}
        },
        {
            "label": "Take it to the United Councils",
            "description": "This is about principle now.",
            "success": (
                "Your 40-minute speech on the injustice of bakery parking "
                "receives a standing ovation from 190 nations. A new "
                "international law is named after you."
            ),
            "failure": (
                "You trip on the way to the podium and spill coffee on the "
                "Velmoravian ambassador. Three countries recall their "
                "diplomats. Your car is now officially a 'disputed territory'."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": 12, "intelligence": 6, "happiness": 6}
        },
        {
            "label": "Declare your car independent",
            "description": "New nation. Population: you. Two seats.",
            "success": (
                "The Free Republic of Hatchbackia is recognised by two "
                "countries and a very enthusiastic seagull. As a sovereign "
                "nation, you are immune to parking fines forever."
            ),
            "failure": (
                "Hatchbackia is immediately invaded by a traffic warden. "
                "The war lasts four minutes. You surrender your car keys "
                "and your national anthem (a car horn)."
            ),
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": 12, "social": 6, "money": 4}
        },
        {
            "label": "Hide in the bakery",
            "description": "Wait it out among the pastries.",
            "success": (
                "The diplomats eventually forget about you. The baker teaches "
                "you to make sourdough. You emerge months later, calm, wiser "
                "and smelling wonderful."
            ),
            "failure": (
                "The bakery is declared neutral ground for peace talks. You "
                "spend nine hours wedged behind a croissant cabinet while "
                "world leaders argue about your hatchback."
            ),
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": -8, "health": 5, "happiness": 4}
        }
    ]
}
