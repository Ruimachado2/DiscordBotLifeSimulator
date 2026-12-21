# School Photo Day

EVENT = {
    "id": "rebel_school_photo_day",
    "stages": ["teen"],
    "title": "School Photo Day",
    "description": (
        "It's School Photo Day. Your mum has done your hair with a wet comb and a worrying look. A chap with a camera and a fake bookcase is calling you forward.\n\n"
        "The photograph will be on the mantelpiece for the next thirty years. No pressure."
    ),
    "options": [
        {
            "label": "Do a normal smile",
            "description": "A safe choice. A boring choice. A choice.",
            "critical_success": "It's a perfect school photo. Your relatives frame it, your teachers keep a copy and a stranger asks for your autograph.",
            "success": "A nice, clean photo. Your gran puts it on the fridge and says you look 'so grown up'.",
            "mild_success": "A decent photo, with only one eyebrow higher than the other.",
            "mild_failure": "You blink at the wrong moment. You look like you've just heard something shocking.",
            "failure": "The flash catches you mid-sneeze, which becomes the family photo for ever.",
            "critical_failure": "The photographer mixes you up with another child, and a stranger's face is on your mantelpiece for thirty years.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "-S"},
        },
        {
            "label": "Pull a daring pose",
            "description": "Chin up. Eyes sideways. Be iconic.",
            "critical_success": "Your pose is so cool the photographer drops the camera. The picture is on the cover of the school prospectus for years.",
            "success": "You look like a magazine model. Your friends cheer and the photographer asks if you're 'with an agency'.",
            "mild_success": "You look more or less cool, apart from the ear. The ear looks nervous.",
            "mild_failure": "You look like you're doing a bad impression of someone doing an impression.",
            "failure": "You pose so hard you pull a muscle in your neck. The picture shows a pupil in pain, but looking dramatic.",
            "critical_failure": "The proof shows a confused ferret trying to hail a taxi. It's you. It's on the wall.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "failure_effects": {"social": "-M"},
            "effects": {"social": "+M", "happiness": "+M"},
        },
        {
            "label": "Photobomb the group shot",
            "description": "Make a legend of yourself.",
            "critical_success": "You appear in the group photo as a ghostly blur in the perfect spot and the school buys three hundred copies. You're a hero.",
            "success": "Your photobomb is a masterpiece. The teachers pretend not to see, and then buy a copy.",
            "mild_success": "The photobomb is fine, but you were out of focus and the picture is mostly your elbow.",
            "mild_failure": "You photobomb the wrong class. They are not impressed and not in your year.",
            "failure": "You photobomb the head teacher, who is, unfortunately, in the picture.",
            "critical_failure": "You photobomb the whole school photo and nobody laughs. The silence lasts an age.",
            "checks": {"social": 1, "stress": -1},
            "failure_effects": {"stress": "+M"},
            "effects": {"social": "+L", "happiness": "+M"},
        },
        {
            "label": "Hide in the toilets",
            "description": "The best photo is no photo.",
            "critical_success": "You hide so well that the school gives up and posts you a free photo anyway, which you tear up with dignity.",
            "success": "You miss the photo. Everyone assumes you were ill, so you get a day's sympathy and a custard cream.",
            "mild_success": "You miss the photo, but they take it again in a fortnight, with your hair even more terrible.",
            "mild_failure": "The toilet has a queue. You meet six new people in it, and one of them is a teacher.",
            "failure": "You're discovered by the photographer, who also needed the toilet.",
            "critical_failure": "You hide in the toilets and get locked in. You miss the photo, lunch and a PE lesson.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
