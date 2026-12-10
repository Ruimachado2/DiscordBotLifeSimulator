# The Pigeon-Racing Scandal

EVENT = {
    "id": "sport_pigeon_scandal",
    "min_age": 16,
    "max_age": 100,
    "title": "The Pigeon-Racing Scandal",
    "description": (
        "The Mid-Snoddington Pigeon Racing Cup is rocked by scandal: "
        "the reigning champion, a pigeon called Sir Flapsworth, has been "
        "spotted taking the bus.\n\n"
        "As the only person in town without a pigeon, you have been "
        "appointed Chief Investigator. You have a magnifying glass and "
        "a hat that says 'INSPECTOR'."
    ),
    "options": [
        {
            "label": "Interrogate Sir Flapsworth",
            "description": "Bright lamp, hard chair, tiny cup of seeds.",
            "success": "After six hours he cracks and coos a full confession. The Pigeon Racing Board awards you a medal shaped like a crumb.",
            "failure": "Sir Flapsworth stares at you in silence for six hours, then pecks your magnifying glass and walks out. You somehow feel like the guilty one.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": 8, "social": 8}
        },
        {
            "label": "Go undercover as a pigeon",
            "description": "Grey jumper, bobbing head, total commitment.",
            "success": "The flock accepts you as one of their own. You uncover a vast bus-pass forgery ring and become a local legend.",
            "failure": "You commit so hard that you are entered in the next race. You come last. You are disqualified for 'not flying'. Also for 'being a person'.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": 10, "social": 8}
        },
        {
            "label": "Ride the bus yourself",
            "description": "Follow the evidence. Route 42.",
            "success": "You find the whole racing field on the top deck, reading newspapers. You crack the case and get a free day pass.",
            "failure": "You fall asleep and wake up at the end of the line in a town where pigeons are the government. They have heard about you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "stress": -6}
        },
        {
            "label": "Accept the bribe",
            "description": "The pigeon owners offer you a bag of 'treats'.",
            "success": "The treats are actually a bag of gold coins. You declare Sir Flapsworth innocent and retire to a nice flat with no pigeons.",
            "failure": "The treats are actually a bag of birdseed. Every pigeon in the county now follows you everywhere, cooing accusingly.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": 12, "stress": -4}
        }
    ]
}
