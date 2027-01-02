# The Secret Handshake

EVENT = {
    "id": "rebel_secret_handshake",
    "stages": ["teen"],
    "title": "The Secret Handshake",
    "description": (
        "You and your friends have invented a secret handshake. It started as "
        "a fist bump. It now has eleven steps, a spin and a whistle.\n\n"
        "Nobody can remember all of it, including the person who invented it."
    ),
    "options": [
        {
            "label": "Teach it to the whole year",
            "description": "Go big or go home.",
            "critical_success": "By lunch the whole year is doing it. Even the head teacher gets the spin right, to your quiet delight.",
            "success": "A good number of people learn it. People nod at you in the school corridors. It feels like being famous.",
            "mild_success": "Half the year gets it, and the other half does it wrong on purpose.",
            "mild_failure": "Everyone does a different version. Nobody can shake hands with anybody.",
            "failure": "A younger pupil does it to a teacher and gets a detention for 'rude hand signs'.",
            "critical_failure": "The whistle part sets off the fire alarm. The whole school is outside for forty minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
        {
            "label": "Keep it truly secret",
            "description": "Only the four of you.",
            "critical_success": "The handshake becomes legend. People only whisper about it and you feel like a spy.",
            "success": "A tight little group, one spin and one whistle at a time. It feels special.",
            "mild_success": "You do it in secret and nobody notices, which is the whole point.",
            "mild_failure": "Someone spots you doing it in the car park and asks if you are all okay.",
            "failure": "One friend tells their cousin. The cousin tells everyone. It is no longer secret.",
            "critical_failure": "A rival group invents a handshake that is better and has twelve steps. You are outdone.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "Only you and {friend} know all eleven steps. You could use it to identify each other in a crisis.",
                    "mild_success": "{friend} remembers ten steps and bluffs the whistle. Nobody else notices.",
                    "failure": "{friend} teaches it to a cousin 'just this once'. You give them a very long look.",
                }
            ],
        },
        {
            "label": "Simplify it back to a fist bump",
            "description": "Less is more.",
            "critical_success": "The fist bump becomes the new school fashion. Everyone says it is wonderfully simple.",
            "success": "It works much better and takes one second. Everyone is relieved.",
            "mild_success": "Some of the group are sad, but the corridors are no longer blocked.",
            "mild_failure": "One friend refuses to drop the spin and does it alone, in silence.",
            "failure": "The friends fall out over the spin. It takes a week and a packet of biscuits to fix it.",
            "critical_failure": "The group splits into the Spin and the No-Spin. They hold separate lunch tables.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Add a twelfth step",
            "description": "It needs an extra fancy move.",
            "critical_success": "The twelfth step is a backwards bow that everyone adores. It becomes the tradition.",
            "success": "The bow is a hit. The handshake is now a minor performance.",
            "mild_success": "It's a little long, but it's nice and nobody complains.",
            "mild_failure": "The new step knocks a plant over. The plant forgives you slowly.",
            "failure": "The extra step ends with someone's elbow in someone's eye. Plasters are used.",
            "critical_failure": "The handshake now takes ninety seconds. You are late for three lessons in a row, and your marks show it.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "critical_failure_effects": {"academics": "-M"},
        },
    ],
}
