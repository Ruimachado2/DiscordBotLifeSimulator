# The Ride-On Lawnmower Derby

EVENT = {
    "id": "sport_lawnmower_derby",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Ride-On Lawnmower Derby",
    "description": (
        "The Grand Mowing Derby is twelve laps round a muddy field on "
        "souped-up ride-on lawnmowers. A neighbour has lent you his mower, "
        "Doris. She has flames painted on the side and no brakes.\n\n"
        "The marshals are wearing helmets. The marshals have never worn helmets before."
    ),
    "options": [
        {
            "label": "Floor it from the start",
            "description": "Doris only has one setting: yes.",
            "critical_success": "You take the lead on lap one and never lose it. Doris does a victory wheelie. The crowd throws grass cuttings like confetti.",
            "success": "You win by half a lap after an overtake round the hay bales that people will talk about for years.",
            "mild_success": "Third place, despite a lap and a half spent mowing the spectators' picnic area by mistake.",
            "mild_failure": "Doris overheats on lap seven and you finish by pushing her. Slowly. In front of everyone.",
            "failure": "You take the hay-bale corner too fast and Doris throws you into the beer tent. Doris finishes the race without you.",
            "critical_failure": "Doris's throttle sticks and she drags you through three hedges and a duck pond. She is never seen again. You are seen, in traction.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Mown down on the final lap by a ride-on mower called Doris",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Drive a clean, careful race",
            "description": "Tortoise, meet hare. Hare has flames on it.",
            "critical_success": "Everyone else crashes into each other on lap ten. You putter past at four miles an hour and win.",
            "success": "Steady laps, no crashes, a respectable fifth. The marshals thank you personally.",
            "mild_success": "You finish eighth out of nine. The ninth was a man who fell asleep.",
            "mild_failure": "You're lapped four times and the crowd starts cheering ironically. Doris seems embarrassed.",
            "failure": "Driving slowly makes you a target. You get rear-ended by a man in a Viking helmet.",
            "critical_failure": "You're so slow the race ends and the field is reopened for a car-boot sale around you. You're still on lap three.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Tune Doris in the shed first",
            "description": "A spanner, a manual and a dream.",
            "critical_success": "You fit Doris with a leaf-blower turbo. She hits 50 miles an hour and the trophy is renamed after her.",
            "success": "A couple of hours of tinkering and Doris purrs. You finish second and earn the neighbour's lifelong respect.",
            "mild_success": "Doris runs better, but now only turns left. Luckily the track only turns left.",
            "mild_failure": "You put Doris back together with three bolts left over. She runs. She rattles. She judges you.",
            "failure": "You fit the wrong part and Doris now mows backwards. You enter in reverse and finish last, gracefully.",
            "critical_failure": "Doris explodes in the shed. The neighbour is very calm about it, and then not calm at all.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
        {
            "label": "Be a marshal instead",
            "description": "A flag, a helmet and a lot of jumping out of the way.",
            "critical_success": "You wave the chequered flag with such authority that a racer proposes to you. You say no but keep the helmet.",
            "success": "You wave flags, dodge mowers and feel extremely official all afternoon.",
            "mild_success": "Good fun, though you wave the wrong flag once and the whole race stops to have a sandwich.",
            "mild_failure": "You have to leap into a hedge twice. The hedge has thorns. You get a free plaster.",
            "failure": "A mower clips your flag and you spin round like a weathervane into a portable toilet.",
            "critical_failure": "You're mown into a neat stripe pattern on lap nine. You'll live. Your trousers won't.",
            "checks": {"health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
