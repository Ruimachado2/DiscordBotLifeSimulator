# Officially Deceased

EVENT = {
    "id": "admin_legally_dead",
    "sets": {"experiences": ["declared_dead"]},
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
            "critical_success": (
                "You're declared alive so efficiently that the office frames "
                "your form as an example to others. The clerk asks for your "
                "autograph."
            ),
            "success": (
                "After 63 pages, two stamps and a witness statement from "
                "your dentist, you are declared alive again. The clerk even "
                "says 'welcome back'."
            ),
            "mild_success": (
                "You're declared alive again, but your middle name is now "
                "listed as 'Deceased'. You'll fill out Form D-48 another day."
            ),
            "mild_failure": (
                "Only page 62 of the form is accepted. You are now officially "
                "'mostly alive', which the bank won't accept either."
            ),
            "failure": (
                "Form D-47 must be signed by the deceased. You sign it. They "
                "reject it because dead people can't sign forms. You are now "
                "also being investigated for forgery."
            ),
            "critical_failure": (
                "The form is processed so badly that you are now legally dead "
                "twice and also, somehow, registered as a small fishing boat."
            ),
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-M", "money": "-XS"},
        },
        {
            "label": "Attend your own funeral",
            "description": "Might as well enjoy the buffet.",
            "critical_success": (
                "Your funeral is such a hit that people start booking you for "
                "theirs. You get a standing ovation, the buffet and three new "
                "friends."
            ),
            "success": (
                "You give a moving eulogy for yourself. There's not a dry "
                "eye in the room. Everyone agrees it's the best funeral "
                "they've been to and you get loads of free sandwiches."
            ),
            "mild_success": (
                "The eulogy goes well, though half the guests leave early "
                "when they discover the sandwiches are all egg."
            ),
            "mild_failure": (
                "Your cousin spots you at the buffet and screams. People are "
                "polite after that, but nobody will pass you the vol-au-"
                "vents."
            ),
            "failure": (
                "Your aunt faints, your uncle calls an exorcist, and a man "
                "nobody recognises reads a eulogy for somebody called "
                "Keith. It takes 40 minutes."
            ),
            # The first one that fits replaces the text above.
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "failure": (
                        "Your aunt faints, your uncle calls an exorcist, and "
                        "{ex} reads a eulogy listing every one of your flaws "
                        "alphabetically. It takes 40 minutes."
                    ),
                },
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "failure": (
                        "Your aunt faints, your uncle calls an exorcist, and "
                        "{partner} reads a eulogy listing every one of your "
                        "flaws alphabetically. It takes 40 minutes."
                    ),
                },
            ],
            "critical_failure": (
                "You're shut in the coffin during the readings by mistake, "
                "and nobody notices until the third hymn. The vicar still "
                "won't speak to you."
            ),
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
        },
        {
            "label": "Haunt the clerk",
            "description": "If they want a ghost, give them one.",
            "critical_success": (
                "The clerk restores your status, fixes your bank account and "
                "offers you a paid job as the office ghost. The chains really "
                "suit you."
            ),
            "success": (
                "After three days of rattling chains outside his window, the "
                "clerk restores your status and begs you to 'go into the "
                "light'. You go into the light. It's the café across the road."
            ),
            "mild_success": (
                "The clerk restores you to 'alive (provisional)'. You have to "
                "come back and rattle chains outside the window every six "
                "months."
            ),
            "mild_failure": (
                "You spend three nights rattling chains outside the wrong "
                "window. Nobody is haunted, and you get a noise complaint."
            ),
            "failure": (
                "The clerk is delighted. He's always wanted to meet a ghost. "
                "He tells the local paper, and now there's a ghost tour that "
                "stops outside your house every evening."
            ),
            "critical_failure": (
                "A real ghost turns up and complains that you're on their "
                "patch. You are now haunted, still dead and still in the "
                "queue. The neighbours, who can hear you both, are not "
                "pleased."
            ),
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "critical_success_sets": {"flags": ["office_ghost"]},
            "failure_sets": {"rep": {"neighbours": "-2"}},
            "critical_failure_sets": {"flags": ["haunted"]},
        },
        {
            "label": "Enjoy being dead",
            "description": "No bills. No taxes. No emails.",
            "critical_success": (
                "Being dead suits you. Your paintings sell brilliantly as "
                "'late works' and the gallery doubles the prices. Anyone who "
                "was after you gives up: you can't chase the dead."
            ),
            "success": (
                "Being dead is great. Nobody chases you for anything. You "
                "take up painting. Anyone who was after you sends a sympathy "
                "card and stops looking."
            ),
            "mild_success": (
                "Being dead is lovely, apart from the neighbours leaving "
                "flowers on your doorstep and gasping when you take the bins "
                "out. At least anyone hunting you has crossed you off."
            ),
            "mild_failure": (
                "Being dead is fine until an old magazine subscription refuses to "
                "cancel. Some contracts outlive everyone."
            ),
            "failure": (
                "You discover the dead still get junk mail, and on top of "
                "that you're now charged a 'posthumous admin fee'. The "
                "afterlife has paperwork too."
            ),
            "critical_failure": (
                "The council sends a hearse to collect you every Tuesday. You "
                "have to explain each time. The driver now waves."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+M", "money": "+XS"},
            "sets": {"flags": ["-wanted_any"]},
        },
        {
            "label": "Reinstate yourself",
            "key": "member_reinstate_yourself",
            "description": "You've got a staff login. Alive: yes or no?",
            "critical_success": "You tick ALIVE, and while you're in there you find three months of pension sent to your ghost. It's yours.",
            "success": "One tick of a box and you're breathing again. Officially.",
            "mild_success": "You're back, though the system insists on 'Alive (Temp)'.",
            "mild_failure": "You tick the box for the person above you in the list. He's thrilled. You're not.",
            "failure": "Editing your own file is a serious matter. The file is locked, with you still dead in it.",
            "critical_failure": "You select all and press something. The whole of your road is now deceased, and they know who did it.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
        },
    ],
}
