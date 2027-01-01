# The Archery Taster Session

EVENT = {
    "id": "sport_archery_taster_session",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Archery Taster Session",
    "description": (
        "You signed up to a one-hour archery taster at the leisure centre, mostly for the cardigan the instructor wears. "
        "Her name is Maureen, she has done this for thirty years, and she says 'nock' with great conviction.\n\n"
        "She hands you a bow and points at a target that looks very far away."
    ),
    "options": [
        {
            "label": "Take it seriously",
            "description": "Feet apart, breathe in, release.",
            "critical_success": "Your arrow lands dead centre and Maureen drops her clipboard. She calls you 'a natural' and writes your name on a certificate.",
            "success": "You hit the gold ring twice and feel a deep calm, like a heron in a cardigan.",
            "mild_success": "Your arrows land mostly on the target and one on the wall behind it. Maureen counts the wall as 'enthusiasm'.",
            "mild_failure": "Your arrows land in a tidy clump, in the grass beside the target. It is a consistent sort of miss.",
            "failure": "You catch your arm with the string and spend the next ten minutes admiring a very fresh bruise.",
            "critical_failure": "An arrow bounces off a pillar and sticks in the fire exit sign. You are asked to leave via a different door.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
        },
        {
            "label": "Aim at the target next door",
            "description": "It looks easier. Slightly closer.",
            "critical_success": "You hit the bullseye on the wrong target, and the neighbouring class, a bit confused, applaud and give you their trophy.",
            "success": "The arrow lands on the neighbours' target, which is, at this point, almost a result.",
            "mild_success": "Your arrow gently lands in the sandbag between the two. Maureen calls it 'diplomatic'.",
            "mild_failure": "A kind member of the other class carries your arrow over, with a tiny sympathetic smile.",
            "failure": "You are given a stern lecture about 'lanes', with a diagram, and a small laminated card.",
            "critical_failure": "You hit the neighbouring instructor's thermos, which pours slowly onto a mat. It was his tea. It was a good tea.",
            "checks": {"social": 1},
            "effects": {"social": "-XS", "happiness": "+S"},
        },
        {
            "label": "Ask Maureen for tips",
            "description": "Thirty years of knowledge, on tap.",
            "critical_success": "Maureen shows you her secret grip and invites you to the club. You win the monthly prize in a month and she cries a bit.",
            "success": "Maureen's tips are gold and you improve at once. She gives you a tiny nod that means the world.",
            "mild_success": "Her tips are good, but she tells them with a lot of stories, so you take half of them in.",
            "mild_failure": "She spends the lesson explaining her knees. You learn a lot about knees, and not much about bows.",
            "failure": "Her advice is so precise you freeze, thinking about thumbs, and cannot shoot at all.",
            "critical_failure": "Maureen demonstrates the perfect shot, perfectly, and you have wandered into the middle of it. She says 'nock' very quietly, one last time.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "deadly": "Stood where Maureen was demonstrating",
        },
        {
            "label": "Take a heroic pose and shoot",
            "description": "If you look like a hero, you'll shoot like one.",
            "critical_success": "The pose is so impressive that the arrow is almost an afterthought. It hits a perfect gold, and a child in the gallery gasps.",
            "success": "You strike a pose, loose an arrow and hit the target. Nobody saw the pose, but it was very good.",
            "mild_success": "The pose is great and the shot is fine. Your confidence is high, and your aim is middling.",
            "mild_failure": "You wobble in the pose and the arrow goes up, and then down, very close to your own foot.",
            "failure": "The heroic pose gives you a twinge in the back and you shoot at the ceiling. A tile falls out.",
            "critical_failure": "The arrow hits the lights and the room goes dark, and in the dark Maureen can be heard saying 'Not again.'",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "health": "-XS"},
        },
    ],
}
