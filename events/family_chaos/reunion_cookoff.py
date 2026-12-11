# The Great Reunion Cook-Off

EVENT = {
    "id": "family_reunion_cookoff",
    "min_age": 16,
    "max_age": 100,
    "title": "The Great Reunion Cook-Off",
    "description": (
        "The family reunion was meant to be a quiet picnic. Then Aunt "
        "Gwendolyn said Uncle Derek's potato salad was 'a bit wet', and "
        "now there are three barbecues, a judging panel, and a trophy "
        "made from a melted-down gravy boat.\n\n"
        "Every relative is in an apron. Grandad has brought a blowtorch."
    ),
    "options": [
        {
            "label": "Cook your signature dish",
            "description": "You've been perfecting this for years. Sort of.",
            "success": "Your dish is so good that Aunt Gwendolyn and Uncle Derek stop arguing and cry into the same tea towel. You lift the gravy boat trophy high.",
            "failure": "Your signature dish sets off every smoke alarm in a three-mile radius. The fire brigade arrive, taste it, and politely ask you to stop.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": 10, "social": 8}
        },
        {
            "label": "Sabotage the competition",
            "description": "A little extra salt in the right places.",
            "success": "Nobody suspects a thing. You win by default and carry the shame quietly, but also the trophy, quite loudly.",
            "failure": "You are caught red-handed with a pepper grinder in Gran's trifle. You are banished to the kids' table for the next 15 reunions.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": 8, "money": 5, "stress": -4}
        },
        {
            "label": "Volunteer as judge",
            "description": "All the food, none of the cooking.",
            "success": "You eat 37 dishes, give everyone a diplomatic 'joint first place' and are hailed as the family's wisest member. Nobody remembers who won.",
            "failure": "You eat 37 dishes and declare the cat's food bowl the winner by mistake. Two branches of the family no longer speak to you.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": 10, "happiness": 6, "health": 3}
        },
        {
            "label": "Order a takeaway",
            "description": "Enter a Burger Baron meal and say you made it.",
            "success": "The judges declare it 'suspiciously consistent' but give you first place anyway. You will take this secret to the grave.",
            "failure": "The delivery driver shouts 'BURGER BARON ORDER FOR YOU!' across the garden mid-judging. Grandad turns off the blowtorch in disgust.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": -8, "happiness": 6, "money": -8}
        }
    ]
}
