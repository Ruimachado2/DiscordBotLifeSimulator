# The Job Centre
# Shows up often for adults with no income.

EVENT = {
    "id": "work_job_hunt",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["-has_job"]},
    "weight": 3,
    "title": "The Job Centre",
    "description": (
        "The job centre adviser, a man with three pens behind each "
        'ear, slides four leaflets across the desk. "These are the '
        'only jobs left," he whispers. "Choose wisely."\n\n'
        "One of the leaflets is slightly damp."
    ),
    "options": [
        {
            "label": "Office job at Grey Box Ltd",
            "description": "Spreadsheets. Forever. Decent pay.",
            "critical_success": "You're hired straight into the corner desk with a window, a plant and a chair that spins. The spreadsheets fear you.",
            "success": "You're hired! Your desk has a plant, a stapler and a view of a slightly nicer wall.",
            "mild_success": "You're hired, but your desk is next to the photocopier, which is always jammed and somehow always your problem.",
            "mild_failure": "You're hired, but only to push the post trolley. It has a wonky wheel, and so does the pay.",
            "failure": "You're hired, but only as the person who refills the stapler. The pay is terrible.",
            "critical_failure": "You're hired as assistant to the stapler refiller. The stapler refiller is a very small, very bossy person called Clive. The pay is worse than Clive.",
            "checks": {"intelligence": 1, "academics": 1},
            "effects": {"intelligence": "+XS", "stress": "+M"},
            "sets": {"flags": ["has_job"], "income": 10},
            "failure_sets": {"flags": ["has_job"], "income": 5},
        },
        {
            "label": "Kitchen helper at Burger Baron",
            "key": "kitchen_porter_at_burger_baron",
            "description": "Hot, loud, and you can eat the mistakes.",
            "critical_success": "You're so fast at the sink that Burger Baron makes you Employee of the Month on your first day. Your photo hangs above the fryer.",
            "success": "You're the fastest dishwasher Burger Baron has ever seen. Someone talks about promoting you to the fryer.",
            "mild_success": "You get the job, but the uniform includes a hat shaped like a burger. It's mandatory. It's in all the photos.",
            "mild_failure": "You get the job, but only the late shift scraping the grill. You'll smell of onions until retirement.",
            "failure": "You get the job, but the chips seem to hate you.",
            "critical_failure": "You get the job, then set the ice machine on fire on day one. Nobody knows how. You're demoted to the car park, waving a sign.",
            "checks": {"health": 1},
            "effects": {"social": "+S", "stress": "+S", "health": "-XS"},
            "sets": {"flags": ["has_job"], "income": 7},
            "failure_sets": {"flags": ["has_job"], "income": 5},
        },
        {
            "label": "Professional queue stander",
            "description": "Stand in queues for rich people.",
            "critical_success": "A film star books you for a premiere and tips you a signed poster. Your diary is full for a year.",
            "success": "You have a gift for standing. Celebrities book you weeks in advance.",
            "mild_success": "You get the work, but mostly at the post office on pension day. The queues are long and the clients are cross.",
            "mild_failure": "You get one booking a week, always outside a shop that only sells buttons. It's quiet work.",
            "failure": "You queue for six hours for a man who wanted a different shop.",
            "critical_failure": "You queue for eight hours, reach the front and discover it was the queue for the toilets. Your client halves your fee on the spot.",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "sets": {"flags": ["has_job"], "income": 6},
            "failure_sets": {"flags": ["has_job"], "income": 3},
        },
        {
            "label": "The damp leaflet",
            "description": '"Assistant to a Mysterious Inventor. Excellent pay. Some risk."',
            "critical_success": "The inventor is a genius and pays in gold coins and prototypes. Your eyebrows survive completely. There's a jetpack in your hall.",
            "success": "The inventor is brilliant and pays in gold coins. Your eyebrows are mostly back.",
            "mild_success": "You get the job and the gold coins, plus a faint glow in the dark. Your eyebrows are about half back.",
            "mild_failure": "The trial shift involves a shrink ray. You're the wrong size for a day, and the inventor decides you're 'not a good fit'. Literally.",
            "failure": "Your first task is testing the anti-gravity boots. You spend a week on the ceiling, and the job goes to someone who can reach the floor.",
            "critical_failure_effects": {"health": -30},
            "critical_failure": "A self-buttering toaster blasts you across the workshop. You wake up in hospital with no eyebrows, no job and toast in your hair.",
            "checks": {"intelligence": 1, "academics": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "stress": "+S"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["has_job"], "income": 13},
        },
        {
            "label": "Show him your course certificate",
            "description": "Gold sticker and all.",
            "critical_success": "He has never seen a gold sticker up close. He opens a locked drawer and gives you the job behind it, with a very grand title.",
            "success": "He nods at the sticker and produces a fifth leaflet, a clean dry one. It's a proper desk job.",
            "mild_success": "He's impressed enough to find you something at a desk, if you share the chair.",
            "mild_failure": "He says the sticker is lovely and offers you the stapler post.",
            "failure": "He holds it upside down for some time, then offers you the stapler post.",
            "critical_failure": "His pen leaks all over the certificate. You take the stapler post to get out of the building.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "flags": [
                    "course_certificate",
                ],
            },
            "sets": {
                "flags": ["has_job"],
                "income": 11,
            },
            "failure_sets": {
                "flags": ["has_job"],
                "income": 5,
            },
        },
    ],
}
