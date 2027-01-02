# The Quiet Carriage

EVENT = {
    "id": "travel_quiet_carriage",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Quiet Carriage",
    "description": (
        "You have sat in the Quiet Carriage. You did not read the sign. A man opposite has read it very carefully, and has been looking at your sandwich for eleven minutes.\n\n"
        "Your phone is about to ring. You can feel it, like a sneeze."
    ),
    "options": [
        {
            "label": "Eat the sandwich silently",
            "description": "One slow bite at a time.",
            "critical_success": "You eat the whole sandwich with no noise at all. The man opposite gives you a slow nod, the highest honour in the carriage.",
            "success": "You finish the sandwich without a sound. A woman across the aisle silently says 'well done'.",
            "mild_success": "One crunchy lettuce leaf gives you away, but nobody says anything. You count it a win.",
            "mild_failure": "The crisps in your bag go off like fireworks. Eleven heads turn.",
            "failure": "The sandwich wrapper is the loudest object in the county. You are asked to leave the carriage by a stare.",
            "critical_failure": "You choke on a pickle and, being in the quiet carriage, try very hard not to cough. You succeed. Nobody notices until the end of the line.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "deadly": "Choked on a pickle so as not to disturb the quiet carriage",
        },
        {
            "label": "Take the call",
            "description": "Whisper. Very fast. Nobody will notice.",
            "critical_success": "Your whisper is so quiet that the caller thinks you are dead and sends flowers. Nobody on the train notices at all.",
            "success": "You finish the call in a whisper in thirty seconds. The carriage lets it pass.",
            "mild_success": "You are told to be quiet twice, but the call is done. It's a small victory.",
            "mild_failure": "Your whisper carries all the way to the buffet. The man opposite writes something down.",
            "failure": "Your ringtone is a goose honking. The carriage turns as one and you whisper-apologise for four stations.",
            "critical_failure": "The call is your mother, on speakerphone, and she wants to talk about your dentist's appointment. For fifteen minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Move to the loud carriage",
            "description": "Freedom, and a bride's party.",
            "critical_success": "The bride and her friends adopt you, give you a sash and a glass of fizz, and you end the journey as the bride's best friend.",
            "success": "The noise is lovely after all that hush. You chat to a stranger and make a friend.",
            "mild_success": "It is noisy, but you find a quiet seat at the end and a tea trolley.",
            "mild_failure": "There is no seat, so you stand next to the toilet for an hour.",
            "failure": "A child plays a recorder next to your ear until your stop. You arrive with a headache.",
            "critical_failure": "The bride's party thinks you're the stripper they ordered. It takes forty minutes and an announcement to clear up.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "The bride and her friends adopt you, give you a sash and a glass of fizz, and you end the journey as the bride's favourite stranger.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "sing_a_power_ballad"}
                        ]
                    },
                    "success": "The loud carriage is singing, and someone recognises you from the night ferry karaoke. You make a friend.",
                    "failure": "Someone from the night ferry spots you and demands your big song, with a child on recorder. You arrive with a headache.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "do_a_duet_with_the_host"}
                        ]
                    },
                    "success": "The loud carriage is singing, and someone recognises you from the night ferry karaoke. You make a friend.",
                    "failure": "Someone from the night ferry spots you and demands your big song, with a child on recorder. You arrive with a headache.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "travel_ferry_karaoke", "option": "sing_a_sea_shanty"}
                        ]
                    },
                    "success": "The loud carriage is singing, and someone recognises you from the night ferry karaoke. You make a friend.",
                    "failure": "Someone from the night ferry spots you and demands your big song, with a child on recorder. You arrive with a headache.",
                },
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M", "stress": "+XS"},
            "critical_failure_effects": {"social": -20, "stress": 20},
        },
        {
            "label": "Fake being asleep",
            "description": "Close your eyes. Breathe. Snore a little.",
            "critical_success": "You fall asleep for real and wake up at your station, rested, with a stranger's blanket draped over you.",
            "success": "Nobody bothers a sleeping passenger. You doze happily for forty minutes.",
            "mild_success": "You doze for ten minutes, wake up with dribble on your chin and feel a bit better.",
            "mild_failure": "You pretend to sleep so well that you miss your stop by one. A kind guard waves you off.",
            "failure": "You snore on purpose and then really snore. The carriage is not amused.",
            "critical_failure": "You wake up at the end of the line, in the depot, with a cleaner asking if you have a ticket.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "health": "+XS", "money": "-XS"},
        },
    ],
}
