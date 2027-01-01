# The Parking Ticket Incident

EVENT = {
    "id": "admin_parking_ticket_incident",
    "title": "The Parking Ticket Incident",
    "description": (
        "You got a parking ticket for leaving your car 30 seconds too long "
        "outside a bakery. You appealed. The appeal was rejected. You "
        "appealed the rejection.\n\n"
        "Three weeks later, the Embassy of the Grand Duchy of Velmoravia "
        "has issued a formal statement about your hatchback, and there is "
        "a news helicopter circling your house."
    ),
    "conditions": {"flags": ["item_car"]},
    "options": [
        {
            "label": "Pay the fine and apologise",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "money_parking_fine_appeal"}]},
                    "success": "You've had a parking fine before and you know when to fold. You pay, the Duchy accepts your apology and you receive a medal for 'services to not arguing'.",
                    "failure": "Your payment gets mixed up with your last parking fine and accidentally collapses the Velmoravian currency. There are calls.",
                }
            ],
            "description": "It was only £30. Make it stop.",
            "critical_success": (
                "Your apology is so gracious that Velmoravia makes you an "
                "honorary noble. You still pay the fine, but now you have a "
                "sash."
            ),
            "success": (
                "You pay the fine. The Duchy accepts your apology and the "
                "crisis is averted. You receive a medal for 'services to "
                "international calm' and a free croissant."
            ),
            "mild_success": (
                "The crisis ends, but your apology is mistranslated and the "
                "Grand Duchy now believes you have proposed marriage to it."
            ),
            "mild_failure": (
                "The fine is paid, but the apology goes to the wrong embassy. "
                "The helicopter keeps circling for another week."
            ),
            "failure": (
                "Your payment is processed in the wrong currency and "
                "accidentally collapses the Velmoravian economy. You now "
                "owe £30, plus one small country."
            ),
            "critical_failure": (
                "Your apology is read out at the wrong embassy and starts a "
                "second, unrelated crisis. Two nations now know your number "
                "plate by heart."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S", "money": "-L"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Take it to the United Councils",
            "description": "This is about principle now.",
            "critical_success": (
                "Your speech abolishes parking fines worldwide. A statue of "
                "your hatchback is unveiled and every bakery on Earth owes "
                "you a bun."
            ),
            "success": (
                "Your 40-minute speech on the injustice of bakery parking "
                "receives a standing ovation from 190 nations. A new "
                "international law is named after you."
            ),
            "mild_success": (
                "The speech goes well, but the law named after you only "
                "applies to bicycles, on Tuesdays."
            ),
            "mild_failure": (
                "You lose your notes and spend 40 minutes describing your "
                "hatchback's upholstery. Polite applause. The motion is "
                "postponed."
            ),
            "failure": (
                "You trip on the way to the podium and spill coffee on the "
                "Velmoravian ambassador. Three countries recall their "
                "diplomats. Your car is now officially a 'disputed territory'."
            ),
            "critical_failure": (
                "You read out your shopping list instead of your speech. "
                "Velmoravia declares war on your car and the bakery is "
                "evacuated."
            ),
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+L", "intelligence": "+M", "happiness": "+M"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Declare your car independent",
            "description": "New nation. Population: you. Two seats.",
            "critical_success": (
                "Hatchbackia joins the United Councils, prints its own stamps "
                "and becomes a famous tax haven with excellent cupholders."
            ),
            "success": (
                "The Free Republic of Hatchbackia is recognised by two "
                "countries and a very enthusiastic seagull. As a sovereign "
                "nation, you are immune to parking fines forever."
            ),
            "mild_success": (
                "Hatchbackia is recognised by one country and the seagull, "
                "but you still have to pay to park at the supermarket."
            ),
            "mild_failure": (
                "Hatchbackia survives as a country, but not as a car. The "
                "traffic warden tows it on Monday and you rule an empty "
                "parking space."
            ),
            "failure": (
                "Hatchbackia is immediately invaded by a traffic warden. "
                "The war lasts four minutes. You surrender your car keys "
                "and your national anthem (a car horn)."
            ),
            "critical_failure": (
                "Hatchbackia is invaded, annexed and towed. Your car is now a province of Velmoravia, you need a visa to sit in it and the release fee is enormous."
            ),
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_sets": {"flags": ["-item_car"]},
            "money_lost": {"critical_failure": -240},
        },
        {
            "label": "Hide in the bakery",
            "description": "Wait it out among the pastries.",
            "critical_success": (
                "You emerge a master baker. Your sourdough wins a national "
                "prize, and nobody remembers anything about a hatchback."
            ),
            "success": (
                "The diplomats eventually forget about you. The baker teaches "
                "you to make sourdough. You emerge months later, calm, wiser "
                "and smelling wonderful."
            ),
            "mild_success": (
                "The diplomats forget you eventually, but not before you've "
                "eaten forty croissants. You feel calm, wise and slightly "
                "round."
            ),
            "mild_failure": (
                "You're found behind the bread rolls after two hours and feel "
                "obliged to buy all of them. The helicopter films you "
                "leaving."
            ),
            "failure": (
                "The bakery is declared neutral ground for peace talks. You "
                "spend nine hours wedged behind a croissant cabinet while "
                "world leaders argue about your hatchback."
            ),
            "critical_failure": (
                "You fall into the dough mixer and are kneaded for a full "
                "cycle on live television. The baker sells the footage."
            ),
            "checks": {"stress": -1, "health": 1},
            "effects": {"stress": "-M", "health": "+S", "happiness": "+S"},
            "critical_success_sets": {"experiences": ["master_baker"]},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Cancel it from your desk",
            "key": "member_cancel_it_at_your_desk",
            "description": "It's one button. Probably.",
            "critical_success": "It's cancelled, and the Grand Duchy sends a crate of its finest biscuits to the official who showed mercy.",
            "success": "One button. The ticket vanishes and the helicopter goes home.",
            "mild_success": "It's cancelled, though the helicopter stays on out of habit.",
            "mild_failure": "The button was Print. You now have ninety copies of your own ticket.",
            "failure": "Cancelling your own ticket is flagged. There's a fine for that, on top of the fine.",
            "critical_failure": "You cancel every ticket in town except yours, and pay it in front of the man from the paper.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
