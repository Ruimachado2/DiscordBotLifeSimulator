# A slippery bath mat and a hallway that goes on for longer than expected.

EVENT = {
    "id": "freak_bath_mat_surf",
    "title": "The Bath Mat Has Plans",
    "description": (
        "{name} steps out of the shower onto the new bath mat. It is rubber, it has little suckers "
        "on the bottom and it has never once stayed put. It begins to move. The bathroom floor is "
        "tiled. The door is open. The hallway is long and polished.\n\n"
        "You are, technically, surfing."
    ),
    "options": [
        {
            "label": "Ride it out",
            "description": "Knees bent, arms wide.",
            "critical_success": "You glide the whole hallway, spin at the end and land on the doormat. A neighbour calls it the best thing they've seen in the building.",
            "success": "A long smooth slide and a tidy stop at the front door. You're a little damp but proud.",
            "mild_success": "You wobble and flail but stay upright until you hit the wall, gently.",
            "mild_failure": "The mat stops before you do. You continue alone for a short way.",
            "failure": "You land on the hallway floor with a smack and a thump. The mat lies there, innocent.",
            "critical_failure": "You ride the mat out of the bathroom, down every stair and into the coat stand, which was waiting with all its hooks. It was a tremendous ride.",
            "deadly": "Surfed a bath mat down the stairs and into the coat stand",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Grab the towel rail",
            "description": "Anchor yourself and wait.",
            "critical_success": "The rail holds, the mat flies on without you and you land perfectly on the bathroom stool, a bit in awe.",
            "success": "You grab the rail and stay put. The mat leaves, you stay dry-ish.",
            "mild_success": "The rail wobbles but holds. You tell nobody about this.",
            "mild_failure": "The rail comes off the wall a bit. You are holding a rail and a towel.",
            "failure": "The rail comes off entirely and you both go to the floor.",
            "critical_failure": "The rail comes off with half the plaster and a pipe. You now need a plumber.",
            "money_lost": {"critical_failure": -200},
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Sit down on purpose",
            "description": "Control the fall.",
            "critical_success": "You sit down gently, the mat stops and you spend a lovely minute on the floor contemplating life.",
            "success": "A controlled sit. The mat stops. You are fine, seated and dignified.",
            "mild_success": "You sit down harder than planned but nothing breaks.",
            "mild_failure": "You sit down on the soap, which is a mistake.",
            "failure": "You sit down on the soap and shoot into the wall at speed.",
            "critical_failure": "You sit on the soap, shoot out of the door and land in a pile of washing.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Shout for help",
            "description": "Someone must be home.",
            "critical_success": "Someone arrives in time to catch you, and you share a hug and a laugh and a flask of tea.",
            "success": "Someone comes, grabs the mat and hauls you to a halt. Mortified, but fine.",
            "mild_success": "Nobody arrives but the shout feels good.",
            "mild_failure": "A neighbour arrives, sees the scene and films it before helping.",
            "failure": "Your shout startles a neighbour's cat, which scratches you in a panic.",
            "critical_failure": "Your shout is heard by the whole street. A small crowd gathers at the window.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
