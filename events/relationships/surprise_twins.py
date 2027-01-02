# Surprise!

EVENT = {
    "id": "rel_surprise_twins",
    "stages": ["young_adult", "adult"],
    "max_age": 45,
    "conditions": {"partner": ["dating", "married"], "children": {"max": 3}},
    "weight": 1,
    "sets": {"children": "+2"},
    "title": "Surprise!",
    "description": (
        "{partner} sits you down. They have news. They have a scan. "
        "The scan has two little blobs on it.\n\n"
        "Twins. You're having twins. Whether you planned it or not, two "
        "tiny people are on their way."
    ),
    "options": [
        {
            "label": "Panic-buy everything",
            "description": "Two of everything. Immediately.",
            "critical_success": "The twins arrive to a perfect nursery, two rocking chairs and enough nappies to last until they leave for university.",
            "success": "By the time the twins arrive, the house is a fortress of nappies and tiny socks. You are ready for anything.",
            "mild_success": "You buy everything you need, plus forty-two bibs. Nobody needs forty-two bibs. You will find this out over the next four years.",
            "mild_failure": "You buy two of everything, but in the wrong sizes. The twins wear tiny socks as hats for a month.",
            "failure": "You buy two of everything, including two prams, which don't fit through the door. Or in the house at all.",
            "critical_failure": "You buy two of everything, including two cots, two prams and, somehow, two cars. Neither car has room for the prams.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-S", "happiness": "+M"},
        },
        {
            "label": "Read every parenting book",
            "description": "Knowledge is power.",
            "critical_success": "You read every book and then write a better one. The twins sleep through the night from week one, and your book sells to other tired parents.",
            "success": "You become an expert. Other parents ask you for advice. The twins sleep through the night by week three.",
            "mild_success": "The books mostly help. The twins sleep through the night on alternate nights, and never the same twin.",
            "mild_failure": "The books disagree, so you follow the shortest one. It's about training puppies. It half works.",
            "failure": "Every book says something different. You end up with a schedule written by twelve authors that nobody follows.",
            "critical_failure": "You read so many books you forget to sleep. You nod off standing up at the twins' first check-up, holding a book about sleep.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Call in the grandparents",
            "description": "Lots of helpers make the job easier.",
            "critical_success": "The grandparents cook, clean and do the night feeds. When they leave, the twins cry for them. So do you.",
            "success": "The grandparents move in for a month and it's wonderful. You sleep. You even shower.",
            "mild_success": "The grandparents help with everything, but turn the heating up until the house feels like a sauna. The twins love it. You sweat through a month.",
            "mild_failure": "The grandparents argue for three weeks about how to fold a nappy. You spend more time refereeing than sleeping.",
            "failure": "The grandparents move in for a month and reorganise everything. You can't find a single spoon.",
            "critical_failure": "The grandparents bring in a strict 1950s routine. The twins thrive. You are sent to bed at 7pm and lose the remote.",
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "The grandparents move in for a month. Your eldest, {child}, runs the whole household from the sofa and frankly does it best.",
                    "failure": "The grandparents move in and reorganise everything, including {child}, who has started asking when they're all going home.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Embrace the chaos",
            "description": "Two babies. How bad can it be?",
            "critical_success": "The twins are delightful chaos from day one. They laugh at each other, at you, at the ceiling. You've never been so tired or so happy.",
            "success": "It's chaotic, loud and sticky, and you've never laughed so much. The twins are a comedy double act from day one.",
            "mild_success": "It's chaotic and wonderful, but there's always a nappy somewhere you didn't put one. Including your coat pocket.",
            "mild_failure": "It's bad, but survivable. You sleep in twenty-minute shifts and once put a twin's dummy in your own mouth.",
            "failure": "Very bad, it turns out. You haven't slept since. You have forgotten what the sky looks like.",
            "critical_failure": "You haven't slept in a month. You've started talking to the kettle. The kettle has started talking back.",
            "checks": {"happiness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 25, "health": -15},
        },
    ],
}
