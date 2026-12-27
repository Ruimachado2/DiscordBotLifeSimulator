# The Family Photo

EVENT = {
    "id": "family_group_photo",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Family Photo",
    "description": (
        "Auntie Maureen has decided this is the year for a proper family "
        "portrait, 'with everyone looking at the camera'. She has borrowed "
        "a tripod and a timer.\n\n"
        "It is the fifteenth attempt. Someone is blinking, someone is "
        "sulking and Uncle Terry has put a tea towel on his head. Maureen "
        "is turning a colour."
    ),
    "options": [
        {
            "label": "Take charge of the camera",
            "description": "Someone competent has to be in charge.",
            "critical_success": "You get a flawless shot with all thirty faces looking at the lens. Maureen frames it and gives you the original, in a glittery card.",
            "success": "The photo is perfect, and Maureen says it's the first time the family has looked normal. She is slightly offended by that.",
            "mild_success": "Most people look at the camera. The tea towel is still there, but you call it character.",
            "mild_failure": "The photo has everyone in it, plus a thumb. It is yours.",
            "failure": "You set the timer wrong and take a lovely picture of the carpet. Maureen has to sit down.",
            "critical_failure": "The tripod collapses onto the cake. Everyone is in the photo, covered in sponge.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_photographer_gone_home",
                                "option": "take_charge",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've shot a whole wedding. The photo is perfect, and Maureen is slightly offended by how easy you make it look.",
                },
            ],
        },
        {
            "label": "Join Uncle Terry with a tea towel",
            "description": "If you can't beat them.",
            "critical_success": "Half the family joins in with towels and tea cosies. The result is the greatest family photo of all time and Maureen cries laughing.",
            "success": "A small crowd of towel-wearers forms. Maureen gives in and joins, with a lovely oven glove.",
            "mild_success": "A few cousins copy you. The photo is a mess but a happy one.",
            "mild_failure": "Nobody else joins in. You and Terry sit under towels like a pair of ghosts.",
            "failure": "Maureen declares that you have ruined the photo and bans you from the next three.",
            "critical_failure": "Terry's tea towel was still damp. The photo shows you both with wet heads and the family in the background rolling their eyes.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
        },
        {
            "label": "Sneak out of the shot",
            "description": "Photos are for other people.",
            "critical_success": "You hide behind a plant and manage to be the family's best-ever photobomb, in the corner of every picture. Everybody loves it.",
            "success": "You slip away to the kitchen for a quiet biscuit. Nobody notices until the end, by which time all is forgiven.",
            "mild_success": "You miss the shot but get a long cuppa. Maureen will tell you about it later.",
            "mild_failure": "Someone spots you mid-sneak and your cousin calls it out. You get a very public ticking-off.",
            "failure": "The photo has a large gap and Maureen sticks a picture of you from 1998 in it. You are in a nappy.",
            "critical_failure": "You lean on the garden gate and fall into the compost heap. It makes it into the photo as a small, muddy blur.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Bribe everyone with sausage rolls",
            "description": "A fed family is a smiling family.",
            "critical_success": "Everyone smiles with their mouth full, and the photo is warm, golden and sausage-roll-shaped. Maureen adds it to the Christmas cards.",
            "success": "The sausage rolls work wonders. Everyone looks at the camera, hungry and hopeful.",
            "mild_success": "Everyone smiles, but there is flaky pastry on three chins.",
            "mild_failure": "The rolls vanish before the photo and the family looks as grumpy as before.",
            "failure": "There are not enough rolls to go round and a cousin is banished to the porch. The photo is tense.",
            "critical_failure": "The dog gets the sausage rolls and chases the cousins around the garden. The photo is a blur of limbs.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
