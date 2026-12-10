# Officially Deceased

EVENT = {
    "id": "admin_legally_dead",
    "min_age": 16,
    "max_age": 100,
    "title": "Officially Deceased",
    "description": (
        "A letter arrives from the Department of Records offering its "
        "condolences on your death. Your bank card stops working. Your "
        "phone contract has been cancelled out of respect.\n\n"
        "When you go to the office in person, the clerk looks at you, "
        "looks at the screen, and says: 'Sorry, the computer says you're "
        "dead. Next!'"
    ),
    "options": [
        {
            "label": "Fill out Form D-47 (Undeath)",
            "description": "There's a form for everything.",
            "success": (
                "After 63 pages, two stamps and a witness statement from "
                "your dentist, you are declared alive again. The clerk even "
                "says 'welcome back'."
            ),
            "failure": (
                "Form D-47 must be signed by the deceased. You sign it. They "
                "reject it because dead people can't sign forms. You are now "
                "also being investigated for forgery."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": 5, "stress": -8, "happiness": 5}
        },
        {
            "label": "Attend your own funeral",
            "description": "Might as well enjoy the buffet.",
            "success": (
                "You give a moving eulogy for yourself. There's not a dry "
                "eye in the room. Everyone agrees it's the best funeral "
                "they've been to and you get loads of free sandwiches."
            ),
            "failure": (
                "Your aunt faints, your uncle calls an exorcist, and your "
                "ex reads a eulogy listing every one of your flaws "
                "alphabetically. It takes 40 minutes."
            ),
            "checks": {"social": 1},
            "effects": {"social": 10, "happiness": 8}
        },
        {
            "label": "Haunt the clerk",
            "description": "If they want a ghost, give them one.",
            "success": (
                "After three days of rattling chains outside his window, the "
                "clerk restores your status and begs you to 'go into the "
                "light'. You go into the light. It's the café across the road."
            ),
            "failure": (
                "The clerk is delighted. He's always wanted to meet a ghost. "
                "He tells the local paper, and now there's a ghost tour that "
                "stops outside your house every evening."
            ),
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": 10, "stress": -5}
        },
        {
            "label": "Enjoy being dead",
            "description": "No bills. No taxes. No emails.",
            "success": (
                "Being dead is great. Nobody chases you for anything. You "
                "take up painting. The tax office sends a sympathy card."
            ),
            "failure": (
                "You discover the dead still get junk mail, and on top of "
                "that you're now charged a 'posthumous admin fee'. The "
                "afterlife has paperwork too."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": -10, "happiness": 6, "money": 4}
        }
    ]
}
