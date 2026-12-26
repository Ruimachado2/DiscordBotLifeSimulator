# The Timetable Lottery

EVENT = {
    "id": "season_school_wrong_timetable",
    "season": "back_to_school",
    "weight": 2,
    "stages": ["teen", "young_adult"],
    "title": "The Timetable Lottery",
    "description": (
        "The new timetable has arrived, and it is a work of fiction. You are apparently in two classrooms at once on Tuesday, and Thursday afternoon is just a picture of a sandwich.\n\n"
        "Nobody can explain it. The office says to 'follow the spirit of it'."
    ),
    "options": [
        {
            "label": "Follow it exactly",
            "description": "You are a good student.",
            "critical_success": "Following it letter by letter finds you a free period that does not exist and a teacher who thanks you for it. You are quietly legendary.",
            "success": "You show up at both rooms, in turns, running. Both teachers are impressed by your dedication.",
            "mild_success": "You miss half of one lesson and all of the sandwich. Not bad.",
            "mild_failure": "You turn up to Thursday's sandwich and there is nothing there. A teacher gives you a sandwich out of pity.",
            "failure": "You spend all morning chasing a room that does not exist. You find a broom cupboard and make friends with a mop.",
            "critical_failure": "The two classes are on opposite sides of the building. You run between them for a term and are known as the Flash.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
        },
        {
            "label": "Make your own timetable",
            "description": "Colour-coded, obviously.",
            "critical_success": "Your timetable is so clear the school adopts it for the whole year. You get a letter of thanks and a gold star.",
            "success": "Your own plan works wonderfully. Everyone is a little jealous of your highlighters.",
            "mild_success": "It mostly works, though one lesson is nowhere to be found. You decide that is a free period.",
            "mild_failure": "The colours confuse you. You are in Maths when it should be Art, wearing the wrong clothes for both.",
            "failure": "You miss two lessons and invent a third. The new lesson turns out to be real. It is a fire drill.",
            "critical_failure": "You swap yourself out of a lesson that was secretly the only one that mattered. A teacher is waiting with a long list.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+S"},
        },
        {
            "label": "Follow the friend who looks sure",
            "description": "They know where they are going.",
            "critical_success": "Your friend has a map, a plan and a flask of tea. You spend the day trailing happily behind and learn something.",
            "success": "They lead you to a perfectly decent lesson. Neither of you knows what it is called.",
            "mild_success": "Your friend is entirely wrong, but with so much confidence you both arrive on time.",
            "mild_failure": "Your friend leads you into the wrong room twice and a cupboard once. You are both calm about it.",
            "failure": "Your friend has no idea either. You both end up in a Year Seven class and learn about volcanoes.",
            "critical_failure": "Your friend has been following a different friend for six weeks. The chain ends at a lost Year Eight.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} leads you to a perfectly decent lesson. Neither of you knows what it is, but you're together.",
                    "failure": "{friend} has no idea either. You both end up in Year Seven, learning about volcanoes, and pass notes.",
                }
            ],
        },
        {
            "label": "Queue at the office for answers",
            "description": "They will have a form.",
            "critical_success": "You are first in the queue, and are given a new timetable on the spot and a biscuit. The office says you are the only reasonable one.",
            "success": "After forty minutes you leave with a corrected timetable and a vague sense of triumph.",
            "mild_success": "You get a fresh timetable that is only slightly wrong. It beats the sandwich.",
            "mild_failure": "The queue is a hundred people long and the office closes for lunch. You take a number. The number is 400.",
            "failure": "You queue for the whole morning and are given the same timetable again. It is slightly more laminated.",
            "critical_failure": "The office tells you the old timetable was correct all along. You have been wrong for two weeks.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
